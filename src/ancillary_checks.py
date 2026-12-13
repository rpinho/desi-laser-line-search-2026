"""Ancillary checks on the 81 final stellar lines (exploratory).

1. Same physical fiber in other exposures (reproducible from the archived peak tables): does the same FIBER, same camera,
   have an SNR >= 5 peak within +-2 A of the candidate wavelength in any other processed exposure? Compared with the
   same fiber at random wavelengths in the camera (null 'random', 40 draws per line) and at offsets of 10-60 A (null
   'local', 40 draws per line).
2. Neighbour fibers (needs forced.npz, not archived; skipped if absent): forced matched-filter flux at the candidate
   pixel in fibers FIDX-1 and FIDX+1 of the same petal and camera, as a ratio to the candidate's own forced flux.
Writes results/ancillary_checks.json and results/ancillary_checks_per_line.csv.
python src/ancillary_checks.py
"""
import glob, json, os
import numpy as np, pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, 'results'); EXP = os.path.join(RES, 'exp')
RANGE = {'b': (3600, 5800), 'r': (5760, 7620), 'z': (7520, 9824)}


def main():
    f = pd.read_csv(os.path.join(RES, 'final_candidates_stellar_final.csv'), low_memory=False)
    pk = []
    for fn in glob.glob(os.path.join(EXP, '*', '*_peaks.parquet')):
        if 'neg_' in fn:
            continue
        pk.append(pd.read_parquet(fn, columns=['EXPID', 'CAM', 'FIBER', 'WAVE']))
    pk = pd.concat(pk, ignore_index=True)
    grp = {k: g for k, g in pk.groupby(['CAM', 'FIBER'])}
    rng = np.random.default_rng(1213)

    def hit(cam, fiber, e, w):
        g = grp.get((cam, fiber))
        if g is None:
            return False
        return bool(((g.EXPID.values != e) & (np.abs(g.WAVE.values - w) <= 2.0)).any())

    pkt = []
    for fn in glob.glob(os.path.join(EXP, '*', 'tgt_peaks.parquet')):
        pkt.append(pd.read_parquet(fn, columns=['EXPID', 'CAM', 'FIBER', 'TARGETID', 'WAVE']))
    pkt = pd.concat(pkt, ignore_index=True)
    gt = {k: g for k, g in pkt.groupby(['CAM', 'FIBER'])}

    def same_tid(r):
        # True if the same-fiber hits are ALL from other exposures of the same TARGETID
        g = grp.get((r.CAM, r.FIBER))
        if g is None:
            return False
        h = g[(g.EXPID.values != r.EXPID) & (np.abs(g.WAVE.values - r.WAVE) <= 2.0)]
        if not len(h):
            return False
        t = gt.get((r.CAM, r.FIBER))
        tt = t[(t.EXPID.values != r.EXPID) & (np.abs(t.WAVE.values - r.WAVE) <= 2.0)] if t is not None else t
        return t is not None and len(tt) == len(h) and (tt.TARGETID == r.TARGETID).all()

    rows = []
    for r in f.itertuples():
        lo, hi = RANGE[r.CAM]
        obs = hit(r.CAM, r.FIBER, r.EXPID, r.WAVE)
        rw = rng.uniform(lo, hi, 200); rw = rw[np.abs(rw - r.WAVE) > 10][:40]
        lw = r.WAVE + rng.choice([-1, 1], 40) * rng.uniform(10, 60, 40)
        rows.append(dict(TARGETID=r.TARGETID, EXPID=r.EXPID, CAM=r.CAM, PETAL=r.PETAL, FIDX=r.FIDX, FIBER=r.FIBER,
                         WAVE=r.WAVE, SAME_FIBER_OTHER_EXP=obs,
                         NULL_RANDOM=np.mean([hit(r.CAM, r.FIBER, r.EXPID, w) for w in rw]),
                         NULL_LOCAL=np.mean([hit(r.CAM, r.FIBER, r.EXPID, w) for w in lw])))
    d = pd.DataFrame(rows)
    out = dict(n_lines=len(d), same_fiber_frac=float(d.SAME_FIBER_OTHER_EXP.mean()),
               same_fiber_n=int(d.SAME_FIBER_OTHER_EXP.sum()),
               null_random_frac=float(d.NULL_RANDOM.mean()), null_local_frac=float(d.NULL_LOCAL.mean()))
    # neighbour fibers (forced.npz)
    rat = []
    for i, r in d.iterrows():
        p = os.path.join(EXP, str(r.EXPID), 'forced.npz')
        if not os.path.exists(p):
            rat.append(np.nan); continue
        z = np.load(p); w = np.load(os.path.join(EXP, str(r.EXPID), f'wave_{r.CAM}.npy'))
        F = z[f'F_{r.CAM}{r.PETAL}'].astype(float); j = int(np.argmin(np.abs(w - r.WAVE)))
        own = F[r.FIDX, j]
        nb = [F[k, j] for k in (r.FIDX - 1, r.FIDX + 1) if 0 <= k < F.shape[0] and np.isfinite(F[k, j])]
        rat.append(max(nb, key=abs) / own if nb and own > 0 else np.nan)
    d['NEIGH_RATIO'] = rat
    if d.NEIGH_RATIO.notna().any():
        out.update(neigh_ratio_median=float(d.NEIGH_RATIO.median()), neigh_ratio_max=float(d.NEIGH_RATIO.max()),
                   n_neigh_gt10x=int((d.NEIGH_RATIO > 10).sum()), n_neigh_gt1x=int((d.NEIGH_RATIO > 1).sum()))
    if d.NEIGH_RATIO.isna().all() and os.path.exists(os.path.join(RES, 'ancillary_checks.json')):
        # archive-only rerun (no forced.npz): keep the stage-B neighbour results instead of overwriting them
        old = json.load(open(os.path.join(RES, 'ancillary_checks.json')))
        out.update({k: v for k, v in old.items() if k.startswith(('neigh', 'n_neigh'))})
        oldl = pd.read_csv(os.path.join(RES, 'ancillary_checks_per_line.csv'))
        d = d.drop(columns='NEIGH_RATIO').merge(oldl[['TARGETID', 'EXPID', 'CAM', 'WAVE', 'NEIGH_RATIO']],
                                                on=['TARGETID', 'EXPID', 'CAM', 'WAVE'], how='left')
    d['SAME_TARGET_OTHER_EXP'] = [same_tid(r) for r in d.itertuples()]
    out['same_fiber_excl_same_target_n'] = int((d.SAME_FIBER_OTHER_EXP & ~d.SAME_TARGET_OTHER_EXP).sum())
    d.to_csv(os.path.join(RES, 'ancillary_checks_per_line.csv'), index=False)
    json.dump(out, open(os.path.join(RES, 'ancillary_checks.json'), 'w'), indent=1)
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    main()
