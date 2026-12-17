"""Evaluate the baryonic-equipotential stretch proposed in stretch_test.md."""
import zipfile
import numpy as np
import pandas as pd
from scipy.integrate import cumulative_trapezoid, quad
from wire_offset import DATA, ROOT, summary

def main():
    pts = pd.read_csv(ROOT / "offset_predictions.csv")
    records = []
    with zipfile.ZipFile(DATA / "Rotmod_LTG.zip") as archive:
        for galaxy, group in pts.groupby("galaxy", sort=False):
            with archive.open(galaxy + "_rotmod.dat") as stream:
                r, v, err, gas, disk, bulge = np.loadtxt(stream, usecols=range(6)).T
            vb2 = gas*abs(gas) + .5*disk*abs(disk) + .7*bulge*abs(bulge)
            keep = (r>0) & (v>0) & (err<=.1*v) & (vb2>0)
            assert np.all(np.diff(r)>0)
            np.testing.assert_allclose(v[keep], group.v)
            np.testing.assert_allclose(vb2[keep], group.vb2)
            K = group.K.iloc[0]
            rc = r[keep][0]/group.x.iloc[0]
            # Use all tabulated baryonic accelerations, even at unscored radii.
            interior = -cumulative_trapezoid((vb2/r)[::-1], r[::-1], initial=0)[::-1]
            depth = (interior + K*rc/r[-1])[keep]
            assert np.all(depth>0)
            records.extend(zip(group.index,depth))
    pts["depth"] = pd.Series(dict(records))
    stretch = np.hypot(1,pts.K/pts.depth)
    pts["equipotential"] = np.sqrt(pts.vb2*stretch)/pts.v
    rows=[]
    for region, data in [("all",pts),("transition",pts[(pts.x>=.5)&(pts.x<1)]),("outer",pts[pts.x>=3])]:
        for name in ["baseline","equipotential"]:
            rows.append(dict(region=region,model=name,**summary(data,name)))
    scores=pd.DataFrame(rows)
    scores.to_csv(ROOT/"stretch_scores.csv",index=False)
    print(scores.to_string(index=False))
    # Flat lapse gives a lower bound when the lapse increases with radius.
    sweep = 2*quad(lambda u: np.hypot(1,3/np.cos(u)),0,np.pi/3)[0]
    print("Azimuth swept inside annulus, degrees:",np.degrees(sweep))

if __name__=="__main__":
    main()
