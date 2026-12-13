"""Process exposures in frozen sample order until N target spectra are done. python src/run_batch.py N_TARGET NWORKERS"""
import json, os, subprocess, sys, glob
import pandas as pd
from concurrent.futures import ThreadPoolExecutor
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ntarget, nw = int(sys.argv[1]), int(sys.argv[2])
so = pd.read_csv(os.path.join(ROOT, 'data', 'sample_order.csv'))
EST = 4300  # target spectra per exposure (estimate, only to decide how many to queue)
done_t = 0
queue = []
for e in so.EXPID:
    m = os.path.join(ROOT, 'results', 'exp', str(e), 'meta.json')
    if os.path.exists(m):
        done_t += json.load(open(m))['nspec']['tgt']
        continue
    queue.append(int(e))
need = max(0, ntarget - done_t)
queue = queue[:int(need / EST) + 1] if need > 0 else []
print('done target spectra', done_t, 'queue', len(queue), flush=True)
def work(e):
    log = os.path.join(ROOT, 'logs', f'exp_{e}.log')
    with open(log, 'w') as fh:
        r = subprocess.run(['nice', '-n', '10', os.path.join(ROOT, '.venv', 'bin', 'python'), '-W', 'ignore',
                            os.path.join(ROOT, 'src', 'pipeline.py'), str(e)], stdout=fh, stderr=subprocess.STDOUT)
    print('EXP', e, 'rc', r.returncode, flush=True)
with ThreadPoolExecutor(nw) as ex:
    list(ex.map(work, queue))
print('BATCH DONE', flush=True)
