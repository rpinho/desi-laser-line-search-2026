# Round 3 referee report — single-exposure DESI DR1 narrow-line search

Reviewed the supplied tree at 4f8b7bb, 2026-12-13. Independent AI audit, without access to the working session.

## Executive assessment

**Accept as a candidate catalogue and a study of selection effects.** I reproduced 81 lines on 80 stellar-selected targets against a pooled sky reference of 19.27, including 77 lines on 76 targets against 18.28 in the 223 confirmatory exposures. The conclusion of no compelling evidence for a technosignature holds. The reference measures only part of the contamination. The pooled result and brightness splits are exploratory.

**The bright concentration survives a like-for-like single-visit check.** The three backup exposures have 47 lines in 4,226 bright spectra versus two in 2,813 other single visits. The oft-quoted two versus 1.7 uses all 20,997 other bright spectra after 12 repeat failures. Agreement there and at intermediate G is descriptive. The faint excess survives restriction to STAR. Neither a specific detector mechanism nor a galaxy origin is established. Three red-wavelength repeats deserve independent spectroscopy. The blue case barely passes the rule. All four repeat on the original fiber.

**The one-third number is partial recovery.** I recover 1,260 of 4,125 strong STAR camera trials through the tested labels. The revised paper correctly withdraws full-chain completeness and per-star confidence limits. The stronger claim in the review brief fails. Nominal 10σ scales and illustrative powers are defensible. All previous release blockers are resolved at this scope. Remaining corrections concern wording, control comparability, counting and reproducibility. I find no new fatal issue.

## Earlier fatal findings checked first

| Finding | Round 3 disposition |
|---|---|
| R1.1 categorical null and causal claims | Resolved. My fibermap join and persistence selection recover 93 stellar-selected lines before repeats, 12 failures, 77 untested and four persistent. The paper retains these cases, identifies the 47/49 concentration and qualifies both physical explanations. |
| R1.2 S2, selection and budget | Resolved by disclosure and sensitivity analysis. I reconstructed both masks, matched all target survivor keys, checked both catalogues, and derived the means from metadata. A4 documents the departures. The literal replay still gives 84/82 on scale and the same four repeats. |
| R1.3 completeness and exclusions | Resolved in combination with R2. My trial counts, r-camera power calculations and direct cframe checks support the revised nominal interpretation. No final 90% exclusion follows. |
| R1.4 attribution, sanitization and reproducibility | Substantially resolved. DESI credit and changes are supplied. I found no machine paths in the exposure metadata. I reran classification and the critical forced tests from archived inputs. The latter match byte for byte for both S2 variants. See (i)–(j) for remaining distribution details. |
| R2.1 claim of every-veto calibration | Resolved. README, REPORT §3 and PRIOR_ART now distinguish the partial experiment. I independently reconstructed the corrected Boolean decisions and partial strong-line counts. The old filename and some source comments still invite misreading. |

I read the protocol, amendments, prior reports and responses, status, science and credit documents, drivers and source, checked dated git history, parsed the top-level results JSONs and CSVs for both variants, and inspected all three figures and eleven final candidate plots. My work is in `_referee_audit/` including `check.py`, `rebuild.py`, `more.py`, `raw.py`, `controls.py`, `extra.py`, `reclass.py` and `doublet.py`. I used independent calculations and targeted reruns of the supplied code. I did not run the entire shell driver. I downloaded three public iron cframes. The absent full arrays preclude a fresh K7 null, full limits run and neighbor-flux calculation. I did not independently enumerate every DR1 visit or repeat the Gaia query. The sandbox refused the priority change under the requested nice invocation and the approval request failed. I ran Python checks serially.

## (a) Registration and sample

The unmodified FREEZE is in the initial commit e00c972 at 19:45:44 on December 12 (UTC−05). The first committed pipeline follows at 19:51:53. A1 at 19:59:27 precedes the reported 20:20 pilot launch. EXPID 96682 indeed has 75 zero-status rows among 603 SKY rows. A2 at 21:40:39 contains the tuning results before the pilot target commit at 21:42:18. A3 at 21:46:05 explicitly uses pilot outcomes. The width was pinned at 21:46:14. Scale results and a brightness plot appear December 13 at 03:31:24, the split summary at 03:54:22, A4 at 04:33:52 and R2 corrections at 05:11:55. Author and committer times agree. The pilot and post-hoc labels in REPORT are appropriate.

