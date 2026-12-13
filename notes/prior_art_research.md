# Prior art: searches of optical spectra for unresolved narrow emission lines (CW laser beacons)

Checked 2026-12-12. Sources read: arXiv full texts (PDF text extracted locally) and abstract pages, the
arXiv API, Crossref metadata for journal citations, and public GitHub repositories. ADS was not queried
directly. Journal citations below come from Crossref unless marked "arXiv only".

Convention warning: papers convert a line-flux threshold to laser power in different ways.
Tellis & Marcy use beam footprint A = pi (1.2 lambda d / D)^2. Norton (seti-tools) uses
P = F d^2 (lambda / 10 m)^2. Fields & Goodman use a 1.22 lambda/D cone and add QE. These differ by a factor
of about 4 to 5 for the same flux. All assume a diffraction-limited 10 m transmitter aimed at Earth.
Before comparing kW numbers, re-derive them from the quoted flux (W m^-2 or erg s^-1 cm^-2) with one formula.

---

## 1. Keck HIRES, Berkeley group (the core of the published literature)

### 1a. Reines & Marcy 2002
- **Citation:** A. E. Reines & G. W. Marcy, "Optical Search for Extraterrestrial Intelligence: A Spectroscopic
  Search for Laser Emission from Nearby Stars", PASP 114, 416-426 (2002). arXiv:astro-ph/0112479;
  DOI 10.1086/342496. https://arxiv.org/abs/astro-ph/0112479
- **Data:** 577 FGKM main-sequence stars (California Planet Search), about 20 spectra per star over 4 yr,
  about 12,500 Keck/HIRES spectra. Searched 4000-5000 A (the iodine-free part).
- **Resolution:** R about 70,000 (5 km/s). A laser line falls in about 2.3 pixels.
- **Detection criteria:** spectra differenced against a per-star reference in 40-pixel chunks. A candidate is a
  6-sigma spike. Cosmic-ray rejection: pixels next to the peak must hold at least 30% of the central spike's
  photons (an instrumental-width test). **Persistence:** candidates from all ~20 spectra of a star are
  histogrammed in wavelength segments and tested against a Poisson model of cosmic-ray hits, so an excess at one
  wavelength flags the star.
- **Sensitivity:** threshold about 3% of the continuum. P > 50 kW for a 10 m diffraction-limited beam (about
  0.01 arcsec) for a representative Sun-like case.
- **False positives / results:** 45 stars showed an excess of hits. About 200 raw CCD images were inspected. The
  best case (HD 29528, 3 hits at 4307.31 A, chance probability 1.2e-7) was a CCD flaw. A B-star taken the same
  night showed the same pixel. Natural emission was seen in flare stars. No laser lines.
- **Relevance:** the first use of repeat-exposure statistics to reject cosmic rays. It is the closest published
  analogue of a per-exposure persistence test.

### 1b. Tellis & Marcy 2015
- **Citation:** N. K. Tellis & G. W. Marcy, "A Search for Optical Laser Emission Using Keck HIRES",
  PASP 127, 540-551 (2015). arXiv:1504.03369; DOI 10.1086/681966. https://arxiv.org/abs/1504.03369
- **Data:** 2796 stars (1368 Kepler Objects of Interest plus CPS stars), 14,380 HIRES spectra (2004-2014).
  Searched the **off-star part of the slit** (2-7 arcsec from the star) on raw 2-D CCD images.
- **Resolution:** R = 60,000. Coverage 3640-7890 A.
- **Detection criteria:** 2-D Gaussian PSF fit, S/N >= 7 (about 100 photons), reduced chi^2 < 2.5 (lenient
  chi^2 < 10 at S/N > 10). Narrower than the instrumental profile means rejected. Sky lines: compared against an
  OH/O2 night-sky catalogue, with a 2-D Gabor filter for sky-line edges. Recurrence across exposures used to
  find instrumental artefacts.
- **Injection-recovery:** synthetic PSF dots injected into real images. At S/N = 7, 99% recovered with
  chi^2 0.7-2.0, about 0.1 false positive per observation.
