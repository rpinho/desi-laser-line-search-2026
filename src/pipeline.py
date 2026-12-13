"""Single-exposure narrow-line search in DESI DR1 cframes (implements FREEZE.md secs. 2-5, 8).

Usage: python src/pipeline.py EXPID [--keep]
Per exposure writes results/exp/<EXPID>/:
  sky_peaks.parquet   SNR>=5 peaks in sky fibers (+ vetoes)          [tuning allowed]
  inj.parquet         injection outcomes                               [tuning allowed]
  tgt_peaks.parquet   SNR>=5 peaks in target fibers (+ vetoes)         [SEALED until amendment commit]
  neg_peaks.parquet   SNR>=5 peaks in -flux of target fibers            [SEALED]
  forced.npz          float16 F, sigF for every target fiber/camera (for persistence)
  meta.json
"""
import json, os, subprocess, sys, time
import numpy as np, pandas as pd
from astropy.io import fits
from scipy.ndimage import median_filter

BASE = 'https://data.desi.lbl.gov/public/dr1/spectro/redux/iron'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, 'data', 'raw')
OUT = os.path.join(ROOT, 'results', 'exp')
DLAM = 0.8
EDGE = 15
NDIAG = 11
HALF = 5
T_PEAK = 5.0          # stored peak threshold (detection tier is applied later: 7.0 primary, 6 diagnostic)
INJ_FRAC = 0.20
CAMS = 'brz'


def fetch(urls_paths, nproc=6):
    todo = [(u, p) for u, p in urls_paths if not os.path.exists(p)]
    if not todo:
        return
    lst = '\n'.join(f'url = "{u}"\noutput = "{p}.part"' for u, p in todo)
    # one curl per file, parallel
    procs = []
    for u, p in todo:
        while len(procs) >= nproc:
            procs = [q for q in procs if q.poll() is None]
            time.sleep(0.05)
        procs.append(subprocess.Popen(['curl', '-s', '-f', '--retry', '5', '--retry-delay', '5', '-m', '900',
                                       '-o', p + '.part', u]))
    for q in procs:
        q.wait()
    for u, p in todo:
        if os.path.exists(p + '.part') and os.path.getsize(p + '.part') > 0:
            os.replace(p + '.part', p)


def shifted(a, k):
    """b[..., j] = a[..., j - HALF + k] with zero padding."""
    off = k - HALF
    b = np.zeros_like(a)
    if off < 0:
        b[..., -off:] = a[..., :off]
    elif off > 0:
        b[..., :-off] = a[..., off:]
    else:
        b[...] = a
    return b


def kernels(res):
    """res: (nfib, 11, npix) desispec diagonals. Column-j profile of the resolution matrix:
    dia_matrix convention data[k, j] = A[j - offset_k, j], offset_k = HALF - k -> row i = j - HALF + k."""
    K = np.clip(res.astype(np.float64), 0, None)
    s = K.sum(axis=1, keepdims=True)
    s[s == 0] = 1
    return K / s


def lsf_sigma(K):
    x = (np.arange(NDIAG) - HALF)[None, :, None]
    m1 = (K * x).sum(1)
    m2 = (K * x * x).sum(1) - m1 ** 2
    return np.sqrt(np.clip(m2, 1e-6, None))


def interp_bad(flux, good):
    f = flux.copy()
    x = np.arange(flux.shape[1])
    for i in range(flux.shape[0]):
        g = good[i]
        if g.sum() < 10:
            f[i] = 0
            continue
        if (~g).any():
            f[i, ~g] = np.interp(x[~g], x[g], flux[i, g])
    return f


