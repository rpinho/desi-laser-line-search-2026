# Round 2 referee report on the DESI DR1 single-exposure search

Reviewed working tree at b3d6399. I recommend a focused revision before release.

## Executive assessment

**The catalogue and the conclusion of no compelling evidence of technology hold up.** I reproduced 81 unexplained lines on 80 stellar-selected targets against a pooled sky reference of 19.27, including 77 lines on 76 targets against 18.28 in the confirmatory exposures. Both S2 variants reproduce. Four lines meet the repeat rule, three convincingly enough to merit particular attention. None has independent instrumental confirmation.

The concentration of 47 bright cases in three exposures is real. All 4,226 bright spectra there are single visits. Elsewhere persistence reduces 14 bright lines to two. Agreement with sky outside the three exposures and at intermediate G is descriptive. The faint excess survives a STAR-only cut. A galaxy origin is plausible but unproven.

**The release still misstates completeness.** I found 285 scale injection recoveries with veto flags set. Correcting the Boolean logic leaves 1,260 of 4,125 strong stellar trials (30.5%) through the tested labels, close to the advertised fraction. No experiment here measures survival through every veto. Per-star powers are defensible as nominal scales. Correct the code and narrow the claim before publication. No new observing campaign is needed for this revision.

## Disposition of the four round-one blockers

1. **Substantially resolved.** My independent host join, persistence cuts, direct cframe measurements and plot checks support the revised headline and exposure concentration. The README still overstates the physical interpretation.
2. **Substantially resolved.** I reconstructed both sky histograms, counted both sets of survivors and checked the split-specific rates. A4 discloses the S2 and REF_CAT deviations. The stellar denominator description still needs correction. Sky is useful as a reference.
3. **Partly resolved, still release-blocking.** The 90% exclusion is withdrawn, the bright trial size is corrected and the revised power arithmetic checks out. The assertion of recovery through every veto survives in public-facing text. The archived trials reveal an additional Boolean error.
4. **Core problem resolved.** The DESI acknowledgment and archive replay work. I found no absolute paths in the exposure metadata. Some derived products and provenance statements need small repairs detailed below.

I used independent scripts in `_referee_audit/` (check.py, more.py, controls.py, follow.py, pilot.py, veto.py and add.py), parsed both sets of summaries and tables, inspected all three figures and nine candidate plots, checked the timed history and read the protocols, correspondence, notes, drivers and source. I ran Stage A in a separate tree using archived inputs. Both sets of final target and sky tables, K7 and persistence outputs, final candidate catalogues and final summaries matched byte for byte. This tests reproducibility from the subset. I cannot compare against the omitted full arrays, regenerate their K7 null or neighbor measurements, verify all DR1 coverage or authenticate private blinding and authorship. I used the requested nice invocation. The sandbox denied the priority change and the escalation request failed.

## (a) Registration

Author and committer times agree. On December 12, 2026 (UTC−05), e00c972 at 19:45:44 predates the first committed pipeline at 19:51:53. A1 at 19:59:27 precedes the recorded pilot start. EXPID 96682 gives 75 zero-status SKY rows among 603 as stated. A2 at 21:40:39 precedes the pilot target commit at 21:42:18. A3 at 21:46:05 explicitly uses the pilot, and the width was pinned nine seconds later. Scale results arrived December 13 at 03:31:24, already with a brightness figure. The split summary followed at 03:54:22 and A4 at 04:33:52. The post-hoc labels are appropriate. The amendments file's opening blanket assertion is obsolete.

The history supports the sequence, without proving when flux or peaks were read. Tuning reads sky, injections and metadata. Target and dip peaks were already produced, contrary to literal FREEZE §8. Counts and all-fiber coincidences encode aggregate target information. The original coincidence loss is 84.3% of recovered trials in the first three ordered exposures. I reproduce four pilot sky survivors and the width window. I cannot reproduce A2's 3.7% replacement loss on the obvious denominators. I get 1.14% of 9,048 recovered pilot trials at injected pixels and 1.09% of 7,998 at S/N ≥7. Specify the subset and denominator. No evidence establishes deliberate unblinding.

I regenerated all 6,570 eligible EXPIDs with seed 1213. The first 26 and 249 match exactly and end at tile boundaries. The 223 later exposures provide a prospective test of the pilot-derived rules, sharing 46 stellar IDs, S2 and the recurrence pool. Call the pooled result exploratory throughout. A4 describes the operative primary analysis. Calling all 81 the result of the literal pre-registration obscures those deviations.

