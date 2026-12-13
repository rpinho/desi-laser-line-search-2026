# REPORT — Unresolved emission lines in single DESI DR1 exposures: a pre-registered search for continuous-laser lines

Date: 2026-12-13. Status: revised after three rounds of blind AI review (`referee/`; round 3: ACCEPT, no FATAL items). Not peer-reviewed.
Pre-registration: `FREEZE.md` (commit e00c972, before any flux was read). Amendments: `FREEZE_AMENDMENTS.md`. A1 and
A2 came before target detections were read; A3 came after the pilot and before the scale-up; A4 is post-outcome and
records deviations found by the referee. Blinding was self-imposed (section 9).

## Answer first

**We find no compelling evidence of a technosignature.** The pre-registered chain (FREEZE + A1–A3) leaves 81
unexplained unresolved lines on 80 stellar targets, out of 236,840 stellar spectra in 249 exposures. In the 223
confirmatory exposures it leaves 77 lines on 76 targets. Applying the same rules to sky fibers gives a reference mean of
18.3 (95% CI of the mean 9.4–31.9). The sky-fiber reference is a partial control, not a calibrated stellar null
(section 2), so the excess is a measured fact, not a detection.

Where the excess sits (exploratory; the split was chosen after the confirmatory result was seen):

| Group (all 249 exposures) | stellar spectra | candidate targets | sky reference mean | reading |
|---|---:|---:|---:|---|
| G < 15, in three backup exposures (126722, 118779, 139637) | 4,226 | 47 | 0.3 | an observed concentration of uncertain origin; all single visits; compare 2 in the 2,813 single-visit bright spectra elsewhere |
| G < 15, all other exposures | 20,997 | 2 | 1.7 | consistent with the sky reference after persistence (14 before; 12 failed the repeat test; restricted to single-visit spectra, 2 against 0.23) |
| 15 ≤ G < 20 | 191,553 | 16 | 15.6 (8.3–26.6) | consistent with the sky reference |
| G ≥ 20 | 6,099 | 10 | 0.50 (0.26–0.85) | excess; 40% of this denominator is QSO/GALAXY admitted by parallax, but 9 of the 10 lines are on the 3,658 STAR spectra (0.30 expected); background or misclassified galaxies are plausible, not shown |
| no Gaia G | 13,965 | 5 (6 lines) | 1.1 (0.6–1.9) | large equivalent widths and low continuum S/N, like the faint group |

- The three backup exposures that hold 47 of the 49 bright candidates are among the five with the highest
  spectroscopic effective times of the 26 backup exposures processed (89, 62 and 69 s against a median of 26 s). The
  other two bright candidates are in the remaining two of those five, so no bright candidate comes from the other 21
  backup exposures. The three also have brighter-than-median sky (r 18.4–19.0 mag against a median of 19.4). All 49
  bright lines are in the r (19) or z (30) camera. All 4,226 bright spectra in the three exposures are single visits,
  so persistence could not test them.
- Some of these lines are large, isolated excursions, not percent-level structure. The median peak height is about
  16% of the continuum, and the line at 8812.8 Å in TARGETID 2305843013579964970 (S/N 42) peaks at about 45%. That
  object is flagged for instrumental investigation. We have not found the mechanism.
- Four lines repeat in a second DR1 exposure (PERSISTENT). All are on faint targets (G 17.6–21 or no Gaia G) and have
  low S/N. They are unexplained narrow-line candidates that need follow-up spectra. Nothing here supports calling any of
  them a laser.

**Did we find something new?** Yes, but not a signal. We report a per-exposure search of a random sample of all DESI
main-survey target types, with a sky-fiber reference and detector-level injections, and we found an
exposure-specific population of narrow positive excursions in high-S/N backup-program spectra that a narrow-line
search must handle. In our search (see `PRIOR_ART.md`) we did not find an earlier example of this combination. Every
ingredient (matched filtering, persistence, sky controls, injections) has prior use.

## 1. Data and method (summary; full text in FREEZE.md)

