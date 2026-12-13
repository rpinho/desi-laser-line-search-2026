"""Bright-star injection check (requested after the confirmatory result; exploratory).

The main injections drew line flux log-uniform in 1e-18..1e-15 erg/s/cm2, which never reaches high S/N in
G < 15 stars. Here: in processed exposures, every stellar target with 0 < Gaia G < 15 gets, per camera, one
LSF-shaped line at a random wavelength with flux = S x sigma_F (its own matched-filter error there), S in
{7, 8, 10, 12, 15, 20, 30, 50}. Full chain: detection (SNR>=7 peak within +-2 px), width (A2 window), A1, A2,
A4 (real sky peaks), A5 (real neighbours), S1, S2 (frozen rule, all sky fibers), S3. A6 not applied.
python src/bright_inject.py N_EXPOSURES OUT.parquet
"""
import json, os, subprocess, sys
import numpy as np, pandas as pd
from astropy.io import fits

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pipeline as P  # noqa: E402
import analyze as A  # noqa: E402

BASE = P.BASE
RAW = os.path.join(ROOT, 'data', 'raw', 'bright')
LEVELS = [7, 8, 10, 12, 15, 20, 30, 50]
W = (0.7707425447288402, 1.521958168538867)


def main(nexp, outp):
    so = pd.read_csv(os.path.join(ROOT, 'data', 'sample_order.csv'))
    sky = A.load('sky_peaks.parquet')
    s2 = A.s2_counts(sky)
    s2mask = {c: A.s2_mask_from(s2[c][0])[0] for c in 'brz'}
    # exposures with many bright stars: bright/backup program, processed
    cand = []
    for e in so[so.PROGRAM.isin(['bright', 'backup'])].EXPID:
        fm = os.path.join(ROOT, 'results', 'exp', str(e), 'fibermap.parquet')
        if os.path.exists(fm):
            d = pd.read_parquet(fm, columns=['OBJTYPE', 'FIBERSTATUS', 'SPECTYPE', 'PARALLAX', 'GAIA_G', 'PETAL'])
            b = d[(d.OBJTYPE == 'TGT') & (d.FIBERSTATUS == 0) & ((d.SPECTYPE == 'STAR') | (d.PARALLAX.astype(float) > 1))
                  & (d.GAIA_G > 0) & (d.GAIA_G < 15)]
            cand.append((e, len(b), b.PETAL.value_counts().index[:3].tolist()))
    cand = sorted(cand, key=lambda x: -x[1])
    rng = np.random.default_rng(1215)
    pick = [cand[i] for i in sorted(rng.choice(min(len(cand), 60), nexp, replace=False))]
    rows = []
    os.makedirs(RAW, exist_ok=True)
    for e, nb, petals in pick:
        night = int(so[so.EXPID == e].NIGHT.iloc[0])
        fm = pd.read_parquet(os.path.join(ROOT, 'results', 'exp', str(e), 'fibermap.parquet'))
        skye = sky[sky.EXPID == e]
        for p in petals[:2]:
            for cam in 'brz':
                files = {}
                for kind in ('cframe', 'sky'):
                    fn = f'{kind}-{cam}{p}-{e:08d}.fits.gz'; path = os.path.join(RAW, fn)
                    if not os.path.exists(path):
                        subprocess.run(['curl', '-s', '-f', '--retry', '5', '-m', '1800', '-o', path,
                                        f'{BASE}/exposures/{night}/{e:08d}/{fn}'], check=False)
                    files[kind] = path
                if not all(os.path.exists(v) for v in files.values()):
                    continue
                with fits.open(files['cframe']) as h:
                    flux = h['FLUX'].data.astype(float); ivar = h['IVAR'].data.astype(float); mask = h['MASK'].data
                    wave = h['WAVELENGTH'].data.astype(float); res = h['RESOLUTION'].data; chi2pix = h['CHI2PIX'].data.astype(float)
                with fits.open(files['sky']) as h:
                    skym = h['SKY'].data.astype(float)
                K = P.kernels(res); sig_lsf = P.lsf_sigma(K)
                mf = P.matched_filter(flux, ivar, mask, K)
                skyC = P.sky_contrast(skym, K)
                fp = fm[fm.PETAL == p]
                sel = fp[(fp.OBJTYPE == 'TGT') & (fp.FIBERSTATUS == 0) & ((fp.SPECTYPE == 'STAR') | (fp.PARALLAX.astype(float) > 1))
                         & (fp.GAIA_G > 0) & (fp.GAIA_G < 15)]
                cnt = np.bincount(skye[skye.CAM == cam].PIX.values, minlength=4000)
                for lev in LEVELS:
                    rows_f = sel.FIDX.values
                    fl2 = flux[rows_f].copy(); inj = []
                    for ii, f in enumerate(rows_f):
                        for _ in range(20):
                            j = int(rng.integers(40, wave.size - 40))
                            if np.isfinite(mf['sigF'][f, j]) and mf['valid'][f, j]:
                                break
                        Fl = lev * mf['sigF'][f, j]
                        for k in range(P.NDIAG):
                            fl2[ii, j - P.HALF + k] += Fl * K[f, k, j] / P.DLAM
                        inj.append((j, Fl))
                    mfi = P.matched_filter(fl2, ivar[rows_f], mask[rows_f], K[rows_f])
                    for ii, f in enumerate(rows_f):
                        j, Fl = inj[ii]
                        row = mfi['snr'][ii]
                        lo, hi = j - 2, j + 3
                        jj = lo + int(np.argmax(row[lo:hi]))
                        det = row[jj] >= 7 and row[jj] >= row[max(0, jj - 2):jj + 3].max()
                        ok = False
                        if det:
                            sfit = P.width_fit(mfi['r'][ii], mfi['w'][ii], jj)
                            rat = sfit / sig_lsf[f, jj]
                            med_chi = np.nanmedian(np.where(mfi['good'][ii], chi2pix[f], np.nan))
                            a1 = (mask[f, jj - 3:jj + 4] != 0).any()
                            a2 = np.nanmax(chi2pix[f, jj - 2:jj + 3]) > 4 and np.nanmax(chi2pix[f, jj - 2:jj + 3]) > 3 * med_chi
                            a4 = cnt[jj - 2:jj + 3].sum() >= 2
                            a5 = any(np.any((mf['snr'][g, jj - 1:jj + 2] >= 4) & (mf['F'][g, jj - 1:jj + 2] >= 0.3 * mfi['F'][ii, jj]))
                                     for g in (f - 2, f - 1, f + 1, f + 2) if 0 <= g < flux.shape[0])
                            s1 = np.nanmax(skyC[f, jj - 2:jj + 3]) > 0.5
                            s2_ = s2mask[cam][jj - 1:jj + 2].any()
                            s3 = A.s3_flag(np.array([wave[jj]]))[0]
                            ok = (W[0] <= rat <= W[1]) and not (a1 or a2 or a4 or a5 or s1 or s2_ or s3)
                        rows.append(dict(EXPID=e, PETAL=p, CAM=cam, FIDX=int(f), G=float(fm.loc[fm.index[(fm.PETAL == p) & (fm.FIDX == f)][0], 'GAIA_G']),
                                         LEVEL=lev, WAVE=float(wave[j]), F=float(Fl), DET=bool(det), FINAL=bool(ok)))
                for v in files.values():
                    os.remove(v)
        print('done', e, len(rows), flush=True)
    d = pd.DataFrame(rows); d.to_parquet(outp, index=False)
    t = d.groupby(['CAM', 'LEVEL']).FINAL.mean().unstack(0).round(3)
    print(t.to_string()); print(d.groupby('LEVEL')[['DET', 'FINAL']].mean().round(3).to_string())


if __name__ == '__main__':
    main(int(sys.argv[1]), sys.argv[2])
