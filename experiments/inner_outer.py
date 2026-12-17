"""Compare inner/outer rotation laws on the galaxy folds of wire_offset.py.

Run python experiments/inner_outer.py after wire_offset.py.
The inner empirical branch is the published RAR. The outer branch is the
paper's two wires. Smooth mixing acts on radial force (squared speed at
fixed radius). The triangle is a separate cost geometry, with vertices
(0,0), (0,2), (x,h), h=a*(Re/rc)^p. All training weights sum equally per
galaxy. No observed speed enters a test galaxy's predictors.
"""
import numpy as np
import pandas as pd
from scipy.optimize import least_squares
from wire_offset import ROOT, read_curves, summary

def triangle(x, h):
    s = np.hypot(x, h)
    t = np.hypot(x, 2-h)
    return x*x*(1/s+1/t)/(2+s+t)

def fit_geometry(data):
    x, k, b, v, size = data[["x","K","vb2","v","re_rc"]].to_numpy().T
    w = 1/np.sqrt(data.groupby("galaxy").x.transform("size").to_numpy())
    def residual(params):
        h = np.exp(params[0])*size**params[1]
        return w*np.log(np.sqrt(b+k*triangle(x,h))/v)
    # Multiple starts account for reflection of the triangle about h=1.
    fits = [least_squares(residual, start, bounds=([-4,-3],[4,3]))
            for start in [[-1,1],[.6,1],[.6,-1],[-1,-1]]]
    return min(fits, key=lambda f: f.cost).x

def main():
    data = read_curves()
    previous = pd.read_csv(ROOT/"offset_predictions.csv")
    np.testing.assert_array_equal(data.galaxy, previous.galaxy)
    np.testing.assert_allclose(data.x, previous.x)
    for column in ["fold","baseline","proportional","RAR"]:
        data[column] = previous[column]
    data["switch"] = np.where(data.x < 1, data.RAR, data.baseline)
    params = []
    for fold in sorted(data.fold.unique()):
        train = data[data.fold != fold]
        test = data[data.fold == fold]
        w = 1/np.sqrt(train.groupby("galaxy").x.transform("size"))
        def blend(d, theta):
            t, n = np.exp(theta)
            outer = 1/(1+(t/d.x)**n)
            return np.sqrt((1-outer)*d.RAR**2+outer*d.baseline**2)
        fit = least_squares(lambda z: w*np.log(blend(train,z)), [0,0],
                            bounds=(np.log([.25,.5]),np.log([8,12])))
        data.loc[test.index,"smooth"] = blend(test,fit.x)
        a,p = fit_geometry(train)
        h = np.exp(a)*test.re_rc**p
        data.loc[test.index,"triangle"] = np.sqrt(test.vb2+test.K*triangle(test.x,h))/test.v
        params.append([fold,*np.exp(fit.x),np.exp(a),p])
    models = ["baseline","proportional","RAR","switch","smooth","triangle"]
    regions = {"all":data,"inner x<1":data[data.x<1],"transition 0.5-1":data[(data.x>=.5)&(data.x<1)],
               "outer x>=1":data[data.x>=1],"far x>=3":data[data.x>=3]}
    rows = [dict(region=name,model=m,**summary(d,m)) for name,d in regions.items() for m in models]
    results=pd.DataFrame(rows)
    results.to_csv(ROOT/"inner_outer_scores.csv",index=False)
    pd.DataFrame(params,columns=["fold","blend_midpoint","blend_power","triangle_scale","triangle_power"]).to_csv(ROOT/"inner_outer_fits.csv",index=False)
    data.to_csv(ROOT/"inner_outer_predictions.csv",index=False)
    print(results.pivot(index="region",columns="model",values="P").round(2))
    print(results.pivot(index="region",columns="model",values="bias").round(2))
    # Paired galaxy bootstrap, conditional on the held-out predictions.
    scores=data[models].sub(1).abs().mul(100).groupby(data.galaxy).median()
    indices=np.random.default_rng(28).integers(len(scores),size=(10000,len(scores)))
    draws=np.median(scores.to_numpy()[indices],axis=1)
    for name in ["smooth","triangle","switch"]:
        delta=draws[:,models.index(name)]-draws[:,0]
        print(name,"P difference vs baseline, 95% interval",np.quantile(delta,[.025,.975]))
    print(params)

if __name__ == "__main__":
    main()
