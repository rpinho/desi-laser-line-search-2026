"""Post-processing: S2 sky-rate mask, S3 line list, width window, veto chain, FP budget, completeness.

python src/analyze.py tune            -> uses ONLY sky peaks + injections (allowed before unblinding)
python src/analyze.py unblind         -> also target peaks / negative peaks (only after amendment commit)
"""
import glob, json, os, sys
import numpy as np, pandas as pd
from scipy import stats

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXP = os.path.join(ROOT, 'results', 'exp')
RES = os.environ.get('RESDIR', os.path.join(ROOT, 'results'))
# S2RULE=literal: FREEZE.md sec. 5 read literally (true pixel range per camera, > 10x median AND >= 5, no +-1 px
# dilation). Default ('impl') is the rule as first implemented (zero-padded 4000-bin median, >=, +-1 px). Both reported.
S2RULE = os.environ.get('S2RULE', 'impl')
NPIX = {'b': 2751, 'r': 2326, 'z': 2881}
T_DET = 7.0
C_KMS = 299792.458

S3_LINES = [5578.9, 6302.0, 6365.5, 5891.6, 5897.6, 4047.9, 4359.6, 5462.3, 5771.2, 5792.3,
            5684.2, 5689.7, 8185.5, 8197.0]
# vacuum rest wavelengths (A)
ASTRO_LINES = {
    'Lya': 1215.67, 'NV': 1240.81, 'SiIV': 1397.6, 'CIV': 1549.06, 'HeII1640': 1640.42, 'CIII]': 1908.73,
    'MgII': 2799.12, '[OII]3727': 3727.09, '[OII]3730': 3729.88, '[NeIII]': 3869.86, 'CaK': 3934.78, 'CaH': 3969.59,
    'H8': 3890.17, 'He': 3971.20, 'Hd': 4102.89, 'Hg': 4341.68, 'HeI4473': 4472.73, 'HeII4687': 4687.02,
    'Hb': 4862.68, '[OIII]4960': 4960.30, '[OIII]5008': 5008.24, 'HeI5017': 5017.08, 'HeI5877': 5877.25,
    '[OI]6302': 6302.05, '[OI]6366': 6365.54, '[NII]6550': 6549.86, 'Ha': 6564.61, '[NII]6585': 6585.27,
    'HeI6680': 6679.99, '[SII]6718': 6718.29, '[SII]6733': 6732.67, 'HeI7067': 7067.14, '[ArIII]7138': 7137.77,
    '[OII]7322': 7321.9, '[OII]7332': 7332.2, 'CaII8500': 8500.36, 'CaII8544': 8544.44, 'CaII8664': 8664.52,
    '[SIII]9071': 9071.1, '[SIII]9533': 9533.2, 'Pa9': 9231.5, 'Pe': 9548.6, 'H9': 3836.47, 'H10': 3798.98,
    'H11': 3771.70, 'H12': 3751.22, 'Pa10': 9017.4, 'Pa11': 8865.2, 'Pa12': 8752.9, 'Pa13': 8667.4, 'Pa14': 8600.8,
    'Pa15': 8547.7, 'Pa16': 8504.8, 'FeII5171': 5170.47, 'FeII5199': 5199.0, '[NI]5200': 5201.7, '[FeVII]6087': 6087.0,
    '[FeX]6375': 6376.3, 'HeI3889': 3889.75, 'HeI4027': 4027.33, 'HeI4923': 4923.3, 'HeI7283': 7283.4,
}
LINE_ARR = np.array(list(ASTRO_LINES.values()))
LINE_NAMES = np.array(list(ASTRO_LINES.keys()))


def load(name):
    fs = sorted(glob.glob(os.path.join(EXP, '*', name)))
    dfs = [pd.read_parquet(f) for f in fs if os.path.getsize(f) > 0]
    dfs = [d for d in dfs if len(d)]
    return pd.concat(dfs, ignore_index=True) if dfs else pd.DataFrame()


def metas():
    return [json.load(open(f)) for f in sorted(glob.glob(os.path.join(EXP, '*', 'meta.json')))]


