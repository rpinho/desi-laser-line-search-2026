"""Frozen sample order (FREEZE sec. 1): main-survey tiles shuffled with default_rng(1213)."""
import numpy as np, pandas as pd, sys
t = pd.read_csv('data/tiles-iron.csv'); e = pd.read_csv('data/exposures-iron.csv')
t = t[(t.SURVEY == 'main') & t.PROGRAM.isin(['dark', 'bright', 'backup'])].sort_values('TILEID').reset_index(drop=True)
order = np.random.default_rng(1213).permutation(len(t))
t = t.iloc[order].reset_index(drop=True)
e = e[(e.EFFTIME_SPEC > 0) & (e.EXPTIME >= 60) & (e.SURVEY == 'main')]
rows = []
for rank, r in t.iterrows():
    ee = e[e.TILEID == r.TILEID]
    for _, x in ee.iterrows():
        rows.append(dict(rank=rank, TILEID=r.TILEID, PROGRAM=r.PROGRAM, NIGHT=int(x.NIGHT), EXPID=int(x.EXPID),
                         EXPTIME=x.EXPTIME, LASTNIGHT=int(r.LASTNIGHT) if 'LASTNIGHT' in r else -1))
out = pd.DataFrame(rows); out.to_csv('data/sample_order.csv', index=False)
print(len(t), 'tiles;', len(out), 'exposures;', out.PROGRAM.value_counts().to_dict())
print(out.head(12).to_string())