- **Sensitivity:** about 0.44 photons m^-2 s^-1 (1 min exposure) to 0.010 photons m^-2 s^-1 (45 min).
  Equivalent to about 90 W at about 100 ly (nearby CPS stars) and about 1 kW at about 1000 ly (Kepler stars),
  10 m diffraction-limited transmitter.
- **False positives / results:** 15,604 initial candidates, 8 after visual cuts, 0 after re-inspection (detector
  defects, ghosts, second-order UV, one planetary nebula). No lasers.

### 1c. Tellis & Marcy 2017
- **Citation:** N. K. Tellis & G. W. Marcy, "A Search for Laser Emission with Megawatt Thresholds from 5600 FGKM
  Stars", AJ 153, 251 (2017). arXiv:1704.02535; DOI 10.3847/1538-3881/aa6d12. https://arxiv.org/abs/1704.02535
- **Data:** 67,708 HIRES spectra of 5600 stars (CPS Aug 2004 - Mar 2016, plus about 1100 KOIs brighter than
  Kp = 14.2 and about 350 fainter multi-planet KOIs). Light within about 0.5 arcsec of the star (a few to tens
  of au).
- **Resolution:** R = 60,000. FWHM 4.3 pixels (0.022 A at 5000 A). Coverage 3640-7890 A.
- **Detection criteria:** at least 3 consecutive pixels above T = (90th-percentile continuum) + 6 x MAD
  (N_mad = 6 chosen to give about 1 false positive per 500 observations). Below 100 photons/pixel the threshold
  was raised to require peaks above the whole continuum. Known stellar and night-sky wavelengths excluded
  (Keck sky-line list). Cosmic rays: lenient spatial-profile chi^2 < 25, then by-eye inspection of the raw 2-D
  image (tracks, single hot pixels, profiles narrower than the PSF). Iodine-cell orders (4950-5600 A) are
  heavily compromised.
- **Injection-recovery:** Gaussian lines (FWHM 4.2 px), 10 per order, 40 flux levels, 40 repeats, 3 iodine and
  3 no-iodine spectra per type (F, G, K, M, Kepler). 480,000 injections per order per class. 80% completeness
  threshold reported in continuum units (Fig. 3). About 50% of continuum in iodine orders. Faint blue orders need
  a peak above the continuum.
- **Sensitivity (physical):** flux-density thresholds about 1e-15 W m^-2 A^-1 (F: about 1e-14 in the near-UV down
  to below 1e-15 at 7800 A; G: 3.4e-15 to 0.2e-15; K: 2.6e-15 to 0.2e-15; M: 0.1e-15 to 0.8e-15).
  Laser power for a 10 m launcher: **3 kW to 13 MW** depending on spectral type and wavelength. F5: 2-13 MW
  (blue/UV), 2-6.5 MW longward of 5000 A. M dwarfs: 1-120 kW. Thresholds are said to be roughly distance-independent
  because exposure times were set for constant S/N.
- **False positives / results:** 5023 algorithm candidates. 2356 left after removing reduction artefacts and ghosts
  (rejected by their recurrence at fixed pixels). 1575 of those were cosmic rays, gamma rays or muons. The rest
  were stellar emission (chromospheric, flare stars such as YZ CMi Si I 3905.5 A). The KIC 8462852 candidate was
  a saturated particle hit. No lasers. Claim: rules out more than 0.1% of warm Earth-size planets in the sample
  beaming lasers at Earth.

---

## 2. Other Marcy works (2021-2026)

None of these searches SDSS, LAMOST or DESI. **No Marcy paper on SDSS/LAMOST laser lines was found**
(arXiv author search "Marcy AND laser" returned only the items below).

