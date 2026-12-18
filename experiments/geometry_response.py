"""Static profile extensions, compared on common whole-galaxy folds."""
import numpy as np
import pandas as pd
from scipy.optimize import least_squares
from wire_offset import ROOT

p=pd.read_csv(ROOT/'offset_predictions.csv')
d=pd.read_csv(ROOT/'extra_acceleration.csv')
assert p.galaxy.equals(d.galaxy) and p.groupby('galaxy').fold.nunique().max()==1
np.testing.assert_allclose(p.x,d.x)
x,k,v,b,size=p[['x','K','v','vb2','re_rc']].to_numpy().T
y=b/(k*x)
obs=d.inferred.to_numpy()/1.2
weights=1/np.sqrt(p.groupby('galaxy').x.transform('size').to_numpy())
edges=np.r_[0,.1,.2,.3,.4,.5,.65,.8,1,1.25,1.5,2,2.5,3,4,5,6,7,8,10,13]
bins=np.digitize(x,edges)
def green(t,a,l,n):
    z=t/l
    return -a*np.expm1(-z**n)/(1.2*z)

def shape(name,a=1/np.sqrt(3),c=0):
    if name=='core':
        return x/(np.hypot(x,a)*(1+np.hypot(x,a)))
    if name=='tilt':
        h=a*size
        shift=c*h/(1+h)
        diag=np.sqrt(x*x+2*shift*x+h*h)
        return (x+shift)/(diag*(1-shift+diag))
    if name=='projection':
        mu=x/np.hypot(x,a*size)
        u=np.sqrt(y/mu)
        return mu*u/(1+u)
    if name=='response':
        mu=x/np.hypot(x,a*size)
        u=np.sqrt(y/mu)
        return mu*u/(1+u+c*u*u/(1+u))
    if name=='blend':
        mu=x/np.hypot(x,a*size)
        flux=(1-c)/(x*x+(a*size)**2)+c*y/mu
        u=np.sqrt(flux)
        return mu*u/(1+u)
    raise ValueError(name)

results={'blue':x/(np.hypot(x,1)*(1+np.hypot(x,1))),
         'size':(p.proportional.to_numpy()**2*v*v-b)/(k*x),
         'RAR':(p.RAR.to_numpy()**2*v*v-b)/(k*x),
         'Kuzmin':shape('blend'),'projected':shape('projection')}
np.testing.assert_allclose(results['blue']*1.2,d.predicted)
np.testing.assert_allclose(shape('blend',.6,1),shape('projection',.6))
spec={'core':([.6],[.01],[4]),'tilt':([.55,.1],[.01,0],[4,1]),
      'projection':([.5],[.01],[4]),'response':([.5,0],[.01,-.95],[4,5]),
      'blend':([.5,.5],[.01,0],[4,1])}
params=[]
for fold in sorted(p.fold.unique()):
    test=p.fold.to_numpy()==fold
    train=~test
    def save(model,theta,values):
        results.setdefault(model,np.full(len(p),np.nan))[test]=values[test]
        params.append([fold,model,*theta])
    # Refit the empirical comparator using training galaxies alone.
    grouped=d[train].groupby([bins[train],'galaxy'])[['x','inferred']].median().groupby(level=0)
    med=grouped.median()
    scale=np.maximum(.025,(grouped.inferred.quantile(.84)-grouped.inferred.quantile(.16))/(2*np.sqrt(grouped.size())))
    fit=least_squares(lambda z:(1.2*green(med.x,*z)-med.inferred)/scale,
                      [.8,1,1.3],bounds=([.01,.02,1.01],[10,10,5]))
    save('green',fit.x,green(x,*fit.x))
    for name,(start,low,high) in spec.items():
        def loss(theta):
            pred=shape(name,*theta)
            return (weights*np.log((y+pred)/(y+obs)))[train]
        fit=least_squares(loss,start,bounds=(low,high))
        save(name,fit.x,shape(name,*fit.x))

params=pd.DataFrame(params,columns=['fold','model','a','c','n'])
print(params.groupby('model').median().round(4))
params.to_csv(ROOT/'geometry_fits.csv',index=False)
r=pd.DataFrame(results)
assert np.isfinite(r).all().all() and (r>0).all().all()
scores=[]
for region,mask in [('all',x>0),('inner',x<.5),('transition',(x>=.5)&(x<1)),('middle',(x>=1)&(x<3)),('outer',x>=3)]:
    ratio=np.sqrt((r.add(y,axis=0)).div(y+obs,axis=0))
    err=r.sub(obs,axis=0).abs()
    def typical(frame):
        return frame[mask].groupby(p.galaxy).median().median()
    scores.append(pd.DataFrame(dict(region=region,speed=100*typical((ratio-1).abs()),
        bias=100*typical(ratio-1),accel=100*typical(err.div(abs(obs),axis=0)),
        absolute=1.2*typical(err),log_rms=100*np.sqrt((np.log(ratio[mask])**2).groupby(p.galaxy).mean().mean()))))