def matched_filter(flux, ivar, mask, K):
    good = (ivar > 0) & (mask == 0)
    npix = flux.shape[1]
    good[:, :EDGE] = False
    good[:, npix - EDGE:] = False
    fi = interp_bad(flux, good)
    cont = median_filter(fi, size=(1, 51), mode='nearest')
    r = flux - cont
    r[~good] = 0
    z = r * np.sqrt(np.where(good, ivar, 0))
    s = np.ones(flux.shape[0])
    for i in range(flux.shape[0]):
        zz = z[i, good[i]]
        if zz.size > 50:
            s[i] = max(1.0, 1.4826 * np.median(np.abs(zz - np.median(zz))))
    w = np.where(good, ivar, 0) / (s[:, None] ** 2)
    num = np.zeros_like(r, dtype=np.float64)
    den = np.zeros_like(num)
    ng = np.zeros(r.shape, dtype=np.int16)
    rw = r * w
    for k in range(NDIAG):
        Kk = K[:, k, :]
        num += Kk * shifted(rw, k)
        den += Kk ** 2 * shifted(w, k)
        ng += shifted(good.astype(np.int16), k)
    valid = good & (ng >= 9) & (den > 0)
    sd = np.sqrt(np.where(den > 0, den, 1))
    snr = np.where(valid, num / sd, 0.0)
    F = np.where(valid, DLAM * num / np.where(den > 0, den, 1), 0.0)
    sigF = np.where(valid, DLAM / sd, np.inf)
    return dict(r=r, w=w, good=good, snr=snr, F=F, sigF=sigF, valid=valid, s=s)


def find_peaks(snr, thr=T_PEAK):
    """Local maxima (>= all within +-2 px) above thr. Returns (fiber_idx, pix)."""
    m = snr >= thr
    for d in (1, 2):
        m &= snr >= np.roll(snr, d, axis=1)
        m &= snr >= np.roll(snr, -d, axis=1)
    m[:, :EDGE] = False
    m[:, -EDGE:] = False
    return np.nonzero(m)


SIG_GRID = np.arange(0.35, 4.01, 0.05)
MU_GRID = np.arange(-1.0, 1.01, 0.25)
_XX = np.arange(-6, 7)
_G = np.exp(-0.5 * ((_XX[None, None, :] - MU_GRID[:, None, None]) / SIG_GRID[None, :, None]) ** 2)  # (mu, sg, x)
W_FIT_MIN_SNR = 6.0


def width_fit(r, w, j):
    """Weighted LSQ fit of a*Gaussian(mu, sigma) + c over +-6 px; returns best sigma (px), grid search."""
    idx = j + _XX
    if idx[0] < 0 or idx[-1] >= r.size:
        return np.nan
    y = r[idx]; ww = w[idx]
    if (ww > 0).sum() < 8:
        return np.nan
    G = _G
    Sw = ww.sum(); Sy = (ww * y).sum(); Syy = (ww * y * y).sum()
    Sg = (G * ww).sum(-1); Sgg = (G * G * ww).sum(-1); Sgy = (G * ww * y).sum(-1)
    det = Sgg * Sw - Sg ** 2
    det = np.where(np.abs(det) < 1e-30, np.nan, det)
    a = (Sgy * Sw - Sg * Sy) / det
    c = (Sgg * Sy - Sg * Sgy) / det
    chi = Syy - 2 * a * Sgy - 2 * c * Sy + a * a * Sgg + 2 * a * c * Sg + c * c * Sw
    chi = np.where(a > 0, chi, np.inf)
    if not np.isfinite(chi).any():
        return np.nan
    k = np.nanargmin(chi)
    return float(SIG_GRID[np.unravel_index(k, chi.shape)[1]])


def sky_contrast(sky, K):
    """Contrast of kernel-shaped features in the sky model relative to its running median."""
    sc = median_filter(sky, size=(1, 51), mode='nearest')
    d = sky - sc
    num = np.zeros_like(d, dtype=np.float64); den = np.zeros_like(num)
    for k in range(NDIAG):
        num += K[:, k, :] * shifted(d, k)
        den += K[:, k, :] ** 2
    amp = num / np.where(den > 0, den, 1) * K.max(axis=1)
    return amp / np.maximum(np.abs(sc), 1e-3)