- **Proxima Cen:** G. W. Marcy, "A search for optical laser emission from Proxima Centauri", MNRAS 505,
  3537-3548 (2021). arXiv:2102.01910; DOI 10.1093/mnras/stab1440. 107 HARPS spectra (R = 115,000, 3781-6913 A,
  2004-2019) plus 95 comparison-star spectra. 57 spectra show **equally spaced "spectral combs"**. They are
  technological but are ghosts of an interferometric etalon in the instrument, Doppler-corrected as if from
  Earth and seen in other stars. Sensitivity 20-120 kW (10 m launcher, 1.3 au field). Lesson for any survey
  search: instrument ghosts can look exactly like a beacon. Test the same pixel in other stars.
- **Alpha Cen AB:** G. W. Marcy, "A search for optical laser emission from Alpha Centauri AB", MNRAS 516, 2938
  (2022). arXiv:2211.11756. 15,362 HARPS spectra (2004-2018). Threshold 10% of continuum (a "10 sigma"
  choice), 3850-6900 A. 8 candidates, all narrower than the instrumental FWHM (0.060 A), so rejected. Sensitivity
  1.4-5.4 MW (Alpha Cen B), 3x higher for A.
- **Solar gravitational lens foci:** Marcy, Tellis & Wishnow, "Laser communication with Proxima and Alpha
  Centauri using the solar gravitational lens", MNRAS 509, 3798-3814 (2021). arXiv:2110.10247;
  DOI 10.1093/mnras/stab3074. About 88,000 + 47,000 one-second exposures, 380-950 nm, pulses and continuous
  emission. Claims sensitivity to about 100 W. None found.
- **Galactic Centre:** Marcy, Tellis & Wishnow, "A search for monochromatic light towards the Galactic Centre",
  MNRAS 515, 3898-3910 (2022). arXiv:2208.13561; DOI 10.1093/mnras/stac1933. 0.28 m Schmidt telescope plus
  objective wedge prism, R about 100 (20-100 A), 34,800 one-second exposures over about 140 deg^2. Thresholds
  about 60 MW at 100 ly and 6000 MW at 1000 ly (1 s, 10 m launcher). None found.
- **Galactic Plane:** Marcy & Tellis, "A search for transient, monochromatic light from the Galactic plane",
  MNRAS 520, 2121-2137 (2023). arXiv:2301.01230; DOI 10.1093/mnras/stad227. 8864 one-second exposures, R about 100.
  About 180 GW pulses. Follow-up 6-deg swath: arXiv:2405.13246 (2024, arXiv only as checked), about 70 GW at
  1 kpc. None found.
- **Review / argument paper:** G. W. Marcy, "Extraterrestrial Silence within 100 Light Years Despite Earth's
  Detectable Biosphere", arXiv:2612.12114 (submitted 2026-12-07). Adopts a 32 MW, 500 nm, 10 m beacon, giving
  about 7,700 photons m^-2 s^-1 at 100 ly. Cites the Keck 6000-star search, HARPS (Fields & Goodman) and
  historical objective-prism surveys. **It does not cite any SDSS, LAMOST or DESI laser search.**
- Proxima paper mentions "Tellis et al. 2021, in preparation" (O, B, A stars). No such publication was found.

---

## 3. "Zhang et al." LAMOST laser search: not found

Searches of arXiv (abstract: laser AND LAMOST; technosignature AND spectra), Crossref and web search (several
phrasings, including RAA) found **no peer-reviewed or arXiv LAMOST laser-line / technosignature spectral search
by a Zhang or anyone else.** Related items:
- T.-J. Zhang's group (Beijing Normal) publishes FAST radio SETI and a "chemical technosignature" search in
  polluted white dwarfs (Huang, Tao & Zhang, arXiv:2605.29811). Not optical laser lines.
- Penn State SETI Symposium 2025 poster (Y. Zhen): Tc-enrichment search in LAMOST DR5 AFGK spectra (absorption,
  "exo-radioactive waste"). https://sites.psu.edu/setisymposium2025/agenda/poster-abstracts/
- The only LAMOST laser-line search found is unrefereed (Norton, seti-tools, Section 4c).
- The Zhang citation in the brief may be a mis-memory. Treat it as unverified.

