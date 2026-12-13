> Historical working log. Some early statements here (continuum structure, same-fiber, crosstalk) were superseded;
> REPORT.md is authoritative.

# STATUS — seti_laser_1213
2026-12-12 20:20 ET
- FREEZE.md committed e00c972 (19:45) before any flux read. A1 amendment committed pre-outcome.
- PRIOR_ART.md: no refereed DESI/SDSS laser search found; Norton seti-tools (DESI 7705 nearby stars, SDSS sky fibers)
  and trimcrae/Seti overlap and are credited.
- Pipeline: src/pipeline.py (per exposure, 30 cframes + 30 sky + 10 redrock, ~2.1 GB download, deleted after;
  2.2 GB peak RSS, ~2 min CPU). Test exposure 96682 fine.
- Pilot: src/run_batch.py 100000 4 started 20:20 (logs/pilot.log). Blinding: tgt_peaks/neg_peaks not read until
  tuning amendment is committed; tuning uses sky fibers + injections only (src/analyze.py tune).

2026-12-12 21:50 ET
- Pilot done (26 exp, 103,558 tgt / 15,982 sky). A2 committed dec028b BEFORE unblinding (FP budget 25.9 [7.1-66.4]).
- Pilot unblinded: 18,665 target lines pass; 97.5% are K1/K2 galaxy lines; 396 unexplained (frozen labels incomplete).
- A3 (bd0f613) written from the pilot (exploratory there), confirmatory on the scale-up. Pilot after A3: 8 lone
  stellar lines vs 1.1 expected from sky; most K7-explained lines are background galaxies (null rate 2.1%).
- Scale-up running: run_batch.py 1000000 3 (209 exposures queued), logs/scale.log. ~2.5 min/exposure.
- Pilot exposure list: results/pilot_expids.json (confirmatory = all others).

2026-12-13 ET
- Scale-up done: 249 exposures, 1,001,833 target / 159,819 sky spectra. Confirmatory (223 exp): 76 stellar targets vs
  18.3 (9.4-31.9) expected from sky. Split by Gaia G: 15<=G<20 consistent with sky (16 vs 15.6, all exp); G<15 excess
  (EW ~0.3 A at continuum S/N ~118: continuum structure, systematic); G>=20 excess (likely misclassified galaxies).
- Checks: same-fiber (no excess), crosstalk (none), Gaia DR3 (ordinary FGK, no ESP-ELS), bright injections (90% of
  plateau at S/N~12), DR1 repeats (4 PERSISTENT, all faint; 77 single-exposure). SIMBAD down (not done).
- REPORT.md drafted. Blind clean-room referee R1 launched (seti_laser_1213_referee/r1).
