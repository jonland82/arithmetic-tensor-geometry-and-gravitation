"""Exploratory circulation corrections to the saved nonlinear disk predictions."""
import numpy as np
import pandas as pd
from scipy.optimize import least_squares
from wire_offset import ROOT, summary

p = pd.read_csv(ROOT / "nonlinear_disk_predictions.csv")
x, size, k, obs, base = p[["x","re_rc","K","v","bulk"]].to_numpy().T
v0 = base * obs
g, names = pd.factorize(p.galaxy, sort=True)
assert len(names) == 149 and len(p) == 2700 and np.all(v0 > 0)
weight = 1 / np.bincount(g)[g]
rng = np.random.default_rng(237)
regions = dict(all=x>0, inner=x<.5, transition=(x>=.5)&(x<1),
               middle=(x>=1)&(x<3), outer=x>=3)

def predict(model, params):
    amplitude, scale = params
    z = x / (scale * (size if model.endswith("_light") else 1))
    t = z*z
    if model == "pressure":
        return np.sqrt(v0**2 + amplitude*k*np.log1p(t))
    if model == "scalar":
        return np.sqrt(v0**2 + amplitude*k*4*t/(1+t)**2)
    if model.startswith("gaussian"):
        shape = 2*z*np.exp(-t)
    elif model == "ring":
        shape = 4*z**3*np.exp(-t)
    else:
        shape = 2*z/(1+t)**2
    half = .5*amplitude*np.sqrt(k)*shape
    return np.hypot(v0, half) + half

models = ["pressure","scalar","soft","soft_light","gaussian","gaussian_light","ring"]
def fit(model, train):
    def residual(params):
        e = np.log(predict(model.removesuffix("_robust"),params)/obs)
        if model.endswith("_robust"):
            e *= np.sqrt(2/(1+np.hypot(1,e/.05)))
        return (np.sqrt(weight)*e)[train]
    fits = [least_squares(residual,[.1,s],bounds=([0,.15],[1,6])) for s in (.5,2.5)]
    return min(fits,key=lambda f:f.cost).x

params = []
models += [m+"_robust" for m in models]
for model in models:
    p[model] = np.nan
fold = (rng.permutation(len(names)) % 5)[g]
for i in range(5):
    test = fold == i
    for model in models:
        a = fit(model, ~test)
        params.append([i,model,*a])
        p.loc[test,model] = predict(model.removesuffix("_robust"),a)[test]/obs[test]
pd.DataFrame(params,columns=["fold","model","amplitude","scale"]).to_csv(
    ROOT/"vortex_fits.csv",index=False)
scores = []
columns = ["bulk","light_wire","RAR"] + models
for region, mask in regions.items():
    d = p[mask]
    errors = np.log(d[columns])**2
    loss = errors.groupby(d.galaxy).mean().to_numpy()
    absolute = (100*(d[columns]-1).abs()).groupby(d.galaxy).median().to_numpy()
    idx = rng.integers(len(loss),size=(5000,len(loss)))
    reference = np.median(absolute[:,0][idx],axis=1)
    for j, model in enumerate(columns):
        delta = (loss[:,j]-loss[:,0])[idx].mean(axis=1)
        lo,hi = np.percentile(delta,[2.5,97.5])
        pl,ph = np.percentile(np.median(absolute[:,j][idx],axis=1)-reference,[2.5,97.5])
        scores.append(dict(region=region,model=model,**summary(d,model),
                           P_delta_low=pl,P_delta_high=ph,
                           rms_log=100*np.sqrt(loss[:,j].mean()),mse_delta_low=lo,mse_delta_high=hi))
df = pd.DataFrame(scores)
df.to_csv(ROOT/"vortex_scores.csv",index=False)
p["fold"] = fold
p[["galaxy","x","v","fold"]+columns].to_csv(ROOT/"vortex_predictions.csv",index=False)
for metric in ["P","bias","rms_log"]:
    print(metric,df.pivot(index="model",columns="region",values=metric).round(3))
print(df[df.region=="all"][["model","mse_delta_low","mse_delta_high"]])
