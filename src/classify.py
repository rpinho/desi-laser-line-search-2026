"""Amendment A3 classification of survivors (applied after the frozen FREEZE+A1+A2 chain).

python src/classify.py TGT_SURVIVORS.csv SKY_SURVIVORS.csv OUTPREFIX
Writes OUTPREFIX_tgt.csv, OUTPREFIX_sky.csv with a CLASS column:
  KNOWN_ASTRO        K1 (extended list, QSO broad-line tolerance) or K2 (z=0)
  LYA_FOREST         QSO and rest wavelength < 1230 A
  BAD_SPECTRUM       >= 5 unexplained lines in one target-exposure
  BACKGROUND_MULTI   2-4 unexplained lines in the same target fit one redshift with a strong-line pair
  INSTR_COINC        another unexplained line in a DIFFERENT target, same exposure+camera, within +-1 px
  RECURRENT          >= 2 other distinct targets with an unexplained line within +-2 A (observed frame, or rest frame)
  UNEXPLAINED        none of the above
"""
import sys, os
import numpy as np, pandas as pd

C = 299792.458
EXTRA = {'[OIII]4364': 4364.44, '[NeIII]3968': 3968.59, '[NII]5756': 5756.24, '[ArIII]7753': 7753.2,
         '[ArIV]4713': 4712.7, '[ArIV]4741': 4741.5, '[SII]4070': 4069.75, '[SII]4078': 4077.5, '[NI]5199': 5199.35,
         'HeI3820': 3820.6, 'HeI4389': 4389.2, 'HeI4714': 4714.5, '[FeIII]4659': 4659.4, '[ClIII]5519': 5519.2,
         '[ClIII]5539': 5539.4, '[NeV]3347': 3346.8, '[NeV]3427': 3426.9, '[FeVII]5722': 5722.3, 'OI8449': 8448.7,
         '[CaII]7293': 7293.5, '[CaII]7326': 7325.9, '[NiII]7380': 7379.9, '[FeII]7157': 7157.1, 'HeII5413': 5413.0,
         'CII]2326': 2326.0, '[NeIV]2424': 2424.0, '[OII]2471': 2471.0, 'H13': 3735.4, 'H14': 3723.0,
         'Pa17': 8469.6, 'Pa18': 8440.3, 'Pa19': 8415.6, 'Pa20': 8394.7, '[SIII]6314': 6313.8, 'HeI3965': 3965.8,
         'OIII3134': 3134.0, 'HeI3188': 3188.7, '[NeIII]3343': 3343.5, 'FeII2600': 2600.2, 'FeII2382': 2382.8}
BROAD = ['Lya', 'NV', 'SiIV', 'CIV', 'HeII1640', 'CIII]', 'MgII', 'Hg', 'Hb', 'Ha', 'Hd']
STRONG = {'Lya': 1215.67, 'CIV': 1549.06, 'CIII]': 1908.73, 'MgII': 2799.12, '[OII]': 3728.48, '[NeIII]': 3869.86,
          'Hd': 4102.89, 'Hg': 4341.68, 'Hb': 4862.68, '[OIII]4960': 4960.30, '[OIII]5008': 5008.24,
          'HeI5877': 5877.25, '[OI]6302': 6302.05, '[NII]6550': 6549.86, 'Ha': 6564.61, '[NII]6585': 6585.27,
          '[SII]6718': 6718.29, '[SII]6733': 6732.67, '[SIII]9071': 9071.1, '[SIII]9533': 9533.2}


def lines():
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import analyze as A
    L = dict(A.ASTRO_LINES); L.update(EXTRA)
    return L


def k_match(w, z, spectype, L):
    names = np.array(list(L.keys())); lam = np.array(list(L.values()))
    broad = np.isin(names, BROAD)
    out = []
    for wi, zi, st in zip(w, z, spectype):
        hit = ''
        for zz, tag in ((zi, 'K1'), (0.0, 'K2')):
            if not np.isfinite(zz):
                continue
            obs = lam * (1 + zz)
            vel = np.where(broad & (st == 'QSO') & (tag == 'K1'), 3000.0, 300.0)
            tol = np.maximum(3.0, obs * vel / C)
            d = np.abs(obs - wi)
            k = np.argmin(d - tol)
            if d[k] <= tol[k]:
                hit = f'{tag}:{names[k]}'
                break
        out.append(hit)
    return np.array(out)