- **Data and search unit.** DESI DR1 (iron), main survey, tiles in a frozen random order (seed 1213). The unit is one
  exposure, one camera (b/r/z) and one fiber, read from the `cframe` files.
- **Sample.** 249 exposures (184–1,808 s, median 961 s). The b-camera counts in `meta.json` give 1,001,833 target and 159,819 sky-fiber spectra. The 236,840 "stellar-selected"
  spectra are counted from the fibermap saved per petal (the last camera read), whose totals are 1,000,197 targets and
  159,395 sky; 25 exposures miss some camera files (A4.4). Counts below are by line, by spectrum or by TARGETID as
  stated. A stellar host is SPECTYPE STAR or
  a fibermap parallax above 1 mas; parallax errors are not available (A4.3). Pilot: 26 exposures (exploratory for A3).
  Confirmatory: the other 223.
- **Detection.** A matched filter whose kernel is each fiber's resolution-matrix column; we checked the desispec
  diagonal convention. It runs on the residual from a 51-px running median, with MAD-inflated noise (inflation only).
  The threshold is S/N ≥ 7.
- **Width.** The fitted Gaussian width over the LSF width must lie in [0.771, 1.522], the 1st–99th percentiles of
  7,998 pilot injections (A2). Model lines pass by construction. So can partly resolved lines and extracted particle
  hits. Single-pixel hits mostly fail. Cosmic-ray rejection efficiency was not measured separately.
- **Instrumental vetoes.** A1 pipeline mask; A2 CHI2PIX (relative to the fiber median, so large absolute values can
  pass); A4 ≥ 2 sky-fiber peaks within ±2 px in the same exposure; A5 adjacent fibers (row adjacency); A6
  overlapping-camera disagreement.
- **Sky vetoes.** S1 sky-model contrast; S2 sky-fiber peak-rate mask; S3 airglow and light-pollution list.
  - The S2 code departs from the FREEZE text: zero-padded median, "≥" instead of ">", ±1 px dilation (A4.1).
  - The literal rule flags 16/13/104 px in b/r/z; the implemented rule flags 16/184/298 before the ±1 px dilation
    (26/425/469 after).
  - Replayed through the whole chain, the literal rule gives 84 confirmatory stellar lines on 82 targets, against 19.8
    (10.5–33.9) expected. The same four lines persist, and the bright concentration is unchanged (52 of 55 bright
    candidate IDs, 53 of 56 lines, in the same three exposures). See `results_s2lit/`.
- **A3 labels.**
  - K1 (lines at the redrock redshift; broad QSO lines at 3,000 km/s) and K2 (z = 0).
  - Lyα forest; ≥ 5 lines in one spectrum; strong-line pairs at one redshift within 3 Å.
  - Same-camera coincidence within ±1 px; recurrence (≥ 2 other targets within ±2 Å, observed or rest frame).
  - The K7 forced-companion test, which falsely explains 3.3% of random wavelengths (`results/k7_null_all.json`).
  - The pair code treats [O II] as one wavelength, so a resolved [O II] doublet can survive as two "lines". One
    missing-G target (39627832204204173: 8124.8 and 8130.4 Å, consistent with [O II] at z ≈ 1.18) is such a case.
- **Persistence.** Forced flux at the same wavelength in every other exposure of the target. Other DR1 exposures were
  found through the healpix redrock EXP_FIBERMAP (main dark/bright/backup; `src/repeats.py`).

## 2. Sky-fiber reference

- **What the reference is.** Sky fibers in the same exposures go through the same instrumental and sky vetoes. Of the
  A3 rules, only coincidence, recurrence and K7 apply to them: they have no redshift, their "rest frame" is the observed
  frame, and K7 uses one exposure. The reference therefore measures the instrumental and sky part of the false-positive
  rate. It cannot measure stellar continuum structure or extraction errors that need source photons. Eleven of the 13
  sky survivors are on stuck positioners on blank sky (FIBERSTATUS bit 2), as A1 allows.
