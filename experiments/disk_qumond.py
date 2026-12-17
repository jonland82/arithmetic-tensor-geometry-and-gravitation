"""Axisymmetric 3D QUMOND projection, using r_c, K and a0 as units."""

import zipfile
import numpy as np
import pandas as pd
from scipy.integrate import cumulative_trapezoid
from scipy.linalg import solve_banded
from scipy.optimize import nnls
from scipy.special import eval_legendre
from scipy.stats import spearmanr
from threadpoolctl import threadpool_limits
from wire_offset import DATA, ROOT, read_curves, summary

def boost(y):
    # Rationalized nu(y)-1.
    return 1/(np.sqrt(y)*np.sqrt(1+y)*(np.sqrt(1+y)+np.sqrt(y)))

class Grid:
    def __init__(self, rmin, rmax, n, lmax):
        self.u=np.linspace(np.log(rmin),np.log(rmax),n)
        self.r=np.exp(self.u)
        self.du=self.u[1]-self.u[0]
        self.l=np.arange(0,lmax+1,2)
        nodes,w=np.polynomial.legendre.leggauss(lmax+12)
        self.mu=(nodes+1)/2
        self.w=w/2
        self.P=np.array([eval_legendre(l,self.mu) for l in self.l])
        self.T=np.zeros_like(self.P)
        for i,l in enumerate(self.l[1:],1):
            self.T[i]=l*(self.mu*self.P[i]-eval_legendre(l-1,self.mu))/np.sqrt(1-self.mu**2)
        self.mid=np.array([eval_legendre(l,0) for l in self.l])

    def grad(self, f):
        return np.gradient(f,self.du,axis=0,edge_order=2)

    def potential(self, rhs, l):
        # Log-radius Laplacian for each nonzero harmonic, vanishing potential
        # at remote boundaries. Monopole force is handled by Gauss's law.
        d=self.du
        band=np.zeros((3,len(self.r)))
        band[0,1:]=1/d**2+1/(2*d)
        band[2,:-1]=1/d**2-1/(2*d)
        band[1,:]=-2/d**2-l*(l+1)
        band[1,[0,-1]]=1
        band[0,1]=band[2,-2]=0
        b=rhs.copy()
        b[[0,-1]]=0
        return solve_banded((1,1),band,b)

    def project(self, radial, polar):
        # Inputs are r times the orthonormal components of grad(U_N).
        y=np.hypot(radial,polar)/self.r[:,None]
        factor=boost(np.maximum(y,1.e-30))
        weights=self.w[:,None]*(2*self.l+1)
        fr=(radial*factor)@(self.P.T*weights)
        angular=(polar*factor)@(-self.T.T*weights)
        source=self.grad(fr)+fr+angular
        extra=fr[:,0].copy()
        for i,l in enumerate(self.l[1:],1):
            extra+=self.mid[i]*self.grad(self.potential(source[:,i],l))
        return extra

def geometry(x, vdisk2, vbul2, thick, n, lmax, return_source=False):
    grid=Grid(min(x[0]*.004,.0005),max(300,x[-1]*80),n,lmax)
    r=grid.r
    # Positive annuli with Gaussian mass per log-radius and constant angular
    # opening. Fit only catalog baryonic fields, never measured orbital speeds.
    centers=np.linspace(np.log(x[0]*.45),np.log(x[-1]*1.6),min(44,max(12,len(x)+4)))
    width=max(.11,.75*(centers[1]-centers[0]))
    shells=np.exp(-.5*((grid.u[:,None]-centers)/width)**2)/(np.sqrt(2*np.pi)*width)
    profile=np.exp(-.5*(grid.mu/thick)**2)
    profile/=profile@grid.w
    angular=(2*grid.l+1)*(grid.P@(grid.w*profile))
    mono=cumulative_trapezoid(shells,grid.u,axis=0,initial=0)/r[:,None]
    modes=[grid.potential(shells/r[:,None]*angular[i],l) for i,l in enumerate(grid.l) if l]
    plane=mono.copy()
    for i,mode in enumerate(modes,1):
        plane+=grid.mid[i]*grid.grad(mode)
    design=np.column_stack([np.interp(x,r,column) for column in plane.T])
    # Bulge spherical enclosed mass from the catalog bulge circular speeds.
    mb=np.maximum.accumulate(np.maximum(x*vbul2,0))
    enclosed=np.interp(r,x,mb)
    enclosed[r<x[0]]=mb[0]*(r[r<x[0]]/x[0])**3
    target_mass=max(.01,1-mb[-1])
    scale=np.maximum(abs(vdisk2),.08*max(abs(vdisk2)))
    scale=np.maximum(scale,.001)
    # Soft total mass constraint and weak smoothness in annular mass.
    D=np.diff(np.eye(len(centers)),n=2,axis=0)
    A=np.vstack([design/scale[:,None],np.ones(len(centers))*10/target_mass,D/target_mass])
    target=np.r_[vdisk2/scale,10.,np.zeros(len(D))]
    mass=nnls(A,target,maxiter=1000)[0]
    pot=np.column_stack([np.zeros(len(r))]+[m@mass for m in modes])
    radial=grid.grad(pot)
    radial[:,0]=mono@mass+enclosed/r
    field=radial@grid.P
    polar=pot@grid.T
    bary=radial@grid.mid
    if return_source:
        return grid, np.interp(x,r,bary), (mono@mass)*r, enclosed, radial
    extra=grid.project(field,polar)
    return np.interp(x,r,bary),np.interp(x,r,extra)