## (b) Detection

The [desispec DIA convention](https://github.com/desihub/desispec/blob/main/py/desispec/resolution.py) places element k,j at row j−5+k for 11 diagonals. Using SciPy sparse matrices on three public iron cframes, I independently recovered the candidate S/N values in section (d). With normalized column K, residual r and weight w, the numerator is Kᵀwr, variance term D is ΣK²w, S/N is numerator/√D and integrated flux is 0.8 times numerator/D. Clipping negative lobes, renormalizing and interpolating adjoining columns approximate the physical response.

The 15-pixel edges, interpolated 51-pixel median, good center and at least 9/11 usable pixels, one-sided MAD inflation, five-pixel maximum and threshold seven are implemented. A global MAD leaves local correlations and absorption gaps. The 13-pixel Gaussian plus constant fit constrains centroid and positive amplitude but imposes no fit-quality test. The 7,998 finite pilot recoveries yield 0.770743–1.521958. About 98% of these model recoveries pass width by design. Real unresolved lines can pass. Isolated single pixels tend to fail, while extracted particle hits, imperfectly masked defects, partially resolved emission and sky residuals can pass. No measured rejection efficiency supports stronger language.

A4 counts peaks, potentially counting a fiber twice. A5 uses extraction row offsets up to two. S1 tests relative sky-model structure, not the subtraction residual itself. A6 needs usable overlap. The [pipeline paper](https://arxiv.org/pdf/2209.14482) describes residual cosmic rays and bright-illumination trails on some red and near-IR amplifiers. Two-dimensional checks matter here.

## (c) Independent sky reference

I summed metadata sky counts, joined pre-K7 candidates to fibermaps, selected STAR or parallax >1 mas, excluded supported companions, retained PERSISTENT or UNTESTED, and counted sky rows surviving coincidence, recurrence and K7. For k lines in N spectra I divided k and the 0.025 and 0.975 gamma quantiles with shapes k and k+1 respectively by N. Scaling these rates gives central 95% Poisson intervals on the reference mean.

| Set and G | Spectra | Lines / IDs | Reference mean (95%) |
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

Scale A–S gives 36 **lines in 34 distinct spectra** among 143,837, or 2.503 (1.753–3.465) × 10⁻⁴ lines per spectrum. Fibers 4476 in 106741 and 2869 in 118779 each contribute twice. Removing 19 recurrent and five further K7 cases leaves 12 distinct cases, 8.343 (4.311–14.573) × 10⁻⁵. Pooled gives 13/159,819, or 8.134 (4.331–13.910) × 10⁻⁵. The reported conditional binomial upper tails reproduce at 6.11 × 10⁻⁸, 0.697 and 0.534. These assume equal independent rates. Clustering, repeat opportunities and post-hoc selection preclude interpreting them as calibrated discovery tests. The 521,383 scale dips include real absorption.

I get 16/184/298 flagged bins before dilation, 26/425/469 after, versus literal 16/13/104. Sky uses leave-one-exposure-out masks. Literal scale gives 42 A–S sky lines, 13 final, 84 stellar lines on 82 IDs against 19.80 (10.54–33.86), and the same four repeats. Pooled literal gives 88/86 against 20.75. The 52/55 bright result counts IDs, with 56 bright lines. The scale detector plateau moves from 0.655 to 0.688 as archived, principally in r.

Position flags alone need not disqualify blank sky. Eleven of 13 have stuck status against 126,532 of 159,395 eligible saved sky rows. STUCKPOSITIONER is [bit index 1, value 2](https://desidatamodel.readthedocs.io/en/23.1/bitmasks.html). Verify actual positions and possible source contamination. The [DR1 cautions](https://data.desi.lbl.gov/doc/releases/dr1/known-issues/) are relevant. Sky can enter its own sky fit, lacks source photons and host structure, skips A3 steps 1–4 and persistence, uses observed wavelength for rest recurrence and one visit for K7. Even the 6567.2 Å sky survivor would encounter local Hα masking on a target. Compare matched stellar residuals and repeat-matched controls before inferring a stellar false-positive distribution.

## (d) Brightness and possible causes

EXPID 126722, 118779 and 139637 contribute 21/1,102, 14/1,399 and 12/1,725 respectively. Their effective times rank 1, 5 and 3 of 26 backup visits. **All five** bright-candidate exposures are the top five by effective time. All 49 bright lines are in r (19) or z (30). Exposure quality, camera and selection deserve joint study. All 4,226 in the top three are single visits. Outside, 18,184/20,997 spectra have repeated IDs. All 12 failures are outside. Before persistence the comparison there is 14 versus 1.71. Restricting to single visits gives two versus 0.229 in 2,813 spectra (nominal conditional tail 0.027). The concentration remains striking. Agreement outside depends on selection. All five G 15–16 cases are also in the three exposures.

| G | Median EW Å | Continuum S/N per pixel | Gaussian peak / continuum | Width ratio |
|---|---:|---:|---:|---:|
| <15 | 0.276 | 118.06 | 0.164 | 0.9049 |
| 15 to <20 | 0.605 | 21.57 | 0.343 | 0.968 |
| ≥20 | 2.859 | 4.45 | 1.341 | 1.302 |
| Missing | 3.703 | 5.31 | 1.670 | 1.160 |

These are residual areas divided by local continuum and peak proxies using EW/(√(2π) × 0.8 × fitted sigma). The plot continuum and errors omit detection's bad-pixel interpolation and MAD adjustment. Selection alone increases EW toward low continuum S/N.

| Public cframe, fiber | Å | Rebuilt S/N | Peak above median | Max CHI2PIX / fiber median |
|---|---:|---:|---:|---:|
| 126722 z5, 2759 | 8812.8 | 42.40 | 44.6% | 51.59 / 22.04 |
| 118779 r1, 872 | 6388.8 | 15.04 | 22.6% | 38.38 / 12.88 |
| 139637 z1, 979 | 8896.8 | 13.57 | 22.1% | 38.92 / 19.82 |

All three are unmasked locally. The relative χ² test admits them. Retain 2305843013579964970 for repeat spectroscopy and detector inspection. Its sharp spike follows a depression. Test PSF errors, particle masks, charge transfer, saturation, amplifier boundaries, scattered light and neighboring trace counts. Compare source-flux dependent sky and calibration residuals, telluric gaps in the observatory frame and activity cores or absorption gaps in stellar templates. No single mechanism is demonstrated.

The Gaia table supports 75/80 matches within 1 arcsec (maximum 0.106 arcsec rounded up), bright types 19 F, 16 G, 11 K, one B, one M and one unknown, 5,733 K over 38, BP−RP 0.860, four high RUWE among 48, one bright variable and two overall. Missing ESP-ELS classifications do not exclude activity. Among 6,099 faint spectra, 1,991 QSO and 450 GALAXY explain denominator contamination. **Nine lines remain among 3,658 STAR spectra against 0.30 from sky.** The tenth is a QSO peak inside complex structure at 4514.4 Å. Nine Gaia parallax significances are available, none above 2.45. No K7 support establishes a galaxy identification. The clearest galaxy-like pair is instead on missing-G 39627832204204173, separated by 5.6 Å versus about 6.1 Å for [O II] at z ≈1.18. Fit the doublet explicitly.

I reproduce 29/81 same-fiber hits. Excluding the same TARGETID leaves **26**, including 16 bright. At fixed candidate pixel ±2, other exposures and different IDs, the fraction of the other 499 fibers per petal with a hit sums to 18.18 expected hits across candidates. This rough comparison lacks live-fiber matching. Random and local baselines 0.2525 and 0.2580 give nominal tails 0.0226 and 0.0298 for 29. A weak hint warrants follow-up. The signed neighbor statistic has median 0.0143, maximum +1.649, minimum −2.049 and two positive ratios over unity. It selects the largest absolute neighbor but retains sign, so it cannot exclude crosstalk generally.

## (e) Recovery and the remaining blocker

The 20% Bernoulli plan draws one log-uniform integrated flux (10⁻¹⁸–10⁻¹⁵ cgs) and one uniform wavelength (3600–9824 Å) per selected row of the first available camera per petal. There are 181,250 scale camera trials on 178,673 exposure-fibers. Overlaps duplicate trials and edges or missing cameras lose trials. Injection into extracted flux reruns continuum, noise, peak and width estimation with unchanged extraction, masks, χ² and input variance. There is no added shot noise. A pre-existing peak can count. True S/N uses the nearest-pixel pre-injection error. A4 and S2 use PIX rather than recovered PK, as does the later coincidence test.

**Reproducible defect.** In `src/analyze.py:133,164–168` missing values on unrecovered injections leave A1_MASK, A2_CHI2, A5_NEIGH and A6_OVERLAP as object columns even after selecting REC. In this environment inversion yields integers −1 and −2, both truthy. My independent reconstruction omitting these four vetoes matches every archived FINAL decision in both splits under both S2 rules. Among 42,194 scale passes I find 120 A1, 21 A2 and 149 A5 flags, 285 distinct rows. EXPID 101160 r8 FIDX 209 PIX 1632 passes despite A1. Pilot has 46 such rows, literal pilot/scale 49/300. No corresponding flagged rows appear among actual A–S target, sky or dip survivors.

After validating nonmissing flags on REC rows and applying Boolean cuts, I obtain 41,909 scale passes, or 41,913 also moving A4/S2 to PK. Holding PIX fixed for comparison gives the following results.

| Scale quantity | Archived | Corrected |
|---|---:|---:|
| All-host plateau b/r/z | .9591/.6412/.5011 | .9563/.6365/.4981 |
| Pooled cameras, S/N ≥20 | .6545 | .6510 |
| S/N 7.5–8 and 9.5–10 | .3110/.6069 | .3085/.6021 |
| STAR ≥20 through A–S | 2,768/4,125 | 2,752/4,125 |
| Same, through tested labels | 1,265/4,125 | 1,260/4,125 |
| Known, recurrence, coincidence flags | 353/1,185/11 | 352/1,175/11 |

The flags overlap. The archived 1,185 is not an incremental removal after known lines. Only 1,150 recurrent cases remain after that cut (1,140 corrected). The sustained 50%/90% relative flux-bin lower edges remain 7.499 × 10⁻¹⁷ and 3.162 × 10⁻¹⁶ cgs. These are pooled detector diagnostics. The z camera never reaches sustained relative 90%. A plateau conditioned on high S/N does not measure geometric searchable bandwidth.

I independently rematched the line lists and pooled recurrence and checked the corrected file with the authors' script. `inj_fullchain.py:29–58` tests K1/K2, coincidence and recurrence against a fixed pool. It does not redo host multiplicity or pair rejection. K7 is a multiplicative estimate from 164/5,000 random wavelengths, without conditioning on survival, and persistence is omitted. A constant input still has noisy repeat measurements and can fail. Of 4,125 strong STAR trials, 1,069 lack a unique single-visit match in the eligible map (including six unmatched), and none of the matched rows is G <15. No inference about every veto or bright-star final completeness follows. The approximate one-third result is useful with this scope.

The bright run has 38,496 trials, 4,812 per level, 120 nonfinite fluxes, six exposures (116295, 129990, 131447, 134281, 138642, 139637), only one dominant exposure. It favors rich petals and valid interior integer pixels and skips A6 and A3. Recovery at 7/8/10/12/15/20/30/50 is .2830/.4686/.6284/.6750/.7039/.7309/.7307/.7346. The unrounded value at 12 is .674979. Twelve is the first tested level above 90% of the plateau.

## (f) Nominal flux and power

The deepest visit minimizes the median positive forced error separately per camera and ID. Ten times this median includes pixels later vetoed. The 172,550 IDs agree with the map. I verified all 32,477 r rows are STAR with parallax >1 mas. Using distance 1000/parallax in pc, 1 pc = 3.0857 × 10¹⁶ m and flux in W m⁻² equal to 0.001 times cgs, I recover 4πd²F and π(1.2λd/10 m)²F to floating precision. The latter agrees with [Tellis & Marcy, p. 38](https://arxiv.org/pdf/1704.02535).

| TARGETID | pc | r flux cgs | EIRP W | Directed W |
|---|---:|---:|---:|---:|
| 39627855339979458 | 432.33 | 3.374e−17 | 7.546e19 | 1.219e5 |
| 39627949741183788 | 907.20 | 2.113e−16 | 2.081e21 | 3.363e6 |
| 2305843042063513669 | 276.57 | 3.684e−15 | 3.372e21 | 5.449e6 |

In public r1 EXPID 118779, I independently obtained 1.85206, 1.98124 and 2.14847 × 10⁻¹⁶ for IDs 2305843017493272530, 2305843017518418001 and 2305843017518418072, within 0.03% of the archive. I checked b and z summaries against JSON only. Medians at 480/670/880 nm, 3.535/1.739/1.369 × 10⁻¹⁶, 2.017/2.400/3.583 MW, 20.99/37.08/120.39 kW nearby, 1,449/1,154/725 below 100 kW and EIRP 2.432/1.485/1.285 × 10²¹ W agree. Samples are 32,487/32,477/32,594 with nominal median 586 pc and selected median duration 602 s. A 15-minute shorthand misses substantial variation. Keep the qualifications about aiming, exposure, searchable wavelengths, inverse-parallax bias, attenuation and lack of confidence coverage. Rename F90/SNR90 in exports or provide a data dictionary.

## (g) Persistence and plots

The ≥5 expected, ≥3 maximum in every deep repeat, <2 in any for failure and intermediate ambiguous rule works on this sample. The subset gives the following independent repeat S/N values. Same physical fiber and zero saved status hold in all nine visits.

| TARGETID, vacuum Å | Fiber | Expected / maximum / center | Assessment |
|---|---:|---|---|
| 39627803049591059, 8012.0 | 1746 | 6.19 / 5.66 / 5.52 | Credible same-night repeat. The unrelated large 7991 Å excursion compresses the second panel. Discovery forced errors are invalid at +6 to +10 pixels, relevant to a possible red [O II] component. |
| 39627794556128565, 8378.4 | 4867 | 9.86 / 6.70 / 6.70 | Clear between sky lines on adjacent nights. The other visit predates discovery. Parallax 2.443 mas at 2.07σ is weak. High priority. |
| 39627907630369844, 4323.2 | 4760 | 6.50 / 3.43 / 2.77 | Same-night maximum at −2 pixels, rising to 4.6 at −5 outside the window. Broad structure near the G band, width ratio 1.429. A marginal rule pass, poor evidence for a repeated narrow peak. |
| 39628465707682391, 7847.2 | 4574 | 5.37 / 3.94 / 3.67 and 8.47 / 6.80 / 6.80 | Three visits over two nights. Variable continuum and nearby sky structure, credible central support. High priority. |

The reported discovery S/N, G, EW and repeat values agree to the stated precision allowing for float16 storage. The DR1 file gives 77 single visits, three doubles and one triple by line. The search covers main programs by ID and silently skips failed downloads. It records status without filtering it. Say “one visit found” and retain a fetch manifest. `summarize.py` exports everything except NOT_PERSISTENT where it should explicitly allow only PERSISTENT and UNTESTED. No ambiguous stellar row affects either final list here.

Selection inflates discovery flux, the five correlated samples incur a trials effect, and same-fiber residuals can recur. Fit a common centroid and line flux against templates, check both [O II] components and masking, and obtain different-fiber or independent spectra. Show quality masks and common-scale zooms. The three summary figures convey the main trends. Replace “after all vetoes” in the detector figure and mark zero counts as upper bounds on the logarithmic G plot.

## (h) Prior art

The qualified “not found in our search” is reasonable for the precise combination of random main-survey tiles across target types, primary single-exposure DESI search and contemporaneous sky reference. I checked public manuscripts and project status directly and searched for DESI, SDSS and LAMOST optical laser searches. This is not proof of priority.

* Norton's [survey manuscript](https://github.com/CharlesCNorton/seti-tools/blob/main/papers/survey_lasers/survey_lasers.tex) includes 7,705 nearby DESI stars with coadd and exposure checks. The 4,749 singletons reached peak lists. His [SDSS manuscript](https://github.com/CharlesCNorton/seti-tools/blob/main/papers/sky_fibres/sky_fibres.tex) searches 381,943 sky spectra with recurrence, dips and exposure tests. Credit is adequate.
* [trimcrae/Seti](https://github.com/trimcrae/Seti/blob/main/STATUS.md) reports 167/167 measured and a galaxy explanation for the last case. Update the stale partial-run notes and cite pinned revisions.
* [Wang et al.](https://arxiv.org/abs/2311.05476) stack DESI sky spectra in galaxy frames. [Borra & Trottier](https://arxiv.org/abs/1610.03031) examine SDSS periodic modulation. [Zuckerman et al.](https://arxiv.org/abs/2301.06971) provide a useful stellar-template precedent. The [Galactic Centre field search](https://arxiv.org/abs/2208.13561) explicitly included continuous **and** pulsed light. Correct §8. I found no support for the alleged Marcy SDSS/LAMOST or Zhang laser searches.

## (i) Numerical and reproducibility corrections

The checks above account for the scientific tables and thresholds. Additional discrepancies and scope issues follow.

* The minimum is 183.534 s, rounding to 184, with median 960.860 and maximum 1807.731. Say “among the five highest” for ranks 1, 5 and 3. The 89/62/69 s, median 26 and sky magnitudes 18.52/18.98/18.42 versus 19.39 agree. Bright width ratio 0.904913 rounds directly to 0.90. The nearby samples are **507/508/508**.
* §1 and A4.4 conflate denominators. Metadata b counts give 1,001,833 targets and 159,819 sky. The 236,840 stellar spectra come from the last camera saved per petal, with 1,000,197 eligible targets and 159,395 sky there. Twenty-five exposures list missing inputs. Camera totals exist for 244 exposures, individual status histories do not. Ten primary pre-K7 rows have K7_NEXP=0, all GALAXY. All 81 final rows join eligible maps. Two are parallax-admitted non-STAR (one GALAXY and one QSO). The summary's 170 GAL/QSO lines overlap stellar selection, leaving 168 disjoint. Use “stellar-selected” and define counts by line, spectrum and ID.
* §2's 36 count is lines, as above. Pilot 4/15,982 scales to 25.92 (7.06–66.36) for 103,558. Commit 8ae6155 has 18,665, of which 18,204 are K1 and **18,269** either (97.88%), leaving 396. REPORT is correct, A3 and STATUS need historical errata. Current pooled-mask pilot gives 17,866 and four final stellar lines versus eight historically. The tune JSON now covers 249 exposures.
* §3's archived 10–30 bins actually span .3417–.3517 and .3305–.3401 after the assumed K7 factor. Quote approximately .34–.35 and .33–.34. The injection corrections above supersede the precise values. The historical pilot plateau with explicit Boolean flags is .6765 overall. The 58 MB subset totals 60,072,485 bytes (57.3 MiB).
* §5's claim of unknown faint parallax significance ignores the supplied Gaia table. The same-fiber nominal 0.02 uses the random baseline and includes same-object repeats. The JSON plug-in probabilities remain, including zeros by subtraction and 0.509 outside the three, despite the response. Replace them with the actual conditional line tests.
* §10 overstates Stage A. It consumes archived K7-null and EW inputs, omits Gaia, bright trials and the DR1 search, and does not compute the quoted conditional tests. It overwrites neighbor results with missing values without full arrays. The literal replay adds a strength block using only 80 matched primary measurements for 88 lines. Keep these outputs separate. Stage zero skips existing metadata and queues only 233 from scratch on the first call. Provide an explicit 249-ID manifest and missing-file policy. Do not rely on glob order for seeded K7 sampling. Replace nonstandard NaN JSON with null. README's history text file is absent in this tree, though git history is present.

## (j) Release hygiene

The [DESI acknowledgment requirements](https://data.desi.lbl.gov/doc/acknowledgments/) are substantively met, including release citation, funding text and changes. Gaia/DPAC and licensing are present. Contrary to the change statement, local [exposures](https://data.desi.lbl.gov/public/dr1/spectro/redux/iron/exposures-iron.csv) and [tiles](https://data.desi.lbl.gov/public/dr1/spectro/redux/iron/tiles-iron.csv) CSVs compare byte-identically to public originals. Identify these exceptions.

I found no obvious secrets or machine paths in the science files checked. The package is identifiable through author name, ORCID, repository handle and git noreply metadata. Retain authorized scholarly attribution and omit private history, environments, caches and audit products from a public archive. The AI disclosure clearly distinguishes AI work from human peer review. I cannot independently certify the model identity, supervision or SIMBAD outage. I found no affirmative technosignature claim.

## Required fixes

1. **FATAL — Correct the release's completeness claim.** README says “Through every veto”, PRIOR_ART claims full-chain calibration, and REPORT §3 uses the same description. The measurements stop short. State the tested stages, STAR trial distribution and indirect K7 assumption everywhere, or run a genuine repeated-source end-to-end calibration. Remove the full-chain novelty claim. A scoped partial estimate suffices.
2. **NON-FATAL — Repair injection flags and regenerate affected products.** Validate and cast REC-row flags to Boolean before inversion, assert no vetoed pass, test recovered centers and update both S2 outputs. The measured impact is small and the catalogue is unaffected.
3. **NON-FATAL — Align interpretation and counting.** Report repeat opportunity and pre-persistence counts, the STAR-only faint comparison, partial sky control, mixed denominators and marginal blue repeat. Soften the README's causal language and qualify the pooled registration.
4. **NON-FATAL — Correct the numerical, provenance, figure, literature and replay issues in (a)–(j).** Preserve historical snapshots with errata and protect Stage B products on an archive-only rerun.

VERDICT: REVISE
