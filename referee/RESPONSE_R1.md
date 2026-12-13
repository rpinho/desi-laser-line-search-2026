# Response to referee round 1 (verdict REVISE; four FATAL, two NON-FATAL)

1. FATAL — categorical null and causal claims.
   - REPORT now opens with the survivor counts and "no compelling evidence of a technosignature".
   - Added the exposure concentration your audit found: 47 of 49 G < 15 candidates sit in three backup exposures,
     against 2 in the other 20,997 bright spectra (1.7 expected); `src/brightness_split.py`,
     `results/bright_by_exposure.csv`.
   - "Percent-level continuum structure" is withdrawn: the median peak is 16% of the continuum.
   - TARGETID 2305843013579964970 is flagged for instrumental study.
   - Host contamination at G ≥ 20 is stated (1,991 QSO + 450 GALAXY in the denominator).
   - The four repeats are described with their forced values and caveats (same fiber, ±2 px maximum, marginal 4323 Å).
   - The [O II] doublet case is named.
   - The same-fiber check was redone from the archived peak tables: 29/81 against 0.25 null (nominal p 0.02). It is
     reported as a weak hint, no longer as "no excess".
2. FATAL — S2 departure; host and camera selection; sky as a reference.
   - S2 read literally is implemented (`S2RULE=literal`) and replayed through the whole chain (`run_s2lit.sh`,
     `results_s2lit/`).
     - Implemented rule: 16/184/298 px masked; 36 sky A–S survivors (scale).
     - Literal rule: 16/13/104 px masked; 42 sky A–S survivors (scale).
     - After A3, literal rule: 84 lines / 82 targets against 19.8 (10.5–33.9).
     - Same four persistent lines; bright concentration unchanged (52 of 55).
   - The S2 departure, self-imposed blinding, the unenforced REF_CAT condition and the denominator definition are
     recorded as post-outcome amendment A4.
   - The sky fibers are called a reference mean with a CI on the mean, and their limits are stated: no source photons;
     A3 steps 1–4 not applicable.
   - The plug-in p-values are replaced by nominal conditional tests with their caveats.
3. FATAL — completeness and per-star 90% claims.
   - Withdrawn. `src/inj_fullchain.py` carries stellar injections through the A3 labels: 31% of S/N ≥ 20 trials pass
     (67% before A3), with recurrence the main loss. This matches your 1,265/4,125.
   - `src/limits.py` now reports a nominal 10σ scale, labelled so. Powers are computed only for SPECTYPE STAR with
     parallax above 1 mas, with the exposure time kept.
   - The bright-star trial is corrected to six exposures (only 139637 of the three dominant ones is included).
   - Figure labels now say "through A1–S3, pooled".
4. FATAL — DESI attribution, sanitising, reproducibility.
   - `ACKNOWLEDGMENTS.md` has the required DESI text verbatim, the DR1 and pipeline citations, the change statement, and
     Gaia/DPAC credit.
   - Absolute paths were removed from the four meta.json files.
   - `run_all.sh` now has stage A, which runs from the archive alone. That includes K7 and persistence, through
     `forced_sub.npz` (58 MB), which reproduces the full-array classifications exactly (473/473 rows identical). Stage B
     needs the full arrays or network access.
   - The Gaia match is scripted, with source_id as a string.
   - Historical pilot snapshots moved to `results/historical/` with provenance notes.
5. NON-FATAL.
   - Chronology wording fixed (section 9 lists what had been read at each commit).
   - Pilot K1/K2 share corrected to 97.9%.
   - Lines and targets are distinguished; G ≥ 20 interval reported as 0.26–0.85; brightness CSV bins now cover
     G to 23.
   - The rate figure is labelled post hoc, with and without the three exposures.
6. NON-FATAL — prior art.
   - Wording restricted to continuous-line searches of stars.
   - Transient/field searches and Borra & Trottier added.
   - trimcrae status updated; priority claim qualified.

Not done: SIMBAD (still 404 on our side); 2D image inspection of the three exposures; new telescope data.