---

## 4. DESI / SDSS / LAMOST: survey-scale work (the direct competitors)

### 4a. Peer-reviewed DESI work touching narrow lines (not technosignature searches)
- **DESI sky-fibre narrow-line search (dark-matter decay):** H. Wang, D. J. Eisenstein et al., "A Spectroscopic
  Search for Optical Emission Lines from Dark Matter Decay", Phys. Rev. D 110, 103007 (2024). arXiv:2311.05476;
  DOI 10.1103/PhysRevD.110.103007. Stacks 80,472 DESI sky-fibre spectra near BGS galaxies and 40,659 near LRGs,
  plus about 437,500 faint background-galaxy spectra, at 5-20 arcsec offsets. Finds no unidentified line.
  5-sigma limit about 1e-19 erg s^-1 cm^-2 arcsec^-2, 2000-9000 A (rest). Notes that a real signal could be
  partly removed by sky subtraction. **This is the best published characterisation of the DESI sky-fibre
  narrow-line floor.** It is a stack, not per-fibre or per-exposure.
- **DESI anomaly detection:** C. Nicolaou et al., "Identifying Anomalous DESI Galaxy Spectra with a Variational
  Autoencoder", MNRAS 547, stag010 (2026). arXiv:2506.17376; DOI 10.1093/mnras/stag010. About 200,000 DESI
  spectra (galaxies, QSOs, stars). Anomalies split into artefacts and physical oddities. Not a narrow-line
  or technosignature search.
- Y. Liang, P. Melchior et al., "Outlier Detection in the DESI Bright Galaxy Survey", arXiv:2307.07664 (2023).
  EDR BGS, autoencoder plus normalizing flow. Finds many stars misclassified as galaxies.
- V. Torres-Gomez et al., "Quality Assessment of Spectroscopic Data Reduction Pipelines Using AI: Scrutinizing
  DR2 from DESI", arXiv:2606.21035 (2026). UMAP + FoF on 58.3M DR2 spectra. 1.1M outlier candidates. Of 391
  inspected, 66.8% show reduction or calibration artefacts and only 4.1% carry a pipeline quality flag. Useful
  warning: the DESI ZWARN / quality flags miss most artefacts.
- P. Clark et al., ECLEs in DESI EDR, MNRAS (2026), arXiv:2601.20964. Narrow coronal lines, not technosignatures.
- Infrastructure: Guy et al. 2023, "The Spectroscopic Data Processing Pipeline for DESI", AJ, DOI
  10.3847/1538-3881/acb212, arXiv:2209.14482 (3600-9800 A, R = 2000-5000, 5000 fibres, 30 CCDs). DESI
  Collaboration, "Data Release 1 of DESI", arXiv:2503.14745 (18.7M objects; about 4M stars).

### 4b. Older SDSS ETI-motivated work
- E. F. Borra, "Searching for Extraterrestrial Intelligence Signals in Astronomical Spectra, Including Existing
  Data", AJ 144, 181 (2012), DOI 10.1088/0004-6256/144/6/181. Proposes Fourier search for periodic spectral
  modulation (pulse trains). Not narrow lines.
- E. F. Borra & E. Trottier, "Discovery of Peculiar Periodic Spectral Modulations in a Small Fraction of
  Solar-type Stars", PASP 128, 114201 (2016), arXiv:1610.03031, DOI 10.1088/1538-3873/128/969/114201. Fourier
  analysis of about 2.5M SDSS spectra. 234 stars (F2-K1) share a period.
- Rebuttals: H. Isaacson et al. (incl. Marcy), "BL: No Evidence of Claimed Periodic Spectral Modulations",
  PASP (2019), arXiv:1812.02258, DOI 10.1088/1538-3873/aaeae0. APF re-observation of 3 stars finds no signal.
  M. Hippke, "Periodic Spectral Modulations Arise from Non-random Spacing of Spectral Absorption Lines", PASP
  (2019), arXiv:1901.00523, DOI 10.1088/1538-3873/aafbac.
