"""Plot the original two-wire static funnel and its counterrotation null prediction."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from wire_offset import ROOT, A0, summary

p = pd.read_csv(ROOT/'nonlinear_disk_predictions.csv')
ic = pd.read_csv(ROOT/'ic719_comparison.csv')
p['observed'] = p.v / np.sqrt(p.K)
p['funnel'] = np.sqrt(p.vb2/p.K + 1 - 1/np.hypot(p.x,1))
np.testing.assert_allclose(p.funnel/p.observed,p.original)
assert len(p)==2700 and p.galaxy.nunique()==149
edges = np.array([0,.1,.2,.3,.4,.5,.65,.8,1,1.25,1.5,2,2.5,3,4,5,6,7,8,10,13])
rows=[]
for lo,hi in zip(edges,edges[1:]):
    d=p[(lo<=p.x)&(p.x<hi)]
    g=d.groupby('galaxy')[['observed','funnel','x']].median()
    rows.append(dict(lo=lo,hi=hi,**g.median().to_dict(),q16=g.observed.quantile(.16),
                     q84=g.observed.quantile(.84),**summary(d,'original')))
t=pd.DataFrame(rows)
assert t.points.sum()==len(p)
t.to_csv(ROOT/'static_funnel_bins.csv',index=False)
print(t[['x','points','galaxies']].round(2))
for d in [p,p[p.x>=3],p[p.x>=8]]:
    print(summary(d,'original'))
print((p.x*p.K/A0).agg(['min','max']))
ink,blue,red,amber='#19354a','#0065a6','#af3249','#b56208'
plt.rcParams.update({'font.size':10,'text.color':ink,'axes.labelcolor':ink,
                     'xtick.color':ink,'ytick.color':ink,'axes.spines.top':False,
                     'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':'#b6c7cd'})
fig=plt.figure(figsize=(13,6.7))
gs=fig.add_gridspec(2,2,width_ratios=[1.65,1],height_ratios=[3,1],left=.065,right=.975,
                    bottom=.235,top=.79,wspace=.28,hspace=.09)
ax=fig.add_subplot(gs[0,0])
n=fig.add_subplot(gs[1,0],sharex=ax)
gap=fig.add_subplot(gs[:,1])
fig.text(.046,.92,'Static funnel   /   Rotation speeds and counterrotation',fontsize=19,weight='bold')
fig.text(.046,.866,'Original two-wire profile with the mass scaling assumed in the galaxy model',fontsize=11)
for a in (ax,n,gap):
    a.grid(axis='y',color='#e4ebee')
    a.set_axisbelow(True)
    a.tick_params(length=0,pad=5)
ax.set_title('SPARC    /    2,700 measurements in 149 galaxies',loc='left',weight='bold',pad=10)
ax.set_xscale('log')
ax.set_xlim(.019,14)
ax.set_ylim(0,p.observed.max()*1.14)
ax.set_ylabel('Speed / predicted outer speed')
ax.tick_params(labelbottom=False)
ax.scatter(p.x,p.observed,s=6,color=ink,alpha=.11,lw=0,rasterized=True)
ax.fill_between(t.x.to_numpy(),t.q16.to_numpy(),t.q84.to_numpy(),color='#90abae',alpha=.27)
ax.plot(t.x,t.funnel,color=blue,lw=2.6,label='Static funnel + stars and gas')
ax.plot(t.x,t.observed,'o',color=red,ms=5,label='Observed median',mec='white',mew=.5)
ax.legend(frameon=False,loc='upper left',ncol=2,fontsize=9)
n.bar(t.x,t.galaxies,width=t.x*.135,color='#527882')
n.set_ylabel('Galaxies')
n.set_yticks([0,50,100])
n.set_xticks([.02,.05,.1,.2,.5,1,2,3,5,8,13],['0.02','0.05','0.1','0.2','0.5','1','2','3','5','8','13'])
n.minorticks_off()
n.set_xlabel('Radius / galaxy transition radius')
gap.set_title('IC 719    /    Counterrotating disks',loc='left',weight='bold',pad=10)
gap.set_xlim(0,3.55)
gap.set_ylim(-24,55)
gap.axhline(0,color=blue,lw=2.6,label='Static funnel')
for b,col,m,off in [('0.5',red,'o',-.025),('1.0',amber,'s',.025)]:
    gap.errorbar(ic.kpc+off,ic['gap_'+b],yerr=ic['sd_'+b],color=col,fmt=m,capsize=2,
                 ms=5,elinewidth=1,label='Inferred, b = '+b)
gap.set_ylabel('Circular speed gap (km/s)')
gap.set_xlabel('Distance from center (kpc)')
gap.legend(frameon=False,loc='upper right',fontsize=9)
fig.text(.046,.105,'Left    Each galaxy counts once per bin. Gray dots show individual speeds. Shading spans the middle 68% of galaxy medians.',fontsize=10)
fig.text(.046,.058,'Right    Two assumptions about random motion (b). Bars show simulated noise only. Data digitized from Pizzella et al. (2018), Fig. 7.',fontsize=10)
for ext in ('png','pdf'):
    fig.savefig(ROOT/f'static_funnel.{ext}',dpi=150)
