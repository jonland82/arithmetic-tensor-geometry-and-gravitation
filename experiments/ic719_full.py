"""Run with the Pizzella et al. 2018 PDF as argument, or use cached figure data."""
import sys
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from wire_offset import ROOT, G, A0

source = ROOT/'ic719_fig7.csv'
if len(sys.argv)>1:
    import pymupdf
    doc = pymupdf.open(sys.argv[1])
    paths = doc[5].get_drawings()
    # Last pair of green curves identifies the visible Fig. 7 panels.
    start, middle = [i for i,p in enumerate(paths) if p['color']==(0,1,0)
                     and len(p['items'])==343][-2:]
    data = {}
    for panel,items,x0,y0,unit in [('v',paths[start:middle],200.17,522.115,.287425),
                                  ('sigma',paths[middle:],429.49,569.14,1.0451)]:
        for component,color in [('main',(0,0,1)),('secondary',(1,0,0))]:
            points = {}
            for path in items:
                box = path['rect']
                if path['color'] != color or not .65<box.width<1.45:
                    continue
                i = round((box.x0+.708-x0)/.75567)
                if abs(i)>120 or not 463<box.y0<580: continue
                points[i] = abs((y0-(box.y0+box.y1)/2)/unit)
            data[panel+'_'+component] = points
    raw = pd.DataFrame(data).dropna().sort_index()
    raw.index = raw.index*.75567/27.28
    raw.index.name='signed_kpc'
    assert 175<=len(raw)<=182 and raw.min().min()>0
    raw.to_csv(source,float_format='%.5f')
raw=pd.read_csv(source)
print(raw.describe().round(2))
# Equal weight for each available side in each radial interval.
x=raw.signed_kpc
bins=np.r_[np.arange(.6,3.1,.3),3.4]
cols=raw.columns[1:]
side=raw.groupby([np.digitize(abs(x),bins),np.sign(x)])[cols].mean()
avg=side.groupby(level=0).mean()
r=abs(x).groupby(np.digitize(abs(x),bins)).mean().to_numpy()
count=side.groupby(level=0).size().to_numpy()
print(avg.round(1),r,count)
fits=pd.read_csv(ROOT/'vortex_fits.csv')
a,s=fits.loc[fits.model=='gaussian_robust',['amplitude','scale']].median()
rc=np.sqrt(G*6.07e10/A0)
def model(radius):
    z=radius/(s*rc)
    return 2*a*np.sqrt(A0*rc)*z*np.exp(-z*z)

def infer(values,b):
    u=values[:,:,:2]/np.sin(np.deg2rad(77))
    sig=values[:,:,2:]/np.sin(np.deg2rad(77))
    # Smooth exponential radial variance profile, fitted to each component.
    w=r-r.mean()
    slope=-np.einsum('r,nrc->nc',w,np.log(sig**2))/(w@w)
    q=sig**2*(1+(r[:,None]*(1/np.array([1.5,1])+slope[:,None,:])-1)/b)
    return np.diff(u*u+q,axis=2)[:,:,0]/u.sum(axis=2)

rng=np.random.default_rng(719)
means=avg.to_numpy()
draws=means+rng.normal(size=(20000,*means.shape))*[5,5,10,10]/np.sqrt(count[:,None])
draws=draws[(draws>0).all(axis=(1,2))]
out=pd.DataFrame(dict(kpc=r,sides=count,predicted=model(r)))
for b in [.5,1.]:
    out[f'gap_{b}']=infer(means[None],b)[0]
    out[f'sd_{b}']=infer(draws,b).std(axis=0)
print(out.round(1))
out.to_csv(ROOT/'ic719_comparison.csv',index=False,float_format='%.3f')

ink,blue,red,amber='#18334a','#0065a6','#af3249','#b56208'
plt.rcParams.update({'font.size':10,'text.color':ink,'axes.labelcolor':ink,
                     'xtick.color':ink,'ytick.color':ink,'axes.spines.top':False,
                     'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':'#acbdc8'})
fig=plt.figure(figsize=(12,7.8))
grid=fig.add_gridspec(2,2,height_ratios=[1.65,1],left=.08,right=.97,bottom=.19,top=.82,hspace=.56,wspace=.22)
wide=fig.add_subplot(grid[0,:])
zoom=fig.add_subplot(grid[1,0])
direct=fig.add_subplot(grid[1,1])
fig.text(.055,.935,'IC 719   /   Speed difference between counterrotating disks',fontsize=19,weight='bold')
fig.text(.055,.89,'Secondary minus main disk   •   Gaussian vortex with the secondary disk favored   •   No fit to IC 719',fontsize=11)
for ax in [wide,zoom,direct]:
    ax.grid(axis='y',color='#e3eaef')
    ax.axhline(0,color='#91a4b1',lw=.9)
    ax.tick_params(length=0,pad=5)
    ax.set_xlabel('Distance from center (kpc)')
    ax.set_ylabel('Gap (km/s)')
for ax,end in [(wide,24),(zoom,3.5)]:
    rad=np.linspace(0,end,600)
    ax.set_xlim(0,end)
    ax.set_ylim(-20,45)
    ax.plot(rad,model(rad),lw=2.7,color=blue,label='Vortex prediction')
    for b,col,m,off in [(.5,red,'o',-.025),(1.,amber,'s',.025)]:
        ax.errorbar(r+off,out[f'gap_{b}'],yerr=out[f'sd_{b}'] if ax==zoom else None,
                    color=col,fmt=m,capsize=2,ms=4.5,elinewidth=1,label=f'Inferred, b = {b:g}')
wide.axvspan(abs(x).min(),abs(x).max(),color='#e8f1f6',zorder=-2)
wide.set_xticks(np.arange(0,25,2))
wide.text(1.95,37,'Data coverage',ha='center',weight='bold')
peak=s*rc/np.sqrt(2)
wide.scatter(peak,model(peak),s=35,color=blue)
wide.text(peak,36,f'Predicted peak at {peak:.1f} kpc',color=blue,ha='center',weight='bold')
wide.text(13,-12,'No paired measurements here in the source',ha='center',color='#536b7b')
wide.legend(loc='upper right',frameon=False)
zoom.set_title('Circular speed estimates with noise bars',loc='left',weight='bold',pad=10)
direct.set_title('Observed line-of-sight speed differences',loc='left',weight='bold',pad=10)
for mask,c,name in [(x<0,'#714e94','Negative slit side'),(x>0,'#007962','Positive slit side')]:
    direct.scatter(abs(x[mask]),(raw.v_secondary-raw.v_main)[mask],s=10,color=c,label=name)
direct.set_xlim(0,3.5)
direct.set_ylim(-10,65)
direct.legend(frameon=False,ncol=2,fontsize=9,loc='upper center')
fig.text(.055,.094,'The two estimates assume different ratios of azimuthal to radial velocity variance (b). Bars show simulated noise only (±1 SD).',fontsize=10)
fig.text(.055,.056,'Source   Pizzella et al. (2018), Fig. 7   •   179 digitized positions, spatially correlated   •   Only one side extends past 2.85 kpc.',fontsize=10)
for ext in ['png','pdf']:
    fig.savefig(ROOT/f'ic719_full.{ext}',dpi=150)