- **Frozen chain (A–S), confirmatory exposures.** 36 lines in 34 distinct sky spectra pass, out of 143,837: 2.50 × 10⁻⁴ (1.75–3.46 × 10⁻⁴).
- **After A3.** 12 of 143,837 sky spectra remain (19 are recurrent and 5 forced-explained): 8.34 × 10⁻⁵
  (4.31–14.57 × 10⁻⁵). Scaled to 219,080 stellar spectra, that gives a reference mean of 18.3 (9.4–31.9). The interval
  is an exact Poisson interval on the mean, not a prediction interval.
- **Pooled, all 249 exposures.** 13 of 159,819 sky spectra, giving a reference mean of 19.3 (10.3–32.9) for 236,840
  stellar spectra.
- **Nominal comparisons.** Under a simple equal-rate test conditional on the total (89 lines), 77 stellar against 12
  sky lines has a tail probability of 6 × 10⁻⁸. For 15 ≤ G < 20 alone, 13 against 12 gives 0.70. For bright stars
  outside the three exposures, 2 against 13 gives 0.53. These tests ignore clustering by exposure and target, and the
  last two are post hoc.
- **Pilot.** The pre-registered A2 budget was 25.9 (7.1–66.4) for all 103,558 targets on the frozen chain. Galaxy lines
  the frozen labels missed overran it: 18,665 lines pass, 97.9% with a K1 or K2 label. That failure is why A3 exists;
  A3 was then applied unchanged to the confirmatory set.
- **Dip control.** The sign-flip control is diagnostic only. 521,383 target dips pass the frozen chain, because real
  absorption lines are common.

## 3. Sensitivity (injection–recovery)

- **Design.**
  - 20% of target spectra got one synthetic unresolved line, with flux log-uniform from 10⁻¹⁸ to 10⁻¹⁵ erg/s/cm² at a
    uniform wavelength from 3,600 to 9,824 Å.
  - Lines were added to the extracted flux. Masks, χ² and input variances stayed fixed, so the added line's own shot
    noise is not included.
  - A4 and S2 are evaluated at the injected pixel.
- **Through A1–S3 (detector level, confirmatory set).** This is the only stage measured end to end.
  - High-S/N plateau: b 0.956, r 0.637, z 0.498 (pooled 0.651). This plateau depends on the trial mix and is not a
    geometric fraction of searchable wavelength.
  - Relative to the plateau, recovery passes 50% in the flux bin starting at 7.5 × 10⁻¹⁷ and 90% in the bin starting
    at 3.2 × 10⁻¹⁶ erg/s/cm² (cameras pooled; bin lower edges). The z camera alone never reaches a sustained 90%.
  - In true matched-filter S/N, recovery is 0.31 at 7.5–8 and 0.60 at 9.5–10.
  - `results/fig_completeness_unblind.png` is pooled over all 249 exposures and stops at S3.
  - An earlier version passed 285 scale injections despite an A1, A2 or A5 flag (a type error the referee found;
    A4.8). The numbers here are after the fix.
- **Partial extension through some A3 labels (`src/inj_fullchain.py`).**
  - What was simulated: each stellar injection recovered through A1–S3 was given the K1/K2, same-camera coincidence and
    recurrence labels, one line at a time, against the real pooled survivor pool.
  - What was not simulated: BAD_SPECTRUM, BACKGROUND_MULTI and host reclassification. K7 enters only as a multiplicative
    3.3% loss taken from random wavelengths, not conditioned on survival. Persistence is not simulated; a constant line
    still has noisy repeats and can fail.
  - The trials are SPECTYPE STAR hosts drawn from the main injection run, which rarely reaches high S/N in G < 15 stars.
  - Of 4,125 STAR camera trials with true S/N ≥ 20, 1,260 (30.5%) pass these labels, against 67% through A1–S3.
    Flags overlap: recurrence alone would flag 1,175, K1/K2 352 and coincidence 11; after K1/K2, recurrence removes
    1,140.
  - Across S/N 10–30, about 0.34–0.35 of trials pass the tested labels, or 0.33–0.34 after the assumed K7 loss.
