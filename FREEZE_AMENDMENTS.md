# FREEZE amendments (each committed before the outcome it could affect)

## A1 — 2026-12-12, pre-outcome (no target detection read; only the test exposure's fibermap and counts seen)
1. Sky-fiber controls: FREEZE sec. 1 said FIBERSTATUS==0. In DESI main-survey exposures most sky fibers are
   stuck positioners parked on verified blank sky (FIBERSTATUS bit STUCKPOSITIONER=2, often with POORPOSITION=1024);
   in the test exposure only 75 of 603 SKY fibers had FIBERSTATUS==0. Position bits are irrelevant for blank sky,
   so sky controls are OBJTYPE=SKY with FIBERSTATUS having no bits other than {2, 512, 1024}. Targets unchanged
   (FIBERSTATUS==0).
2. S2 (sky-rate mask) applied to sky fibers themselves is built leave-one-exposure-out (the peak's own exposure is
   excluded from the counts), so the false-positive rate is not biased low by self-masking. Targets use the mask
   from all sky fibers.
3. The width fit is computed only for peaks with SNR >= 6 (detection is SNR >= 7; compute saving, no effect on
   any decision).
4. FIBERMAP carries Gaia PARALLAX but no parallax error, so K3's "Gaia parallax/error > 5" becomes: stellar host =
   redrock SPECTYPE == STAR, or Gaia PARALLAX > 1 mas with a Gaia match (REF_CAT G2/G3). Parallax errors for
   physical limits are taken from Gaia DR3 for the final stellar candidates only.

## A2 — 2026-12-12, tuning phase, pre-unblinding (only sky-fiber peaks and injections read; tgt/neg peak files sealed)
Pilot as processed: 26 exposures (main bright/dark/backup, frozen order), 103,558 target and 15,982 sky
single-exposure spectra. (Exposure 139166 was SIGTERM-killed twice in batch by something outside the pipeline; a solo
retry completed and it is included. Nothing was chosen on outcome.)
1. A4 redefined. As frozen ("any other fiber, target or sky"), target fibers carry ~1 astrophysical SNR>=5 peak per
   pixel per exposure, so 85% of injected lines at random wavelengths were vetoed (pilot, first 3 exposures).
   A4 now counts only SKY fibers in the same exposure and camera: veto if >= 2 other sky fibers have an SNR>=5 peak
   within +-2 px. Injection loss from the new A4: 3.7%.
2. Width window W = [0.771, 1.522] (1st-99th percentile of sigma_fit/sigma_LSF for 7,998 injected lines recovered at
   SNR >= 7), per the FREEZE rule.
3. Completeness cannot reach 90% in absolute terms, because S1 removes sky-line wavelengths (plateau for injected
   lines with true SNR >= 20: b 0.96, r 0.72, z 0.50, all 0.68). We report the plateau (= fraction of spectrum
   searchable) and flux limits relative to it: F50rel, F90rel = flux where completeness reaches 50%/90% of the
   plateau. S1 threshold stays 0.5 as frozen (not tuned).
4. S2 thresholds as computed by the frozen rule (>= 5 sky peaks per pixel; 1/4/63 px masked in b/r/z).
5. Pre-registered false-positive budget, recorded BEFORE unblinding: 4 of 15,982 sky spectra pass detection, width,
   A1-A6 and S1-S3 (rate 2.5e-4, 95% CI 6.8e-5 to 6.4e-4), so 25.9 (7.1-66.4) expected target false positives in
   103,558 target spectra. Verdict comparison: N_target passing the same chain AND not matched by K1/K2 versus this
   budget. Target survivors matched by K1/K2 are listed as explained astrophysical lines.
6. Persistence: a deep repeat with 2 <= forced SNR < 3 is neither PERSISTENT nor NOT_PERSISTENT; it is labelled
   AMBIGUOUS, excluded from final candidates and listed.
7. The sign-flipped (dip) control is diagnostic only: stellar absorption lines make dips intrinsically more common.

## A3 — 2026-12-12 21:46, AFTER pilot unblinding, BEFORE any scale-up detection is read
The pilot (26 exposures) has been unblinded under FREEZE+A1+A2; its frozen result is recorded in
results/summary_unblind.json (18,665 target lines pass the instrument+sky chain; 18,204 match K1/K2; 396 unmatched vs
a sky budget of 25.9 [7.1-66.4]: the frozen labels are incomplete). Everything below was designed by looking at the
pilot, so on the pilot it is EXPLORATORY. The scale-up sample (the next tiles in the frozen order, processed by the
unchanged pipeline) is the CONFIRMATORY test of FREEZE+A1+A2+A3. Code: src/classify.py, src/companions.py, src/persist.py.
1. K1 extended with standard nebular/stellar lines missing from the frozen list ([OIII]4364, [NeIII]3968, [NII]5756,
   [ArIII]7753, [ArIV], [SII]4070/4078, [NI]5199, HeI 3820/4389/4714/3965, [FeIII]4659, [ClIII], [NeV], [FeVII]5722,
   OI 8449, [CaII]7293/7326, [NiII]7380, [FeII]7157, HeII 5413, CII], [NeIV], [OII]2471, H13-14, Pa17-20,
   [SIII]6314, FeII 2382/2600, OIII 3134, HeI 3188). For SPECTYPE QSO the broad lines (Lya, NV, SiIV, CIV, HeII,
   CIII], MgII, Hd, Hg, Hb, Ha) use max(3 A, 3000 km/s).