Git supports this sequence but cannot establish the first flux read or absence of peeking. FREEZE discloses prior headers and a fibermap. The dec028b tuning branch reads sky peaks, injections and metadata. Target/dip products and counts already existed, contrary to literal §8. All-fiber coincidences encode aggregate target information even in injections. I get 84.33% vetoed among recovered first-three trials under the original rule and 103/9,048 = 1.14% under the replacement across the pilot. A4.7 acknowledges the unverified 3.7%. I see no evidence of premature individual target inspection. Call this self-reported procedural blinding. The amendments heading cannot apply to A4.

I regenerated the entire 6,570-exposure order from the two metadata tables and seed 1213. The first 26 and first 249 match and end at tile boundaries. Randomization is by tile. The later exposures share 46 stellar IDs, S2 and the recurrence pool with the pilot. A3 classification code is stable. Use “prospectively specified for the scale exposures, with documented deviations” and qualify the pooled headline. A1's REF_CAT condition was never enforced.

## (b) Detector

The [desispec implementation](https://github.com/desihub/desispec/blob/main/py/desispec/resolution.py) uses descending DIA offsets. With 11 diagonals, data[k,j] belongs at row j−5+k of column j. I built SciPy sparse matrices directly from the downloaded resolution arrays. For normalized column K, residual r and weight w, the numerator is ΣKwr, D = ΣK²w, S/N = numerator/√D, flux = 0.8 numerator/D and error = 0.8/√D. All nine checked peak significances agree within 0.0001. Clipping negative entries and interpolating neighboring columns approximate the true response.

The interpolated 51-pixel median, 15-pixel exclusions, good center and ≥9/11 usable samples, global MAD inflation only, five-pixel maximum and threshold seven work as described. The median can turn absorption gaps into positive residuals. The MAD cannot correct local correlations. The weighted positive Gaussian plus constant over 13 pixels uses a bounded centroid and width grid without a goodness-of-fit cut. I find 7,998 pilot recoveries at S/N ≥7 with finite widths and percentiles 0.770743 and 1.521958. Roughly 98% pass width conditional on that model and detection. Physical unresolved lines can pass. Completeness depends on more than width.

An isolated bad pixel generally fits too narrowly. Extraction can spread particle hits or defects across pixels. A1–A6 and sky checks reduce these, without measuring rejection efficiency. A2 can admit high absolute CHI2PIX. A4 counts peaks, so two peaks of one other fiber can suffice. Saved FIBER equals 500 × PETAL + FIDX throughout, supporting numerical row adjacency for A5. Actual optical leakage depends on traces. A6 needs usable overlap. S1 measures model contrast, leaving weak or flux-dependent subtraction residuals possible. See the [DESI pipeline paper](https://arxiv.org/pdf/2209.14482) on detector artifacts.

## (c) Independent reference calculation

I summed metadata sky denominators, selected eligible TGT rows with zero status and STAR or parallax >1 mas, joined the pre-persistence lines, excluded K7 support and retained PERSISTENT or UNTESTED. For k lines in N sky spectra I used k/N with central 95% limits given by the 0.025 and 0.975 unit-scale gamma quantiles of shapes k and k+1 divided by N. Multiplying by the stellar spectrum count gives uncertainty on the reference **mean**. It ignores clustering and is not a predictive interval.

| Exposure set and G | Spectra | Lines / IDs | Sky mean (95%) |
|---|---:|---:|---:|
| Scale total | 219,080 | 77 / 76 | 18.28 (9.44–31.93) |
| <15 | 25,223 | 49 / 49 | 2.10 (1.09–3.68) |
| 15 to <20 | 176,420 | 13 / 13 | 14.72 (7.61–25.71) |
| ≥20 | 5,469 | 9 / 9 | 0.46 (0.24–0.80) |
| Missing | 11,968 | 6 / 5 | 1.00 (0.52–1.74) |
| Pooled total | 236,840 | 81 / 80 | 19.27 (10.26–32.94) |
| <15 | 25,223 | 49 / 49 | 2.05 (1.09–3.51) |
| 15 to <20 | 191,553 | 16 / 16 | 15.58 (8.30–26.64) |
| ≥20 | 6,099 | 10 / 10 | 0.50 (0.26–0.85) |
| Missing | 13,965 | 6 / 5 | 1.14 (0.60–1.94) |

On scale, 36 A–S lines in 34 sky spectra out of 143,837 give 2.503 (1.753–3.465) × 10⁻⁴ per spectrum. Removing 19 recurrent and five further K7 cases leaves 12, or 8.343 (4.311–14.573) × 10⁻⁵. Pooled 13/159,819 gives 8.134 (4.331–13.910) × 10⁻⁵. The conditional binomial upper tails for scale, scale intermediate and pooled other bright reproduce at 6.11 × 10⁻⁸, 0.697 and 0.534. These assume independent lines and equal rates. The 521,383 scale dips include stellar absorption and cannot calibrate positive tails.

Including position-only sky flags is reasonable for verified blank sky. [STUCKPOSITIONER](https://desidatamodel.readthedocs.io/en/23.1/bitmasks.html) is bit index 1, value 2. I find 11/13 with this flag against 126,532/159,395 eligible last-camera sky rows. Verify actual sky positions before inferring purity. Sky can contribute to its own sky fit, lacks stellar photons, skips host tests and persistence, substitutes observed for rest wavelength, and uses one visit for K7. Its leave-one-exposure-out S2 also differs from the target mask. Coincidence and observed recurrence make sense. Rest-frame comparisons to sky are a convention.

**New sensitivity check.** K2 needs no host. Four final sky lines at 6567.2, 7322.4, 8462.4 and 9015.2 Å fall within the actual local windows. Applying K2 to sky before recurrence removed nine of 40 inputs, changed no target class and left retained sky classes unchanged among those still tested. With archived K7 this gives nine pooled, eight scale, or means 13.34 (6.10–25.32) and 12.18 (5.26–24.01). This alternative illustrates uncertainty in comparability. Keep the specified analysis primary. Use matched stellar residuals and visit-matched controls for any stronger claim.

## (d) Brightness and physical alternatives

The three concentrations are 21/1,102 (126722), 14/1,399 (118779) and 12/1,725 (139637). Their spectroscopic effective times rank 1, 5 and 3 among 26 backup exposures, with 89.3, 62.2 and 68.9 s versus median 26.2. Sky magnitudes are 18.52, 18.98 and 18.42 versus 19.39. The remaining two bright cases occupy ranks 2 and 4. All 49 are r/z (19/30). The three contain all five cases at 15 ≤ G < 16 as well. The intermediate total hides substantial structure.

All 4,226 bright spectra there are single visits in the processed stellar sample. Elsewhere 18,184/20,997 are repeated-ID rows. The 14 pre-persistence lines become two after all 12 failures. Comparing only single visits gives 1.11% versus 0.071%, a factor of 15.6. Even restricting to 13 ≤ G < 15 gives 40/3,595 versus 0/2,345. Selection of the three exposures was post hoc. Outside them two singletons versus 0.229 from sky has nominal conditional tail 0.027. The apparently good agreement using all other spectra depends on selection. Only two reference survivors are in 30,356 backup sky spectra, one in 2,476 sky spectra in the three exposures, too few to determine a local rate accurately.

From `measurements.csv` and the candidate fits I obtain these medians. EW is residual area divided by continuum. The peak proxy divides EW by √(2π) × 0.8 × fitted pixel sigma. Continuum S/N here uses input inverse variance, without detection MAD inflation.

| G | EW (Å) | Continuum S/N per pixel | Peak / continuum | Width ratio |
|---|---:|---:|---:|---:|
| <15 | 0.276 | 118.06 | 0.164 | 0.905 |
| 15 to <20 | 0.605 | 21.57 | 0.343 | 0.968 |
| ≥20 | 2.859 | 4.45 | 1.341 | 1.302 |
| Missing | 3.703 | 5.31 | 1.670 | 1.160 |

Representative independent [iron cframe](https://data.desi.lbl.gov/public/dr1/spectro/redux/iron/exposures/) measurements follow. The peak column here is the largest local pixel excess relative to continuum.

| EXPID / fiber | Å | Filter S/N | Peak | Max CHI2PIX ±2 / fiber median |
|---|---:|---:|---:|---:|
| 118779 / 872 | 6388.8 | 15.04 | 23% | 38.38 / 12.88 |
| 139637 / 775 | 7906.4 | 15.33 | 27% | 17.50 / 7.59 |
| 126722 / 2759 | 8812.8 | 42.40 | 45% | 51.59 / 22.04 |

These spikes have zero local mask bits and elevated absolute extraction statistics. The last follows a substantial depression. Keep 2305843013579964970 for repeat spectroscopy and 2D inspection. “Percent-level continuum structure” is inadequate. The two plots at exactly 9491.2 Å in different stars and exposures deserve comparison too. A pair can evade the two-*other*-ID rule. Inspect pre-veto rates, raw traces, particle rejection, PSF mismatch, saturation, charge transfer, amplifier boundaries, scattered light and adjacent bright continua. Test flux-dependent sky and calibration residuals versus counts, telluric gaps in the observatory frame, and absorption gaps or emission cores in velocity-shifted stellar templates. A sharp positive excursion on high continuum need not be astrophysical. Causation remains open.

The 75/80 Gaia matches have maximum recorded separation 0.1052″ rounded up. Bright types are 19 F, 16 G, 11 K, one B, one M and one unknown. Median temperature is 5,733 K over 38 and BP−RP 0.860. Four of 48 RUWE exceed 1.4. One bright star and the faint QSO are VARIABLE. No bright target has a published ESP-ELS class here. Activity and intermittent emission remain possible.

At G ≥20, 1,991 QSO and 450 GALAXY enter through parallax. Nine survivors are among 3,658 STAR spectra (0.298 expected). The other is a QSO with a complicated trough at 4514.4 Å. The nine available parallax significances reach only 2.448. K7 supports none. Larger EW is partly required by selection. Wrong classification, a superposed emitter and low-S/N artifacts remain distinct possibilities. The clearest galaxy-like example is instead missing-G 39627832204204173. Both peaks are visible at 8124.8 and 8130.4 Å, separated by 5.6 Å versus about 6.1 Å for [O II] near z = 1.18. The pair code collapses the doublet to one wavelength. Fit both components before assigning an origin.

I independently find 29/81 same-fiber hits, 26 excluding same-target-only hits. Archived random/local rates 0.25247/0.25802 give tails 0.0226/0.0298 for 29. These include expected real repeats and heterogeneous opportunities. Compare against other live fibers at fixed wavelength. The signed largest-absolute neighbor statistic has median 0.0143, extremes −2.049 and +1.649 and two values above +1. This cannot rule out general crosstalk or count both neighbors individually.

## (e) Recovery

The 20% is a Bernoulli draw on eligible rows in the first available camera per petal. One log-uniform flux (10⁻¹⁸–10⁻¹⁵ cgs) and uniform 3600–9824 Å wavelength are shared across cameras. Overlaps duplicate and edges or missing cameras drop trials. I count 181,250 scale camera trials on 178,673 exposure-fibers. Injection into extracted flux reruns continuum, MAD, peak finding and width, with unchanged extraction, variance, masks and χ². Added shot noise is absent. True S/N uses the original nearest-pixel error. Pre-existing peaks can count. The best point within ±2 pixels must also be a local maximum.

Independent Boolean cuts reproduce every FINAL flag in both variants. Omitting the four formerly broken vetoes gives 42,194 primary scale passes versus 41,909 corrected, the stated 285. No corrected pass carries such a flag. Moving A4 and S2 from PIX to recovered PK gives 41,913. The later coincidence test also uses PIX. Use PK consistently in a future rerun. “End to end” here is confined to the extracted-spectrum detector approximation.

Scale S/N ≥20 recovery is 0.95628/0.63651/0.49814 in b/r/z and 0.65104 combined. Literal S2 raises the combined value to 0.68430. Sustained half and 90% of the conditional plateau begin at pooled bin edges 7.499 × 10⁻¹⁷ and 3.162 × 10⁻¹⁶ cgs. The z camera misses sustained relative 90%. Recovery at 7.5–8 and 9.5–10 is 0.3085 and 0.6021. These are trial-mix diagnostics. There is no geometric searchable fraction or per-object probability here.

I independently rematched the operative line lists and fixed recurrence pool. Of 4,125 strong scale STAR trials, 2,752 reach S3 and 1,260 (30.55% to two decimals) pass the tested labels. Flags overlap, with 352 known, 1,175 recurrent, 11 coincident and 1,140 recurrent after known-line removal. Recurrence is the largest tested **additional** loss and removes 42.7% of S3 passes, 28.5% of all strong trials. It does not alone explain most total losses. Across S/N 10–30 the tested bins give 0.3385–0.3509, or 0.3274–0.3394 with the assumed K7 factor. K7's 164/5,000 random hits are unconditional. Host multiplicity, pair rejection, changes to the pool and noisy persistence were not simulated. A constant source can fail a repeat. No full-chain efficiency can be inferred.

Bright trials cover 116295, 129990, 131447, 134281, 138642 and 139637, with only the last in the dominant three. The selection favors rich petals and usable interior integer centers, omitting A6 and A3. At levels 7/8/10/12/15/20/30/50 I obtain 0.2830/0.4686/0.6284/0.6750/0.7039/0.7309/0.7307/0.7346. At 12 the unrounded value is 0.674979, correctly printed as 0.67. Twelve is the first tested level above 90% of ~0.73. Of 38,496 attempts, 120 have infinite input flux after failed pixel selection, 15 per level, all counted as failures. Finite-only recovery at 12 is 0.6771. Label attempts separately and fix failed draws.

## (f) Nominal flux and power

The deepest visit minimizes the median positive forced error per ID and camera. The scale is ten times that median, including subsequently vetoed wavelengths. I count 172,550 stellar-selected IDs. For all 32,477 r power rows I used d = 1000/parallax(mas) pc, F in W m⁻² = 0.001 × cgs, EIRP = 4πd²F and directed P = π(1.2λd/10 m)²F per [Tellis & Marcy, p. 38](https://arxiv.org/pdf/1704.02535). Both powers agree within 0.0015% using a more precise parsec. Ten direct r1 error reconstructions in 118779 agree within 0.05%, consistent with float16 storage.

| TARGETID | pc | Rebuilt r 10σ cgs | Archived EIRP W | Directed W |
|---|---:|---:|---:|---:|
| 2305843017493272530 | 277.39 | 1.8521e−16 | 1.706e20 | 2.756e5 |
| 2305843017518419900 | 963.99 | 3.1978e−16 | 3.555e21 | 5.745e6 |
| 2305843017518416275 | 813.84 | 5.9562e−16 | 4.721e21 | 7.629e6 |

The JSON supports b/r/z medians 3.535/1.739/1.369 × 10⁻¹⁶ cgs, 32,487/32,477/32,594 STAR rows above 1 mas, nominal median 586 pc, 2.017/2.400/3.583 MW at 480/670/880 nm, EIRP 2.432/1.485/1.285 × 10²¹ W, 1,449/1,154/725 below 100 kW, and 20.99/37.08/120.39 kW among 507/508/508 within nominal 100 pc. I verified b and z population aggregates against summaries only. The median selected exposure is 602 s. Full sample durations span 183.534–1807.731 s with median 960.860. No uniform 15-minute observation applies. Keep the assumptions of beam alignment throughout the visit, negligible attenuation, searchable wavelength and nominal inverse parallax. Low-significance distances and d² bias matter. Rename historical F90/SNR90 fields or document them beside the tables.

## (g) Persistence and follow-up

For expected S/N ≥5 in another visit, every such visit must reach ≥3 in the ±2-pixel maximum. Any below two fails, intermediate cases are ambiguous and no deep test means untested. This is implemented correctly for these candidates. The DR1 table gives 77 single visits, three doubles and one triple by line. The subset confirms zero saved status and the same physical fiber across each object's visits. The discovery flux is selected upward and five correlated samples give a trials effect. Throughput changes, repeated stellar structure and persistent instrumental defects limit interpretation.

| TARGETID, vacuum Å | Fiber, discovery S/N | Repeat expected / max / center | Independent reading |
|---|---|---|---|
| 39627803049591059, 8012.0 | 1746, 7.96 | 6.19 / 5.66 / 5.52 | G 21.04, EW 3.16 Å. Credible same-night repeat. The much larger 7991 Å excursion compresses the second panel. Discovery errors are unusable at +6 to +10 pixels. |
| 39627794556128565, 8378.4 | 4867, 8.93 | 9.86 / 6.70 / 6.70 | G 20.71, clear between sky lines on adjacent nights. The other exposure came first. Parallax 2.443 mas at 2.07σ is weak. High priority. |
| 39627907630369844, 4323.2 | 4760, 7.03 | 6.50 / 3.43 / 2.77 | G 17.59, G-type spectrum, ratio 1.429. Same-night maximum at −2 pixels, 4.59 at −5 on a broad rise. Marginal forced pass only. |
| 39628465707682391, 7847.2 | 4574, 8.70 | 5.37 / 3.94 / 3.67 and 8.47 / 6.80 / 6.80 | Missing G, EW 4.17 Å. Three visits over two nights. Real central support despite changing continuum and nearby sky structure. High priority. |

Section 6 is fair. In other targets on fiber 4760 I find five raw ≥5 peaks within ±2 pixels in four exposures, including two other STAR rows and a broad galaxy peak. These are raw hits, insufficient to identify a fiber defect. I find no other-ID hit there for the three z repeats on their respective fibers. Fit a stellar template to the blue case before spending follow-up time.

No K7 hypothesis is supported. At R ~4,000 the [O II] spacing spans about three resolution elements. I separately forced both possible other components using 3727.09 and 3729.88 Å, inverse-variance combining visits at each of five offsets. Maximum S/N over both windows was ≤2.16 for each z repeat. The possible red partner at 8018 Å loses discovery coverage. At 4323 Å the windows approach the discovery feature and overlap broad structure. No secure doublet identification follows. Obtain spectra through different fibers or instruments, with common-scale zooms, masks, inflated errors and full spectra.

`repeats.py` queries main dark/bright/backup by ID, silently skips failed downloads and does not require clean status in its external tests. The saved results support “one visit found.” A complete census needs a fetch manifest and quality flags. The external table is separate from the selection export.

## (h) Literature and priority

I checked the public manuscripts and project status and searched for DESI, SDSS and LAMOST laser-line work. “Not found in our search” is defensible for random main-survey tiles across target types, primary single-exposure DESI detection and a contemporaneous sky-fiber reference in combination. I would retain that narrow wording. Credit is broadly adequate.

- Norton's [survey manuscript](https://github.com/CharlesCNorton/seti-tools/blob/main/papers/survey_lasers/survey_lasers.tex) reports 7,705 nearby DESI stars, coadds and exposure checks. The 4,749 singletons reached peak lists. REPORT describes this more accurately than PRIOR_ART's “left unsearched.” His [SDSS sky-fiber manuscript](https://github.com/CharlesCNorton/seti-tools/blob/main/papers/sky_fibres/sky_fibres.tex) covers 381,943 spectra with recurrence, dips and exposure vetting.
- [trimcrae/Seti status](https://github.com/trimcrae/Seti/blob/main/STATUS.md) reports 167/167 measured and the last open feature attributed to a galaxy. Update the older research notes and pin repository revisions.
- [Wang et al.](https://arxiv.org/abs/2311.05476) stack DESI sky spectra in galaxy rest frames for dark-matter decay. [Borra & Trottier](https://arxiv.org/abs/1610.03031) searched SDSS for periodic modulation. Add the [2023 ALIAS abstract](https://baas.aas.org/pub/2023n2i309p01/release/1) and [2024 initial sample](https://baas.aas.org/pub/2024n2i356p01/release/1) on SDSS/APOGEE near-infrared laser work, including 1,200 solar-type stars. These conference reports do not establish the claimed DESI combination. I found no substantiation for the alleged Marcy SDSS/LAMOST or Zhang LAMOST laser searches. [Zuckerman et al.](https://arxiv.org/abs/2301.06971) are especially relevant to stellar-template subtraction.

## (i) Numerical reconciliation and replay

The tables and calculations above cover REPORT's scientific numerical claims. The remaining differences, ambiguous units and provenance issues are small.

- Opening and §1. Use “stellar-selected” consistently. One GALAXY at G 19.46 and one QSO at G 20.38 are among the 80 IDs. Metadata b counts give 1,001,833 targets and 159,819 sky versus 1,000,197 and 159,395 in last-camera maps. The 236,840 come from the latter. Twenty-five metadata files list missing inputs and 244 provide separate camera counts. The summary's 170 GAL/QSO lines overlap the stellar cut by two, leaving 168 disjoint. Missing-G has six lines on five IDs. Lack of G alone does not establish faintness.
- S2. I find 16/184/298 flagged bins **before** dilation, 26/425/469 actually masked on pooled target grids, versus literal 16/13/104. A–S yields 151,450 versus 158,502 target lines overall and 36 versus 42 sky lines on scale. Literal scale gives 84/82 against 19.80 (10.54–33.86), pooled 88/86 against 20.75. Literal bright 52/55 counts IDs, 53/56 counts lines. The alternate strength block joins only 80 of 88 to primary measurements.
- §2. The scale A–S upper endpoint is 3.46497594 × 10⁻⁴, directly **3.46**, printed 3.47. Pilot sky 4/15,982 scales to 25.92 (7.06–66.36) for 103,558. Commit 8ae6155 gives 18,665, of which 18,204 K1 and 18,269 either (97.88%), leaving 396. With pooled S2 there are 17,866 and four final pilot stellar lines versus eight historically. The current tune file spans 249. The original 1/4/63 S2 and pilot plateau 0.681 are in dec028b. The errata are warranted.
- §§3–6. The strong trial fraction, bin edges, powers, Gaia and repeat values agree to printed precision with the qualifications above. The Gaia type is literally “unknown” rather than an empty field. State “two lines with selected signed neighbor ratio >1” and distinguish raw peak height from the Gaussian proxy. Replace “recurrence removes about half” in §7 with the conditional denominator in (e).
- §§9–10. The heading still says revised after R1. The history includes R2. The 60,072,485-byte subset is 57.3 MiB. Both classification runs reproduce, and all 473 primary and 498 alternate pre-K7 target rows replay through persistence. The regenerated primary partial-injection JSON matches. The driver consumes earlier measurements and null inputs. `summarize.py` writes overall split tails only. The reported 0.70 and 0.53 are independently correct, but `brightness_split.json` still writes the plug-in Poisson tail 0.5092 outside the three. Name the statistic and export the conditional subgroup tests. Standalone `run_s2lit.sh` omits the brightness step that the parent driver adds.
- Stage zero skips existing metadata and initially queues 233 exposures from scratch for a million. Provide a 249-ID replay mode, missing-input manifest and deterministic sorted K7 sampling. Require complete full-array coverage before Stage B writes results. Remove nonstandard JSON NaN tokens. Show zero-count upper limits explicitly on the log G figure. The pooled cascade and recovery plots otherwise convey their scope.

## (j) Release hygiene

The [DESI requirements](https://data.desi.lbl.gov/doc/acknowledgments/), [DR1 citation](https://doi.org/10.3847/1538-3881/ae4c43), pipeline reference, CC BY attribution, funding and changes including the two unchanged metadata tables are substantively covered. Gaia/DPAC and software credit are present. No obvious secrets, private contact details or absolute machine paths surfaced in the reviewed science files. This is not an anonymous package. The author name, ORCID, GitHub handle and git noreply identity are identifiable metadata. Retain authorized scholarly credit and exclude repository internals, environments, audit files and downloads from the release. The working tree already lacks tracked `make_release.sh`. Its committed version explains the promised history text, absent here. I did not verify an external archive.

The AI statement explicitly distinguishes analysis, human direction and AI review. I can attest to this AI audit only. Model identity, human oversight, prior private actions and the earlier SIMBAD outage cannot be independently certified. No affirmative technological detection is claimed. Mark STATUS as historical, particularly its stronger continuum, same-fiber and crosstalk assertions.

## Required fixes

1. **NON-FATAL — Align the public summary.** Describe the pooled catalogue, stellar selection, amended protocol, partial sky control and repeat opportunity consistently in README, REPORT and PRIOR_ART. Replace the categorical “an exposure-specific systematic” with an observed concentration of uncertain origin. Keep the partial recovery and nominal sensitivity language in any release summary.
2. **NON-FATAL — Correct numerical and labeling details.** Apply (i), distinguish flagged and dilated bins, lines and IDs, attempted and finite bright trials, conditional and plug-in tests, and historical and current products. Update misleading source comments about full-chain recovery and constant-source persistence.
3. **NON-FATAL — Improve controls and reproducibility.** Record the K2 sensitivity, recovered-pixel check and single-visit comparison. Add the manifests, explicit coverage checks and data dictionary described above. Clarify the literature and distribution details in (h)–(j).

Independent observations and two-dimensional detector inspection would materially improve attribution. Neither is required to release this carefully limited catalogue. No FATAL item remains.

VERDICT: ACCEPT