- **What this means.** The recurrence veto, fed by the dense population of real survivor lines, makes much of the
  spectrum unsearchable for a new isolated line. **We do not claim a completeness for the whole chain.** Roughly a third
  of strong stellar lines survive the stages tested; the rest of the chain can only lower that.
- **Bright stars (`src/bright_inject.py`).**
  - Six exposures, 38,496 trials into G < 15 stars.
  - Lines at fixed S/N went through A1–S3 without A6 or A3.
  - Recovery: 0.28 / 0.47 / 0.63 / 0.67 / 0.70 / 0.73 at S/N 7 / 8 / 10 / 12 / 15 / 20. 90% of the 0.73 plateau is
    first reached at S/N 12.
  - Only one of the three dominant exposures (139637) is among the six. This shows that the detector recovers added
    lines in bright stars. It says nothing about where the false positives come from.

## 4. Nominal sensitivity and illustrative powers

- **Line-flux scale.** We report a nominal 10σ line-flux scale per spectrum: 10 × the median matched-filter error
  σ_F, taken from the deepest exposure of each star and camera over 172,550 stellar targets (`results/limits_all.json`).
  This is not a calibrated 90% upper limit. It ignores vetoed pixels, the variation of σ_F within a spectrum, and the
  A3 losses in section 3.
- **Median scale.** 3.5 × 10⁻¹⁶ (b), 1.7 × 10⁻¹⁶ (r), 1.4 × 10⁻¹⁶ (z) erg/s/cm².
- **Illustrative powers.**
  - Computed only for SPECTYPE STAR with parallax above 1 mas: about 32,500 stars per camera, nominal median distance
    586 pc.
  - Tellis & Marcy convention: a diffraction-limited 10 m transmitter at 480/670/880 nm, with the beam on the Sun
    during the exposure (median exposure time of the deepest exposures 602 s).
  - The median over stars is 2.0 / 2.4 / 3.6 MW (b/r/z).
  - For the 507 / 508 / 508 stars nominally within 100 pc, it is 21 / 37 / 120 kW.
  - 725–1,449 stars, depending on camera, fall below 100 kW.
  - Isotropic-equivalent medians are 1.3–2.4 × 10²¹ W.
  - These are medians of per-star values, without distance errors or attenuation, and apply only where the spectrum was
    searchable.

## 5. Follow-up checks on the stellar candidates

1. **Exposure concentration** (`src/brightness_split.py`, `results/bright_by_exposure.csv`). See "Answer first". The 12
   lines dropped as NOT_PERSISTENT are all bright. Candidates for exposure-quality, amplifier and extraction checks:
   - the three exposures;
   - bright controls on the same petal and amplifier;
   - PSF and extraction residuals;
   - cosmic-ray masks;
   - saturation and nonlinearity;
   - charge transfer;
   - scattered light.
   None has been done yet.
2. **Line strength** (`brightness_split.json`, line_strength_by_group).
   - G < 15: median EW 0.28 Å at continuum S/N 118 per pixel; median peak/continuum 0.16; width ratio 0.90.
   - 15 ≤ G < 20: EW 0.61 Å.
   - G ≥ 20: EW 2.9 Å, peak/continuum 1.3.
   At fixed detection significance, low-S/N spectra require large equivalent widths, so these medians partly reflect
   selection.
3. **Natural emission-line stars** (`src/gaia_match.py`, `results/gaia_summary.json`). 75 of 80 candidate targets have a Gaia DR3 source
   within 1″. The 49 bright ones are ordinary stars by Gaia's ESP-HS type (19 F, 16 G, 11 K, 1 B, 1 M, 1 "unknown");
   median Teff 5,733 K (38 with GSP-Phot) and BP−RP 0.86. One is flagged VARIABLE (a second variable is a faint target),
   4 of 48 have RUWE > 1.4, and none has an ESP-ELS emission-line class. This does not support a population of
   catalogued emission-line stars, but it does not exclude activity.
   An empty Gaia emission-line (ESP-ELS) field means no classification was published, not "no emission". SIMBAD TAP
   returned HTTP 404 during the run; no SIMBAD cross-match was done.
