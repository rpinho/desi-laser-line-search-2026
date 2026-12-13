"""Write results/exp/<EXPID>/forced_sub.npz: the forced matched-filter arrays (same keys and shapes as forced.npz)
kept only for the fibers that K7 (companions.py classify) and persistence (persist.py) read, NaN elsewhere.
This lets the archived release rerun K7 and persistence without the 35 GB forced.npz files.
Fibers kept: every exposure of every TARGETID with a pre-K7 unexplained line (both S2 variants), and the sky fibers
with an A3 sky survivor. companions.py / persist.py fall back to forced_sub.npz when forced.npz is absent.
python src/forced_subset.py
"""
import glob, os
import numpy as np, pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXP = os.path.join(ROOT, 'results', 'exp')


def main():
    tids, skyrows = set(), set()
    for r in ['results', 'results_s2lit']:
        p = os.path.join(ROOT, r, 'final_tgt_unexpl.csv')
        if os.path.exists(p):
            tids |= set(pd.read_csv(p, usecols=['TARGETID']).TARGETID)
        p = os.path.join(ROOT, r, 'final_sky.csv')
        if os.path.exists(p):
            s = pd.read_csv(p, usecols=['EXPID', 'PETAL', 'FIDX'])
            skyrows |= set(map(tuple, s[['EXPID', 'PETAL', 'FIDX']].astype(int).values))
    nkeep = 0
    for d in sorted(glob.glob(os.path.join(EXP, '*'))):
        e = int(os.path.basename(d))
        fm = pd.read_parquet(os.path.join(d, 'fibermap.parquet'), columns=['TARGETID', 'PETAL', 'FIDX'])
        keep = {(int(p), int(f)) for t, p, f in fm[['TARGETID', 'PETAL', 'FIDX']].values if t in tids}
        keep |= {(p, f) for (ee, p, f) in skyrows if ee == e}
        z = np.load(os.path.join(d, 'forced.npz'))
        out = {}
        for k in z.files:
            a = z[k]; b = np.full_like(a, np.nan)
            petal = int(k.split('_')[1][1:])
            idx = [f for (p, f) in keep if p == petal]
            if idx:
                b[idx] = a[idx]
            out[k] = b
        np.savez_compressed(os.path.join(d, 'forced_sub.npz'), **out)
        nkeep += len(keep)
    print('fibers kept (exposure-fiber pairs):', nkeep)


if __name__ == '__main__':
    main()
