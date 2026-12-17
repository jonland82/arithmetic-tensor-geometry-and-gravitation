"""Score the disk solve and bootstrap matched whole galaxies."""
import numpy as np
import pandas as pd
from wire_offset import ROOT,summary

p=pd.read_csv(ROOT/"nonlinear_disk_predictions.csv")
checks=pd.read_csv(ROOT/"nonlinear_disk_checks.csv")
print(checks.groupby("label").agg(dict(steps="max",residual="max",minimum="min")))
if "fine" in p:
    print("Absolute relative speed change (%)",np.percentile(100*abs(p.fine/p.bulk-1),[50,95,99,100]))
regions={"all":p,"inner":p[p.x<.5],"transition":p[(p.x>=.5)&(p.x<1)],
         "middle":p[(p.x>=1)&(p.x<3)],"outer":p[p.x>=3]}
rng=np.random.default_rng(20261217)
rows=[]
for key,d in regions.items():
    errors=(100*(d.loc[:,"RAR":]-1).abs()).groupby(d.galaxy).median()
    ix=rng.integers(len(errors),size=(10000,len(errors)))
    new=np.median(errors.bulk.to_numpy()[ix],axis=1)
    for name in errors.columns:
        change=new-np.median(errors[name].to_numpy()[ix],axis=1)
        low,high=np.percentile(change,[2.5,97.5])
        rows.append(dict(region=key,model=name,**summary(d,name),
                         bulk_wins=sum(errors.bulk<errors[name]),
                         delta=errors.bulk.median()-errors[name].median(),low=low,high=high))
df=pd.DataFrame(rows)
df.to_csv(ROOT/"nonlinear_disk_scores.csv",index=False)
print(df.pivot(index="model",columns="region",values="P").round(3))
print(df[df.model.isin(["bulk","light_wire"])].round(3).to_string(index=False))
