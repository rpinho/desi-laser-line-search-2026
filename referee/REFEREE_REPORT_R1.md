# Independent referee report on the single-exposure DESI DR1 line search

Reviewed at 1cf2776. Major revision required before public release.

## Executive assessment

**No convincing evidence of a laser is presented.** The survey, the basic line detector, the large excess relative to the chosen sky reference, and four repeat flags are real results. The final stellar sample contains **81 lines on 80 targets**, including 77 lines without a deep repeat. Four meet the authors' persistence rule. Saying that nothing survived the checks contradicts the selection. None of the four warrants a technological interpretation.

The confirmatory split gives **77 lines on 76 targets versus 18.28 expected** by simple sky scaling. The post-hoc 15 ≤ G < 20 bin gives 13 versus 14.72, a reasonable descriptive agreement. Sky fibers do not establish a calibrated stellar false-positive distribution. The proposed causes of the excess are unproven. **47 of 49 bright cases are in just three backup exposures.** Some are large, isolated excursions with poor extraction fits. At G ≥ 20, 40% of the denominator is already classified as QSO or GALAXY. No retained faint line has a supported K7 companion.

**The quoted final completeness and 90% per-star exclusions are unsupported.** The injections stop before astrophysical rejection and persistence. In my partial replay, just 1,265 of 2,768 high-S/N stellar recoveries survived even the line-list and recurrence checks. The flux-to-power arithmetic checks out. The survey can support a valuable candidate catalogue and detector sensitivity study after the inference, calibration, provenance and attribution are repaired.

## Scope and independence

I read the protocol, amendments, status, report, prior-art material, driver and source, inspected the dated history, parsed the result JSONs and CSVs, and examined all three summary figures and ten final candidate plots. I regenerated the sample order and the instrumental and sky selections from the supplied products, including matching the surviving peak keys. I used the supplied downstream classifications and forced-test summaries where the required arrays were absent. I independently read 12 public iron cframes covering nine bright or intermediate cases and all nine observations of the four repeats. The scripts and working data are in `_referee_audit/` (`count.py`, `more.py`, `s2.py`, `check.py`, `power.py`). The sandbox refused the requested priority change even though Python ran under the specified nice command. An escalation request failed. I ran one Python audit at a time. I did not reproduce the full 35 GB forced-data stage, independently survey all DR1 repeats, or authenticate private actions or authorship.

## (a) Registration and sample

The repository supports a prospective design with a documented exploratory pilot. Author and committer times agree. On December 12, 2026, UTC−05, e00c972 at 19:45:44 contains the freeze before the first committed pipeline at 19:51:53. A1 at 19:59:27 (c40df5c) precedes the reported 20:20 pilot launch. A2 at 21:40:39 (dec028b) contains tuning results and the budget before the 21:42:18 target release (8ae6155). A3 at 21:46:05 (bd0f613) expressly acknowledges seeing the pilot. The 21:46:14 follow-up pins the width. The scale results were committed December 13 at 03:31:24, the split JSON at 03:54:22 and draft at 03:55:43. The rate plot already accompanies the scale commit. Section 7 correctly calls the split post hoc.

Git cannot prove when flux or peak files were first opened. A1's status-count rationale is plausible. A2's committed tune path reads sky, injections and metadata. The pilot injection width and sky budget reproduce. But `pipeline.py` already produces target and negative peaks, counts them in meta and embeds all-fiber coincidences in injection and sky records. This permits the original A4 loss estimate without opening target peak tables, while exposing aggregate target information. It also departs from FREEZE §8's literal “before ... produced” rule. Describe this as self-reported blinding to individual detections. No evidence here establishes deliberate peeking. Correct the blanket pre-outcome statement and preserve historic snapshots.

The 6,570 eligible exposures, first 26 and first 249 match the seeded tile order exactly, ending at tile boundaries. A3 classification code is stable, but the pilot and later sets share the pooled mask, recurrence pool and some targets (46 stellar IDs in common). This was substantially specified in advance. The test is prospective by exposure with shared processing. The combined headline is exploratory. A1's REF_CAT G2/G3 requirement is neither saved nor enforced. The parallax-significance limit sample also changed without an equivalent calibration.

