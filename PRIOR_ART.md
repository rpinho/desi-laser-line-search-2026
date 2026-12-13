# PRIOR_ART — narrow-line (CW laser) searches in optical spectra

Checked 2026-12-12 (arXiv full texts, Crossref, GitHub; ADS not queried directly). Full notes with every
citation: `notes/prior_art_research.md`. "Not found" below means not found in that search, not proof of absence.

## Published (peer-reviewed) searches for continuous laser lines in high-resolution spectra of selected stars (none reports a detection)
| Work | Data | Limit (as published) |
|---|---|---|
| Reines & Marcy 2002, PASP 114, 416 | 577 stars, Keck HIRES R~70k, repeat spectra for CR rejection | ~50 kW; 3% of continuum |
| Tellis & Marcy 2015, PASP 127, 540 | 2796 stars, off-star slit | ~90 W at 30 pc |
| Tellis & Marcy 2017, AJ 153, 251 | 5600 stars, 67,708 HIRES spectra, injection–recovery | 3 kW – 13 MW (10 m launcher) |
| Lipman et al. 2019, PASP 131, 034202 | Boyajian's star, APF | ~24 MW |
| Zuckerman et al. 2023, AJ 165, 114 | 388 stars, APF, same-night persistence, injections | 84 kW at median distance |
| Marcy 2021/22 (HARPS, Proxima/alpha Cen) | targeted | 20–120 kW (Proxima) |
| Fields & Goodman 2025, arXiv:2508.08628 (not refereed) | 2821 stars HARPS | 4 of 7 survivors were same-night terrestrial |

Other optical SETI observables (not continuous narrow lines in spectra of stars): transient/pulsed or field searches,
e.g. the Galactic-centre field search for continuous and pulsed light (arXiv:2208.13561) and a Galactic-plane search for transient monochromatic light
(MNRAS 531, 2669, 2024); periodic spectral modulation in SDSS (Borra & Trottier 2016, arXiv:1610.03031). Their
sensitivity is to different signals; we do not compare limits directly.

The task brief named "Marcy 2021 (SDSS and LAMOST)" and "Zhang et al. (LAMOST)". Neither was found as a laser-line
search of SDSS/LAMOST; Marcy's 2021–26 work is HARPS and prism surveys. We do not cite them as such.

## DESI
- Wang et al. 2024, PRD 110, 103007: stacked ~121k DESI sky-fiber spectra for dark-matter decay lines; no
  unidentified line (surface-brightness limit, not per-spectrum point-source).
- ML anomaly searches in DESI exist; none targets unresolved single lines.

## Unrefereed public work that overlaps directly (must be credited)
- C. C. Norton, `seti-tools` (github.com/CharlesCNorton/seti-tools), draft manuscripts: DESI DR1 7705 stars
  within 100 pc, coadd search with per-exposure vetting, null result, 4749 single-exposure stars left unsearched,
  nominal threshold ~2.1e-16 erg/s/cm2; SDSS DR17 381,943 sky-fiber spectra with per-exposure persistence and a
  peak-vs-dip null (no excess).
- `trimcrae/Seti` (github.com/trimcrae/Seti): agent-run SDSS-DR17/DESI-DR1 narrow-line channel. Its STATUS.md (read by
  our referee on 2026-12-13) reports 167/167 cases measured, the last attributed to a galaxy; no detection claimed.

## What this project adds (stated as "not found in our search"; the ingredients are not new)
1. Single DESI exposures (cframes) as the search unit over a random sample of all main-survey targets (~1e5 pilot
   → ~1e6), not only nearby stars and not coadds.
2. A false-positive budget from DESI sky fibers in the same exposures, same pipeline.
3. Injection–recovery through the detector-level vetoes (A1–S3) in physical line-flux units, per camera, with a
   partial extension through the main A3 labels (not through every rule).
4. Both a sky-fiber null and a sign-flip (dip) null in one DESI analysis.
Not new: the idea, the matched filter, persistence, sky-line masking (Reines & Marcy 2002; Zuckerman 2023; Norton).
At R~2000–5000 DESI is far less sensitive than Keck in continuum units for bright stars; we compare line fluxes.

## Conversion convention
Line flux F to power: we report EIRP = 4 pi d^2 F, and for comparison the Tellis & Marcy convention
(diffraction-limited 10 m transmitter, beam footprint A = pi (1.2 lambda d / D)^2, P = F A).