scores=pd.concat(scores).rename_axis('model').reset_index()
scores.to_csv(ROOT/'geometry_scores.csv',index=False)
for col in ['accel','speed','log_rms']:
    print(scores.pivot(index='model',columns='region',values=col).round(2))
pd.concat([p[['galaxy','fold','x']],d.inferred,1.2*r],axis=1).to_csv(ROOT/'geometry_predictions.csv',index=False)

# Paired, fixed-prediction bootstrap. Resample galaxies, never individual radii.
rng=np.random.default_rng(713)
ix=rng.integers(149,size=(10000,149))
pairs=[]
for metric,frame in [('acceleration',100*err.div(abs(obs),axis=0)),('speed',100*(ratio-1).abs())]:
    m=frame.groupby(p.galaxy).median()
    def draws(model):
        return np.median(m[model].to_numpy()[ix],axis=1)
    new=draws('blend')
    for other in ['blue','green','size','Kuzmin','RAR']:
        low,high=np.percentile(new-draws(other),[2.5,97.5])
        pairs.append([metric,other,(m.blend<m[other]).sum(),m.blend.median()-m[other].median(),low,high])
pairs=pd.DataFrame(pairs,columns=['metric','reference','wins','change','low','high'])
print(pairs.round(2))
pairs.to_csv(ROOT/'geometry_pairs.csv',index=False)

# Reproduce the original empirical target for display only.
import matplotlib.pyplot as plt
t=pd.read_csv(ROOT/'extra_acceleration_bins.csv')
t['blend']=1.2*r.blend.groupby([bins,p.galaxy]).median().groupby(level=0).median().to_numpy()
g=pd.read_csv(ROOT/'profile_fit_curves.csv')
t['blue']=1.2*(1-1/np.hypot(t.x,1))/t.x
t.to_csv(ROOT/'geometry_bins.csv',index=False)
ink,blue,red,green,purple='#193349','#126ca7','#b33343','#008267','#7342ad'
plt.rcParams.update({'font.size':11,'text.color':ink,'axes.labelcolor':ink,
                     'xtick.color':ink,'ytick.color':ink,'axes.spines.top':False,
                     'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':'#acbdc8'})
fig,(ax,delta)=plt.subplots(2,1,figsize=(11,8),sharex=True,gridspec_kw={'height_ratios':[2,1]})
fig.subplots_adjust(left=.115,right=.95,bottom=.17,top=.82,hspace=.18)
fig.text(.068,.927,'Using the measured pull of stars and gas to reshape the funnel',weight='bold',fontsize=17)
fig.text(.068,.88,'149 SPARC galaxies    /    2,700 measurements    /    Acceleration in units of 10⁻¹⁰ m/s²',fontsize=11)
for a in [ax,delta]:
    a.set_xscale('log')
    a.grid(axis='y',color='#dfe7ec')
    a.axvspan(.5,1,color='#eef1f5',zorder=-2)
    a.tick_params(length=0,pad=6)
ax.plot(g.x,g.original,lw=2,color=blue,label='Original funnel')
ax.plot(g.x,g.exponential,lw=2,ls='--',color=green,label='Empirical target')
ax.plot(t.x,t.blend,lw=2.6,color=purple,label='Revised model')
ax.scatter(t.x,t['median'],color=red,s=38,zorder=5,edgecolor='white',label='Observed medians')
ax.set_ylim(0,.81)
ax.set_ylabel('Extra acceleration')
ax.legend(frameon=False,ncol=2,loc='upper right',fontsize=10)
delta.axhline(0,color=blue,lw=1.5)
delta.plot(g.x,g.exponential-g.original,color=green,ls='--',lw=2)
delta.plot(t.x,t.blend-t.blue,color=purple,lw=2.6)
delta.set_ylabel('Change from original')
delta.set_xticks([.025,.05,.1,.2,.5,1,2,3,5,8,13],['0.025','0.05','0.1','0.2','0.5','1','2','3','5','8','13'])
delta.minorticks_off()
delta.set_xlim(.019,14)
delta.set_xlabel('Radius / galaxy transition radius',labelpad=8)
fig.text(.068,.048,'Purple shows medians from held-out galaxies. Green shows the original full-sample fit. Gray marks the transition region.',fontsize=10)
for ext in ['png','pdf']:
    fig.savefig(ROOT/f'geometry_response.{ext}',dpi=140)
