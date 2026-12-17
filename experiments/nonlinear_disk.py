"""Axisymmetric nonlinear bulk field in dual flux variables."""
import zipfile
import numpy as np
import pandas as pd
from scipy.special import erf, eval_legendre
from scipy.linalg import solveh_banded
from threadpoolctl import threadpool_limits
from disk_qumond import geometry, Grid
from wire_offset import ROOT, DATA, read_curves, summary, ratio

def solve(grid, disk, bulge, radial, h, m):
    u = grid.u
    du = u[1]-u[0]
    mu = np.sinh(2*np.linspace(0,1,m+1))/np.sinh(2)
    cdf = erf(mu/(np.sqrt(2)*h))/erf(1/(np.sqrt(2)*h)) if h else np.ones_like(mu)
    load = disk[:,None]*cdf + bulge[:,None]*mu
    # Initialize integrated radial flux from the Newtonian multipoles.
    H = (disk+bulge)[:,None]*mu
    if radial is not None:
        Q = np.array([(eval_legendre(l+1,mu)-eval_legendre(l-1,mu))/(2*l+1)
                      for l in grid.l[1:]])

        H += (grid.r[:,None]*radial[:,1:])@Q
    H[:,[0,-1]] = load[:,[0,-1]]
    H[:,0] = 0
    # Four right triangles per rectangle average the two diagonal choices.
    n = len(u)
    i,j,k = np.indices((n-1,m,4)).reshape(3,-1)
    a,b = i+k//2,j+k%2
    sx,sy = 1-2*(k//2),1-2*(k%2)
    dm = np.diff(mu)[j]
    r = np.exp(u[a]+sx*du/3)
    sin = np.sqrt(1-(mu[b]+sy*dm/3)**2)
    A,B = sy/dm,sx/(du*sin)
    ids = np.array([a*(m+1)+b,a*(m+1)+b+sy,(a+sx)*(m+1)+b])
    off = B*(load.ravel()[ids[2]]-load.ravel()[ids[0]])
    free = (ids%(m+1)!=0)&(ids%(m+1)!=m)
    L = H.size
    rows,cols = np.tril_indices(3)
    idx = (abs(ids[rows]-ids[cols])*L+np.minimum(ids[rows],ids[cols]))
    valid = free[rows]&free[cols]
    index = idx[valid]
    def flux(X):
        t,p,q = X.ravel()[ids]
        x,y = A*(p-t),B*(q-t)-off
        z = np.hypot(x,y)
        w = dm/(np.sqrt(z+1e-10)+z/r)
        return x,y,z,w
    def gradient(x,y,w):
        e,f = A*x*w,B*y*w
        return np.bincount(ids.ravel(),weights=(np.array([-e-f,e,f])*free).ravel(),minlength=L)
    for step in range(400):
        x,y,z,w = flux(H)
        grad = gradient(x,y,w)
        res = np.max(abs(grad))
        if res < 1e-7:
            break
        t = (.5/np.sqrt(z+1e-10)+1/r)*w**2/dm/np.maximum(z,1e-30)
        xx,yy,xy = A*A*(w-t*x*x),B*B*(w-t*y*y),-A*B*t*x*y
        vals = np.array([xx+yy+2*xy,-xx-xy,xx,-yy-xy,xy,yy])
        band = np.bincount(index,weights=vals[valid],minlength=(m+3)*L).reshape(m+3,L)
        band[0].reshape(H.shape)[:,[0,-1]]=1
        delta = solveh_banded(band,-grad,lower=True,overwrite_ab=True,check_finite=False).reshape(H.shape)
        # Backtrack until the directional derivative has decreased in magnitude.
        t0,p0,q0 = delta.ravel()[ids]
        dx,dy = A*(p0-t0),B*(q0-t0)
        limit = -.35*np.sum((x*dx+y*dy)*w)
        fac = 1.
        while fac > 1e-6:
            X,Y,_,W = flux(H+fac*delta)
            if np.sum((X*dx+Y*dy)*W) <= limit:
                break
            fac *= .5

        H += fac*delta
    else:
        raise RuntimeError(('Check residual',res))
    jr = (H[:,1]-H[:,0])/mu[1]
    jt = -np.gradient(disk,du) if not h else 0.
    norm = np.hypot(jr,jt)
    return jr/(np.sqrt(norm+1e-10)+norm/grid.r),step,res

def check():
    for n,m in [(320,24),(520,40)]:
        grid=Grid(.0005,500,n,2)
        r=grid.r
        d=np.hypot(1,r)
        expected=r*r/(d*(1+d))
        v,it,res=solve(grid,1-1/d,0*r,None,0,m)
        mask=(r>.5)&(r<30)
        print(n,m,it,res,max(abs(v[mask]/expected[mask]-1)),flush=True)

def run(args):
    galaxy,group,label,h,n,m,l = args
    with threadpool_limits(limits=1), zipfile.ZipFile(DATA/"Rotmod_LTG.zip") as files:
        with files.open(galaxy+"_rotmod.dat") as stream:
            r,v,err,gas,stars,bulge=np.loadtxt(stream,usecols=range(6)).T
        K=group.K.iloc[0]
        vd=(gas*abs(gas)+.5*stars*abs(stars))/K
        vb=.7*bulge*abs(bulge)/K
        keep=(r>0)&(v>0)&(vd+vb>0)&(err<=.1*v)
        x=r*group.x.iloc[0]/r[keep][0]
        np.testing.assert_allclose(x[keep],group.x)
        grid,bary,disk,bul,radial=geometry(x,vd,vb,h,n,l,return_source=True)
        extra,step,res=solve(grid,disk,bul,radial,h,m)
        q=np.interp(x[keep],grid.r,extra)*K
        total=bary[keep]*K+q
        return dict(galaxy=galaxy,label=label,steps=step,residual=res,
                    minimum=total.min(),mass=disk[-1]+bul[-1]),group.index,total,q

def main():
    from concurrent.futures import ProcessPoolExecutor
    check()
    p=read_curves()
    p["RAR"]=np.sqrt(p.vb2/-np.expm1(-np.sqrt(p.vb2/(p.x*p.K))))/p.v
    p["original"]=ratio(p,1.)
    p["light_wire"]=ratio(p,p.re_rc/np.sqrt(3))
    settings=[("bulk",.1,360,24,40),("fine",.1,600,40,56),
              ("thin",.05,450,36,60),("thick",.2,360,24,40)]
    log=[]
    with ProcessPoolExecutor(max_workers=6) as pool:
        for setting in settings:
            jobs=[(g,d,*setting) for g,d in p.groupby("galaxy",sort=False)]
            for job,answer in zip(jobs,pool.map(run,jobs)):
                info,ix,total,q=answer
                label=info["label"]
                log.append(info)
                if len(log)%25==0:
                    print(len(log),info,flush=True)
                p.loc[ix,label]=np.sqrt(np.maximum(total,0))/p.v.loc[ix]
                if label=="bulk":
                    p.loc[ix,"catalog"]=np.sqrt(np.maximum(p.vb2.loc[ix]+q,0))/p.v.loc[ix]
            p.to_csv(ROOT/"nonlinear_disk_predictions.csv",index=False)
            pd.DataFrame(log).to_csv(ROOT/"nonlinear_disk_checks.csv",index=False)

if __name__=="__main__":
    main()
