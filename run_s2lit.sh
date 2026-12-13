#!/bin/bash
# Sensitivity replay with S2 read literally from FREEZE.md sec. 5 (referee R1). Outputs in results_s2lit/.
set -euo pipefail
cd "$(dirname "$0")"
PY=${PY:-.venv/bin/python}; R=results_s2lit
export S2RULE=literal RESDIR=$R
EXPSET=pilot $PY -W ignore src/analyze.py unblind
EXPSET=scale $PY -W ignore src/analyze.py unblind
$PY -W ignore src/analyze.py unblind
$PY -W ignore src/classify.py $R/tgt_survivors_unblind.csv $R/sky_survivors_unblind.csv $R/final
$PY -W ignore -c "import pandas as pd; t=pd.read_csv('$R/final_tgt.csv',low_memory=False); t[t.CLASS=='UNEXPLAINED'].to_csv('$R/final_tgt_unexpl.csv',index=False)"
$PY -W ignore src/companions.py classify $R/final_tgt_unexpl.csv $R/final_tgt_k7.csv
$PY -W ignore src/companions.py classify $R/final_sky.csv $R/final_sky_k7.csv
$PY -W ignore src/persist.py $R/final_tgt_k7.csv $R/final_tgt_k7p.csv
$PY -W ignore src/summarize.py
RESDIR=$R $PY -W ignore src/brightness_split.py