2. LYA_FOREST: QSO host and rest wavelength < 1230 A (transmission gaps between forest absorbers).
3. BAD_SPECTRUM: >= 5 still-unexplained lines in one target-exposure.
4. BACKGROUND_MULTI: 2-4 unexplained lines in one target (any exposures) of which a pair matches a strong-line pair
   at one redshift within 3 A.
5. INSTR_COINC: another target/sky unexplained line in the same exposure+camera within +-1 px.
   RECURRENT: >= 2 other distinct targets/sky positions with an unexplained line within +-2 A in the observed frame
   or in the rest frame (redrock z), pooled over the whole processed set. (Limitation stated in the report: a beacon
   at the same frequency in several unrelated stars would be classed RECURRENT; recurrent groups are listed.)
6. K7 forced-companion test (src/companions.py): for a lone line, hypotheses Ha, [OIII]5008, [OIII]4960, Hb, [OII],
   Lya, MgII each predict companion lines; companion flux is forced on the inverse-variance coadd of all processed
   exposures of the target (sky fibers: own exposure). Supported if one companion has SNR >= 5 or two have SNR >= 3
   -> BACKGROUND_FORCED. Null calibration on the pilot: 21 of 1,000 random wavelengths in random stellar spectra
   were falsely explained (2.1%); this is a completeness loss and is re-measured on the full sample.
7. Persistence as FREEZE sec. 7 (+ A2.6 AMBIGUOUS).
8. Confirmatory verdict (scale-up): final stellar candidates = host SPECTYPE STAR (or Gaia PARALLAX > 1 mas),
   class UNEXPLAINED after 1-6, persistence PERSISTENT or UNTESTED. Compared with the sky budget defined by the
   SAME rules applied to sky survivors (5 and 6 apply to sky; 1-4 cannot), scaled to the number of stellar spectra.
   Pilot (exploratory) values for reference: sky survivors after A3: 1 of 15,982; stellar spectra 17,428; stellar
   UNEXPLAINED (single, before persistence) 8. Galaxy/QSO-host lone lines are listed as POSSIBLE_BACKGROUND_EMITTER.

## A4 — 2026-12-13, POST-OUTCOME (the file's opening statement about pre-outcome amendments covers A1–A2 only): documented deviations and changes after blind referee round 1 (not pre-registered)
Everything here was written after all results, including the confirmatory scale-up, had been seen. None of it changes
the A3 candidate selection; it records where the code departed from the text and what was added.
1. S2 as implemented departs from FREEZE sec. 5: the camera median was taken over a zero-padded 4000-bin array
   (true grids 2751/2326/2881 px), the test was ">=" the threshold, and flagged bins were dilated by +-1 px. The
   literal rule (true pixel range, "> 10x median and >= 5", no dilation) is implemented as S2RULE=literal
   (src/analyze.py) and replayed through the whole chain (run_s2lit.sh, results_s2lit/). Both are reported; the
   implemented rule stays the primary analysis because it produced the published counts, not because it is better.
2. The "A2 committed before any target peak was produced" wording is too strong: src/pipeline.py writes target and
   negative peak tables and their counts at processing time. Blinding was self-imposed (target peak tables were not
   read until A2 was committed), not enforced by the code.
3. Stellar host: SPECTYPE STAR or fibermap PARALLAX > 1 mas, as used throughout. A1's REF_CAT G2/G3 condition was not
   enforced. With no parallax errors in the fibermap, the parallax arm admits 1,991 QSO and 450 GALAXY spectra at
   G >= 20 (and others brighter); this is reported, not changed.
4. Denominators: spectrum counts come from meta.json (rows of the b-camera fibermap per petal); some petals lack one or
   two cameras (missing files listed in meta.json). Camera-level eligibility is not tracked separately.
5. Added analyses (all exploratory): brightness and exposure split (src/brightness_split.py, src/fig_brightness.py);
   injection recovery carried through the A3 labels (src/inj_fullchain.py); same-fiber and neighbour checks
   (src/ancillary_checks.py); Gaia DR3 cross-match (src/gaia_match.py); bright-star injections
   (src/bright_inject.py, six exposures); DR1 repeat search via healpix EXP_FIBERMAP (src/repeats.py).
6. Physical limits are re-labelled: a nominal 10-sigma detector-level line-flux scale per spectrum, not a calibrated
   90% upper limit; illustrative powers only for SPECTYPE STAR with PARALLAX > 1 mas (src/limits.py).
7. Errata (referee R2): A3's pilot figure "18,204 K1/K2" is the K1 count alone; K1 or K2 is 18,269 of 18,665 (97.9%),
   and STATUS's "97.5%" is likewise K1 alone. A3's "17,428 stellar spectra" counts SPECTYPE STAR only (17,760 with the
   parallax arm). A3's 8 pilot stellar lines come from the pilot-era S2 mask; the current pooled analysis gives 4.
   A2's "3.7% replacement loss" for the redefined A4 could not be reproduced from the archived pilot injections on the
   obvious denominators (the referee gets about 1.1%). We do not know which subset produced 3.7%.
8. Injection flags (referee R2): object-dtype veto flags on injection rows were inverted to truthy integers in
   src/analyze.py, so 285 scale injections passed despite an A1, A2 or A5 flag. Fixed by casting to bool; all
   injection-derived numbers were regenerated. No real target, sky or dip survivor was affected.
