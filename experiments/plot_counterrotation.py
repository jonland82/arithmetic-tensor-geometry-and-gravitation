"""Draw the matched-radius comparison and Gaussian extrapolation for IC 719."""
import matplotlib.pyplot as plt
from counterrotation import ROOT, np, split, mass, a, s, A0, G, radii, results, sig, gradient, h, v

ink, blue, red, gold = '#172f43', '#006aa6', '#b23d35', '#ae6500'
plt.rcParams.update({'font.size':11,'text.color':ink,'axes.labelcolor':ink,
                     'xtick.color':ink,'ytick.color':ink,'axes.spines.top':False,
                     'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':'#afbdc5'})
fig,(ax,wide)=plt.subplots(1,2,figsize=(12,6.3))
fig.subplots_adjust(left=.085,right=.97,bottom=.24,top=.73,wspace=.24)
fig.text(.055,.92,'IC 719   /   Speed gap between counterrotating disks',fontsize=20,weight='bold')
fig.text(.055,.86,'Secondary minus main circular speed (km/s), assuming the vortex favors the secondary disk',fontsize=12)
for panel,lo,hi in [(ax,1.3,2.7),(wide,0,24)]:
    x=np.linspace(lo,hi,501)
    panel.set_xlim(lo,hi)
    panel.grid(axis='y',color='#e1e8ec')
    panel.axhline(0,color='#81949f',lw=1)
    panel.plot(x,split(mass,x,a,s),lw=3,color=blue,label='Gaussian vortex')
    panel.set_xlabel('Distance from center (kpc)',labelpad=9)
    panel.tick_params(length=0,pad=6)
ax.set_title('Three radii tested',loc='left',weight='bold',pad=13)
wide.set_title('Predicted spread beyond the test',loc='left',weight='bold',pad=13)
ax.set_ylim(-20,55)
ax.set_xticks(radii)
ax.set_ylabel('Speed gap (km/s)')
for b,offset,c,m in [(.5,-.023,red,'o'),(1.,.023,gold,'s')]:
    q=sig**2*(1+(radii[:,None]/h+gradient[:,None,:]-1)/b)
    noise=(np.diff(v**2+q,axis=2).squeeze(-1)/v.sum(axis=2)).std(axis=0)
    y=results[f'inferred_b{b}']
    ax.plot(radii,y,ls='--',lw=1.4,color=c)
    ax.errorbar(radii+offset,y,yerr=noise,fmt=m,color=c,capsize=4,lw=1.25,
                label=f'Inferred, b = {b:g}')
wide.axvspan(1.5,2.5,color='#dfe8e9',zorder=-1)
wide.set_ylim(0,40)
wide.set_xticks(np.arange(0,25,4))
peak=s*np.sqrt(G*mass/A0/2)
height=split(mass,peak,a,s)
wide.plot(peak,height,'o',color=blue)
wide.text(peak,height+2,f'Peak at {peak:.1f} kpc',ha='center',color=blue,weight='bold')
wide.text(2,35,'Tested',ha='center',fontsize=10)
ax.legend(loc='upper right',frameon=False,fontsize=10)
fig.text(.055,.088,'Dashed lines connect estimates under two assumptions about random stellar motion (b). Points are offset for visibility.',fontsize=10)
fig.text(.055,.044,'Bars show simulated noise (±1 SD) only. Based on approximate readings from Pizzella et al. (2018), Fig. 7.',fontsize=10)
for ext in ['png','pdf']:
    fig.savefig(ROOT/f'counterrotation_spread.{ext}',dpi=160)
