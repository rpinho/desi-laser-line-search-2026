"""A3 K7: forced companion-line test for lone unexplained lines, plus its null calibration.

For a line at observed wavelength w in target T, each hypothesis H (the line is line X at z = w/X - 1) predicts
companion lines. Companion flux is measured by forced matched filter on the coadd of all processed exposures of T
(inverse-variance weighted, from forced.npz), max over +-2 px. H is SUPPORTED if any companion has coadd SNR >= 5,
or at least two companions have SNR >= 3. A line with a supported hypothesis is BACKGROUND_FORCED.
python src/companions.py classify IN.csv OUT.csv     |     python src/companions.py null N_DRAWS OUT.json
"""
import glob, json, os, sys
import numpy as np, pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXP = os.path.join(ROOT, 'results', 'exp')

def forced_path(e):
    """forced.npz if present (working copy), else the release subset forced_sub.npz; FORCED=sub forces the subset."""
    full = os.path.join(EXP, str(e), 'forced.npz')
    if os.environ.get('FORCED') != 'sub' and os.path.exists(full):
        return full
    return os.path.join(EXP, str(e), 'forced_sub.npz')

HYP = {
    'Ha': (6564.61, [6585.27, 6549.86, 6718.29, 6732.67, 4862.68, 5008.24]),
    '[OIII]5008': (5008.24, [4960.30, 4862.68, 6564.61, 3728.48]),
    '[OII]3728': (3728.48, [4862.68, 5008.24, 3869.86, 4341.68, 6564.61]),
    'Hb': (4862.68, [5008.24, 4960.30, 6564.61, 3728.48]),
    'Lya': (1215.67, [1549.06, 1240.81, 1908.73]),
    '[OIII]4960': (4960.30, [5008.24, 4862.68, 6564.61]),
    'MgII': (2799.12, [3728.48, 1908.73]),
}
_cache = {}
_arr = {}
_npz = {}


def arr(e, key):
    k = (e, key)
    if k not in _arr:
        if len(_arr) > 3000:
            _arr.clear(); _npz.clear()
        if e not in _npz:
            _npz[e] = np.load(forced_path(e))
        z = _npz[e]
        _arr[k] = z[key] if key in z.files else None
    return _arr[k]


def waves(e):
    if e not in _cache:
        _cache[e] = {c: np.load(os.path.join(EXP, str(e), f'wave_{c}.npy')) for c in 'brz'
                     if os.path.exists(os.path.join(EXP, str(e), f'wave_{c}.npy'))}
    return _cache[e]


def build_index():
    rows = []
    for f in glob.glob(os.path.join(EXP, '*', 'fibermap.parquet')):
        if not os.path.exists(f.replace('fibermap.parquet', 'meta.json')):
            continue
        d = pd.read_parquet(f, columns=['TARGETID', 'PETAL', 'FIDX', 'FIBERSTATUS', 'OBJTYPE', 'SPECTYPE'])
        d['EXPID'] = int(os.path.basename(os.path.dirname(f)))
        rows.append(d)
    return pd.concat(rows, ignore_index=True)


def coadd_snr(obs_list, w):
    """obs_list: [(expid, petal, fidx)]. Coadd forced matched-filter SNR at observed wavelength w (max over +-2 px)."""
    num = None; den = None; best = -np.inf
    acc = {}
    for e, p, f in obs_list:
        for c, wv in waves(e).items():
            if not (wv[15] <= w <= wv[-16]):
                continue
            arrF = arr(e, f'F_{c}{p}'); arrS = arr(e, f'S_{c}{p}')
            if arrF is None or arrS is None:
                continue
            j = int(np.argmin(np.abs(wv - w)))
            F = arrF[f, j - 2:j + 3].astype(np.float64); S = arrS[f, j - 2:j + 3].astype(np.float64)
            for k in range(5):
                if S[k] > 0:
                    a = acc.setdefault(k, [0.0, 0.0])
                    a[0] += F[k] / S[k] ** 2; a[1] += 1 / S[k] ** 2
    vals = [a[0] / np.sqrt(a[1]) for a in acc.values() if a[1] > 0]
    return max(vals) if vals else np.nan


def test_line(obs_list, w):
    out = []
    for name, (lam0, comps) in HYP.items():
        z = w / lam0 - 1
        if z < -0.003:
            continue
        snrs = [coadd_snr(obs_list, c * (1 + z)) for c in comps]
        snrs = np.array([s for s in snrs if np.isfinite(s)])
        if snrs.size == 0:
            continue
        sup = (snrs >= 5).any() or (snrs >= 3).sum() >= 2
        out.append((name, z, float(snrs.max()), int((snrs >= 3).sum()), sup))
    sup = [o for o in out if o[4]]
    return (sup[0][0], sup[0][1]) if sup else ('', np.nan), out


def classify(inp, outp):
    d = pd.read_csv(inp, low_memory=False)
    idx = build_index()
    idx = idx[(idx.OBJTYPE == 'TGT') & (idx.FIBERSTATUS == 0)]
    res = []
    for _, r in d.iterrows():
        if str(r.get('OBJTYPE', 'TGT')) == 'SKY':
            obs = [(int(r.EXPID), int(r.PETAL), int(r.FIDX))]  # a sky position: only its own exposure
        else:
            obs = [(int(o.EXPID), int(o.PETAL), int(o.FIDX)) for o in idx[idx.TARGETID == r.TARGETID].itertuples()]
        (h, z), detail = test_line(obs, r.WAVE)
        res.append(dict(K7_HYP=h, K7_Z=z, K7_NEXP=len(obs),
                        K7_DETAIL=';'.join(f'{n}:z={zz:.4f}:max={m:.1f}:n3={n3}' for n, zz, m, n3, s in detail)))
    d = pd.concat([d.reset_index(drop=True), pd.DataFrame(res)], axis=1)
    d.to_csv(outp, index=False)
    print(d.groupby('HOST').apply(lambda g: (g.K7_HYP.fillna('') != '').mean()).to_dict() if 'HOST' in d else '')


def null(n, outp):
    """Random wavelengths in random STELLAR target spectra: fraction falsely 'explained' by K7."""
    idx = build_index()
    st = idx[(idx.OBJTYPE == 'TGT') & (idx.FIBERSTATUS == 0) & (idx.SPECTYPE == 'STAR')]
    rng = np.random.default_rng(7)
    tids = rng.choice(st.TARGETID.unique(), n, replace=True)
    hits = 0; done = 0
    for tid in tids:
        obs = [(int(o.EXPID), int(o.PETAL), int(o.FIDX)) for o in st[st.TARGETID == tid].itertuples()]
        w = rng.uniform(3700, 9700)
        (h, z), _ = test_line(obs, w)
        done += 1; hits += h != ''
    json.dump(dict(n=done, false_explained=hits, rate=hits / done), open(outp, 'w'), indent=1)
    print(done, hits, hits / done)


if __name__ == '__main__':
    if sys.argv[1] == 'classify':
        classify(sys.argv[2], sys.argv[3])
    else:
        null(int(sys.argv[2]), sys.argv[3])
