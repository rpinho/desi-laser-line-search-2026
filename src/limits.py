"""Nominal per-star line-flux sensitivity and illustrative powers (revised after referee R1).

Per stellar spectrum and camera: F10 = 10 x median(sigma_F) over pixels with sigma_F > 0, where sigma_F is that
spectrum's own matched-filter line-flux error (forced.npz, includes the MAD noise inflation). The deepest exposure per
star and camera is kept. This is a NOMINAL detector-level 10-sigma scale, not a calibrated 90% upper limit: it ignores
pixels later vetoed, the A3 labels (which remove ~2/3 of injected stellar lines, results/inj_fullchain.json), and the
spread of sigma_F within a spectrum. (The output keys keep the historical name F90.)
Illustrative powers: EIRP = 4 pi d^2 F10; Tellis & Marcy convention P = F10 * pi (1.2 lambda d / D)^2, D = 10 m,
lambda = 480/670/880 nm. d = 1000/parallax(mas) only for SPECTYPE STAR with PARALLAX > 1 mas (no parallax errors in the
DESI fibermap, so distances are nominal); the beam is assumed to point at the Sun during the exposure (EXPTIME kept).
python src/limits.py EXPSET(all|pilot|scale) OUT.json
"""
import glob, json, os, sys
import numpy as np, pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXP = os.path.join(ROOT, 'results', 'exp')
PC = 3.0857e18
LAM = dict(b=4800e-8, r=6700e-8, z=8800e-8)
D_TX = 1000.0
SNR90 = 10.0


def main(expset, outp):
    global EXPT
    ex = pd.read_csv(os.path.join(ROOT, 'data', 'exposures-iron.csv')); EXPT = dict(zip(ex.EXPID, ex.EXPTIME))
    pil = set(json.load(open(os.path.join(ROOT, 'results', 'pilot_expids.json'))))
    recs = []
    for f in sorted(glob.glob(os.path.join(EXP, '*', 'fibermap.parquet'))):
        e = int(os.path.basename(os.path.dirname(f)))
        if not os.path.exists(f.replace('fibermap.parquet', 'meta.json')):
            continue
        if (expset == 'pilot' and e not in pil) or (expset == 'scale' and e in pil):
            continue
        d = pd.read_parquet(f, columns=['TARGETID', 'OBJTYPE', 'FIBERSTATUS', 'SPECTYPE', 'PARALLAX', 'GAIA_G', 'PETAL', 'FIDX'])
        texp = float(EXPT.get(e, np.nan))
        d = d[(d.OBJTYPE == 'TGT') & (d.FIBERSTATUS == 0) & ((d.SPECTYPE == 'STAR') | (d.PARALLAX.astype(float) > 1))]
        if not len(d):
            continue
        z = np.load(os.path.join(EXP, str(e), 'forced.npz'))
        for cam in 'brz':
            for p, g in d.groupby('PETAL'):
                key = f'S_{cam}{p}'
                if key not in z.files:
                    continue
                S = z[key][g.FIDX.values].astype(np.float64)
                S[S <= 0] = np.nan
                med = np.nanmedian(S, axis=1)
                recs.append(pd.DataFrame(dict(TARGETID=g.TARGETID.values, EXPID=e, CAM=cam, PLX=g.PARALLAX.values.astype(float),
                                              G=g.GAIA_G.values.astype(float), SPECTYPE=g.SPECTYPE.values,
                                              EXPTIME=texp, F90=SNR90 * med * 1e-17)))
    r = pd.concat(recs, ignore_index=True).dropna(subset=['F90'])
    # best (deepest) exposure per star and camera
    best = r.sort_values('F90').drop_duplicates(['TARGETID', 'CAM'])
    out = dict(label='nominal 10-sigma detector sensitivity; powers illustrative (see docstring)', SNR90=SNR90, n_stellar_spectrum_cameras=int(len(r)), n_stellar_targets=int(r.TARGETID.nunique()))
    for cam in 'brz':
        b = best[best.CAM == cam]
        out[cam] = dict(F90_cgs_median_all_stars=float(b.F90.median()),
                        F90_cgs_p10_p90=[float(b.F90.quantile(0.1)), float(b.F90.quantile(0.9))])
        nb = b[(b.PLX > 1) & (b.SPECTYPE == 'STAR')].copy()
        dcm = 1000.0 / nb.PLX.values * PC
        nb['EIRP_W'] = 4 * np.pi * dcm ** 2 * nb.F90.values / 1e7
        nb['P10m_W'] = nb.F90.values * np.pi * (1.2 * LAM[cam] * dcm / D_TX) ** 2 / 1e7
        nb['D_PC'] = 1000.0 / nb.PLX.values
        out[cam].update(dict(
            n_plx_gt1=int(len(nb)), median_dist_pc=float(nb.D_PC.median()), exptime_s_median=float(nb.EXPTIME.median()),
            P10m_W_median=float(nb.P10m_W.median()), P10m_W_p10_p90=[float(nb.P10m_W.quantile(0.1)), float(nb.P10m_W.quantile(0.9))],
            EIRP_W_median=float(nb.EIRP_W.median()),
            n_P10m_below_100kW=int((nb.P10m_W < 1e5).sum()), n_P10m_below_10kW=int((nb.P10m_W < 1e4).sum()),
            within_100pc=dict(n=int((nb.D_PC < 100).sum()), P10m_W_median=float(nb[nb.D_PC < 100].P10m_W.median()) if (nb.D_PC < 100).any() else None)))
        if cam == 'r':
            nb.to_csv(os.path.join(ROOT, 'results', f'limits_per_star_r_{expset}.csv.gz'), index=False)
    json.dump(out, open(outp, 'w'), indent=1)
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    main(*sys.argv[1:3])