def s2_counts(sky):
    """Per camera, per pixel, per exposure counts of SNR>=5 sky-fiber peaks."""
    out = {}
    for cam in 'brz':
        d = sky[sky.CAM == cam]
        tot = np.bincount(d.PIX, minlength=4000)
        per = {e: np.bincount(g.PIX, minlength=4000) for e, g in d.groupby('EXPID')}
        out[cam] = (tot, per)
    return out


def s2_mask_from(counts, cam=None):
    if S2RULE == 'literal':
        c = counts[:NPIX[cam]]
        thr = 10 * np.median(c)
        m = np.zeros(counts.size, bool); m[:c.size] = (c > thr) & (c >= 5)
        return m, max(thr, 5.0)
    thr = max(5, 10 * (np.median(counts[15:-15]) if counts.size else 0))
    return counts >= thr, thr


def apply_s2(df, s2, loo):
    """loo=True: exclude the peak's own exposure when building the mask (sky-fiber FP evaluation)."""
    flag = np.zeros(len(df), bool)
    cache = {}
    for i, (cam, e, j) in enumerate(zip(df.CAM.values, df.EXPID.values, df.PIX.values)):
        tot, per = s2[cam]
        key = (cam, e if loo else None)
        if key not in cache:
            c = tot - per[e] if (loo and e in per) else tot
            cache[key] = s2_mask_from(c, cam)[0]
        m = cache[key]
        flag[i] = m[j] if S2RULE == 'literal' else m[max(0, j - 1):j + 2].any()
    return flag


def s3_flag(w):
    w = np.asarray(w)[:, None]
    return (np.abs(w - np.array(S3_LINES)[None, :]) <= 2.0).any(1)


def astro_match(w, z):
    """Returns (name or '') for the nearest listed line at redshift z within max(3 A, 300 km/s)."""
    out = []
    for wi, zi in zip(np.asarray(w), np.asarray(z)):
        if not np.isfinite(zi):
            out.append(''); continue
        obs = LINE_ARR * (1 + zi)
        tol = np.maximum(3.0, obs * 300 / C_KMS)
        d = np.abs(obs - wi)
        k = np.argmin(d - tol)
        out.append(LINE_NAMES[k] if d[k] <= tol[k] else '')
    return np.array(out)


def sky_coinc(df, sky, is_sky):
    """A4 (amendment A2): number of OTHER sky fibers in the same exposure+camera with an SNR>=5 peak within +-2 px."""
    cnt = {}
    for (e, c), g in sky.groupby(['EXPID', 'CAM']):
        cnt[(e, c)] = np.bincount(g.PIX.values, minlength=4000)
    out = np.zeros(len(df), int)
    for i, (e, c, j) in enumerate(zip(df.EXPID.values, df.CAM.values, df.PIX.values)):
        h = cnt.get((e, c))
        if h is None:
            continue
        out[i] = h[max(0, j - 2):j + 3].sum() - (1 if is_sky else 0)
    return out


SKY_ALL = None


def veto_chain(df, W, s2, loo):
    d = df.copy()
    d['A4_NCOINC'] = sky_coinc(d, SKY_ALL, is_sky=loo) if len(d) else 0
    # referee R2: object-dtype flags (None on injection rows) inverted to -1/-2 (truthy). Validate and cast to bool.
    for col in ['A1_MASK', 'A2_CHI2', 'A5_NEIGH', 'A6_OVERLAP']:
        if col in d and len(d):
            v = d[col]
            if v.isna().any():
                if col != 'A6_OVERLAP':
                    raise ValueError(f'missing {col} on {int(v.isna().sum())} rows')
                v = v.fillna(False)  # no usable camera overlap -> A6 cannot veto
            d[col] = v.astype(bool)
    d['DET'] = d.SNR >= T_DET
    d['RATIO'] = d.SIG_FIT / d.SIG_LSF
    d['WIDTH_OK'] = (d.RATIO >= W[0]) & (d.RATIO <= W[1])
    d['A4'] = d.A4_NCOINC >= 2
    d['S1'] = d.S1_SKYC > 0.5
    d['S2'] = apply_s2(d, s2, loo) if len(d) else False
    d['S3'] = s3_flag(d.WAVE.values) if len(d) else False
    d['PASS_INSTR'] = d.DET & d.WIDTH_OK & ~d.A1_MASK & ~d.A2_CHI2 & ~d.A4 & ~d.A5_NEIGH & ~d.A6_OVERLAP
    d['PASS_SKY'] = ~d.S1 & ~d.S2 & ~d.S3
    d['PASS'] = d.PASS_INSTR & d.PASS_SKY
    return d