- **SDSS "unidentified emission line" catalogue:** none found. General SDSS outlier work: Baron & Poznanski 2017,
  "The weirdest SDSS galaxies", MNRAS 465, 4530, arXiv:1611.07526 (unsupervised random forest, about 2M DR12
  galaxy spectra). Not narrow-line or stellar.
- **LAMOST anomalous spectra:** Škoda et al. arXiv:1612.07549 (LOF on DR1: mostly artefacts); arXiv:2107.02337
  (LOF on more than 3M DR5 AFGK spectra, 3,627 outliers); Yang et al. arXiv:2303.09836 (about 638k DR5 "Unknown"
  spectra clustered into 13 types, including splicing problems). None targets unresolved single lines.

### 4c. Unrefereed public projects that already search SDSS / DESI / LAMOST for laser lines (IMPORTANT)
These are GitHub repositories, not papers. They are not peer-reviewed, and they are recent and active. Any
novelty claim must take them into account.

1. **C. C. Norton, `seti-tools`** (https://github.com/CharlesCNorton/seti-tools; created 2026-10-17, last push
   2026-10-29). Two LaTeX manuscripts in `papers/`, not found on arXiv (title search, 2026-12-12):
   - *"A search for laser lines in five large spectroscopic surveys of nearby stars"*
     (`papers/survey_lasers/survey_lasers.tex`). Gaia DR3 RVS (2363 stars), GALAH DR4 (621), APOGEE DR17 (3370
     stars, 14,178 visits), **DESI DR1 (7705 stars within 100 pc, 360-982 nm)** and **LAMOST DR10 MRS (14,400
     stars, 35,179 observations)**. Method: each spectrum is modelled as a non-negative combination of its most
     similar survey spectra. Emission-like residuals are compared with absorption-like residuals (a sign-flip
     null). k = 5 sigma for DESI. **DESI candidates are checked exposure by exposure.** Result for DESI: 1091
     stars with 3 or more exposures and 1878 two-exposure coadds match the null. Every peak was a cosmic ray, a
     corrupt exposure, an OH residual, or a telluric or WD-Paschen mismatch. **4749 single-exposure stars (62%)
     were left unsearched** for lack of a second exposure. DESI median threshold 2.1e-16 erg s^-1 cm^-2 per
     camera, which is about 5 kW at the median star through 10 m (their convention), 300 W within 20 pc, 5 W at
     3.6 pc. Thresholds are stated as nominal. Injection recovery (from their UV search) reaches 90% at 3-5x
     nominal. LAMOST MRS: 12,261 unresolved 6-sigma spikes, 110 persist in two exposures, 19 left, all 1-2 px wide
     against a 5.6-6.5 px instrumental FWHM (detector pixels). Threshold 3e-15 erg s^-1 cm^-2, about 6e4 W.
   - *"Lines in the blank sky: a search of the SDSS sky fibres for laser emission, and the galaxies behind them"*
     (`papers/sky_fibres/sky_fibres.tex`). **381,943 SDSS DR17 BOSS/eBOSS sky-fibre spectra on 3853 plates**,
     3600-10400 A, R about 2000. Matched filter at 6 sigma, off airglow, instrument-narrow, absent from the plate's
     other sky fibres. Uses absorption-like dips as the null. 762 of 3217 clean peaks recur in the same fibre
     (detector). 156 fibres show multi-line galaxies (154 galaxies, z = 0.02-1.07). At 8 sigma: 485 peaks vs 336
     dips. **Per-exposure: 359 peaks and 241 dips hold through the frames. Net of counterparts, 202 persistent
     peaks vs 253 persistent dips** (no excess). Median 8-sigma line flux 8e-17 erg s^-1 cm^-2 (37 W at 10 pc,
     3.7 kW at 100 pc, their convention). 0.68 recovery. Fewer than about 850 such transmitters per deg^2 over the
     0.093 deg^2 covered. **This is a worked sky-fibre false-positive budget for SDSS, but not for DESI.**
