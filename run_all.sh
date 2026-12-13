#!/bin/bash
# Reproduce the analysis from the archived per-exposure products (results/exp/*).
#
# Stage 0 (not in the archive; regenerates results/exp from public DESI DR1, ~2 GB streamed per exposure):
#   python src/select_sample.py; python src/run_batch.py 1000000 3    (needs logs/; 249 exposures were processed)
# Stage A (archive only): every number in REPORT.md sections 2-3, 5-6 except those marked stage B.
# Stage B (needs the full forced.npz arrays from stage 0, or network access): K7 null, per-star sensitivity,
#   DR1 repeats, Gaia match, bright-star injections, candidate plots, neighbour check, forced_sub.npz.
# Historical pilot-era snapshots are kept in results/historical/ and in the git history; this script does not
# regenerate them.
set -euo pipefail
cd "$(dirname "$0")"
PY=${PY:-.venv/bin/python}
mkdir -p logs

# ---- Stage A ----
$PY -W ignore src/analyze.py tune                       # sky + injections only (tuning view)
EXPSET=pilot $PY -W ignore src/analyze.py unblind       # pilot, frozen chain (exploratory for A3)
EXPSET=scale $PY -W ignore src/analyze.py unblind       # scale-up, frozen chain (confirmatory)
$PY -W ignore src/analyze.py unblind                    # all exposures (pooled survivors for A3 recurrence)
$PY -W ignore src/classify.py results/tgt_survivors_unblind.csv results/sky_survivors_unblind.csv results/final
$PY -W ignore -c "import pandas as pd; t=pd.read_csv('results/final_tgt.csv',low_memory=False); t[t.CLASS=='UNEXPLAINED'].to_csv('results/final_tgt_unexpl.csv',index=False)"
$PY -W ignore src/companions.py classify results/final_tgt_unexpl.csv results/final_tgt_k7.csv   # uses forced_sub.npz if forced.npz absent
$PY -W ignore src/companions.py classify results/final_sky.csv results/final_sky_k7.csv
$PY -W ignore src/persist.py results/final_tgt_k7.csv results/final_tgt_k7p.csv
$PY -W ignore src/summarize.py
$PY -W ignore src/brightness_split.py
$PY -W ignore src/inj_fullchain.py
$PY -W ignore src/ancillary_checks.py                   # same-fiber part; neighbour part only with forced.npz
$PY -W ignore src/fig_brightness.py
$PY src/figures.py unblind
./run_s2lit.sh                                          # S2 read literally from FREEZE.md (results_s2lit/)
RESDIR=results_s2lit $PY -W ignore src/brightness_split.py

# ---- Stage B ----
if ls results/exp/*/forced.npz >/dev/null 2>&1; then
  $PY -W ignore src/companions.py null 5000 results/k7_null_all.json
  $PY -W ignore src/limits.py all results/limits_all.json
  $PY -W ignore src/forced_subset.py
fi
if [ "${NETWORK:-0}" = 1 ]; then
  $PY -W ignore src/repeats.py results/final_candidates_stellar_final.csv results/final_stellar_repeats.csv   # DR1 repeats via healpix redrock EXP_FIBERMAP (downloads cframes)
  $PY -W ignore src/gaia_match.py       # Gaia DR3 TAP
  $PY -W ignore src/bright_inject.py 10 results/bright_inject.parquet   # 10 requested; 6 yielded trials
  $PY -W ignore src/inspect_cands.py results/final_candidates_stellar_final.csv results/inspect_final   # plots + EW
fi