def peak_records(sign, mf, K, sig_lsf, mask, chi2pix, skyC, fibers, tids, objtype, cam, petal, expid, wave):
    snr = sign * mf['snr']
    fi, pj = find_peaks(snr)
    if fi.size == 0:
        return []
    med_chi = np.nanmedian(np.where(mf['good'], chi2pix, np.nan), axis=1)
    recs = []
    npix = snr.shape[1]
    for f, j in zip(fi, pj):
        lo3, hi3 = max(0, j - 3), min(npix, j + 4)
        lo2, hi2 = max(0, j - 2), min(npix, j + 3)
        rr = sign * mf['r'][f]
        sfit = width_fit(rr, mf['w'][f], j) if snr[f, j] >= W_FIT_MIN_SNR else np.nan
        recs.append(dict(
            EXPID=expid, CAM=cam, PETAL=petal, FIBER=int(fibers[f]), FIDX=int(f), TARGETID=int(tids[f]),
            OBJTYPE=objtype[f], PIX=int(j), WAVE=float(wave[j]), SNR=float(snr[f, j]),
            F=float(sign * mf['F'][f, j]), SIGF=float(mf['sigF'][f, j]), NOISE_S=float(mf['s'][f]),
            SIG_LSF=float(sig_lsf[f, j]), SIG_FIT=float(sfit),
            A1_MASK=bool((mask[f, lo3:hi3] != 0).any()),
            A2_CHI2=bool(np.nanmax(chi2pix[f, lo2:hi2]) > 4 and np.nanmax(chi2pix[f, lo2:hi2]) > 3 * med_chi[f]),
            S1_SKYC=float(np.nanmax(skyC[f, lo2:hi2])),
        ))
    return recs


def add_neighbour_veto(recs, store, sign):
    """A5: fiber with |dFIBER|<=2 in same petal, forced SNR>=4 at pix+-1 and F >= 0.3 F_cand."""
    for r in recs:
        mf = store[(r['CAM'], r['PETAL'])]
        f, j = r['FIDX'], r['PIX']
        veto = False
        for df in (-2, -1, 1, 2):
            g = f + df
            if g < 0 or g >= mf['snr'].shape[0]:
                continue
            s = sign * mf['snr'][g, j - 1:j + 2]
            F = sign * mf['F'][g, j - 1:j + 2]
            if s.size and np.any((s >= 4) & (F >= 0.3 * r['F'])):
                veto = True
        r['A5_NEIGH'] = veto


def add_coincidence(recs, counts_by_cam):
    """A4: >=2 OTHER fibers in same exposure+camera with an SNR>=5 peak within +-2 px."""
    for r in recs:
        c = counts_by_cam[r['CAM']]
        j = r['PIX']
        n = c[max(0, j - 2):j + 3].sum() - (1 if r.get('_self_counted', True) else 0)
        r['A4_NCOINC'] = int(n)


def add_overlap(recs, store_cam, waves, sign):
    """A6: in camera overlaps, other camera forced SNR >= 2 required when expected SNR >= 5."""
    for r in recs:
        r['A6_OVERLAP'] = False
        r['OVL_EXP'] = np.nan
        r['OVL_SNR'] = np.nan
        for oc in CAMS:
            if oc == r['CAM']:
                continue
            ow = waves.get(oc)
            if ow is None or not (ow[EDGE] <= r['WAVE'] <= ow[-EDGE - 1]):
                continue
            mf = store_cam.get((oc, r['PETAL']))
            if mf is None:
                continue
            jj = int(np.argmin(np.abs(ow - r['WAVE'])))
            lo, hi = max(0, jj - 2), jj + 3
            sigF = mf['sigF'][r['FIDX'], jj]
            if not np.isfinite(sigF):
                continue
            exp = r['F'] / sigF
            got = np.max(sign * mf['snr'][r['FIDX'], lo:hi])
            r['OVL_EXP'] = float(exp); r['OVL_SNR'] = float(got)
            if exp >= 5 and got < 2:
                r['A6_OVERLAP'] = True


