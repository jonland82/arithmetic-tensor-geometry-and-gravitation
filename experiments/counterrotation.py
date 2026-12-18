"""Counterrotation diagnostic. Run after vortex.py. See counterrotation.md."""
import numpy as np
import pandas as pd
from wire_offset import ROOT, G, A0

fits = pd.read_csv(ROOT / "vortex_fits.csv")
params = fits.loc[fits.model == "gaussian_robust", ["amplitude", "scale"]].to_numpy()
a, s = np.median(params, axis=0)
r = 2.0
projection = np.sin(np.deg2rad(77))
mass = 6.07e10

def split(m, radius, amp, scale):
    rc = np.sqrt(G*m/A0)
    z = radius/(scale*rc)
    return 2*amp*np.sqrt(A0*rc)*z*np.exp(-z*z)

D = split(mass,r,a,s)
print("IC 719 circular split (km/s), intrinsic and projected", D, D*projection)
print("Projected by fold",projection*split(mass,r,*params.T))
print("Projected for half/double mass",projection*split(mass*np.array([.5,2]),r,a,s))
# Check both signed circular branches at arbitrary positive baseline speeds.
v0 = np.array([100,150,200])
mid = np.hypot(v0,D/2)
assert np.allclose((mid+D/2)**2-D*(mid+D/2),v0**2)
assert np.allclose((mid-D/2)**2+D*(mid-D/2),v0**2)

u = np.array([150.,180.])/projection
h = np.array([1.5,1.])
rows = []
for los in ([50,30],[60,40],[70,50]):
    for b in [.5,1.]:
        for slope in [0.,1.,2.]:
            sigma_phi2 = (np.array(los)/projection)**2
            q = sigma_phi2*(1+(r/h+slope-1)/b)
            inferred = np.diff(u*u+q).item()/u.sum()
            rows.append(dict(main_sigma=los[0],secondary_sigma=los[1],b=b,slope=slope,
                             implied_D=inferred,secondary_favored=inferred-D,
                             main_favored=inferred+D,no_vortex=inferred))
df = pd.DataFrame(rows)
df.to_csv(ROOT/"counterrotation.csv",index=False)
print(df.round(2).to_string(index=False))
print("NGC 4550 shared dispersion coefficient for zero split",
      (143**2-118**2)/(68**2-36**2))

# Rounded manual readings of Fig. 7, absolute projected speeds and dispersions.
# Sample both sides separately before averaging the magnitudes.
radii = np.array([1.5,2.,2.5])
left = np.array([[136,162,64,39],[143,163,62,30],[149,165,57,30]])
right = np.array([[134,161,56,38],[146,166,54,38],[151,170,47,32]])
means = (left+right)/2
velocity = means[:,:2]/projection
dispersion = means[:,2:]/projection
slopes = -np.polyfit(np.log(radii),np.log(dispersion**2),1)[0]
print("Approximate slopes",slopes)
pred = split(mass,radii,a,s)
results = pd.DataFrame(dict(radius=radii,projected_gap=means[:,1]-means[:,0],
                            projected_prediction=pred*projection,intrinsic_prediction=pred))
for b in [.5,1.]:
    support = dispersion**2*(1+(radii[:,None]/h+slopes-1)/b)
    results[f"inferred_b{b}"] = np.diff(velocity**2+support,axis=1).ravel()/velocity.sum(axis=1)
print(results.round(2).to_string(index=False))
results.to_csv(ROOT/"counterrotation_profile.csv",index=False)

# Illustrative noise propagation. Shared fitted slopes correlate the three bins.
rng = np.random.default_rng(719)
samples = (means + rng.normal(size=(30000,3,4))*[5,5,10,10]/np.sqrt(2))/projection
samples = samples[(samples>0).all(axis=(1,2))]
v, sig = samples[:,:,:2], samples[:,:,2:]
logr = np.log(radii)
w = (logr-logr.mean())/np.sum((logr-logr.mean())**2)
gradient = -np.einsum("r,nrc->nc",w,np.log(sig**2))
for b in [.5,1.]:
    q = sig**2*(1+(radii[:,None]/h+gradient[:,None,:]-1)/b)
    gaps = np.diff(v**2+q,axis=2).squeeze(-1)/v.sum(axis=2)
    cov = np.cov(gaps.T)
    weights = np.linalg.solve(cov,pred)
    weights /= pred @ weights
    print("b",b,"central relative amplitude",results[f"inferred_b{b}"].values @ weights,
          "noise SD",np.std(gaps@weights),"gap SD",gaps.std(axis=0))
