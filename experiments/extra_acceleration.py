"""Compare extra accelerations in units of 1e-10 m/s^2. Fixed catalog inputs."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from wire_offset import ROOT, read_curves, A0, ratio

p = read_curves(include_errors=True)
assert len(p)==2700 and p.galaxy.nunique()==149
p['radius_kpc'] = p.x*p.K/A0
factor = 1.2/(p.x*p.K)
p['inferred'] = (p.v**2-p.vb2)*factor
def funnel(x):
    return 1.2*(1-1/np.hypot(1,x))/x
p['predicted'] = funnel(p.x)
speed = np.sqrt(p.vb2+p.predicted/factor)
np.testing.assert_allclose(speed/p.v,ratio(p,1))
p['lower'] = ((p.v-p.speed_error)**2-p.vb2)*factor
p['upper'] = ((p.v+p.speed_error)**2-p.vb2)*factor
p['abs_gap'] = abs(p.inferred-p.predicted)
p['percent'] = 100*p.abs_gap/p.inferred.abs().replace(0,np.nan)
p['speed_sigmas'] = (speed-p.v)/p.speed_error.replace(0,np.nan)
p['within'] = p.predicted.between(p.lower,p.upper)
assert (p.within == ((speed-p.v).abs()<=p.speed_error)).all()
p.to_csv(ROOT/'extra_acceleration.csv',index=False)
print('nonpositive',sum(p.inferred<=0),'zero error',sum(p.speed_error==0))
def stats(d):
    g=d.groupby('galaxy')
    return dict(n=len(d),galaxies=g.ngroups,typical_pct=g.percent.median().median(),
                abs_error=g.abs_gap.median().median(),within=d.within.sum(),
                within_pct=100*d.within.mean(),typical_sigma=g.speed_sigmas.apply(lambda x:x.abs().median()).median())
for name,d in [('all',p),('positive',p[p.inferred>0]),('transition',p[p.x.between(.5,1,inclusive='left')]),('outer',p[p.x>=3])]:
    print(name,stats(d))
print(p.inferred.describe())
edges=np.array([0,.1,.2,.3,.4,.5,.65,.8,1,1.25,1.5,2,2.5,3,4,5,6,7,8,10,13])
rows=[]
for lo,hi in zip(edges,edges[1:]):
    d=p[(p.x>=lo)&(p.x<hi)]
    g=d.groupby('galaxy')[['x','inferred']].median()
    rows.append(dict(x=g.x.median(),median=g.inferred.median(),lo=g.inferred.quantile(.16),
                     hi=g.inferred.quantile(.84),**stats(d)))
t=pd.DataFrame(rows)
t.to_csv(ROOT/'extra_acceleration_bins.csv',index=False)
print(t[['x','median','lo','hi']].round(2))

ink,blue,red,teal='#18334a','#0069ad','#b63940','#008374'
plt.rcParams.update({'font.size':10,'text.color':ink,'axes.labelcolor':ink,
                     'xtick.color':ink,'ytick.color':ink,'axes.spines.top':False,
                     'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':'#acc0cc'})
fig,(ax,sc)=plt.subplots(1,2,figsize=(13,6.8),gridspec_kw={'width_ratios':[1.2,1]})
fig.subplots_adjust(left=.075,right=.97,bottom=.235,top=.78,wspace=.25)
fig.text(.045,.918,'How much acceleration is missing after accounting for stars and gas?',weight='bold',fontsize=18)
fig.text(.045,.86,'Static two-wire funnel    /    149 SPARC galaxies    /    2,700 measurements    /    Accelerations in units of 10⁻¹⁰ m/s²',fontsize=11)
for a in (ax,sc):
    a.set_axisbelow(True)
    a.grid(axis='y',color='#e0e8ed')
    a.tick_params(length=0,pad=6)
ax.set_title('Radial profile across galaxies',loc='left',weight='bold',pad=12)
xx=np.geomspace(p.x.min(),p.x.max(),500)
ax.set_xscale('log')
ax.plot(xx,funnel(xx),color=blue,lw=3,label='Funnel prediction')
ax.plot(t.x,t['median'],'o',ms=6,color=red,label='Median inferred from observations')
ax.set_xticks([.025,.05,.1,.2,.5,1,2,3,5,8,13],['0.025','0.05','0.1','0.2','0.5','1','2','3','5','8','13'])
ax.minorticks_off()
ax.set_xlim(.019,14)
ax.set_ylim(0,.88)
ax.set_ylabel('Extra acceleration')
ax.set_xlabel('Radius / galaxy transition radius',labelpad=8)
ax.axvspan(.5,1,color='#eef1f3',zorder=-2)
ax.text(.707,.08,'Transition',rotation=90,ha='center',color='#546b7a',fontsize=9)
ax.legend(frameon=False,loc='upper right')
sc.set_title('Individual measurements',loc='left',weight='bold',pad=12)
sc.set_yscale('asinh',linear_width=.25)
sc.set_yticks([-25,-5,-1,0,.2,.4,.7,1,2,5,10,30],['−25','−5','−1','0','0.2','0.4','0.7','1','2','5','10','30'])
sc.minorticks_off()
sc.set_ylim(-36,45)
sc.set_xlim(0,.42)
sc.set_xlabel('Predicted extra acceleration',labelpad=8)
sc.set_ylabel('Inferred extra acceleration')
for inside,c,label in [(False,red,'Outside'),(True,teal,'Within')]:
    d=p[p.within==inside]
    sc.scatter(d.predicted,d.inferred,s=7,color=c,alpha=.38,lw=0,rasterized=True)
sc.plot([0,.42],[0,.42],color=blue,lw=2)
sc.text(.013,15,'Blue line = exact agreement',color=blue,fontsize=9)
sc.text(.013,-4,'18.9% within quoted speed error',color=teal,weight='bold')
sc.text(.013,-10,'81.1% outside',color=red,weight='bold')
fig.text(.045,.113,'Left    Each galaxy counts once per radial bin. Right    The vertical scale compresses extreme values and retains negative estimates.',fontsize=10)
fig.text(.045,.066,'Colors on the right use the reported speed errors only. Distances, inclinations and stellar mass-to-light ratios are held fixed.',fontsize=10)
for ext in ['png','pdf']:
    fig.savefig(ROOT/f'extra_acceleration.{ext}',dpi=145)
