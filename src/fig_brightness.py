"""Exploratory (post-confirmatory) figure: final stellar candidates per spectrum vs Gaia G, all 249 exposures, with and
without the three backup exposures that hold 47 of the 49 G < 15 candidates; sky-fiber reference rate (A3 rules) as a
band. Counts are candidate TARGETIDs per stellar spectrum. Writes results/fig_rate_vs_G.png and results/rate_vs_G.csv."""
import glob, json, os
import numpy as np, pandas as pd
from scipy import stats
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); RES = os.path.join(ROOT, 'results')
TOP3 = json.load(open(os.path.join(RES, 'brightness_split.json')))['bright_exposure_concentration']['top3_expids']
f = pd.read_csv(os.path.join(RES, 'final_candidates_stellar_final.csv'), low_memory=False).drop_duplicates('TARGETID')
rows = []
for fn in glob.glob(os.path.join(RES, 'exp', '*', 'fibermap.parquet')):
    e = int(fn.split(os.sep)[-2])
    d = pd.read_parquet(fn, columns=['OBJTYPE', 'FIBERSTATUS', 'SPECTYPE', 'PARALLAX', 'GAIA_G'])
    d = d[(d.OBJTYPE == 'TGT') & (d.FIBERSTATUS == 0) & ((d.SPECTYPE == 'STAR') | (d.PARALLAX.astype(float) > 1))]
    rows.append(pd.DataFrame(dict(EXPID=e, G=d.GAIA_G.astype(float).values)))
g = pd.concat(rows, ignore_index=True)
bins = np.array([10, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 23])
S = json.load(open(os.path.join(RES, 'final_summary.json')))['all']
x = 0.5 * (bins[1:] + bins[:-1])
fig, ax = plt.subplots(figsize=(6.5, 4))
out = dict(G_lo=bins[:-1], G_hi=bins[1:])
for lab, gg, ff, col, dx in [('all 249 exposures', g, f, '#c0392b', -0.08),
                             ('without exposures ' + ', '.join(map(str, TOP3)), g[~g.EXPID.isin(TOP3)],
                              f[~f.EXPID.isin(TOP3)], '#555555', 0.08)]:
    n = np.histogram(gg.G, bins)[0]; k = np.histogram(ff.GAIA_G.astype(float), bins)[0]
    lo = np.array([0 if v == 0 else stats.chi2.ppf(0.16, 2 * v) / 2 for v in k]); hi = stats.chi2.ppf(0.84, 2 * k + 2) / 2
    ok = n > 0
    ax.errorbar(x[ok] + dx, k[ok] / n[ok], yerr=[(k - lo)[ok] / n[ok], (hi - k)[ok] / n[ok]], fmt='o', color=col, ms=4, label=lab)
    key = 'all' if lab.startswith('all') else 'no_top3'
    out[f'n_spectra_{key}'] = n; out[f'n_cands_{key}'] = k
ax.axhspan(S['sky_rate'][1], S['sky_rate'][2], color='#3b6fb6', alpha=0.2, lw=0, label='sky fibers, A3 rules, 95% CI of mean')
ax.set_yscale('log'); ax.set_xlabel('Gaia G (mag)'); ax.set_ylabel('candidate targets per stellar spectrum (68% CI)')
ax.set_title('Exploratory: post-hoc split', fontsize=9)
ax.legend(frameon=False, fontsize=7); fig.tight_layout(); fig.savefig(os.path.join(RES, 'fig_rate_vs_G.png'), dpi=140)
pd.DataFrame(out).to_csv(os.path.join(RES, 'rate_vs_G.csv'), index=False)
print(pd.read_csv(os.path.join(RES, 'rate_vs_G.csv')).to_string())
