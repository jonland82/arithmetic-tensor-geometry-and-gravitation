"""Test a variable moving-wire offset against the original SPARC predictions.
Data: SPARC_Lelli2016c.mrt and Rotmod_LTG.zip, doi:10.5281/zenodo.16284118.
Run with python experiments/wire_offset.py. Outputs are relative to this file.
"""
from pathlib import Path
import zipfile

import numpy as np
import pandas as pd
from scipy.optimize import brentq, least_squares

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "sparc_data"
G = 4.30091e-6
A0 = 1.2e-10 * 3.085677581491367e19 / 1e6


def read_curves(include_errors=False):
    groups = []
    with zipfile.ZipFile(DATA / "Rotmod_LTG.zip") as archive:
        catalog = (DATA / "SPARC_Lelli2016c.mrt").read_text().splitlines()
        for row in catalog:
            name = row[:11].strip()
            member = name + "_rotmod.dat"
            if member not in archive.namelist():
                continue
            fields = row.split()
            if int(fields[17]) > 2 or float(fields[5]) < 30:
                continue
            mass = 1e9 * (0.5 * float(fields[7]) + 1.33 * float(fields[13]))
            with archive.open(member) as stream:
                r, v, err, gas, disk, bulge = np.loadtxt(stream, usecols=range(6)).T
            vb2 = gas * abs(gas) + 0.5 * disk * abs(disk) + 0.7 * bulge * abs(bulge)
            keep = (r > 0) & (v > 0) & (vb2 > 0) & (err <= 0.1 * v)
            rc = np.sqrt(G * mass / A0)
            groups.append(pd.DataFrame(dict(galaxy=name, x=r[keep]/rc, v=v[keep],
                                            vb2=vb2[keep], K=A0*rc, re_rc=float(fields[9])/rc)))
            if include_errors:
                groups[-1]["speed_error"] = err[keep]
    return pd.concat(groups, ignore_index=True)


def ratio(points, offset):
    s = np.hypot(points.x, offset)
    extra = points.K * points.x**2 / (s * (s + 1))
    return np.sqrt(points.vb2 + extra) / points.v


def train(points, use_size=False):
    transition = points[points.x.between(0.5, 1, inclusive="left")]
    scale = transition.re_rc if use_size else 1.0
    def bias(h):
        return ratio(transition, h * scale).groupby(transition.galaxy).median().median() - 1
    low, high = 0.01, 5.0
    if bias(low) <= 0:
        return low
    if bias(high) >= 0:
        return high
    return brentq(bias, low, high)


def train_size(points):
    # Give every galaxy equal total weight in each of two samples:
    # the full curves and the transition region that motivated the test.
    counts = points.groupby("galaxy").x.transform("size")
    weight = 1 / (counts * points.galaxy.nunique())
    sel = (points.x >= 0.5) & (points.x < 1)
    trans = points[sel].groupby("galaxy").x.transform("size")
    weight.loc[sel] += 1 / (trans * points.loc[sel, "galaxy"].nunique())
    def residuals(params):
        offset = np.exp(params[0]) * points.re_rc**params[1]
        return np.sqrt(weight) * np.log(ratio(points, offset))
    return least_squares(residuals, [0, 0], bounds=([-4, -3], [4, 3])).x


def summary(points, column):
    q = points[column]
    per_galaxy = pd.DataFrame(dict(bias=100*(q-1), P=100*abs(q-1),
                                   log2=np.log10(q)**2)).groupby(points.galaxy)
    return dict(galaxies=per_galaxy.ngroups, points=len(q),
                bias=per_galaxy.bias.median().median(), P=per_galaxy.P.median().median(),
                E=np.sqrt(per_galaxy.log2.mean()).median(), pooled_bias=100*(q.median()-1))


def main():
    points = read_curves()
    points["baseline"] = ratio(points, 1)
    names = np.unique(points.galaxy)
    rng = np.random.default_rng(20261217)
    for fold, test_names in enumerate(np.array_split(rng.permutation(names), 5)):
        test = points.galaxy.isin(test_names)
        offset = train(points[~test])
        points.loc[test, "offset"] = offset
        points.loc[test, "fold"] = fold + 1
        factor = train(points[~test], use_size=True)
        points.loc[test, "size_factor"] = factor
        points.loc[test, "proportional"] = ratio(points[test], factor * points.loc[test, "re_rc"])
        log_scale, power = train_size(points[~test])
        h_size = np.exp(log_scale) * points.loc[test, "re_rc"]**power
        points.loc[test, "size"] = ratio(points[test], h_size)
    points["modified"] = ratio(points, points.offset)
    gb_over_a0 = points.vb2 / (points.x*points.K)
    points["RAR"] = np.sqrt(points.vb2 / -np.expm1(-np.sqrt(gb_over_a0))) / points.v
    print("Proportional size coefficient:", train(points, True))
    print("Fitted offset, full sample:", train(points))
    print("Size law full sample (log scale and power):", train_size(points))
    print("Training offsets by fold:", points.groupby("fold").offset.first().to_list())
    rows = []
    for region, subset in [("all", points), ("inner", points[points.x < .5]),
                           ("transition", points[(points.x >= .5) & (points.x < 1)]),
                           ("1-3", points[(points.x >= 1) & (points.x < 3)]),
                           ("outer", points[points.x >= 3])]:
        for col in ["baseline", "modified", "proportional", "size", "RAR"]:
            rows.append(dict(region=region, model=col, **summary(subset, col)))
    results = pd.DataFrame(rows)
    results.to_csv(ROOT / "offset_scores.csv", index=False)
    points.to_csv(ROOT / "offset_predictions.csv", index=False)
    print(results.round(4).to_string(index=False))


if __name__ == "__main__":
    main()



