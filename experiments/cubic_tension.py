"""Test an isolated, radially weighted cubic interface energy. No velocity fits."""
import numpy as np
import pandas as pd
from scipy.integrate import quad
from scipy.optimize import brentq
from wire_offset import ROOT, G, A0, read_curves, summary

def solve_flux(mass, radius):
    # Minimize the radial field energy in each ring via its stationarity condition.
    return brentq(lambda g: radius**2*g*abs(g)/(G*A0)-mass,0,1e9)

def check():
    for mass in [1e8,1e10,1e12]:
        for radius in [0.2,3.,100.]:
            a=2.
            enclosed=quad(lambda r:mass*a*r/np.hypot(r,a)**3,0,radius)[0]
            v2=radius*solve_flux(enclosed,radius)
            fraction=1-a/np.hypot(radius,a)
            np.testing.assert_allclose(v2,np.sqrt(G*A0*mass*fraction),rtol=1e-8)
    np.testing.assert_allclose(solve_flux(16e10,30)/solve_flux(1e10,30),4.)

def main():
    check()
    p=read_curves()
    a=p.re_rc/np.sqrt(3)
    light=1-a/np.hypot(p.x,a)
    original=1-1/np.hypot(p.x,1)
    models={"original":original,"linear_light":light,
            "cubic_light":np.sqrt(light),"cubic_rc":np.sqrt(original)}
    # Compare a total-mass-dependent quadratic term to a local acceleration cap.
    # Offset fixed by cancelling the 1/r correction for a Kuzmin load of scale rc.
    for label,fraction in [("light",light),("rc",original)]:
        z=.5/p.x
        models["mixed_"+label]=fraction/(np.hypot(np.sqrt(fraction),z)+z)
        z=.5*fraction/p.x
        models["capped_"+label]=fraction/(np.hypot(np.sqrt(fraction),z)+z)
        g=A0*models["capped_"+label]/p.x
        r=p.x*p.K/A0
        np.testing.assert_allclose(r**2*g**2/(1-g/A0),p.K**2*fraction)
    for name,shape in models.items():
        p[name]=np.sqrt(p.vb2+p.K*shape)/p.v
    regions={"all":p,"transition":p[(p.x>=.5)&(p.x<1)],"outer":p[p.x>=3]}
    scores=pd.DataFrame([dict(region=region,model=name,**summary(d,name))
                         for region,d in regions.items() for name in models])
    print(scores.round(3).to_string(index=False))
    scores.to_csv(ROOT/"cubic_tension_scores.csv",index=False)
    p.to_csv(ROOT/"cubic_tension_predictions.csv",index=False)

if __name__=="__main__":
    main()