2. **`trimcrae/Seti`** (https://github.com/trimcrae/Seti; created 2026-06-28, **last push 2026-12-12**, an
   agent-run multi-channel search). Channel "Narrow lines": blind unresolved-line search in **SDSS-DR17 and
   DESI-DR1 via SPARCL**. `results/spectra/summary.json`: 10,500 SDSS-DR17 STAR spectra searched, 191 candidates.
   Rejection counts include resolved_line 39,269, oversubtraction 6,836, recurrent artefact 2,649, sky residual
   237, cosmic ray 88. Completeness 0.34 at 8 sigma to 0.61 at 50 sigma. Triage: 350 to 167 survivors (112 emission,
   55 absorption). Its "SPECTRA-PERSIST" stage (STATUS.md, 2026-09-22) re-measures survivors **in individual SDSS
   exposures and DESI cframes**, with an offset-null estimator. As of the last summary it was incomplete and
   uncalibrated: 62 of 141 spectra, 6 "persistent unidentified" lines, all M-dwarf / 6400-8600 A region where its
   OH list has gaps. These are not claimed as detections. Coverage of DESI in that channel looks thin (2 DESI
   survivors, both Balmer H11/H12).

### 4d. Other archival high-resolution searches
- **HARPS archive:** B. Fields & J. C. Goodman, "A 2821 Star Optical SETI Survey using ESO HARPS archival data",
  arXiv:2508.08628 (2025; no journal DOI found in Crossref on 2026-12-12). R = 115,000. One spectrum per star.
  At least 4 consecutive pixels above 3.5 sigma (up to 60 px wide). Airglow masked within 1 A of bright lines,
  then checked against the Hanuschik 2003 atlas. 285 peaks, 8 follow-up targets, 1,835 more observations searched.
  No repeats at the same wavelength. **4 of 7 surviving candidates appear in other stars the same night in the
  telescope frame, an unknown terrestrial source.** 3 unexplained (2 M dwarfs, 1 red giant). Example sensitivity:
  about 700 W for the GJ 317 candidate (15.2 pc, 900 s). No injection-recovery grid.
- **Breakthrough Listen / APF:**
  - D. Lipman et al., "BL: Searching Boyajian's Star for Laser Line Emission", PASP 131, 034202 (2019).
    arXiv:1812.10161; DOI 10.1088/1538-3873/aafe86. 177 APF spectra, 374-970 nm, R about 100,000. 2-D Gaussian
    fits. Spectral FWHM 2.36-3.53 px. Spatial FWHM from 3.23 px (cosmic-ray cut) to 5.77 px (airglow cut, since
    airglow fills the slit). 20,000 injections into 20 raw frames: 98.3% recovered at SNR 20. About 24 MW at
    1470 ly. All candidates explained (cosmic rays, stellar lines, airglow).
  - A. Zuckerman et al., "BL: A Laser Search Pipeline for the Automated Planet Finder", AJ 165, 114 (2023).
    arXiv:2301.06971; DOI 10.3847/1538-3881/acb342. 1983 spectra of 388 stars. SpecMatch-Emp residuals (an
    empirical-template subtraction). 6 x AMD threshold. Gaussian-profile MSE test calibrated by 25,000 injections.
    Mt Hamilton sky-line catalogue (266 lines). **Persistence required across 3 or more same-night exposures.**
    84 kW at the median distance (78.5 ly). No convincing candidates.
- **Near-IR:** HPF/HET commensal pipeline (A. Nielsen, PSU SETI Symposium 2025 poster). 14 spectra of TOI-5205.
  Injection with LFC-shaped lines. About 0.5-3 MW in Z/Y/J.
- **Pulsed photometric OSETI (context only):** Stone et al. 2005, "Lick Observatory Optical SETI: Targeted Search
  and New Directions", Astrobiology 5, 604, DOI 10.1089/ast.2005.5.604. Photon-counting pulses, not spectra.

---

