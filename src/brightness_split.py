"""Post-hoc split of the stellar candidates by Gaia G and by exposure (exploratory; decided after the confirmatory result).

Denominators: stellar-host target spectra (OBJTYPE TGT, FIBERSTATUS 0, SPECTYPE STAR or PARALLAX > 1) counted once per
fibermap row (the fibermap of the last camera read; see REPORT on denominators).
Writes results/brightness_split.json and results/bright_by_exposure.csv.
python src/brightness_split.py
"""
import glob, json, os
import numpy as np, pandas as pd
from scipy import stats

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.environ.get('RESDIR', os.path.join(ROOT, 'results'))
EXPD = os.path.join(ROOT, 'results', 'exp')


def grp(G):
    G = np.asarray(G, float)
    return np.where(~(G > 0.1), 'no Gaia', np.where(G < 15, 'G<15', np.where(G < 20, '15<=G<20', 'G>=20')))


def main():
    pil = set(json.load(open(os.path.join(RES, 'pilot_expids.json'))))
    S = json.load(open(os.path.join(RES, 'final_summary.json')))
    f = pd.read_csv(os.path.join(RES, 'final_candidates_stellar_final.csv'), low_memory=False)
    rows = []
    for fn in glob.glob(os.path.join(EXPD, '*', 'fibermap.parquet')):
        e = int(fn.split(os.sep)[-2])
        d = pd.read_parquet(fn, columns=['OBJTYPE', 'FIBERSTATUS', 'SPECTYPE', 'PARALLAX', 'GAIA_G'])
        d = d[(d.OBJTYPE == 'TGT') & (d.FIBERSTATUS == 0) & ((d.SPECTYPE == 'STAR') | (d.PARALLAX.astype(float) > 1))]
        rows.append(pd.DataFrame(dict(EXPID=e, G=d.GAIA_G.astype(float).values, SPECTYPE=d.SPECTYPE.values)))
    g = pd.concat(rows, ignore_index=True)
    g['GRP'] = grp(g.G); g['SPLIT'] = np.where(g.EXPID.isin(pil), 'pilot', 'scale')
    f['GRP'] = grp(f.GAIA_G); f['SPLIT'] = np.where(f.EXPID.isin(pil), 'pilot', 'scale')
    out = {}
    for sp in ['scale', 'all']:
        rate, lo, hi = S[sp]['sky_rate']
        gg = g if sp == 'all' else g[g.SPLIT == sp]
        ff = f if sp == 'all' else f[f.SPLIT == sp]
        for k in ['G<15', '15<=G<20', 'G>=20', 'no Gaia']:
            n = int((gg.GRP == k).sum()); fk = ff[ff.GRP == k]
            c = int(fk.TARGETID.nunique()); exp = rate * n
            out[f'{sp}|{k}'] = dict(n_spectra=n, n_cand_targets=c, n_cand_lines=int(len(fk)), expected_sky=round(exp, 2),
                                    expected_sky_ci=[round(lo * n, 2), round(hi * n, 2)],
                                    host_spectype={str(a): int(b) for a, b in gg[gg.GRP == k].SPECTYPE.value_counts().items()})
    # exposure concentration of the bright candidates
    rate = S['all']['sky_rate'][0]
    b = g[g.GRP == 'G<15'].groupby('EXPID').size().rename('n_bright_spectra')
    c = f[f.GRP == 'G<15'].groupby('EXPID').TARGETID.nunique().rename('n_bright_cands')
    be = pd.concat([b, c], axis=1).fillna(0).astype(int).sort_values('n_bright_cands', ascending=False)
    ex = pd.read_csv(os.path.join(ROOT, 'data', 'exposures-iron.csv'))
    be = be.join(ex.set_index('EXPID')[['TILEID', 'NIGHT', 'PROGRAM', 'EXPTIME', 'EFFTIME_SPEC', 'SKY_MAG_R_SPEC',
                                        'SEEING_ETC', 'TRANSPARENCY_GFA', 'AIRMASS']])
    be.to_csv(os.path.join(RES, 'bright_by_exposure.csv'))
    top = be.index[:3]
    nin, cin = int(be.loc[top, 'n_bright_spectra'].sum()), int(be.loc[top, 'n_bright_cands'].sum())
    nout, cout = int(be.n_bright_spectra.sum()) - nin, int(be.n_bright_cands.sum()) - cin
    bk = ex[ex.EXPID.isin(g.EXPID.unique()) & (ex.PROGRAM == 'backup')]
    out['bright_exposure_concentration'] = dict(
        top3_expids=[int(x) for x in top], top3_bright_spectra=nin, top3_cands=cin,
        other_bright_spectra=nout, other_cands=cout, other_expected_sky=round(rate * nout, 2),
        top3_efftime_spec=[round(float(x), 1) for x in be.loc[top, 'EFFTIME_SPEC']],
        backup_exposures_processed=int(len(bk)), backup_efftime_spec_median=round(float(bk.EFFTIME_SPEC.median()), 1),
        backup_efftime_spec_rank_of_top3=[int((bk.EFFTIME_SPEC > v).sum()) + 1 for v in be.loc[top, 'EFFTIME_SPEC']],
        top3_sky_mag_r=[round(float(x), 2) for x in be.loc[top, 'SKY_MAG_R_SPEC']],
        backup_sky_mag_r_median=round(float(bk.SKY_MAG_R_SPEC.median()), 2),
        nominal_conditional_binom_tail_other=float(stats.binom.sf(cout - 1, cout + S['all']['sky_unexplained'],
                                                                  nout / (nout + S['all']['counts']['n_sky']))))
    # line strength vs brightness (inspect_cands.py measurements; peak proxy = EW / (sqrt(2 pi) 0.8 A * sigma_fit px))
    mp = os.path.join(ROOT, 'results', 'inspect_final', 'measurements.csv')
    if os.path.exists(mp):
        m = pd.read_csv(mp)
        fm = f.merge(m[['TARGETID', 'EXPID', 'CAM', 'WAVE', 'EW_A', 'CONT_SNR_PER_PX']].round({'WAVE': 1}),
                     on=['TARGETID', 'EXPID', 'CAM'], suffixes=('', '_m'))
        fm = fm[np.abs(fm.WAVE - fm.WAVE_m) < 1]
        fm['PEAK_REL'] = fm.EW_A / (np.sqrt(2 * np.pi) * 0.8 * fm.SIG_FIT)
        out['line_strength_by_group'] = {k: dict(n=int(len(x)), ew_A_median=round(float(x.EW_A.median()), 3),
                                                 cont_snr_px_median=round(float(x.CONT_SNR_PER_PX.median()), 1),
                                                 peak_over_continuum_median=round(float(x.PEAK_REL.median()), 3),
                                                 width_ratio_median=round(float((x.SIG_FIT / x.SIG_LSF).median()), 3))
                                         for k, x in fm.groupby('GRP')}
    json.dump(out, open(os.path.join(RES, 'brightness_split.json'), 'w'), indent=1)
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    main()
