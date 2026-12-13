"""Final A3 tiers per split (pilot = exploratory, scale = confirmatory, all).
Inputs: results/final_tgt_k7p.csv (classified + K7 + persistence), results/final_sky_k7.csv, results/exp/*/meta.json
python src/summarize.py -> results/final_summary.json, results/final_candidates_stellar.csv, results/final_lone_galaxy_qso.csv
"""
import glob, json, os
import numpy as np, pandas as pd
from scipy import stats

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.environ.get('RESDIR', os.path.join(ROOT, 'results'))
EXPD = os.path.join(ROOT, 'results', 'exp')


def pci(k):
    lo = 0.0 if k == 0 else stats.chi2.ppf(0.025, 2 * k) / 2
    return lo, stats.chi2.ppf(0.975, 2 * k + 2) / 2


def main():
    pil = set(json.load(open(os.path.join(RES, 'pilot_expids.json'))))
    t = pd.read_csv(os.path.join(RES, 'final_tgt.csv'), low_memory=False)
    kp = pd.read_csv(os.path.join(RES, 'final_tgt_k7p.csv'), low_memory=False)
    key = ['EXPID', 'CAM', 'PETAL', 'FIDX', 'PIX']
    t = t.merge(kp[key + ['K7_HYP', 'K7_Z', 'K7_DETAIL', 'PERSIST', 'N_OTHER', 'N_DEEP', 'OTHER']], on=key, how='left')
    plx = []
    for e, g in t.groupby('EXPID'):
        fm = pd.read_parquet(os.path.join(EXPD, str(e), 'fibermap.parquet'), columns=['PETAL', 'FIDX', 'PARALLAX', 'GAIA_G', 'RA', 'DEC'])
        plx.append(g[key].merge(fm, on=['PETAL', 'FIDX'], how='left'))
    t = t.merge(pd.concat(plx), on=key, how='left')
    s = pd.read_csv(os.path.join(RES, 'final_sky_k7.csv'), low_memory=False)
    # stellar spectra counts per split
    cnt = {}
    for f in glob.glob(os.path.join(EXPD, '*', 'fibermap.parquet')):
        e = int(os.path.basename(os.path.dirname(f)))
        mf = f.replace('fibermap.parquet', 'meta.json')
        if not os.path.exists(mf):
            continue
        m = json.load(open(mf))
        d = pd.read_parquet(f, columns=['OBJTYPE', 'FIBERSTATUS', 'SPECTYPE', 'PARALLAX'])
        tg = d[(d.OBJTYPE == 'TGT') & (d.FIBERSTATUS == 0)]
        sp = 'pilot' if e in pil else 'scale'
        c = cnt.setdefault(sp, dict(n_exp=0, n_tgt=0, n_sky=0, n_star=0, n_gal=0, n_qso=0))
        c['n_exp'] += 1; c['n_tgt'] += m['nspec']['tgt']; c['n_sky'] += m['nspec']['sky']
        star = (tg.SPECTYPE == 'STAR') | (tg.PARALLAX.astype(float) > 1)
        c['n_star'] += int(star.sum()); c['n_gal'] += int((tg.SPECTYPE == 'GALAXY').sum()); c['n_qso'] += int((tg.SPECTYPE == 'QSO').sum())
    cnt['all'] = {k: cnt['pilot'][k] + cnt['scale'][k] for k in cnt['pilot']}
    t['SPLIT'] = np.where(t.EXPID.isin(pil), 'pilot', 'scale'); s['SPLIT'] = np.where(s.EXPID.isin(pil), 'pilot', 'scale')
    t['K7'] = t.K7_HYP.fillna('') != ''
    s['K7'] = s.K7_HYP.fillna('') != '' if 'K7_HYP' in s else False
    t['STELLAR'] = (t.SPECTYPE == 'STAR') | (t.PARALLAX.astype(float) > 1)
    t['FINAL_CLASS'] = t.CLASS
    t.loc[(t.CLASS == 'UNEXPLAINED') & t.K7, 'FINAL_CLASS'] = 'BACKGROUND_FORCED'
    s['FINAL_CLASS'] = s.CLASS
    s.loc[(s.CLASS == 'UNEXPLAINED') & s.K7, 'FINAL_CLASS'] = 'BACKGROUND_FORCED'
    out = {}
    for sp in ['pilot', 'scale', 'all']:
        tt = t if sp == 'all' else t[t.SPLIT == sp]
        ss = s if sp == 'all' else s[s.SPLIT == sp]
        c = cnt[sp]
        k_sky = int((ss.FINAL_CLASS == 'UNEXPLAINED').sum())
        lo, hi = pci(k_sky)
        rate = k_sky / c['n_sky']
        un = tt[tt.FINAL_CLASS == 'UNEXPLAINED']
        st = un[un.STELLAR]
        st_final = st[st.PERSIST.isin(['PERSISTENT', 'UNTESTED'])]
        out[sp] = dict(counts=c,
                       target_classes=tt.FINAL_CLASS.value_counts().to_dict(),
                       sky_classes=ss.FINAL_CLASS.value_counts().to_dict(),
                       sky_unexplained=k_sky, sky_rate=[rate, lo / c['n_sky'], hi / c['n_sky']],
                       stellar_expected_from_sky=[rate * c['n_star'], lo / c['n_sky'] * c['n_star'], hi / c['n_sky'] * c['n_star']],
                       all_target_expected_from_sky=[rate * c['n_tgt'], lo / c['n_sky'] * c['n_tgt'], hi / c['n_sky'] * c['n_tgt']],
                       unexplained_all_hosts=int(len(un)),
                       unexplained_stellar_lines=int(len(st)), unexplained_stellar_targets=int(st.TARGETID.nunique()),
                       stellar_persistence=st.PERSIST.value_counts().to_dict(),
                       stellar_final_lines=int(len(st_final)), stellar_final_targets=int(st_final.TARGETID.nunique()),
                       lone_galaxy_qso_lines=int((un.HOST == 'GAL/QSO').sum()))
        # nominal equal-rate test conditional on the total number of lines (ignores clustering; not a discovery test)
        kt = out[sp]['stellar_final_lines']; pp = c['n_star'] / (c['n_star'] + c['n_sky'])
        out[sp]['nominal_conditional_binom_tail'] = float(stats.binom.sf(kt - 1, kt + k_sky, pp)) if kt else 1.0
    json.dump(out, open(os.path.join(RES, 'final_summary.json'), 'w'), indent=1, default=float)
    fin = t[(t.FINAL_CLASS == 'UNEXPLAINED') & t.STELLAR]
    fin.to_csv(os.path.join(RES, 'final_candidates_stellar.csv'), index=False)  # all 93 unexplained stellar lines
    fin[fin.PERSIST.isin(['PERSISTENT', 'UNTESTED'])].to_csv(os.path.join(RES, 'final_candidates_stellar_final.csv'), index=False)
    t[(t.FINAL_CLASS == 'UNEXPLAINED') & ~t.STELLAR].to_csv(os.path.join(RES, 'final_lone_galaxy_qso.csv'), index=False)
    print(json.dumps(out, indent=1, default=float))


if __name__ == '__main__':
    main()
