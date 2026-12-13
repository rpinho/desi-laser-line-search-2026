"""Gaia DR3 cross-match of the final stellar candidates (nearest source within 1 arcsec of the DESI target position).
Columns from gaiadr3.gaia_source and gaiadr3.astrophysical_parameters (ESP-ELS class and H-alpha EW, ESP-HS type,
GSP-Phot Teff). Empty ESP fields mean no classification was published, not "no emission".
Writes results/gaia_candidates.csv (source_id kept as a string) and results/gaia_summary.json.
python src/gaia_match.py
"""
import io, json, os, time, urllib.parse, urllib.request
import numpy as np, pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, 'results')
TAP = 'https://gea.esac.esa.int/tap-server/tap/sync'
COLS = ('g.source_id, g.ra, g.dec, g.phot_g_mean_mag, g.parallax, g.parallax_over_error, g.ruwe, g.phot_variable_flag, '
        'g.bp_rp, a.classlabel_espels, a.ew_espels_halpha, a.spectraltype_esphs, a.teff_gspphot')


def query(ra, dec):
    q = (f"SELECT {COLS}, DISTANCE(POINT('ICRS', g.ra, g.dec), POINT('ICRS', {ra}, {dec})) AS sep "
         f"FROM gaiadr3.gaia_source AS g LEFT JOIN gaiadr3.astrophysical_parameters AS a USING (source_id) "
         f"WHERE 1 = CONTAINS(POINT('ICRS', g.ra, g.dec), CIRCLE('ICRS', {ra}, {dec}, {1/3600})) ORDER BY sep")
    data = urllib.parse.urlencode(dict(REQUEST='doQuery', LANG='ADQL', FORMAT='csv', QUERY=q)).encode()
    for k in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(TAP, data=data), timeout=60) as r:
                return pd.read_csv(io.BytesIO(r.read()), dtype={'source_id': str})
        except Exception:
            time.sleep(5 * (k + 1))
    raise RuntimeError('Gaia TAP failed')


def main():
    f = pd.read_csv(os.path.join(RES, 'final_candidates_stellar_final.csv'), low_memory=False).drop_duplicates('TARGETID')
    rows = []
    for r in f.itertuples():
        d = query(r.RA, r.DEC)
        if len(d):
            x = d.iloc[0].to_dict(); x['sep_arcsec'] = float(x.pop('sep')) * 3600
        else:
            x = {}
        x.update(TARGETID=r.TARGETID, DESI_GAIA_G=r.GAIA_G)
        rows.append(x)
    g = pd.DataFrame(rows)
    g.to_csv(os.path.join(RES, 'gaia_candidates.csv'), index=False)
    br = g[(g.DESI_GAIA_G > 0) & (g.DESI_GAIA_G < 15)]
    out = dict(n_targets=len(g), n_matched=int(g.source_id.notna().sum()),
               bright=dict(n=len(br), spectraltype=br.spectraltype_esphs.fillna('none').value_counts().to_dict(),
                           teff_median=float(br.teff_gspphot.median()), n_teff=int(br.teff_gspphot.notna().sum()),
                           bp_rp_median=float(br.bp_rp.median()), n_bp_rp=int(br.bp_rp.notna().sum()),
                           n_ruwe_gt1p4=int((br.ruwe > 1.4).sum()), n_ruwe=int(br.ruwe.notna().sum()),
                           n_variable=int((br.phot_variable_flag == 'VARIABLE').sum()),
                           n_espels_class=int(br.classlabel_espels.notna().sum())),
               all_n_variable=int((g.phot_variable_flag == 'VARIABLE').sum()),
               all_n_espels_class=int(g.classlabel_espels.notna().sum()))
    json.dump(out, open(os.path.join(RES, 'gaia_summary.json'), 'w'), indent=1, default=str)
    print(json.dumps(out, indent=1, default=str))


if __name__ == '__main__':
    main()