def cascade(d):
    steps = [('SNR>=7', d.DET), ('width', d.WIDTH_OK), ('A1 mask', ~d.A1_MASK), ('A2 chi2', ~d.A2_CHI2),
             ('A4 coincidence', ~d.A4), ('A5 neighbour', ~d.A5_NEIGH), ('A6 overlap', ~d.A6_OVERLAP),
             ('S1 sky model', ~d.S1), ('S2 sky-rate mask', ~d.S2), ('S3 line list', ~d.S3)]
    m = np.ones(len(d), bool); rows = []
    for name, s in steps:
        m &= s.values
        rows.append((name, int(m.sum())))
    return rows


def poisson_ci(k, cl=0.95):
    a = (1 - cl) / 2
    lo = 0.0 if k == 0 else stats.chi2.ppf(a, 2 * k) / 2
    hi = stats.chi2.ppf(1 - a, 2 * k + 2) / 2
    return lo, hi


def width_window(inj):
    r = inj[inj.REC & (inj.SNR >= T_DET)]
    rat = (r.SIG_FIT / r.SIG_LSF).dropna()
    return (float(np.percentile(rat, 1)), float(np.percentile(rat, 99))), len(rat)


def completeness(inj, W, s2):
    d = inj.copy()
    rec = d[d.REC].copy()
    rec = veto_chain(rec, W, s2, loo=False)
    d['FINAL'] = False
    d.loc[rec.index, 'FINAL'] = rec.PASS.values
    d['DETONLY'] = False
    d.loc[rec.index, 'DETONLY'] = rec.DET.values
    out = {}
    bins = 10 ** np.arange(-1, 2.01, 0.125)
    for cam in ['b', 'r', 'z', 'all']:
        x = d if cam == 'all' else d[d.CAM == cam]
        rows = []
        for lo, hi in zip(bins[:-1], bins[1:]):
            s = x[(x.INJ_F >= lo) & (x.INJ_F < hi)]
            rows.append(dict(F_lo=lo, F_hi=hi, n=len(s), det=float(s.DETONLY.mean()) if len(s) else np.nan,
                             final=float(s.FINAL.mean()) if len(s) else np.nan))
        out[cam] = rows
    sbins = [0, 3, 5, 7, 9, 12, 15, 20, 30, 50, 100, 1e9]
    snr_rows = []
    for lo, hi in zip(sbins[:-1], sbins[1:]):
        s = d[(d.TRUE_SNR >= lo) & (d.TRUE_SNR < hi)]
        snr_rows.append(dict(snr_lo=lo, snr_hi=hi, n=len(s), det=float(s.DETONLY.mean()) if len(s) else np.nan,
                             final=float(s.FINAL.mean()) if len(s) else np.nan))
    out['by_true_snr'] = snr_rows
    return out, d


def flux_at(rows, frac):
    """Lowest bin lower edge from which completeness stays >= frac (bins with n < 20 ignored)."""
    ok = [(r['final'] >= frac) if (np.isfinite(r['final']) and r['n'] >= 20) else True for r in rows]
    for i in range(len(rows)):
        if all(ok[i:]):
            return rows[i]['F_lo']
    return np.nan


