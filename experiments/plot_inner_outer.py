"""Plot an illustrative held-out galaxy with coverage of both regimes."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from wire_offset import ROOT

data = pd.read_csv(ROOT / "inner_outer_predictions.csv")
eligible = data.groupby("galaxy").filter(lambda g: (g.x < 1).sum() >= 3 and (g.x >= 3).sum() >= 3)
errors = (eligible.smooth - 1).abs().groupby(eligible.galaxy).median()
name = (errors - errors.median()).abs().idxmin()
curve = eligible[eligible.galaxy == name].sort_values("x")
fig, ax = plt.subplots(figsize=(7.6,4.4),layout="constrained")
for column,label,color,style in [("baseline","Original two wires","#777777",":"),
                                 ("triangle","ATG triangle","#aa5721","--"),
                                 ("smooth","Smooth inner / outer blend","#2464a1","-")]:
    ax.plot(curve.x,curve[column]*curve.v,style,color=color,label=label,lw=2)
ax.scatter(curve.x,curve.v,s=16,color="black",label="SPARC observations",zorder=4)
ax.axvspan(.5,1,color="grey",alpha=.10)
ax.set(xscale="log",xlabel=r"Radius $r/r_c$",ylabel="Orbital speed (km/s)",title=f"{name}  |  held-out predictions")
ax.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"inner_outer_example.png",dpi=170)
print(name, len(curve), "points,", errors[name]*100, "% median absolute error")