def run(expid, keep=False):
    t0 = time.time()
    so = pd.read_csv(os.path.join(ROOT, 'data', 'sample_order.csv'))
    row = so[so.EXPID == expid].iloc[0]
    night, tile, last = int(row.NIGHT), int(row.TILEID), int(row.LASTNIGHT)
    odir = os.path.join(OUT, str(expid)); os.makedirs(odir, exist_ok=True)
    rdir = os.path.join(RAW, str(expid)); os.makedirs(rdir, exist_ok=True)
    eurl = f'{BASE}/exposures/{night}/{expid:08d}'
    jobs = []
    for cam in CAMS:
        for p in range(10):
            for kind in ('cframe', 'sky'):
                fn = f'{kind}-{cam}{p}-{expid:08d}.fits.gz'
                jobs.append((f'{eurl}/{fn}', os.path.join(rdir, fn)))
    for p in range(10):
        fn = f'redrock-{p}-{tile}-thru{last}.fits'
        jobs.append((f'{BASE}/tiles/cumulative/{tile}/{last}/{fn}', os.path.join(rdir, fn)))
    for attempt in range(4):
        fetch(jobs)
        if all(os.path.exists(p_) for _, p_ in jobs):
            break
        time.sleep(30)
    t_dl = time.time() - t0

    # redshifts
    zrows = []
    for p in range(10):
        fn = os.path.join(rdir, f'redrock-{p}-{tile}-thru{last}.fits')
        if os.path.exists(fn):
            d = fits.getdata(fn, 'REDSHIFTS')
            zrows.append(pd.DataFrame(dict(TARGETID=d['TARGETID'].astype(np.int64), Z=d['Z'], ZWARN=d['ZWARN'],
                                           SPECTYPE=np.char.strip(d['SPECTYPE'].astype(str)), DELTACHI2=d['DELTACHI2'])))
    zdf = pd.concat(zrows) if zrows else pd.DataFrame(columns=['TARGETID', 'Z', 'ZWARN', 'SPECTYPE', 'DELTACHI2'])

    rng = np.random.default_rng([1213, expid])
    store = {}; waves = {}; fibermaps = {}
    sky_recs, tgt_recs, neg_recs = [], [], []
    inj_plan = {}  # petal -> dict(fidx -> (lam, Fline, frac))
    inj_results = []
    forced = {}
    counts = {c: np.zeros(4000, dtype=np.int32) for c in CAMS}
    ncounts = {c: np.zeros(4000, dtype=np.int32) for c in CAMS}
    nspec = dict(tgt=0, sky=0)
    inj_store = {}
    for cam in CAMS:
        for p in range(10):
            fn = os.path.join(rdir, f'cframe-{cam}{p}-{expid:08d}.fits.gz')
            sfn = os.path.join(rdir, f'sky-{cam}{p}-{expid:08d}.fits.gz')
            if not (os.path.exists(fn) and os.path.exists(sfn)):
                continue
            with fits.open(fn, memmap=False) as h:
                flux = h['FLUX'].data.astype(np.float64); ivar = h['IVAR'].data.astype(np.float64)
                mask = h['MASK'].data; wave = h['WAVELENGTH'].data.astype(np.float64)
                res = h['RESOLUTION'].data; chi2pix = h['CHI2PIX'].data.astype(np.float64)
                fm = h['FIBERMAP'].data
                fibers = np.asarray(fm['FIBER']); tids = np.asarray(fm['TARGETID']).astype(np.int64)
                objtype = np.char.strip(np.asarray(fm['OBJTYPE']).astype(str))
                fstat = np.asarray(fm['FIBERSTATUS'])
                extra = dict(TARGETID=tids, FIBER=fibers, OBJTYPE=objtype, FIBERSTATUS=fstat,
                             PARALLAX=np.asarray(fm['PARALLAX']), GAIA_G=np.asarray(fm['GAIA_PHOT_G_MEAN_MAG']),
                             RA=np.asarray(fm['TARGET_RA']), DEC=np.asarray(fm['TARGET_DEC']),
                             MWS_TARGET=np.asarray(fm['MWS_TARGET']), DESI_TARGET=np.asarray(fm['DESI_TARGET']))
            with fits.open(sfn, memmap=False) as h:
                sky = h['SKY'].data.astype(np.float64)
            waves[cam] = wave
            fibermaps[p] = extra
            K = kernels(res); del res
            sig_lsf = lsf_sigma(K)
            mf = matched_filter(flux, ivar, mask, K)
            skyC = sky_contrast(sky, K)
            # targets: FIBERSTATUS == 0. sky controls: position-only bits allowed (amendment A1):
            # STUCKPOSITIONER (2), BADPOSITION (512), POORPOSITION (1024) do not matter for blank sky.
            is_t = (fstat == 0) & (objtype == 'TGT')
            is_s = ((fstat & ~np.int64(2 | 512 | 1024)) == 0) & (objtype == 'SKY')
            okfib = is_t | is_s
            if cam == 'b':
                nspec['tgt'] += int(is_t.sum()); nspec['sky'] += int(is_s.sum())
            nspec[f'tgt_{cam}'] = nspec.get(f'tgt_{cam}', 0) + int(is_t.sum())
            nspec[f'sky_{cam}'] = nspec.get(f'sky_{cam}', 0) + int(is_s.sum())
            for sign, bucket, cnt in ((1, None, counts[cam]), (-1, neg_recs, ncounts[cam])):
                recs = peak_records(sign, mf, K, sig_lsf, mask, chi2pix, skyC, fibers, tids, objtype, cam, p, expid, wave)
                recs = [r for r in recs if okfib[r['FIDX']]]
                for r in recs:
                    cnt[r['PIX']] += 1
                if sign == 1:
                    for r in recs:
                        (sky_recs if r['OBJTYPE'] == 'SKY' else tgt_recs).append(r)
                else:
                    neg_recs.extend([r for r in recs if r['OBJTYPE'] == 'TGT'])
            store[(cam, p)] = dict(snr=mf['snr'].astype(np.float32), F=mf['F'].astype(np.float32),
                                   sigF=mf['sigF'].astype(np.float32))
            forced[f'F_{cam}{p}'] = np.clip(mf['F'], -6e4, 6e4).astype(np.float16)
            forced[f'S_{cam}{p}'] = np.where(np.isfinite(mf['sigF']) & (mf['sigF'] < 6e4), mf['sigF'], 0).astype(np.float16)

            # ---------------- injections ----------------
            if p not in inj_plan:
                cand = np.nonzero(is_t)[0]
                sel = cand[rng.random(cand.size) < INJ_FRAC]
                lam = rng.uniform(3600.0, 9824.0, sel.size)
                Fl = 10 ** rng.uniform(-1, 2, sel.size)  # 1e-18..1e-15 erg/s/cm2 in 1e-17 units
                inj_plan[p] = {int(f): (float(l), float(F_)) for f, l, F_ in zip(sel, lam, Fl)}
            plan = inj_plan[p]
            rows = [f for f, (l, F_) in plan.items() if wave[EDGE] <= l <= wave[-EDGE - 1]]
            if rows:
                rows = np.array(rows)
                fl2 = flux[rows].copy()
                for ii, f in enumerate(rows):
                    l, F_ = plan[int(f)]
                    x = (l - wave[0]) / DLAM
                    j0 = int(np.floor(x)); t = x - j0
                    for jj, wt in ((j0, 1 - t), (j0 + 1, t)):
                        if EDGE <= jj < wave.size - EDGE:
                            for k in range(NDIAG):
                                i = jj - HALF + k
                                fl2[ii, i] += wt * F_ * K[f, k, jj] / DLAM
                mfi = matched_filter(fl2, ivar[rows], mask[rows], K[rows])
                inj_store[(cam, p)] = (rows, mfi)
                for ii, f in enumerate(rows):
                    l, F_ = plan[int(f)]
                    j = int(np.argmin(np.abs(wave - l)))
                    true_snr = F_ / mf['sigF'][f, j] if np.isfinite(mf['sigF'][f, j]) else 0.0
                    # look for a peak within +-2 px in the injected spectrum
                    snr_row = mfi['snr'][ii]
                    lo, hi = max(EDGE, j - 2), min(wave.size - EDGE, j + 3)
                    pk = None
                    if hi > lo:
                        jj = lo + int(np.argmax(snr_row[lo:hi]))
                        loc_ok = snr_row[jj] >= max(snr_row[max(0, jj - 2):jj + 3])
                        if loc_ok and snr_row[jj] >= T_PEAK:
                            pk = jj
                    rec = dict(EXPID=expid, CAM=cam, PETAL=p, FIDX=int(f), FIBER=int(fibers[f]), TARGETID=int(tids[f]),
                               INJ_WAVE=l, INJ_F=F_, TRUE_SNR=float(true_snr), PIX=int(j), REC=pk is not None)
                    if pk is not None:
                        lo3, hi3 = max(0, pk - 3), pk + 4
                        lo2, hi2 = max(0, pk - 2), pk + 3
                        med_chi = np.nanmedian(np.where(mfi['good'][ii], chi2pix[f], np.nan))
                        rec.update(dict(PK=int(pk), WAVE=float(wave[pk]), SNR=float(snr_row[pk]), F=float(mfi['F'][ii, pk]),
                                        SIG_LSF=float(sig_lsf[f, pk]), SIG_FIT=float(width_fit(mfi['r'][ii], mfi['w'][ii], pk)) if snr_row[pk] >= W_FIT_MIN_SNR else np.nan,
                                        A1_MASK=bool((mask[f, lo3:hi3] != 0).any()),
                                        A2_CHI2=bool(np.nanmax(chi2pix[f, lo2:hi2]) > 4 and np.nanmax(chi2pix[f, lo2:hi2]) > 3 * med_chi),
                                        S1_SKYC=float(np.nanmax(skyC[f, lo2:hi2]))))
                        # A5 against REAL neighbours
                        veto = False
                        for df in (-2, -1, 1, 2):
                            g = f + df
                            if 0 <= g < flux.shape[0]:
                                s_ = mf['snr'][g, pk - 1:pk + 2]; F2 = mf['F'][g, pk - 1:pk + 2]
                                if np.any((s_ >= 4) & (F2 >= 0.3 * rec['F'])):
                                    veto = True
                        rec['A5_NEIGH'] = veto
                    inj_results.append(rec)
            del flux, ivar, K, mf, sky, skyC, chi2pix, mask

    # A4 (counts include self), A5, A6
    for recs, sign, cnts in ((sky_recs, 1, counts), (tgt_recs, 1, counts), (neg_recs, -1, ncounts)):
        add_coincidence(recs, cnts)
        add_neighbour_veto(recs, store, sign)
        add_overlap(recs, store, waves, sign)
    for r in inj_results:
        if r['REC']:
            c = counts[r['CAM']]; j = r['PK']
            r['A4_NCOINC'] = int(c[max(0, j - 2):j + 3].sum())  # injected line itself not in counts
            # A6 against injected other camera if the line was injected there too
            r['A6_OVERLAP'] = False
            for oc in CAMS:
                if oc == r['CAM'] or oc not in waves:
                    continue
                ow = waves[oc]
                if not (ow[EDGE] <= r['WAVE'] <= ow[-EDGE - 1]):
                    continue
                st = inj_store.get((oc, r['PETAL']))
                if st is None:
                    continue
                rows, mfi = st
                ii = np.nonzero(rows == r['FIDX'])[0]
                if ii.size == 0:
                    continue
                jj = int(np.argmin(np.abs(ow - r['WAVE'])))
                sigF = mfi['sigF'][ii[0], jj]
                if np.isfinite(sigF) and r['F'] / sigF >= 5 and np.max(mfi['snr'][ii[0], max(0, jj - 2):jj + 3]) < 2:
                    r['A6_OVERLAP'] = True

    def dump(recs, name):
        df = pd.DataFrame(recs)
        if len(df) and 'TARGETID' in df:
            df = df.merge(zdf, on='TARGETID', how='left')
        df.to_parquet(os.path.join(odir, name), index=False)
        return len(df)
    n = dict(sky=dump(sky_recs, 'sky_peaks.parquet'), tgt=dump(tgt_recs, 'tgt_peaks.parquet'),
             neg=dump(neg_recs, 'neg_peaks.parquet'), inj=dump(inj_results, 'inj.parquet'))
    np.savez(os.path.join(odir, 'forced.npz'), **forced)
    fmdf = pd.concat([pd.DataFrame({k: v for k, v in fm.items()}).assign(PETAL=p) for p, fm in fibermaps.items()])
    fmdf['FIDX'] = fmdf.groupby('PETAL').cumcount()
    fmdf.merge(zdf, on='TARGETID', how='left').to_parquet(os.path.join(odir, 'fibermap.parquet'), index=False)
    for c in CAMS:
        if c in waves:
            np.save(os.path.join(odir, f'wave_{c}.npy'), waves[c])
    meta = dict(EXPID=expid, NIGHT=night, TILEID=tile, PROGRAM=row.PROGRAM, nspec=nspec, npeaks=n,
                t_download=t_dl, t_total=time.time() - t0, files=len(jobs),
                missing=[os.path.basename(p) for _, p in jobs if not os.path.exists(p)])
    json.dump(meta, open(os.path.join(odir, 'meta.json'), 'w'), indent=1)
    if not keep:
        for _, p in jobs:
            if os.path.exists(p):
                os.remove(p)  # downloaded public copies, re-fetchable
        try:
            os.rmdir(rdir)
        except OSError:
            pass
    print(json.dumps(meta))


if __name__ == '__main__':
    run(int(sys.argv[1]), keep='--keep' in sys.argv)
