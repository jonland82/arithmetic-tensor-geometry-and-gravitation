"""Empirical fits to the plotted SPARC medians. Run after extra_acceleration.py."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.optimize import least_squares

root = Path(__file__).resolve().parent
data = pd.read_csv(root/'extra_acceleration_bins.csv')
x,y = data[['x','median']].to_numpy().T
# Use the observed bin scatter to downweight noisy inner bins. The floor
# prevents the narrowest outer bins dominating the visual fit.
scale = np.maximum(.025, (data.hi-data.lo).to_numpy()/(2*np.sqrt(data.galaxies.to_numpy())))
data['scatter_scale']=scale
def original(x):
    return 1.2*(1-1/np.hypot(1,x))/x

def curve(name,x,a,b,p=1,q=2):
    z=x/b
    if name=='rescaled':
        return a*original(z)
    if name=='warped':
        return a*original(z+p*z**q)
    if name=='exponential':
        return a*(1-np.exp(-z**p))/z
    return a*z**p/(1+z**q)**((p+1)/q)

models={'rescaled':[1,.5],'warped':[1.5,.7,.4,.3],'exponential':[1,.6,1.2],
        'rounded':[.7,1.6,.2],'flexible':[.7,1.6,.2,2.]}
def fit(name,mask):
    initial=models[name]
    n=len(initial)
    low=[.01,.02,1.01 if name=='exponential' else .01,.3][:n]
    high=[10,10,5,10][:n]
    if name=='warped':
        low[-1],high[-1]=.01,1.
    def residual(theta):
        return ((curve(name,x,*theta)-y)/scale)[mask]
    return least_squares(residual,initial,bounds=(low,high)).x

scores=[]
grid=np.geomspace(.019,14,1200)
lines=pd.DataFrame(dict(x=grid,original=original(grid)))
for key in ['original',*models,'equal']:
    name='flexible' if key=='equal' else key
    if key=='equal':
        scale=np.ones_like(x)
    theta=[]
    pred=held=original(x)
    if name!='original':
        theta=fit(name,x>0)
        pred=curve(name,x,*theta)
        held=np.array([curve(name,r,*fit(name,x!=r)) for r in x])
        lines[key]=curve(name,grid,*theta)
    name=key
    scale=data.scatter_scale.to_numpy()
    data[name]=pred
    data[name+'_held']=held
    scores.append(dict(model=name,rmse=np.mean((pred-y)**2)**.5,
                       held_rmse=np.mean((held-y)**2)**.5,
                       held_scaled=np.mean(((held-y)/scale)**2)**.5,
                       peak_x=grid[lines[name].argmax()],peak=lines[name].max(),
                       **dict(zip('abpq',theta))))
scores=pd.DataFrame(scores)
print(scores.to_string(index=False))
print(data[['x','median','rounded','flexible']].round(3))
scores.to_csv(root/'profile_fit_scores.csv',index=False)
data.to_csv(root/'profile_fit_bins.csv',index=False)
lines.to_csv(root/'profile_fit_curves.csv',index=False)
best=scores.loc[scores.held_rmse.idxmin(),'model']
assert best=='exponential'
for col in ['original',best,'equal']:
    delta=np.diff(lines[col])
    assert sum(np.diff(np.sign(delta))!=0)==1
    print(col,'median absolute deviation from points',np.median(abs(data[col]-y)))

ink,blue,red,green='#193349','#126ca7','#b33343','#008267'
plt.rcParams.update({'font.size':11,'text.color':ink,'axes.labelcolor':ink,
                     'xtick.color':ink,'ytick.color':ink,'axes.spines.top':False,
                     'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':'#acbdc8'})
fig,ax=plt.subplots(figsize=(10.8,6.6))
fig.subplots_adjust(left=.098,right=.96,bottom=.21,top=.81)
fig.text(.058,.915,'Fitting the missing acceleration across 149 galaxies',weight='bold',fontsize=19)
fig.text(.058,.857,'20 radial medians   /   One smooth peak and a declining tail',fontsize=12)
ax.set_xscale('log')
ax.grid(axis='y',color='#dfe7ec')
ax.axvspan(.5,1,color='#eef2f5',zorder=-2)
ax.text(.705,.045,'Transition',rotation=90,ha='center',color='#526575',fontsize=9)
ax.plot(grid,lines.original,lw=2.4,color=blue,label='Original funnel')
ax.plot(grid,lines.equal,lw=1.8,ls='--',color='#786887',label='Equal weight per bin')
ax.plot(grid,lines[best],lw=3,color=green,label='Best held-out fit')
ax.scatter(x,y,color=red,s=55,zorder=5,edgecolor='white',label='Observed medians')
ax.set_xticks([.025,.05,.1,.2,.5,1,2,3,5,8,13],['0.025','0.05','0.1','0.2','0.5','1','2','3','5','8','13'])
ax.minorticks_off()
ax.set_xlim(.019,14)
ax.set_ylim(0,.81)
ax.set_ylabel('Extra acceleration (10⁻¹⁰ m/s²)')
ax.set_xlabel('Radius / galaxy transition radius',labelpad=8)
ax.tick_params(length=0,pad=6)
ax.legend(frameon=False,loc='upper right',ncol=2,fontsize=10)
fig.text(.06,.063,'Green gives less weight to bins with wider scatter. Each bin was left out once to compare predictions.',fontsize=10)
for ext in ['png','pdf']:
    fig.savefig(root/f'profile_fit.{ext}',dpi=150)
