# Response to referee round 3 (verdict ACCEPT; no FATAL items)

Applied before release:
- "An exposure-specific systematic" is replaced by "an observed concentration of uncertain origin". The like-for-like
  single-visit comparison (47 in 4,226 vs 2 in 2,813) is added to REPORT and README.
- Corrected: flagged vs dilated S2 bins (16/184/298 before dilation, 26/425/469 after); 53/56 lines for the literal
  replay; the sky upper limit 3.46 × 10⁻⁴; the signed-neighbour wording; the §7 recurrence statement, now with its
  conditional denominator; the Gaia "unknown" type; 57.3 MiB; the report status line; the A4 heading; STATUS marked as
  a historical log.
- `src/inj_fullchain.py` docstring states partial recovery.
- `brightness_split.json` now writes the nominal conditional test instead of the plug-in Poisson tail.
  `run_s2lit.sh` includes its brightness step.

Not done (noted as limitations or future work): a 249-ID replay mode and missing-input manifest for stage 0;
deterministic sorted K7 sampling; full-array coverage checks before stage B; a data dictionary; JSON NaN tokens; a K2
sensitivity run; recovered-pixel A4/S2 evaluation for injections; 2D detector inspection; independent spectroscopy.