def multi_z(g):
    """g: unexplained lines of ONE target. Returns z if some pair matches a strong-line ratio."""
    w = np.sort(g.WAVE.unique())
    names = list(STRONG.keys()); lam = np.array(list(STRONG.values()))
    for i in range(len(w)):
        for j in range(i + 1, len(w)):
            if w[j] - w[i] < 5:
                continue
            r = w[j] / w[i]
            for p in range(len(lam)):
                for q in range(len(lam)):
                    if lam[q] <= lam[p]:
                        continue
                    if abs(w[j] - w[i] * lam[q] / lam[p]) <= 3.0:
                        z = w[i] / lam[p] - 1
                        if z > -0.005:
                            return z, f'{names[p]}+{names[q]}'
    return np.nan, ''


def classify(tgt, sky):
    L = lines()
    t = tgt.copy(); s = sky.copy()
    t['ZBG_PAIR'] = ''
    t['SPECTYPE'] = t.SPECTYPE.fillna('')
    t['KM'] = k_match(t.WAVE.values, t.Z.values, t.SPECTYPE.values, L)
    t['REST'] = t.WAVE / (1 + t.Z.fillna(0))
    t['CLASS'] = np.where(t.KM != '', 'KNOWN_ASTRO', '')
    t.loc[(t.CLASS == '') & (t.SPECTYPE == 'QSO') & (t.REST < 1230), 'CLASS'] = 'LYA_FOREST'
    t['ZBG'] = np.nan; t['ZBG_PAIR'] = ''
    # BAD_SPECTRUM: >= 5 still-unexplained lines in one target-exposure (pathological spectrum)
    un = t[t.CLASS == '']
    nper = un.groupby(['TARGETID', 'EXPID']).WAVE.transform('count')
    t.loc[nper[nper >= 5].index, 'CLASS'] = 'BAD_SPECTRUM'
    un = t[t.CLASS == '']
    for tid, g in un.groupby('TARGETID'):
        if g.WAVE.nunique() >= 2:
            z, pair = multi_z(g)
            if np.isfinite(z):
                t.loc[g.index, 'CLASS'] = 'BACKGROUND_MULTI'; t.loc[g.index, 'ZBG'] = z; t.loc[g.index, 'ZBG_PAIR'] = pair
    # recurrence universe: still-unexplained target lines + sky survivors
    s['REST'] = s.WAVE; s['CLASS'] = ''
    pool = pd.concat([t[t.CLASS == ''][['TARGETID', 'EXPID', 'CAM', 'PIX', 'WAVE', 'REST']].assign(SRC='T'),
                      s[['TARGETID', 'EXPID', 'CAM', 'PIX', 'WAVE', 'REST']].assign(SRC='S')], ignore_index=True)
    pw, pr, pid = pool.WAVE.values, pool.REST.values, pool.TARGETID.values
    pe, pc, pp = pool.EXPID.values, pool.CAM.values, pool.PIX.values

    def recur(df):
        coinc = np.zeros(len(df), bool); nobs = np.zeros(len(df), int); nrest = np.zeros(len(df), int)
        for i, (w, r, tid, e, c, p) in enumerate(zip(df.WAVE.values, df.REST.values, df.TARGETID.values,
                                                     df.EXPID.values, df.CAM.values, df.PIX.values)):
            other = pid != tid
            coinc[i] = np.any(other & (pe == e) & (pc == c) & (np.abs(pp - p) <= 1))
            nobs[i] = len(set(pid[other & (np.abs(pw - w) <= 2.0)]))
            nrest[i] = len(set(pid[other & (np.abs(pr - r) <= 2.0)]))
        return coinc, nobs, nrest

    for df in (t, s):
        m = df.CLASS == ''
        if m.any():
            co, no, nr = recur(df[m])
            df.loc[m, 'INSTR_COINC_FLAG'] = co; df.loc[m, 'NREC_OBS'] = no; df.loc[m, 'NREC_REST'] = nr
            cls = np.where(co, 'INSTR_COINC', np.where((no >= 2) | (nr >= 2), 'RECURRENT', 'UNEXPLAINED'))
            df.loc[m, 'CLASS'] = cls
    t['HOST'] = np.where(t.SPECTYPE == 'STAR', 'STAR', np.where(t.SPECTYPE.isin(['GALAXY', 'QSO']), 'GAL/QSO', 'OTHER'))
    # A1 stellar rule also admits Gaia parallax > 1 mas (filled by caller if available)
    return t, s


if __name__ == '__main__':
    tgt = pd.read_csv(sys.argv[1]); sky = pd.read_csv(sys.argv[2]); pre = sys.argv[3]
    t, s = classify(tgt, sky)
    t.to_csv(pre + '_tgt.csv', index=False); s.to_csv(pre + '_sky.csv', index=False)
    print('targets:', t.CLASS.value_counts().to_dict())
    print('unexplained by host:', t[t.CLASS == 'UNEXPLAINED'].HOST.value_counts().to_dict())
    print('sky:', s.CLASS.value_counts().to_dict())
