"""FREEZE sec. 7 persistence for target survivors, using the processed set (forced.npz per exposure).
python src/persist.py results/tgt_survivors_unblind.csv results/tgt_persist.csv
"""
import glob, os, sys
import numpy as np, pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXP = os.path.join(ROOT, 'results', 'exp')

def forced_path(e):
    """forced.npz if present (working copy), else the release subset forced_sub.npz; FORCED=sub forces the subset."""
    full = os.path.join(EXP, str(e), 'forced.npz')
    if os.environ.get('FORCED') != 'sub' and os.path.exists(full):
        return full
    return os.path.join(EXP, str(e), 'forced_sub.npz')



def index():
    rows = []
    for f in glob.glob(os.path.join(EXP, '*', 'fibermap.parquet')):
        e = int(os.path.basename(os.path.dirname(f)))
        d = pd.read_parquet(f, columns=['TARGETID', 'PETAL', 'FIDX', 'FIBERSTATUS', 'OBJTYPE'])
        d = d[(d.OBJTYPE == 'TGT') & (d.FIBERSTATUS == 0)]
        d['EXPID'] = e
        rows.append(d)
    return pd.concat(rows, ignore_index=True)


def forced(expid, cam, petal, fidx, wave):
    z = np.load(forced_path(expid))
    w = np.load(os.path.join(EXP, str(expid), f'wave_{cam}.npy'))
    F = z[f'F_{cam}{petal}'][fidx].astype(np.float64); S = z[f'S_{cam}{petal}'][fidx].astype(np.float64)
    j = int(np.argmin(np.abs(w - wave)))
    lo, hi = max(0, j - 2), j + 3
    s = S[lo:hi]; f = F[lo:hi]
    ok = s > 0
    if not ok.any() or S[j] <= 0:
        return np.nan, np.nan, np.nan
    return float(np.max(f[ok] / s[ok])), float(S[j]), float(F[j])


def main(inp, out):
    surv = pd.read_csv(inp)
    idx = index()
    res = []
    for _, r in surv.iterrows():
        others = idx[(idx.TARGETID == r.TARGETID) & (idx.EXPID != r.EXPID)]
        tests = []
        for _, o in others.iterrows():
            snr, sig, F = forced(o.EXPID, r.CAM, o.PETAL, o.FIDX, r.WAVE)
            if np.isfinite(sig):
                tests.append(dict(EXPID=int(o.EXPID), FORCED_SNR=snr, SNR_EXP=r.F / sig, F=F))
        deep = [t for t in tests if t['SNR_EXP'] >= 5]
        if not deep:
            cls = 'UNTESTED'
        elif any(t['FORCED_SNR'] < 2 for t in deep):
            cls = 'NOT_PERSISTENT'
        elif all(t['FORCED_SNR'] >= 3 for t in deep):
            cls = 'PERSISTENT'
        else:
            cls = 'AMBIGUOUS'  # some deep exposure with 2 <= forced SNR < 3
        res.append(dict(r.to_dict(), N_OTHER=len(tests), N_DEEP=len(deep), PERSIST=cls,
                        OTHER=';'.join(f"{t['EXPID']}:{t['FORCED_SNR']:.1f}/{t['SNR_EXP']:.1f}" for t in tests)))
    pd.DataFrame(res).to_csv(out, index=False)
    print(pd.DataFrame(res).PERSIST.value_counts() if res else 'no survivors')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
