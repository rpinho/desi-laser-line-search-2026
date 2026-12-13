"""Persistence for final candidates using ALL DR1 exposures of the target (FREEZE sec. 7: 'for final candidates
only, extra DR1 exposures fetched on demand'). Exposure lists come from the healpix redrock EXP_FIBERMAP
(main dark/bright/backup); each extra exposure's cframe for the candidate camera is fetched and the pipeline's
matched filter is forced at the candidate wavelength (max over +-2 px).
python src/repeats.py CANDS.csv OUT.csv
"""
import os, subprocess, sys
import numpy as np, pandas as pd
from astropy.io import fits
from astropy_healpix import HEALPix
import astropy.units as u

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pipeline as P  # noqa: E402

BASE = P.BASE
RAW = os.path.join(ROOT, 'data', 'raw', 'repeats')
HP = HEALPix(nside=64, order='nested')


def curl(url, path):
    if not os.path.exists(path):
        subprocess.run(['curl', '-s', '-f', '--retry', '5', '-m', '1800', '-o', path, url], check=False)
    return path if os.path.exists(path) else None


def exposures_of(tid, ra, dec):
    hp = int(HP.lonlat_to_healpix(ra * u.deg, dec * u.deg))
    out = []
    for prog in ('dark', 'bright', 'backup'):
        fn = f'redrock-main-{prog}-{hp}.fits'
        p = curl(f'{BASE}/healpix/main/{prog}/{hp // 100}/{hp}/{fn}', os.path.join(RAW, fn))
        if p is None:
            continue
        d = fits.getdata(p, 'EXP_FIBERMAP')
        m = d['TARGETID'] == tid
        for x in d[m]:
            out.append((int(x['NIGHT']), int(x['EXPID']), int(x['PETAL_LOC']), int(x['FIBER']), int(x['FIBERSTATUS'])))
    return sorted(set(out))


def forced(night, expid, cam, petal, fiber, wave0):
    fn = f'cframe-{cam}{petal}-{expid:08d}.fits.gz'
    p = curl(f'{BASE}/exposures/{night}/{expid:08d}/{fn}', os.path.join(RAW, fn))
    if p is None:
        return None
    with fits.open(p) as h:
        fm = h['FIBERMAP'].data
        idx = np.nonzero(np.asarray(fm['FIBER']) == fiber)[0]
        if idx.size == 0:
            return None
        i = int(idx[0])
        flux = h['FLUX'].data[i:i + 1].astype(float); ivar = h['IVAR'].data[i:i + 1].astype(float)
        mask = h['MASK'].data[i:i + 1]; wave = h['WAVELENGTH'].data.astype(float); res = h['RESOLUTION'].data[i:i + 1]
    os.remove(p)
    mf = P.matched_filter(flux, ivar, mask, P.kernels(res))
    j = int(np.argmin(np.abs(wave - wave0)))
    s = mf['snr'][0, j - 2:j + 3]; sig = mf['sigF'][0, j]
    return float(np.max(s)), float(sig)


def main(inp, outp):
    os.makedirs(RAW, exist_ok=True)
    c = pd.read_csv(inp, low_memory=False).drop_duplicates(['TARGETID', 'WAVE'])
    res = []
    for _, r in c.iterrows():
        exps = exposures_of(int(r.TARGETID), float(r.RA), float(r.DEC))
        tests = []
        for night, e, petal, fiber, fst in exps:
            if e == r.EXPID:
                continue
            got = forced(night, e, r.CAM, petal, fiber, r.WAVE)
            if got is None or not np.isfinite(got[1]):
                continue
            snr, sig = got
            tests.append(dict(EXPID=e, FORCED_SNR=snr, SNR_EXP=r.F / sig, FIBERSTATUS=fst))
        deep = [t for t in tests if t['SNR_EXP'] >= 5]
        if not deep:
            cls = 'UNTESTED'
        elif any(t['FORCED_SNR'] < 2 for t in deep):
            cls = 'NOT_PERSISTENT'
        elif all(t['FORCED_SNR'] >= 3 for t in deep):
            cls = 'PERSISTENT'
        else:
            cls = 'AMBIGUOUS'
        res.append(dict(TARGETID=r.TARGETID, WAVE=r.WAVE, CAM=r.CAM, N_DR1_EXP=len(exps), N_TESTED=len(tests), N_DEEP=len(deep),
                        PERSIST_DR1=cls, DR1_TESTS=';'.join(f"{t['EXPID']}:{t['FORCED_SNR']:.1f}/{t['SNR_EXP']:.1f}" for t in tests)))
        print(r.TARGETID, r.WAVE, cls, len(exps), flush=True)
    d = pd.DataFrame(res); d.to_csv(outp, index=False)
    print(d.PERSIST_DR1.value_counts().to_dict())
    for fn in os.listdir(RAW):
        os.remove(os.path.join(RAW, fn))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