4. **Same physical fiber in other exposures** (`src/ancillary_checks.py`, from the archived peak tables).
   - 29 of 81 lines (0.36) have an S/N ≥ 5 peak within ±2 Å in the same fiber and camera in another exposure.
   - Null rates: 0.25 for random wavelengths in the same fiber, 0.26 for offsets of 10–60 Å.
   - Excluding hits that come only from other exposures of the same target leaves 26 of 81.
   - Nominal binomial tail 0.02 against the random null (0.03 against the local one), not corrected for the several
     checks run. It is a weak hint of a fiber-dependent component, and we do not dismiss it.
5. **Neighbour fibers** (forced flux at the candidate pixel in FIDX ± 1, from the full forced arrays). Median
   neighbour/candidate ratio 0.014, maximum +1.65, minimum −2.05 (the statistic keeps the sign of the largest absolute
   neighbour); for 2 of 81 lines the selected signed neighbour ratio exceeds 1, and none
   exceeds 10.
   This addresses only one form of crosstalk into adjacent extraction rows and does not exclude crosstalk in general.
6. **Faint group.** The ten G ≥ 20 survivors are 9 STAR and 1 QSO (a peak inside complex structure at 4514.4 Å). Gaia
   parallax significance is available for nine of them, none above 2.45σ. None has a supported K7 companion. "Background or misclassified galaxy" is the leading explanation
   and is not demonstrated object by object.

## 6. The four persistent candidates

| TARGETID | camera, λ (Å, vacuum) | Gaia G | repeat evidence | notes |
|---|---|---|---|---|
| 39627803049591059 | z, 8012.0 | 21.0 | discovery S/N 8.0; repeat forced S/N 5.7 (6.2 expected) | EW 3.2 Å; background origin open |
| 39627794556128565 | z, 8378.4 | 20.7 | S/N 8.9; repeat 6.7 (9.9 expected) | clear peak between OH lines; parallax 2.44 mas but weak; good follow-up target |
| 39627907630369844 | b, 4323.2 | 17.6 | S/N 7.0; repeat 3.4 (6.5 expected), maximum over ±2 px; the referee measured 2.8 at the exact centre | Gaia type G star near the G band and Hγ; width ratio 1.43; the forced S/N rises to 4.6 at −5 px, outside the window, amid broad structure: a marginal rule pass and poor evidence for a repeated narrow peak |
| 39628465707682391 | z, 7847.2 | — | S/N 8.7; repeats 3.9 and 6.8 (5.4 and 8.5 expected) | EW 4.2 Å; three visits; strong follow-up priority |

- "Expected" is the forced S/N predicted from the discovery flux and the repeat's own noise; PERSISTENT means
  forced S/N ≥ 3 in every deep repeat (FREEZE §7). The referee found each target was observed through the same physical
  fiber in every exposure, so the repeats are not independent of
  the instrument. The repeat maximum is taken over ±2 px (a small trials effect).
- K7 supports none of the four. At R ≈ 4,000 an [O II] doublet would usually be resolved, so a single line is not
  generally a blended doublet.
- Plots: `results/inspect_final/cand_<TARGETID>_<λ>.png`. Repeat values: `results/final_stellar_repeats.csv`.

## 7. Limitations

- **Coverage.** 249 of 6,570 eligible exposures. For 77 of 81 candidate lines only one DR1 visit was found (`src/repeats.py` searches main dark/bright/backup by TARGETID and skips failed downloads silently).
- **Pilot and confirmatory sets.** A3 was written after the pilot. The pilot and confirmatory sets share the pooled S2
  mask, the recurrence pool and 46 stellar TARGETIDs, so they are separate by exposure but not fully independent.
  Combined numbers are exploratory.
