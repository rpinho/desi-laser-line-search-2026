# Acknowledgments, data licences and citations

## DESI

This work uses DESI Data Release 1 (iron reduction), public under the Creative Commons Attribution 4.0 International
License (https://data.desi.lbl.gov/doc/releases/dr1/). Please cite the data release paper:
DESI Collaboration et al. 2026, "Data Release 1 of the Dark Energy Spectroscopic Instrument", AJ 171, 285
(ADS 2026AJ....171..285D). Please also cite the DESI technical papers relevant to the spectroscopic pipeline
(https://data.desi.lbl.gov/doc/papers/), in particular the spectroscopic pipeline paper (Guy et al. 2023, AJ 165, 144,
arXiv:2209.14482).

Changes made to DESI data (CC BY 4.0, section 3(a)(1)(B)): two DESI metadata tables are redistributed unchanged for
convenience (`data/exposures-iron.csv`, `data/tiles-iron.csv`, from the DR1 iron redux directory); no other DESI file
is redistributed unchanged. The archive holds
products derived from DR1 `cframe`, `sky` and cumulative `redrock` files: per-exposure tables of matched-filter peaks,
injection–recovery records, a subset of fibermap columns merged with redrock Z/SPECTYPE, wavelength grids, and (in
`forced_sub.npz`) matched-filter line-flux and error arrays for a small set of fibers. They were computed by the code in
`src/`.

Required DESI acknowledgment text (https://data.desi.lbl.gov/doc/acknowledgments/):

> This research used data obtained with the Dark Energy Spectroscopic Instrument (DESI). DESI construction and
> operations is managed by the Lawrence Berkeley National Laboratory. This material is based upon work supported by the
> U.S. Department of Energy, Office of Science, Office of High-Energy Physics, under Contract No. DE–AC02–05CH11231, and
> by the National Energy Research Scientific Computing Center, a DOE Office of Science User Facility under the same
> contract. Additional support for DESI was provided by the U.S. National Science Foundation (NSF), Division of
> Astronomical Sciences under Contract No. AST-0950945 to the NSF’s National Optical-Infrared Astronomy Research
> Laboratory; the Science and Technology Facilities Council of the United Kingdom; the Gordon and Betty Moore
> Foundation; the Heising-Simons Foundation; the French Alternative Energies and Atomic Energy Commission (CEA); the
> National Council of Humanities, Science and Technology of Mexico (CONAHCYT); the Ministry of Science and Innovation of
> Spain (MICINN), and by the DESI Member Institutions: www.desi.lbl.gov/collaborating-institutions. The DESI
> collaboration is honored to be permitted to conduct scientific research on I’oligam Du’ag (Kitt Peak), a mountain
> with particular significance to the Tohono O’odham Nation. Any opinions, findings, and conclusions or recommendations
> expressed in this material are those of the author(s) and do not necessarily reflect the views of the U.S. National
> Science Foundation, the U.S. Department of Energy, or any of the listed funding agencies.

## Gaia

This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia),
processed by the Gaia Data Processing and Analysis Consortium (DPAC,
https://www.cosmos.esa.int/web/gaia/dpac/consortium). Funding for the DPAC has been provided by national institutions,
in particular the institutions participating in the Gaia Multilateral Agreement. Gaia DR3: Gaia Collaboration, Vallenari
et al. 2023, A&A 674, A1. Queried through the ESA Gaia Archive TAP service (gaiadr3.gaia_source and
gaiadr3.astrophysical_parameters).

## Software

numpy, scipy, pandas, pyarrow, astropy (Astropy Collaboration 2013, 2018, 2022), astropy-healpix, fitsio, matplotlib.

## Prior work this builds on

See `PRIOR_ART.md`. In particular C. C. Norton's `seti-tools` (github.com/CharlesCNorton/seti-tools) and
`trimcrae/Seti` (github.com/trimcrae/Seti), which searched DESI/SDSS spectra for narrow lines before this work.

## Licences

Code, text and derived tables in this repository: CC BY 4.0 (`LICENSE`). DESI-derived products remain subject to the
DESI DR1 CC BY 4.0 terms above.