## (b) Detector and departures from the protocol

The [desispec Resolution implementation](https://github.com/desihub/desispec/blob/main/py/desispec/resolution.py) uses descending DIA offsets. For 11 diagonals, element k,j maps to row j−5+k, column j. The shifts, weighted numerator, normalization, 0.8 Å integration and error agree with my SciPy sparse-matrix calculation. Clipping negative entries and renormalizing approximates a delta response. It is not an exact independent model of a physical off-grid line.

The interpolated 51-pixel median, good-center and 9/11 conditions, edge cut, one-sided MAD inflation and five-pixel peak test are intelligible. The global MAD cannot whiten local structured residuals. A median across absorption features can create positive gaps. The positive Gaussian plus constant over 13 pixels has a bounded centroid and width grid, with no fit-quality cut. The empirical 1st–99th percentiles are 0.770743 and 1.521958 for 7,998 finite fits at recovered S/N ≥ 7. Thus most detected model lines pass width by construction. A partly resolved line, extracted particle hit, bad column or sky residual can also pass. An isolated one-pixel hit generally fails. No independent cosmic-ray rejection efficiency is measured. The [DESI pipeline paper](https://arxiv.org/abs/2209.14482) discusses residual particle hits and CCD effects. Inspect two-dimensional data before assigning causes.

**S2 changes the sample.** In `analyze.py`, the median includes zero padding to 4,000 bins. The actual grids contain 2,751/2,326/2,881 bins. Medians are 0/0/1 padded versus 0/2/2 on the trimmed grids. Code uses ≥ and dilates by ±1 pixel. FREEZE specifies exceeding ten times the median with at least five peaks, in one-pixel bins. I obtain 16/184/298 flagged bins before dilation versus 16/13/104 under the literal count rule. Changing just these choices with leave-one-out sky gives **46 sky and 158,502 target survivors** versus 40 and 151,450, including 42 versus 36 sky on scale. These are pre-A3 counts. Recompute downstream or explicitly amend and compare both. A4 counts peaks rather than distinct other fibers. A5 assumes row adjacency. Validate those approximations. The implemented line list also includes additions beyond the written short list. Publish the operative list and tolerances.

## (c) Independent budget

I used the authors' metadata denominator and fibermap host selection, reconstructed A–S, checked sky recurrence against the pooled target and sky universe, excluded supported K7 cases and applied the recorded stellar persistence flags. For k sky events in N spectra I used k/N and exact central 95% Poisson limits from Gamma(k) at 0.025 and Gamma(k+1) at 0.975 divided by N. Multiplication by stellar spectrum counts gives intervals for the **reference mean**, not prediction intervals.

| Set and G | Spectra | Lines / IDs | Expected (95%) |
|---|---:|---:|---:|
| Scale total | 219,080 | 77 / 76 | 18.28 (9.44–31.93) |
| <15 | 25,223 | 49 / 49 | 2.10 (1.09–3.68) |
| 15 to <20 | 176,420 | 13 / 13 | 14.72 (7.61–25.71) |
| ≥20 | 5,469 | 9 / 9 | 0.46 (0.24–0.80) |
| Missing | 11,968 | 6 / 5 | 1.00 (0.52–1.74) |
| All | 236,840 | 81 / 80 | 19.27 (10.26–32.94) |
| <15 | 25,223 | 49 / 49 | 2.05 (1.09–3.51) |
| 15 to <20 | 191,553 | 16 / 16 | 15.58 (8.30–26.64) |
| ≥20 | 6,099 | 10 / 10 | 0.50 (0.26–0.85) |
| Missing | 13,965 | 6 / 5 | 1.14 (0.60–1.94) |

Scale A–S gives 36/143,837 or 2.503 (1.753–3.465) × 10⁻⁴. A3 removes 19 recurrent and five forced cases, leaving 12/143,837 or 8.343 (4.311–14.573) × 10⁻⁵. Pooled gives 13/159,819 or 8.134 (4.331–13.910) × 10⁻⁵. Pilot A2's 4/15,982 gives 25.92 (7.06–66.36) for 103,558 targets. The 521,383 scale dips are real and a poor symmetric control for stellar absorption.

A simple independent equal-rate conditional binomial tail for 77 of 89 scale events is 6.1 × 10⁻⁸, and for 13 of 25 intermediate events 0.697. These illustrate the nominal excess and compatibility only. The saved plug-in Poisson tests mix IDs and spectra, ignore reference uncertainty and round tails to zero by subtraction. Cluster by tile/exposure and target, account for search coverage, repeat opportunity, program and selection, and report exploratory comparisons as such. The intermediate bin contains five backup cases at G 15–16 and four total at 19–20. Its agreement does not establish uniformity or absence of signals.

Sky measures a useful subset of instrumental contamination. [Position bits](https://desidatamodel.readthedocs.io/en/23.1/bitmasks.html) alone need not invalidate verified blank sky. In the saved maps 11 of 13 survivors have stuck bits and two have zero status, against 126,532 stuck and 32,416 zero-status rows. Check actual positions, contamination and the effect of using sky fibers to fit their own sky model. Blank sky lacks source photons, stellar structure and comparable extraction errors. A3 steps 1–4 are skipped, rest is set to observed wavelength, K7 uses one exposure and sky has no comparable persistence requirement. Even a 6567.2 Å sky survivor would encounter local Hα masking on a target. Same-exposure coincidence is meaningful. Rest-frame recurrence on sky is arbitrary. Remove “identical chain” and use matched stellar residuals and repeated sky or offset tests as complementary controls.

Denominators are inconsistent. Metadata counts b rows, while `fibermaps[p]` is overwritten by the last camera read. I find 1,000,197 eligible targets and 159,395 sky rows there versus 1,001,833 and 159,819 from metadata. Scale sky maps give 143,153. Twenty-five exposures list missing inputs, some with only part of a petal's cameras available. Report camera-specific live counts and a defined union of eligible fiber-exposures. Audit repeat and limit eligibility per camera. The numerical discrepancy is small compared with the null-model uncertainty.

## (d) Brightness and physical interpretation

The medians reproduce. Bright EW is 0.276 Å at local continuum S/N 118.06 per pixel, faint EW 2.859 at 4.45, missing-G line median 3.70 at 5.31. These are matched residual areas divided by a running continuum. Selection at fixed line significance alone drives larger minimum EW at low continuum S/N. The plotted errors and continuum S/N omit the detection MAD adjustment. The Gaussian peak proxy EW/(√(2π) × 0.8 × fitted sigma in pixels) has bright median **16.4%**. “Percent-level” badly understates some peaks.

All bright spectra are backup. EXPIDs 126722, 118779 and 139637 contribute 21, 14 and 12 cases among 4,226 bright spectra, versus two in the remaining 20,997. Those 4,226 have single coverage in the sample. Only 7,039 bright IDs have single coverage overall. All 12 rejected nonpersistent lines are bright. Even among single visits the concentration is striking. Check exposure quality, brightness distribution, seeing, throughput, sky and detector location before inferring a brightness mechanism.

| EXPID / fiber | Å | S/N | Peak above median | max CHI2PIX ±2 / fiber median |
|---|---:|---:|---:|---:|
| 126722 / 2759 | 8812.8 | 42.40 | 45% | 51.6 / 22.0 |
| 118779 / 872 | 6388.8 | 15.04 | 23% | 38.4 / 12.9 |
| 139637 / 979 | 8896.8 | 13.57 | 22% | 38.9 / 19.8 |

These unmasked spikes reproduce in the cframes. The relative χ² clause lets them through despite large absolute values. At 8812.8 Å an adjacent depression precedes a sharp excursion on a relatively flat continuum. **Retain TARGETID 2305843013579964970 for specific instrumental investigation and a repeat spectrum.** Compare bright controls on the same amplifier and petal, PSF/extraction residuals, cosmic-ray masks, saturation/nonlinearity, charge transfer, scattered light and adjacent traces in counts. Model stellar absorption gaps and emission reversals with velocity-shifted templates, and test telluric residuals between bands and sky/flux-calibration residuals against source flux and observatory wavelength. No one cause is established. The 6597.6 Å panel even has a much brighter continuum neighbor. The forced-line ratio (median 0.136, maximum 3.35) addresses only one form of crosstalk.

Gaia bright types are 19 F, 16 G, 11 K, one each B, M and unknown. Median Teff 5,733 K uses 38 measurements, BP−RP 0.860 uses 49. Four of 48 measured RUWE exceed 1.4. Only **one** bright object is flagged VARIABLE. The other variable is a faint QSO. Empty ESP-ELS fields give no positive classification and do not exclude activity. Verify positional matches and missing data, and soften the natural-emission exclusion.

Of 6,099 faint “stellar” spectra only 3,658 are STAR, with 1,991 QSO and 450 GALAXY admitted by parallax. The ten survivors are nine STAR and one QSO (39627929084231814, 4514.4 Å in a complex trough). Nine have parallax S/N, at most 2.45. Sixteen faint pre-K7 lines have supported hypotheses, **zero of the ten retained do**. A background superposition and a wrong host classification are distinct. Refit spectra, inspect images, require reliable astrometry for a clean stellar subset and compare against brightness-matched controls. A particularly good galaxy hypothesis is the **missing-G** object 39627832204204173. Its two clear peaks at 8124.8 and 8130.4 Å are consistent within sampling with [O II] at z ≈ 1.18 (predicted spacing 6.1 Å). The pair code collapses the doublet to one wavelength. Fit it explicitly.

## (e) Completeness

The main trial draws with probability 0.2, one log-uniform flux from 10⁻¹⁸ to 10⁻¹⁵ erg s⁻¹ cm⁻² and a uniform 3600–9824 Å wavelength per selected fiber. It adds interpolated adjacent columns to extracted flux, recomputes continuum and noise, and tests nearby recovery. It holds extraction, masks, χ² and input variances fixed, omitting extra shot noise and potential pipeline rejection. The scale file has 181,250 camera trials on 178,673 distinct exposure-fibers. Overlap duplicates trials, edges can disappear, and a pre-existing peak can count. A4 and S2 use the injection pixel instead of the recovered peak pixel (3,566 scale detections at ≥7 have different centers). Check the counterfactual uninjected spectra.

The `FINAL` flag in `analyze.completeness` ends at A–S. **No K labels, recurrence, K7 or persistence.** In `more.py` I took 4,125 scale SPECTYPE STAR camera trials with true S/N ≥20. Of 2,768 A–S recoveries, 1,583 pass the distinct-other-ID recurrence criterion against the actual pooled 1,648 pre-recurrence lines. Adding the extended K1/K2 windows leaves 1,265 (30.7% of trials). This is a fixed-pool diagnostic inserting one line at a time, without reclassifying the host or other lines. It is not a final completeness estimate. Even independent, unique frequencies are lost. K7 random support is 164/5,000 (3.28%, pilot 21/1,000), unconditional on selection and brightness.

The high-true-S/N plateau is conditional on favorable errors and trial mix. It is not a geometric wavelength fraction. Scale b/r/z give 0.9591/0.6412/0.5011, combined 0.6545. Pooled-camera bin lower edges for sustained 50% and 90% relative recovery are 7.50 × 10⁻¹⁷ and 3.16 × 10⁻¹⁶. At 7.5–8 and 9.5–10, recovery is 0.311 and 0.607, making ≈7.7 and ≈10 reasonable rough detector values. Specify interpolation and uncertainties. Per-camera relative F50 in 10⁻¹⁷ units is 13.34/5.62/4.22 and F90 is 74.99/31.62/unreached. The figures pool pilot and scale and stop at S3. Relabel both.

The bright file has **six** EXPIDs (116295, 129990, 131447, 134281, 138642, 139637), 38,496 rows, 4,812 per level, 120 nonfinite fluxes. Only one of the three dominant exposures is present. The code chooses rich petals, valid interior integer centers, and skips A6 and all downstream classification. Recovery at 7/8/10/12/15/20/30/50 is 0.2830/0.4686/0.6284/0.6750/0.7039/0.7309/0.7307/0.7346 (12 gives 0.674979 before rounding). The plateau near 0.73 and first tested 90%-relative crossing at 12 are credible for these trials. At 10 recovery is only about 86% of plateau. Recovery of added lines does not diagnose the origin of false positives. Repeat with subpixel signals throughout all eligible visits, propagate through the actual decision chain one source at a time, and report absolute recovery and uncertainty by host, camera, wavelength and exposure.

## (f) Physical interpretation

I recomputed the r values for all 35,035 listed rows from flux and parallax. With d = 1000/parallax(mas) pc converted to meters, F in W m⁻² = 0.001 × cgs flux, EIRP = 4πd²F and directed power = π(1.2λd/10 m)²F, the arithmetic agrees to floating precision. The beam footprint matches [Tellis & Marcy 2017, p. 38](https://arxiv.org/pdf/1704.02535). Wavelengths are representative 480/670/880 nm. In EXPID 118779 r1 I also rebuilt the filter errors directly from the public spectra. Unrounded and saved thresholds agree within 0.03%, consistent with float16 storage.

| TARGETID | pc | Rebuilt 10σ (cgs) | EIRP W | Directed W |
|---|---:|---:|---:|---:|
| 2305843017493272530 | 277.39 | 1.8521e−16 | 1.706e20 | 2.756e5 |
| 2305843017518421482 | 878.70 | 1.1330e−15 | 1.047e22 | 1.691e7 |
| 2305843017518425266 | 261.78 | 1.0604e−14 | 8.697e21 | 1.405e7 |

The problem is the asserted confidence. `limits.py` takes the smallest exposure median of positive errors per ID and camera, including valid pixels subsequently vetoed. Half of a spectrum can have worse sensitivity than its median, and neither the pooled S/N curve nor the bright trials establish per-star 90% recovery. This differs from FREEZE §10's camera F90 and significant parallax. In r alone 1,653 QSO and 905 GALAXY rows receive nominal distances. A noisy parallax cut creates selection and inverse-distance bias amplified in d². Use quality-controlled Gaia distances with uncertainty or clearly label illustrative values. Include aiming, wavelength, attenuation assumptions, coupling, duty cycle and actual exposure time. The 249 exposures span 184–1,808 s with median 961 s. Selected r parallax exposures have median 602 s. The generic 15 min statement is inadequate for individual constraints. A null cannot exclude powers at wavelengths or epochs that were discarded.

## (g) Persistence and individual objects

The frozen ≥5 expected, ≥3 observed in every deep repeat, <2 in any for failure, otherwise ambiguous rule is implemented. The 93 stellar lines reduce by 12 to 81. Final DR1 results give 77 singles, three two-visit cases and one three-visit case. All five repeat maxima reproduce. The same physical fiber was used in every repeat of each object, with zero status in the downloaded frames. There are no independent instrument confirmations. Discovery flux is selected upward, repeat throughput can change, and the maximum of five correlated samples has a trials effect. Calibrate against offsets and other fibers and fit common versus variable flux, centroid and profile. Require valid repeat quality and record failed fetches. `repeats.py` searches main programs by ID, silently skips failures and records but does not filter status. It cannot certify all possible DR1 coverage. Repeated stellar structure and detector residuals can persist.

| TARGETID and vacuum Å | Independent assessment |
|---|---|
| 39627803049591059, 8012.0 | G 21.04, EW 3.16 Å. 7.96 then 5.67 (6.19 expected), same night. The large distracting 7991 Å excursion in 101891 is masked with zero weight. Repeat at 8012 is credible. Background origin open. |
| 39627794556128565, 8378.4 | G 20.71. 8.93 and 6.71 (9.87 expected) on adjacent nights. Clear peaks between sky features. Parallax 2.443 mas at 2.07σ is weak. Good follow-up target. |
| 39627907630369844, 4323.2 | G 17.59, Gaia G type, ratio 1.429. 7.03 then 3.43 (6.50 expected) on the same night. Exact-center repeat is **2.78**. Maximum occurs at −2 pixels amid broad structure near the G band and Hγ. Marginal forced repeat only. Fit a stellar template. |
| 39628465707682391, 7847.2 | No matched G, EW 4.17 Å. **Three visits** over two nights. 8.70 then 3.95/6.80 (5.37/8.47 expected). Changing continuum and sky residuals deserve scrutiny. Strong follow-up priority along with 8378.4. |

K7 supports none. At R ≈ 4,000 the [O II] separation is about three resolution elements (2.79/3728 × R). A normal narrow doublet should usually be resolved. Test the second component, unequal ratios, broadening and masking. A single line does not generally imply a blended doublet. Show masked pixels, inflated errors, common-scale zooms and full spectra. Use a different fiber or instrument for follow-up.

## (h) Literature and credit

I found no earlier example of the precise combination of a random all-type DESI single-exposure primary search and contemporaneous sky-fiber budget in the literature and public repositories checked. Retain the qualified wording, search dates and scope. Do not claim priority for the ingredients or full-chain calibration.

* Norton's [survey manuscript](https://github.com/CharlesCNorton/seti-tools/blob/main/papers/survey_lasers/survey_lasers.tex) describes 7,705 nearby DESI stars, coadds and individual exposure checks, with 4,749 singletons outside the repeat test. The [SDSS sky-fiber manuscript](https://github.com/CharlesCNorton/seti-tools/blob/main/papers/sky_fibres/sky_fibres.tex) has 381,943 sky spectra, exposure vetting, recurrence, injections and a peak/dip control. Credit these specific overlaps in the main text.
* [trimcrae/Seti](https://github.com/trimcrae/Seti) explicitly covers SDSS/DESI. Its [status](https://github.com/trimcrae/Seti/blob/main/STATUS.md) reports 167/167 measured and the last open case attributed to a galaxy. The “in progress” statement and partial-run notes are stale. Cite pinned versions.
* [Wang et al.](https://arxiv.org/abs/2311.05476) stack DESI sky spectra in galaxy rest frames for dark matter. [Borra & Trottier](https://arxiv.org/abs/1610.03031) searched SDSS periodic modulations. Both address different observables. I could not substantiate the attributed Marcy SDSS/LAMOST or Zhang LAMOST line searches.
* “All refereed ... targeted and high-resolution” is untenable in that breadth, even in the supplied notes. Include the [Galactic Centre field survey](https://arxiv.org/abs/2208.13561) and [Galactic plane search](https://academic.oup.com/mnras/article/531/2/2669/7680598), distinguish transient from continuous sensitivity, and restrict null statements to specified studies. Compare like integrated flux, duration and beam conventions. Include [Zuckerman et al.](https://arxiv.org/abs/2301.06971) for template and repeat methodology.

## (i) Numerical reconciliation and reproducibility

The tables and checks above cover the sample, rates, injection, host, follow-up and power figures. Additional corrections and distinctions follow.

* The opening 80 is an ID count. The missing-G row counts five IDs but six lines. Scale 76/77 is correct. 77/81 = 95.1% untested is correct by line. The rate CSV stops at 21.5 and contains 6,096 in its last bin, omitting three from the ≥20 denominator. The pooled faint upper mean 0.84835 rounds directly to **0.8**, or report 0.85. The reported 0.9 follows double rounding.
* Historical pilot 8ae6155 has 18,665 survivors, 18,204 K1, 65 additional K2-only, **18,269 either (97.88%)**, 396 neither. Section 2's 97.5% is K1 alone. A3's written 18,204 “K1/K2” is incorrect. With pooled S2 the current pilot has 17,866 and 97.83% either. A3's 17,428 pilot stars are STAR only versus 17,760 including parallax. Historic eight pilot candidates and current four are different analyses. Preserve each, including the original 1/4/63 S2 masks and A2 plateaus. The current tune file uses all 249.
* Bright exposures six versus ten, the S/N 12 rounding, variable count and three-visit case are detailed above. The 0.32 same-fiber fraction is 26/81. The 0.28 local and 0.25 random baselines and telluric 0.17/0.16 and 0.51/0.58 lack reproducible masks, simulations or denominators here. No significance follows from these values. The Gaia and neighbor tabulations are checkable but their generation is missing. SIMBAD outage, memory and runtime figures are author reports without logs.
* `limits_all.json` gives 172,550 IDs, medians 3.535/1.739/1.369 × 10⁻¹⁶, **535/535/537** within nominal 100 pc with 20.49/34.49/109.55 kW. Counts below 100 kW are **1,701/1,421/906**, giving 906–1,701. Parallax sample medians are 590–591 pc, 1.747/2.089/3.165 MW (upper end better quoted 3.2), EIRP 2.106/1.293/1.135 × 10²¹ W. These are medians over nominal distances, not powers computed at one median distance. Pilot and scale limit JSONs use an older method including z F50 and cannot be reproduced with the current driver.
* `final_summary.json` counts 170 pooled GAL/QSO-host lines versus 168 in the nonstellar export because two also qualify by parallax. Separate overlapping flags from disjoint categories. The 168 are outside the stellar inference. SDSS was optional under §11, not §12. No full-exposure completeness or false-positive statement about all host types follows from the stellar analysis.
* `run_all.sh` cannot recreate the final report. It requires omitted forced arrays, overwrites historical outputs, lacks generation of the final filtered file, Gaia match, ancillary nulls and brightness JSON, and omits follow-up steps. The git ignore rules exclude exposure and parquet products. `run_batch.py` needs a logs directory and a specific environment and queues an estimate once (233 for a million from scratch). Supply a manifest, missing-file policy, stable seeds and input order, explicit 249-ID replay, reduced forced-test data, summary-only path and complete release driver. Keep Gaia source IDs as exact integers or strings rather than floating point. Replace nonstandard NaN JSON tokens by null with explanations.

## (j) Release hygiene

I found no obvious credentials in the reviewed science files. Four untracked exposure metadata files (96682, 109524, 126175, 128910) expose ten absolute local paths. Scrub them. A named individual appears in the AI disclosure and git history carries author metadata including a GitHub noreply identity. Confirm consent or anonymize the distributed copy as appropriate. Preserve attribution to public work. Exclude the audit environment, raw downloads, caches and repository internals from a sanitized data archive.

The [DESI DR1 release page](https://data.desi.lbl.gov/doc/releases/dr1/) specifies CC BY 4.0 and directs users to the [citation and acknowledgment text](https://data.desi.lbl.gov/doc/acknowledgments/). The package lacks the required acknowledgment and clear license/change attribution. Include them, the DR1 and pipeline citations, Gaia/DPAC credit, catalogue versions and separate code licensing. The explicit AI disclosure and absence of a claimed discovery are strengths. I cannot verify the historical model identity or human oversight. Describe this check as an AI audit with partial independent reproduction. Avoid implying human peer review, universal numerical certification or a definitive exclusion.

## Required fixes

FATAL marks a release-blocking inference or omission. These problems are repairable without discarding the survey.

1. **FATAL** — Replace the categorical null and causal claims with the actual survivor counts, no compelling evidence of technology, and competing explanations. Report the three-exposure concentration, repeat selection, high χ² cases, host contamination and four qualified repeats.
2. **FATAL** — Correct or formally document S2 and the host and camera selection departures. Replay the downstream counts and sensitivity, and present sky as a reference with appropriate uncertainty. A calibrated stellar budget requires matched controls.
3. **FATAL** — Withdraw the full-chain completeness and per-star 90% exclusion claims unless calibrated through every relevant decision. Correct the bright trial sample and physical numbers. Nominal detector scales and explicitly illustrative powers are acceptable.
4. **FATAL** — Before distribution, supply DESI attribution and acknowledgment, sanitize the release, and provide a reproducible path from archived products to the published conclusions or remove unsupported checks.
5. **NON-FATAL** — Correct the chronology wording, pilot arithmetic, units of counting, table rounding, figure labels and historical file provenance. Document all post-hoc choices.
6. **NON-FATAL** — Update literature status, qualify priority, preserve precise crossmatch IDs, document missing Gaia fields and improve the follow-up plots. New telescope observations are desirable but unnecessary for a carefully limited catalogue paper.

VERDICT: REVISE