## 5. Reviews and context
- J. T. Wright, "SETI in 2020", arXiv:2107.07512; Wright et al., "SETI in 2022", arXiv:2410.08253. Annual
  bibliographies. Optical SETI covered as one category.
- NASA Technosignatures Workshop report (2018), arXiv:1812.08681.
- C. Vidal et al., "The Search for Technosignatures: a Review of Possibilities", arXiv:2605.21093 (2026).
  Highlights anomaly detection as an agnostic strategy.
- M. Hippke, "Interstellar communication. X. The colors of optical SETI", arXiv:1804.01249 (2018), for
  wavelength choice.
- S. Croft, "The Robots are Coming: AI Searching for ETI", arXiv:2610.04449 (2026). Not read in full.
- **2024-2026 ML searches for monochromatic lines in survey spectra:** none found in the peer-reviewed
  literature. ML anomaly work in DESI/SDSS/LAMOST (Section 4a/4b) is not targeted at unresolved single lines.

---

## 6. Sky-line and spurious-feature lists for masking
- **UVES sky atlas:** R. W. Hanuschik, "A flux-calibrated, high-resolution atlas of optical sky emission from
  UVES", A&A 407, 1157-1164 (2003), DOI 10.1051/0004-6361:20030885. About 3100-10400 A, R about 45,000, with line
  lists (used by Fields & Goodman). The default for faint OH/O2/Na lines.
- **Osterbrock et al. Keck HIRES night-sky atlases:** PASP 108, 277 (1996), DOI 10.1086/133722 (OH and O2); PASP
  109, 614-627 (1997), DOI 10.1086/133920 (OH, to about 1 micron); PASP 110, 1499-1510 (1998), DOI 10.1086/316272
  (faint OH v'=10, 17-OH, 18-OH lines).
- **ESO SkyCalc / Cerro Paranal sky model:** Noll et al., A&A 543, A92 (2012), DOI 10.1051/0004-6361/201219040.
  A model airglow line list, including the red/near-IR OH bands where hand lists have gaps.
- **Rousselot et al. 2000** (A&A 354, 1134) for near-IR OH (DOI not verified here).
- **SDSS residual-sky features:** Wild & Hewett, "Peering through the OH forest", MNRAS 358, 1083-1099 (2005),
  DOI 10.1111/j.1365-2966.2005.08844.x. PCA removal of residual sky in SDSS. Their analysis shows where SDSS
  sky-subtraction residuals concentrate. SDSS also sets per-pixel mask bits (e.g. BRIGHTSKY) in the spec files.
- **Empirical recurrent-wavelength masks (recommended):** both GitHub projects found that the largest
  false-positive class is the same wavelength or pixel recurring across unrelated spectra (SDSS sky fibres: 762 of
  3217 peaks. trimcrae: "recurrent_artifact" 2,649). Build the mask from the data, e.g. a histogram of candidate
  wavelengths in the observatory frame across all sky fibres and all targets per night/tile/camera. Fields &
  Goodman's same-night, telescope-frame coincidences and Marcy's HARPS etalon combs show why.
- **DESI-specific:** the DESI pipeline sky model (Guy et al. 2023) is fitted per exposure from the sky fibres.
  Its residuals are available per exposure in the `sky` and `cframe` files. No published DESI spurious-line list
  was found. The Wang et al. 2024 sky-fibre stacks are the nearest published residual characterisation.

---

## 7. Conclusions

**(a) Most comparable prior search to a DESI DR1 single-exposure narrow-line search.**
- *Peer-reviewed:* none uses DESI or any low-resolution (R about 2000-5000) fibre survey for laser lines. The closest
  in design is **Zuckerman et al. 2023 (APF)**: template residuals, injection-calibrated, with persistence
  required across same-night exposures. Next is **Tellis & Marcy 2017**: the largest sample (5600 stars, 67,708
  spectra), with full injection-recovery and the reference sensitivity table. Reines & Marcy 2002 pioneered
  multi-exposure Poisson persistence. For the sky-fibre component, the only peer-reviewed DESI analogue is
  **Wang et al. 2024 (PRD)**, which stacks sky fibres and finds no unidentified line.
- *Unrefereed but directly overlapping:* **Norton's "five surveys" manuscript (DESI DR1, 7705 stars within 100 pc,
  per-exposure vetting)** and **Norton's SDSS DR17 sky-fibre search (381,943 sky spectra, per-exposure
  persistence, peak vs dip null)**, plus the in-progress **trimcrae/Seti** SDSS-DR17/DESI-DR1 SPARCL search with
  per-exposure follow-up. These are the closest to the planned project and must be cited or acknowledged.