def exact_check():
    # Kuzmin disk above the midplane has a displaced point-mass field.
    # Multiplication by nu preserves its zero curl in each hemisphere.
    g=Grid(.0001,2000,900,64)
    r=g.r[:,None]
    den=(1+r*r+2*r*g.mu)**1.5
    radial=r*(r+g.mu)/den
    polar=-r*np.sqrt(1-g.mu**2)/den
    expected=boost(1/(1+g.r**2))*g.r**2/(1+g.r**2)**1.5
    mask=(g.r>.5)&(g.r<30)
    error=max(abs(g.project(radial,polar)[mask]/expected[mask]-1))
    print("Kuzmin maximum relative extra-force error:",error,flush=True)
    assert error<.02

def main():
    exact_check()
    points=read_curves()
    points["baseline"]=np.sqrt(points.vb2+points.K*(1-1/np.hypot(1,points.x)))/points.v
    y=points.vb2/(points.K*points.x)
    points["algebraic"]=np.sqrt(points.vb2*(1+boost(y)))/points.v
    settings=[("disk",.10,600,40),("thin",.05,720,60),("thick",.20,600,40),("fine",.10,900,64)]
    with zipfile.ZipFile(DATA/"Rotmod_LTG.zip") as files:
        for galaxy,group in points.groupby("galaxy",sort=False):
            with files.open(galaxy+"_rotmod.dat") as stream:
                r,v,err,gas,stars,bulge=np.loadtxt(stream,usecols=range(6)).T
            K=group.K.iloc[0]
            vd=(gas*abs(gas)+.5*stars*abs(stars))/K
            vb=.7*bulge*abs(bulge)/K
            keep=(r>0)&(v>0)&(vd+vb>0)&(err<=.1*v)
            x=r*group.x.iloc[0]/r[keep][0]
            np.testing.assert_allclose(x[keep],group.x)
            for label,h,n,l in settings:
                bary,extra=geometry(x,vd,vb,h,n,l)
                total=(bary+extra)[keep]*K
                points.loc[group.index,label]=np.sqrt(np.maximum(total,0))/group.v
                if label=="disk":
                    points.loc[group.index,"inward"]=total>0
                    points.loc[group.index,"bary_ratio"]=np.sqrt(np.maximum(bary[keep]*K,0)/group.vb2)
                    points.loc[group.index,"catalog_plus_extra"]=np.sqrt(np.maximum(group.vb2+extra[keep]*K,0))/group.v
    points.to_csv(ROOT/"disk_qumond_predictions.csv",index=False)
    scores=[]
    for region,d in [("all",points),("transition",points[(points.x>=.5)&(points.x<1)]),
                     ("outer",points[points.x>=3])]:
        for col in ["baseline","algebraic","disk","thin","thick","fine","catalog_plus_extra"]:
            scores.append(dict(region=region,model=col,**summary(d,col)))
    df=pd.DataFrame(scores)
    df.to_csv(ROOT/"disk_qumond_scores.csv",index=False)
    print(df.round(3).to_string(index=False))

if __name__=="__main__":
    with threadpool_limits(limits=1):
        main()

