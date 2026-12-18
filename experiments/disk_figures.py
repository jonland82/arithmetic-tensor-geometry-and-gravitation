"""Vector figures for disk-response.tex. Run after geometry_response.py."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from wire_offset import ROOT

dest = ROOT.parent / 'plots'
t = pd.read_csv(ROOT/'geometry_bins.csv')
g = pd.read_csv(ROOT/'profile_fit_curves.csv')
s = pd.read_csv(ROOT/'static_funnel_bins.csv')
pairs = pd.read_csv(ROOT/'geometry_pairs.csv')
np.testing.assert_allclose(s.x,t.x)
assert t.n.sum()==2700
blue,red,green,purple='#125b94','#ac3037','#007457','#68389a'
plt.rcParams.update({'font.family':'serif','mathtext.fontset':'cm','font.size':9,
                     'pdf.fonttype':42,'axes.spines.top':False,'axes.spines.right':False,
                     'axes.edgecolor':'#717171','axes.linewidth':.6,'lines.linewidth':1.6,
                     'legend.frameon':False,'legend.fontsize':8,'legend.handlelength':2})
def panel(ax):
    ax.grid(axis='y',color='.89',lw=.5)
    ax.set_axisbelow(True)
    ax.tick_params(length=2,width=.5,pad=3)
def radial(ax):
    panel(ax)
    ax.set_xscale('log')
    ax.axvspan(.5,1,color='#edf0f2',zorder=-3)
    ax.set_xticks([.05,.1,.2,.5,1,2,5,10],['0.05','0.1','0.2','0.5','1','2','5','10'])
    ax.set_xlim(.038,14)
    ax.minorticks_off()
    ax.set_xlabel(r'Radius $R/r_c$',labelpad=1)

fig,(l,r)=plt.subplots(1,2,figsize=(6.48,2.34))
fig.subplots_adjust(left=.065,right=.98,bottom=.2,top=.87,wspace=.25)
for a in [l,r]:
    radial(a)
l.set_title(r'Circular speed $v/\sqrt{K}$',fontsize=10)
l.fill_between(s.x.to_numpy(),s.q16.to_numpy(),s.q84.to_numpy(),color='#dce5eb')
l.plot(s.x,s.funnel,color=blue,label='Two wires')
l.scatter(s.x,s.observed,color=red,s=11,zorder=4,label='Observed')
l.set_ylim(0,1.57)
l.legend(loc='lower right')
r.set_title(r'Extra acceleration $[10^{-10}\,{\rm m\,s}^{-2}]$',fontsize=10)
r.plot(g.x,g.original,color=blue)
r.plot(g.x,g.exponential,'--',color=green,label='Empirical fit')
r.scatter(t.x,t['median'],color=red,s=11,zorder=4)
r.set_ylim(0,.8)
r.legend(loc='upper right')
fig.savefig(dest/'disk-observations.pdf')

fig,(l,r)=plt.subplots(1,2,figsize=(6.48,2.38))
fig.subplots_adjust(left=.065,right=.98,bottom=.2,top=.87,wspace=.27)
for a in [l,r]:
    radial(a)
l.set_title('Extra acceleration',fontsize=10)
l.plot(g.x,g.original,color=blue)
l.plot(g.x,g.exponential,'--',color=green)
l.plot(t.x,t.blend,color=purple,label='Revised')
l.scatter(t.x,t['median'],s=12,color=red,zorder=4)
l.set_ylim(0,.8)
l.legend(loc='upper right')
r.set_title('Change from the original profile',fontsize=10)
r.axhline(0,color=blue,lw=.8)
r.plot(g.x,g.exponential-g.original,'--',color=green,label='Empirical fit')
r.plot(t.x,t.blend-t.blue,color=purple,label='Revised')
r.set_ylim(-.05,.59)
r.legend(loc='upper right')
fig.savefig(dest/'disk-correction.pdf')

fig,axes=plt.subplots(1,2,figsize=(6.45,1.82),sharey=True)
fig.subplots_adjust(left=.195,right=.978,bottom=.19,top=.81,wspace=.17)
for ax,(metric,group) in zip(axes,pairs.groupby('metric',sort=False)):
    panel(ax)
    ax.axvline(0,color='.25',ls='--',lw=.8)
    for i,row in enumerate(group.itertuples()):
        ax.plot([row.low,row.high],[-i,-i],color=purple)
        ax.plot(row.change,-i,'o',ms=4,color=purple)
    ax.set_yticks(-np.arange(5),['Two wires','Empirical fit','Size rule','Kuzmin disk','Empirical RAR'])
    ax.set_ylim(-4.45,.45)
    ax.set_title('Extra acceleration' if metric=='acceleration' else 'Circular speed',fontsize=10)
fig.savefig(dest/'disk-pairs.pdf')