- **Post-hoc splits.** The brightness and exposure splits are post hoc.
- **Recurrence veto.** RECURRENT removes a beacon that shares one frequency across stars. Through the dense survivor
  pool it flags 1,175 of the 2,752 strong stellar injections that pass A1–S3 (1,140 after the K1/K2 cut).
- **Sky reference.** The sky fibers do not model stellar continua or extraction errors that depend on source flux.
- **Blinding.** Self-imposed only. The pipeline produced target peak tables, and their counts, before A2.
- **Not done.** SIMBAD (service down); 2D image inspection; SDSS phase (optional under FREEZE §11).
- **Resolution.** R ≈ 2,000–5,000. In continuum units DESI is far less sensitive than Keck/APF for bright stars, so
  comparisons should be made in line flux.

## 8. Prior art and credit

Refereed targeted searches for continuous laser lines in high-resolution spectra report no detections: Reines & Marcy
2002; Tellis & Marcy 2015 and 2017; Lipman et al. 2019; Zuckerman et al. 2023; Marcy's HARPS work. Field and transient
searches (a Galactic-centre field search for continuous and pulsed light, arXiv:2208.13561; a Galactic-plane search for
transient monochromatic light) use different targets and observing modes, so we do not compare limits directly. C. C. Norton's `seti-tools` searched 7,705 DESI DR1 stars within 100 pc (coadds with individual-exposure
checks; 4,749 single-exposure stars outside its repeat test) and 381,943 SDSS sky fibers, with recurrence, injections
and a peak/dip control. `trimcrae/Seti` runs a related SDSS/DESI channel; its public status reports all measured cases
closed. Wang et al. 2024 stacked DESI sky fibers for dark-matter decay lines. We could not substantiate the brief's
"Marcy 2021 (SDSS/LAMOST)" and "Zhang et al. (LAMOST)" laser searches. Full list and search scope: `PRIOR_ART.md`.

## 9. Blinding record

| Step | Commit (2026-12-12, UTC−05) | What had been read |
|---|---|---|
| FREEZE.md | e00c972, 19:45 | metadata only |
| first pipeline commit | 19:51 | — |
| A1 | c40df5c, 19:59 | fiber status counts of one test exposure |
| A2 | dec028b, 21:40 | pilot sky-fiber peaks and injections (the pipeline had also written target peak tables, unread) |
| target peaks read (pilot) | 8ae6155, 21:42 | pilot target peaks |
| A3 | bd0f613, 21:46 | pilot target peaks (pilot becomes exploratory) |
| scale-up results | 2026-12-13 03:31 | — |
| A4 (post-outcome) | 2026-12-13 | everything |

Git shows the order of commits, not when files were opened.

## 10. Reproduce

- `run_all.sh`.
  - **Stage A** rebuilds sections 2 and 3, the exposure and brightness split, the same-fiber check and the persistence
    and K7 classifications from the archived per-exposure products, using `forced_sub.npz` (a 57.3 MiB subset of the
    forced arrays). It reads, but does not regenerate, the archived K7 null and the equivalent-width measurements, and it
    keeps (does not overwrite) the neighbour results when the full arrays are absent.
  - **Stage B** needs the full forced arrays (regenerated by `src/run_batch.py` from DESI DR1) or network access. It
    covers the K7 null, per-star sensitivity, the neighbour check, DR1 repeats, Gaia, bright-star injections and plots.
  - The nominal conditional tests are written by `src/summarize.py` (final_summary.json) and computed in section 2 from
    those counts.
- `run_s2lit.sh` replays the literal S2 rule.
- `results/historical/` holds pilot-era snapshots.

AI involvement: AI agents (Claude) wrote and ran the code and the analysis at Ricardo Pinho's direction. A separate AI
model, run in a clean room with no access to the working session, refereed the bundle and partly reproduced it. No
human astronomer has reviewed this result.

DESI data are used under CC BY 4.0; acknowledgments and citations are in `ACKNOWLEDGMENTS.md`.