**(b) What would be genuinely new (stated as "not found in our search", 2026-12-12).**
- Not found: any **peer-reviewed** laser-line search of DESI, SDSS or LAMOST spectra. The first refereed DESI DR1
  laser-line search appears to be open, but unrefereed versions exist publicly (Section 4c). "First DESI search"
  should not be claimed without that caveat.
- Not found: a search of **DESI single exposures as the primary unit** across the whole DR1 stellar sample (or all
  targets). Norton used coadds plus per-exposure vetting, limited to 7705 stars within 100 pc, and explicitly left
  the 4749 single-exposure stars unsearched.
- Not found: a **DESI sky-fibre false-positive budget at the single-fibre, single-exposure level** (Wang et al. stack
  sky fibres; Norton did the per-fibre budget for SDSS only). Using DESI sky fibres as an empirical null, with the
  same detector, same tiles and same exposures, would be new for DESI.
- Not found: an **injection-recovery calibration in physical units for DESI** (Norton's DESI thresholds are nominal,
  with completeness taken from a different search).
- Possibly new: combining an absorption-dip sign-flip null with a sky-fibre null and per-exposure persistence in one
  DESI analysis. Norton uses the dip null; nobody found uses both nulls on DESI.

**(c) Best published sensitivity numbers to compare against.**
- Tellis & Marcy 2017 (Keck, R = 60k): flux density about (0.1-10) x 1e-15 W m^-2 A^-1. Times the instrumental
  width of 0.022 A this is a line flux of about (0.2-20) x 1e-17 W m^-2, i.e. about (0.2-20) x 1e-14 erg s^-1 cm^-2.
  Power 3 kW (M dwarfs, red) to 13 MW (F stars, blue), 10 m launcher. M dwarfs 1-120 kW.
- Tellis & Marcy 2015 (off-star slit): 0.010-0.44 photons m^-2 s^-1. About 90 W at 30 pc, about 1 kW at 300 pc.
- Reines & Marcy 2002: 3% of continuum. 50 kW.
- Zuckerman et al. 2023 (APF): 84 kW at 78.5 ly median.
- Marcy 2021/2022 (HARPS): Proxima 20-120 kW; Alpha Cen B 1.4-5.4 MW at 10% of continuum.
- Lipman et al. 2019: 24 MW at 1470 ly.
- Fields & Goodman 2025 (HARPS): about 700 W example (GJ 317), not a survey-wide limit.
- For a low-resolution survey the relevant figure is line flux, not fraction of continuum. Unrefereed DESI
  benchmark (Norton): median 2.1e-16 erg s^-1 cm^-2 per camera (nominal), real completeness 3-5x higher.
  Unrefereed SDSS sky-fibre benchmark: 8e-17 erg s^-1 cm^-2 at 8 sigma, 0.68 recovery. Peer-reviewed DESI
  sky-fibre stack: 1e-19 erg s^-1 cm^-2 arcsec^-2 (a stacked surface-brightness limit, not a point-source
  per-spectrum limit).
- Note that at R about 2000-5000 a laser competes with about 25x more stellar continuum per resolution element
  than at R = 60k. So in continuum units DESI will be much less sensitive than Keck for bright stars. Its advantages
  are sample size (about 4M DR1 stars), faint and distant targets, and sky fibres. Quote limits as line flux and
  as an occurrence-rate bound, not only as kW.
