"""PARTIAL injection recovery: A1-S3 survivors given some A3 labels (referee R1, FATAL 3). Not full-chain completeness.

Injections that pass A-S (FINAL) on SPECTYPE STAR hosts are given the A3 labels one at a time, against the real
pooled survivor set (each injected line is added alone; the host's other lines are not reclassified):
  KNOWN_ASTRO (K1 at the host redshift or K2 at z=0), INSTR_COINC (another target's pre-recurrence line in the
  same exposure+camera within +-1 px), RECURRENT (>= 2 other targets within +-2 A, observed or rest frame).
K7 (forced-companion) removes a further ~3.3% at random (k7_null_all.json); persistence is not applied (a constant
line repeats by construction, and most stars have one exposure).
Output: results/inj_fullchain.json (absolute recovery = fraction of ALL stellar trials in each true-S/N bin).

python src/inj_fullchain.py [INJ_PARQUET] [OUT_JSON]
"""
import json, os, sys
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import classify as K

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, 'results')


def main(inj_path, out_path):
    inj = pd.read_parquet(inj_path)
    inj = inj[inj.SPECTYPE == 'STAR'].copy()
    t = pd.read_csv(os.path.join(RES, 'final_tgt.csv'), low_memory=False,
                    usecols=['TARGETID', 'EXPID', 'CAM', 'PIX', 'WAVE', 'REST', 'CLASS'])
    s = pd.read_csv(os.path.join(RES, 'final_sky.csv'), low_memory=False, usecols=['TARGETID', 'EXPID', 'CAM', 'PIX', 'WAVE'])
    s['REST'] = s.WAVE
    pool = pd.concat([t[t.CLASS.isin(['INSTR_COINC', 'RECURRENT', 'UNEXPLAINED'])], s], ignore_index=True)
    pw, pr, pid = pool.WAVE.values, pool.REST.values, pool.TARGETID.values
    pe, pc, pp = pool.EXPID.values, pool.CAM.values, pool.PIX.values
    p = inj[inj.FINAL.astype(bool)].copy()
    L = K.lines()
    p['KM'] = K.k_match(p.WAVE.values, p.Z.values, p.SPECTYPE.fillna('').values, L)
    p['REST'] = p.WAVE / (1 + p.Z.fillna(0))
    co = np.zeros(len(p), bool); rec = np.zeros(len(p), bool)
    for i, (w, r, tid, e, c, px) in enumerate(zip(p.WAVE.values, p.REST.values, p.TARGETID.values,
                                                  p.EXPID.values, p.CAM.values, p.PIX.values)):
        other = pid != tid
        co[i] = np.any(other & (pe == e) & (pc == c) & (np.abs(pp - px) <= 1))
        rec[i] = (len(set(pid[other & (np.abs(pw - w) <= 2.0)])) >= 2) or (len(set(pid[other & (np.abs(pr - r) <= 2.0)])) >= 2)
    p['A3_PASS'] = (p.KM == '') & ~co & ~rec
    inj['A3_PASS'] = False
    inj.loc[p.index, 'A3_PASS'] = p.A3_PASS
    k7 = json.load(open(os.path.join(RES, 'k7_null_all.json')))
    k7r = k7.get('rate', k7.get('frac', 0.0328))
    edges = [0, 5, 7, 8, 9, 10, 12, 15, 20, 30, 50, 1e9]
    out = dict(n_stellar_trials=int(len(inj)), k7_random_rate=k7r, note=__doc__.strip().splitlines()[0], bins=[])
    for cam in ['all', 'b', 'r', 'z']:
        d = inj if cam == 'all' else inj[inj.CAM == cam]
        for lo, hi in zip(edges[:-1], edges[1:]):
            m = (d.TRUE_SNR >= lo) & (d.TRUE_SNR < hi)
            n = int(m.sum())
            if n == 0:
                continue
            a_s = float(d.FINAL[m].astype(bool).mean()); a3 = float(d.A3_PASS[m].mean())
            out['bins'].append(dict(cam=cam, snr_lo=lo, snr_hi=hi, n=n, pass_AS=round(a_s, 4), pass_A3=round(a3, 4),
                                    pass_A3_K7=round(a3 * (1 - k7r), 4)))
    hi = inj.TRUE_SNR >= 20
    out['true_snr_ge20'] = dict(n=int(hi.sum()), pass_AS=float(inj.FINAL[hi].astype(bool).mean()),
                                pass_A3=float(inj.A3_PASS[hi].mean()),
                                lost_known_astro=int(((p.KM != '') & (p.TRUE_SNR >= 20)).sum()),
                                lost_instr_coinc=int((co & (p.TRUE_SNR.values >= 20)).sum()),
                                lost_recurrent=int((rec & (p.TRUE_SNR.values >= 20)).sum()))
    json.dump(out, open(out_path, 'w'), indent=1)
    print(json.dumps(out['true_snr_ge20'], indent=1))
    for b in out['bins']:
        if b['cam'] == 'all':
            print(b)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(RES, 'inj_all_unblind_scale.parquet'),
         sys.argv[2] if len(sys.argv) > 2 else os.path.join(RES, 'inj_fullchain.json'))
