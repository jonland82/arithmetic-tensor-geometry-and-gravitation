"""Test the tensioned-interface analogue without fitting observed speeds."""
import numpy as np
import pandas as pd
from scipy.integrate import quad
from wire_offset import ROOT, read_curves, summary

def load_density(r,a,b):
    s=np.hypot(r,a)
    return (b*s*s+2*a*a*s+b*a*a)/(2*np.pi*s**3*(s+b)**2)

def main():
    # Normalized positive load whose membrane solution is log(sqrt(r^2+a^2)+b).
    for a,b in [(1,1),(.2,1),(2,1)]:
        total=quad(lambda r:2*np.pi*r*load_density(r,a,b),0,np.inf)[0]
        np.testing.assert_allclose(total,1,rtol=1e-9)
        for r in [.1,1,10]:
            enclosed=quad(lambda t:2*np.pi*t*load_density(t,a,b),0,r)[0]
            s=np.hypot(r,a)
            np.testing.assert_allclose(enclosed,r*r/(s*(s+b)),rtol=1e-9)
    p=read_curves()
    # Kuzmin cumulative projected light reaches half at R_e=sqrt(3)*a.
    a=p.re_rc/np.sqrt(3)
    # Retain paper's K to isolate the change of shape. This K is an imposed
    # mass normalization, not a prediction of a constant-tension medium.
    p["size_membrane"]=np.sqrt(p.vb2+p.K*(1-a/np.hypot(p.x,a)))/p.v
    p["original"]=np.sqrt(p.vb2+p.K*(1-1/np.hypot(p.x,1)))/p.v
    results=[]
    for region,d in [("all",p),("transition",p[(p.x>=.5)&(p.x<1)]),("outer",p[p.x>=3])]:
        for name in ["original","size_membrane"]:
            results.append(dict(region=region,model=name,**summary(d,name)))
    scores=pd.DataFrame(results)
    scores.to_csv(ROOT/"interface_scores.csv",index=False)
    print(scores.round(4).to_string(index=False))

if __name__=="__main__":
    main()
