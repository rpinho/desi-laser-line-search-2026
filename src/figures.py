"""Figures from results/summary_<mode>.json. python src/figures.py MODE"""
import json, os, sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, 'results')
mode = sys.argv[1]
S = json.load(open(os.path.join(RES, f'summary_{mode}.json')))
C = S['completeness']

fig, ax = plt.subplots(1, 2, figsize=(10, 4))
fig.suptitle(f"Injection recovery through A1-S3 (before A3 labels), exposure set: {S.get('expset', 'all')}", fontsize=9)
cols = dict(b='#3b6fb6', r='#c0392b', z='#7a4f9a', all='#222222')
for cam in ['b', 'r', 'z', 'all']:
    rows = C[cam]
    x = np.sqrt(np.array([r['F_lo'] for r in rows]) * np.array([r['F_hi'] for r in rows])) * 1e-17
    y = np.array([r['final'] for r in rows])
    ax[0].plot(x, y, '-o', ms=3, color=cols[cam], label=cam if cam != 'all' else 'all cameras')
ax[0].set_xscale('log'); ax[0].set_xlabel('injected line flux (erg s$^{-1}$ cm$^{-2}$)')
ax[0].set_ylabel('fraction recovered through A1-S3 (before A3 labels)'); ax[0].set_ylim(0, 1); ax[0].axhline(0.9, color='grey', lw=0.5, ls=':')
ax[0].axhline(0.5, color='grey', lw=0.5, ls=':'); ax[0].legend(frameon=False)
rows = C['by_true_snr']
x = np.array([0.5 * (r['snr_lo'] + min(r['snr_hi'], 150)) for r in rows])
ax[1].plot(x, [r['det'] for r in rows], '-o', ms=3, color='#888888', label='peak found (SNR$\\geq$7)')
ax[1].plot(x, [r['final'] for r in rows], '-o', ms=3, color='#222222', label='through A1-S3')
ax[1].set_xscale('log'); ax[1].set_xlabel('injected line S/N (matched filter, true)'); ax[1].set_ylim(0, 1)
ax[1].legend(frameon=False)
fig.tight_layout(); fig.savefig(os.path.join(RES, f'fig_completeness_{mode}.png'), dpi=140)

fig, ax = plt.subplots(figsize=(6.5, 4))
for key, lab, c in (('sky_cascade', 'sky fibers', '#3b6fb6'), ('tgt_cascade', 'target fibers', '#c0392b'),
                    ('neg_cascade', 'targets, sign-flipped', '#999999')):
    if key in S:
        names = [n for n, _ in S[key]]; vals = [max(v, 0.5) for _, v in S[key]]
        ax.plot(range(len(vals)), vals, '-o', ms=3, color=c, label=lab)
ax.set_yscale('log'); ax.set_xticks(range(len(names))); ax.set_xticklabels(names, rotation=45, ha='right', fontsize=8)
ax.set_ylabel('peaks remaining'); ax.legend(frameon=False); fig.tight_layout()
fig.savefig(os.path.join(RES, f'fig_cascade_{mode}.png'), dpi=140)
print('ok')
