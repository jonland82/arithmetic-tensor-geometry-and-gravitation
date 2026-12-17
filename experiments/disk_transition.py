"""Galaxy-level sign test for the transition-region correction."""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from wire_offset import ROOT

data = pd.read_csv(ROOT / "disk_qumond_predictions.csv")
transition = data[(data.x >= 0.5) & (data.x < 1)].copy()
transition["needed_pct"] = 100*(1/transition.baseline-1)
transition["predicted_pct"] = 100*(transition.disk/transition.baseline-1)
by_galaxy = transition.groupby("galaxy")[["needed_pct","predicted_pct"]].median()
by_galaxy["n"] = transition.groupby("galaxy").size()
by_galaxy.to_csv(ROOT / "disk_transition_galaxies.csv")
print(pd.crosstab(by_galaxy.needed_pct > 0, by_galaxy.predicted_pct > 0))
fig, ax = plt.subplots(figsize=(7,4.6), layout="constrained")
ax.axvline(0,color="0.7",lw=.9)
ax.axhline(0,color="0.7",lw=.9)
ax.scatter(by_galaxy.needed_pct,by_galaxy.predicted_pct,s=22,color="#23598a",alpha=.76)
ax.set(xlabel="Speed change needed to match observations (%)",
       ylabel="Speed change predicted by the disk solve (%)",
       title="Transition region: one point per galaxy")
ax.axline((0,0),slope=1,ls=":",lw=1,color="0.4",label="Exact correction")
ax.legend(frameon=False)
fig.savefig(ROOT / "disk_transition.png",dpi=175)