def main(mode):
    global SKY_ALL
    sky = load('sky_peaks.parquet'); inj = load('inj.parquet'); ms = metas()
    SKY_ALL = sky
    s2 = s2_counts(sky)  # frozen rule: S2 from ALL processed sky fibers
    expset = os.environ.get('EXPSET', 'all')
    pil = set(json.load(open(os.path.join(RES, 'pilot_expids.json'))))
    def keep(e):
        return expset == 'all' or (expset == 'pilot') == (e in pil)
    sky = sky[sky.EXPID.map(keep)]; inj = inj[inj.EXPID.map(keep)]; ms = [m for m in ms if keep(m['EXPID'])]
    mode = mode if expset == 'all' else f'{mode}_{expset}'
    n_sky = sum(m['nspec']['sky'] for m in ms); n_tgt = sum(m['nspec']['tgt'] for m in ms)
    W, nW = width_window(inj)
    W_A2 = (0.7707425447288402, 1.521958168538867)  # frozen in A2 (pilot injections)
    if not mode.startswith('tune'):
        W = W_A2
    out = dict(expset=expset, n_exposures=len(ms), n_sky_spectra=n_sky, n_target_spectra=n_tgt, width_window=W, n_width_calib=nW)
    for cam in 'brz':
        tot = s2[cam][0]
        m, thr = s2_mask_from(tot, cam)
        out[f'S2_{cam}_threshold'] = float(thr); out[f'S2_{cam}_masked_px'] = int(m.sum())
    ds = veto_chain(sky, W, s2, loo=True)
    out['sky_cascade'] = cascade(ds)
    k = int(ds.PASS.sum())
    lo, hi = poisson_ci(k)
    out['sky_pass'] = k
    out['sky_fp_rate'] = [k / n_sky, lo / n_sky, hi / n_sky]
    out['expected_target_fp'] = [k / n_sky * n_tgt, lo / n_sky * n_tgt, hi / n_sky * n_tgt]
    comp, dinj = completeness(inj, W, s2)
    out['completeness'] = comp
    for cam in ['b', 'r', 'z', 'all']:
        x = dinj if cam == 'all' else dinj[dinj.CAM == cam]
        hi = x[x.TRUE_SNR >= 20]
        plateau = float(hi.FINAL.mean()) if len(hi) else np.nan
        out[f'plateau_{cam}'] = plateau  # 1 - plateau = fraction of injected bright lines lost to masks/vetoes
        out[f'plateau_n_{cam}'] = int(len(hi))
        out[f'F50abs_{cam}'] = flux_at(comp[cam], 0.5)
        out[f'F50rel_{cam}'] = flux_at(comp[cam], 0.5 * plateau)
        out[f'F90rel_{cam}'] = flux_at(comp[cam], 0.9 * plateau)
    ds[ds.PASS].to_csv(os.path.join(RES, f'sky_survivors_{mode}.csv'), index=False)
    dinj.to_parquet(os.path.join(RES, f'inj_all_{mode}.parquet'), index=False)
    if mode.startswith('unblind'):
        tgt = load('tgt_peaks.parquet'); neg = load('neg_peaks.parquet')
        tgt = tgt[tgt.EXPID.map(keep)]; neg = neg[neg.EXPID.map(keep)]
        dt = veto_chain(tgt, W, s2, loo=False); dn = veto_chain(neg, W, s2, loo=False)
        out['tgt_cascade'] = cascade(dt); out['neg_cascade'] = cascade(dn)
        out['tgt_pass'] = int(dt.PASS.sum()); out['neg_pass'] = int(dn.PASS.sum())
        surv = dt[dt.PASS].copy()
        surv['K1'] = astro_match(surv.WAVE, surv.Z)
        surv['K2'] = astro_match(surv.WAVE, np.zeros(len(surv)))
        surv.to_csv(os.path.join(RES, f'tgt_survivors_{mode}.csv'), index=False)
        nsurv = dn[dn.PASS].copy(); nsurv.to_csv(os.path.join(RES, f'neg_survivors_{mode}.csv'), index=False)
    json.dump(out, open(os.path.join(RES, f'summary_{mode}.json'), 'w'), indent=1, default=float)
    print(json.dumps({k: v for k, v in out.items() if k != 'completeness'}, indent=1, default=float))


if __name__ == '__main__':
    main(sys.argv[1])
