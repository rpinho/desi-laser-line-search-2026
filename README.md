# Looking for laser lines in one million DESI spectra (DR1, single exposures)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25151007.svg)](https://doi.org/10.5281/zenodo.25151007)

The question: does any DESI spectrum show an unresolved emission line that no known astrophysics, sky line or detector
effect explains, the kind of line a continuous laser pointed at us would leave?

We searched single exposures, not coadds. A pre-registered random sample of 249 DESI DR1 main-survey exposures gives
1,001,833 target spectra (236,840 of them stars) and 159,819 sky-fiber spectra. Each spectrum went through a matched
filter built from its own line-spread function, then a fixed chain of vetoes. The sky fibers went through the same chain,
and their survivors are the reference for how many false lines to expect.

## What we found

**No compelling evidence of a technosignature.**
- The pre-registered chain leaves 81 unexplained lines on 80 stars. The sky-fiber reference predicts about 19
  (10–33). The excess is real in the data, but it is not a signal:
  - 47 of the 49 candidates on bright stars (G < 15) come from just three backup-program exposures, all among the five
    with the longest effective times. Elsewhere, bright stars give 2 candidates against 1.7 expected, but only after the repeat
    test removed 12 more. We don't know the mechanism. It is tied to those exposures, so an instrumental or
    observing-condition cause seems more likely to us than an astrophysical one, but we have not shown it. Compared
    like for like (single visits only), the other bright spectra give 2 candidates in 2,813.
  - Stars with 15 ≤ G < 20 give 16 candidates against 15.6 expected.
  - The faintest group (G ≥ 20) has 10 candidates against 0.5. Nine are on spectra classified as stars. Background or
    misclassified galaxies are plausible, not proven.
- Four lines repeat in a second exposure. All four are on faint targets and have low S/N; one of them (4323 Å) is
  marginal. They are unexplained narrow-line candidates that need follow-up spectra. We do not call them laser
  candidates.
- We carried injected lines through the detector vetoes and the main labels (known lines, coincidences, recurrence).
  Only about a third of strong injected lines in stars survive, mostly because of the recurrence veto. Persistence and
  the multi-line rules were not simulated, so we don't quote a completeness for the whole chain. The per-star numbers in
  `REPORT.md` are a nominal 10σ detector-level sensitivity, not upper limits.

## What this is and isn't

- **It is not peer-reviewed.** An AI referee checked it in a clean room over three rounds; the last round accepted it with
  no fatal issues (see `referee/`).
- **The split by brightness and by exposure came after the pre-registered result.** It is exploratory.
- **Prior work:**
  - Keck and APF searches of selected stars (Reines & Marcy; Tellis & Marcy; Zuckerman et al.) found no laser lines.
  - C. C. Norton's [seti-tools](https://github.com/CharlesCNorton/seti-tools) already searched nearby DESI stars and
    SDSS sky fibers.
  - [trimcrae/Seti](https://github.com/trimcrae/Seti) runs a related channel.
  - We did not find a search like this one (random targets of all types, single exposures, sky-fiber reference), but
    that is not proof there isn't one. See `PRIOR_ART.md`.

![Candidates per spectrum vs Gaia G](results/fig_rate_vs_G.png)

## Files

- `REPORT.md`: the full write-up. `PRIOR_ART.md`: what exists.
- `FREEZE.md`: pre-registration. `FREEZE_AMENDMENTS.md`:
  - A1–A2 (before target detections were read);
  - A3 (after the pilot, before the scale-up);
  - A4 (post-outcome deviations found by the referee).
- `GIT_HISTORY_WORKING_REPO.txt`: the working repository's commit log with times. It shows order, not proof of what was
  seen when.
- `src/`, `run_all.sh`, `run_s2lit.sh`: code. `results/`: summaries, candidate tables, figures and candidate plots.
- The per-exposure products (peaks, injections, fibermaps, a forced-flux subset) are in the Zenodo archive, not in git.
- `referee/`: referee reports and our responses. `ACKNOWLEDGMENTS.md`: DESI and Gaia credits and licences.

## Credits

- **Data:** DESI Data Release 1 (CC BY 4.0; DESI Collaboration 2026, AJ 171, 285) and Gaia DR3 (ESA/DPAC). Full
  acknowledgments in `ACKNOWLEDGMENTS.md`.
- **How it was made:** AI agents (Claude) did the analysis; I directed it.

License: CC-BY-4.0 for this repository's original code, text and derived tables.
