"""Diagnostic plots for final candidates: per exposure, +-60 A around the line: flux, continuum, sky model (scaled),
and the two neighbouring fibers. Re-downloads only the needed cframe/sky files (to data/raw/inspect/, deleted after).
python src/inspect_cands.py CANDS.csv OUTDIR
"""
import os, sys, subprocess
import numpy as np, pandas as pd
from astropy.io import fits
from scipy.ndimage import median_filter
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = 'https://data.desi.lbl.gov/public/dr1/spectro/redux/iron'
RAW = os.path.join(ROOT, 'data', 'raw', 'inspect')


def get(night, expid, kind, cam, petal):
    os.makedirs(RAW, exist_ok=True)
    fn = f'{kind}-{cam}{petal}-{expid:08d}.fits.gz'
    p = os.path.join(RAW, fn)
    if not os.path.exists(p):
        subprocess.run(['curl', '-s', '-f', '--retry', '5', '-m', '1800', '-o', p,
                        f'{BASE}/exposures/{night}/{expid:08d}/{fn}'], check=False)
    return p if os.path.exists(p) else None


def main(inp, outdir):
    os.makedirs(outdir, exist_ok=True)
    so = pd.read_csv(os.path.join(ROOT, 'data', 'sample_order.csv'))
    exp_fm = {}
    meas = []
    c = pd.read_csv(inp, low_memory=False)
    for k, r in c.drop_duplicates(['TARGETID', 'WAVE']).iterrows():
        # all processed exposures of this target
        rows = []
        for e in so.EXPID:
            f = os.path.join(ROOT, 'results', 'exp', str(e), 'fibermap.parquet')
            if not os.path.exists(f):
                continue
            if e not in exp_fm:
                exp_fm[e] = pd.read_parquet(f, columns=['TARGETID', 'PETAL', 'FIDX'])
            m = exp_fm[e][exp_fm[e].TARGETID == r.TARGETID]
            for _, x in m.iterrows():
                rows.append((int(e), int(x.PETAL), int(x.FIDX)))
        fig, axes = plt.subplots(len(rows), 1, figsize=(8, 2.6 * len(rows)), squeeze=False)
        for ax, (e, p, f) in zip(axes[:, 0], rows):
            night = int(so[so.EXPID == e].NIGHT.iloc[0])
            cf = get(night, e, 'cframe', r.CAM, p); sk = get(night, e, 'sky', r.CAM, p)
            if cf is None:
                ax.set_title(f'exp {e}: download failed'); continue
            with fits.open(cf) as h:
                w = h['WAVELENGTH'].data.astype(float); fl = h['FLUX'].data.astype(float); iv = h['IVAR'].data.astype(float)
            j = np.abs(w - r.WAVE) <= 60
            for df, col, lab in ((0, 'k', 'target'), (-1, '#bbbbbb', 'fiber-1'), (1, '#dddddd', 'fiber+1')):
                g = f + df
                if 0 <= g < fl.shape[0]:
                    ax.plot(w[j], fl[g, j], color=col, lw=0.8 if df == 0 else 0.6, label=lab, zorder=3 if df == 0 else 1)
            cont = median_filter(fl[f], 51, mode='nearest')
            ax.plot(w[j], cont[j], color='#3b6fb6', lw=0.8, label='51-px median')
            err = 1 / np.sqrt(np.where(iv[f] > 0, iv[f], np.inf))
            ax.fill_between(w[j], cont[j] - err[j], cont[j] + err[j], color='#3b6fb6', alpha=0.15, lw=0)
            if sk:
                with fits.open(sk) as h:
                    sky = h['SKY'].data[f].astype(float)
                s = sky[j]; s = (s - np.median(s)) / (np.ptp(s) + 1e-9) * np.ptp(fl[f, j]) * 0.5 + np.min(fl[f, j])
                ax.plot(w[j], s, color='#c0392b', lw=0.6, alpha=0.7, label='sky model (scaled)')
            ax.axvline(r.WAVE, color='orange', lw=0.6, ls='--')
            jj = int(np.argmin(np.abs(w - r.WAVE)))
            if e == r.EXPID:
                cl = float(cont[jj]); csnr = float(np.median((cont * np.sqrt(np.clip(iv[f], 0, None)))[max(0, jj - 60):jj + 61]))
                meas.append(dict(TARGETID=r.TARGETID, EXPID=e, CAM=r.CAM, WAVE=r.WAVE, F=r.F, CONT=cl,
                                 EW_A=r.F / cl if cl > 0 else np.nan, CONT_SNR_PER_PX=csnr))
            ax.set_title(f'TARGETID {r.TARGETID}  exp {e}  cam {r.CAM}  line {r.WAVE:.1f} A', fontsize=9)
            ax.legend(fontsize=6, ncol=5, frameon=False)
        axes[-1, 0].set_xlabel('wavelength (A, vacuum)')
        fig.tight_layout()
        fig.savefig(os.path.join(outdir, f'cand_{r.TARGETID}_{r.WAVE:.0f}.png'), dpi=120)
        plt.close(fig)
    pd.DataFrame(meas).to_csv(os.path.join(outdir, 'measurements.csv'), index=False)
    for fn in os.listdir(RAW):
        os.remove(os.path.join(RAW, fn))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
