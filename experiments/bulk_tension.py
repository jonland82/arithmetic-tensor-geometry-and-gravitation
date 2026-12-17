"""Exact Kuzmin solutions for a family of local extra-field energies."""
import numpy as np
import pandas as pd
from wire_offset import ROOT, read_curves, summary, ratio

def main():
    p = read_curves()
    a = p.re_rc / np.sqrt(3)
    d = np.hypot(p.x, a)
    projection = (p.x/d)**2
    newton = p.K*projection/d
    # s = g/a0, where g is the full extra gradient just above the disk.
    fields = [1/d, 2/(1+np.sqrt(1+4*d**2)), 1/(1+d)]
    models = ["original", "planar_cubic", "planar_cap"]
    p["original"] = ratio(p, 1.)
    f = 1-a/d
    p["planar_cubic"] = np.sqrt(p.vb2+p.K*np.sqrt(f))/p.v
    z = f/(2*p.x)
    p["planar_cap"] = np.sqrt(p.vb2+p.K*f/(np.hypot(np.sqrt(f),z)+z))/p.v
    for n, (label,s) in enumerate(zip(["cubic","cap","wire"], fields)):
        flux = s**2/(1-s)**n
        np.testing.assert_allclose(flux, 1/d**2)
        # Jump of vertical flux divided by a0 equals 4 pi G Sigma/a0.
        np.testing.assert_allclose(2*flux*a/d, 2*a/d**3)
        extra = p.K*projection*d*s
        for source,bary in [("kuzmin",newton), ("catalog",p.vb2)]:
            name = source+"_"+label
            models.append(name)
            p[name] = np.sqrt(bary+extra)/p.v
    total = 1/d**2+fields[1]
    np.testing.assert_allclose(total**2/(1+total), 1/d**2)
    np.testing.assert_allclose(p.catalog_wire, ratio(p,a))
    regions = {"all":p, "transition":p[(p.x>=.5)&(p.x<1)], "outer":p[p.x>=3]}
    scores = pd.DataFrame([dict(region=region,model=name,**summary(dset,name))
                           for region,dset in regions.items() for name in models])
    rng = np.random.default_rng(20261217)
    paired = []
    for region, subset in regions.items():
        errors = (100*(subset[["original","catalog_wire"]]-1).abs()).groupby(subset.galaxy).median()
        old, new = errors.to_numpy().T
        ix = rng.integers(len(old), size=(10000,len(old)))
        delta = np.median(new[ix],axis=1)-np.median(old[ix],axis=1)
        low, high = np.percentile(delta,[2.5,97.5])
        paired.append(dict(region=region, improved=sum(new<old), galaxies=len(old),
                           delta_P=np.median(new)-np.median(old), low=low, high=high))
    paired = pd.DataFrame(paired)
    paired.to_csv(ROOT/"bulk_tension_paired.csv",index=False)
    print(paired.round(3).to_string(index=False))
    print(scores.round(4).to_string(index=False))
    scores.to_csv(ROOT/"bulk_tension_scores.csv", index=False)
    p.to_csv(ROOT/"bulk_tension_predictions.csv", index=False)

if __name__ == "__main__":
    main()
