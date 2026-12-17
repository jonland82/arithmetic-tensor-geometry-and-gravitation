"""Check the two-wire light-deflection integral and compare its outer amplitude."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.integrate import quad
from wire_offset import G, A0

# Mistele et al. (2024), Table 2, all morphologies, 50 < R < 300 kpc.
log_mass = np.array([10.10, 10.66, 10.96, 11.29])
observed = np.array([137.3, 182.1, 204.7, 260.2])
error = np.array([11.5, 10.8, 8.2, 6.2])
K = np.sqrt(G * 10**log_mass * A0)
rc = K / A0
speed = np.sqrt(K)
# Bound the finite-radius correction using the smallest radius in the stack
# for a point lens at the representative mass; this is not a shear-stack fit.
x = 50 / rc
finite_factor = np.sqrt(1 + 1/x - 1/np.hypot(1,x))
out = pd.DataFrame(dict(log_mass=log_mass, predicted=speed, observed=observed,
                        stat_error=error, fractional_error=speed/observed-1,
                        residual_in_stat_errors=(speed-observed)/error,
                        representative_correction_50kpc=finite_factor-1))
print(out.round(4).to_string(index=False))
out.to_csv(Path(__file__).with_name("weak_metric_lensing.csv"),index=False)
# z=b*t, compare quadrature of the original line-of-sight force with
# the closed form in units K/c^2. Rationalize 1-1/s near the origin.
for q in np.geomspace(.01,100,17):
    def integrand(t):
        s = np.sqrt(1 + q*q*(1+t*t))
        return 4*q*q/(s*(s+1))
    numeric = quad(integrand,0,np.inf)[0]
    np.testing.assert_allclose(numeric,4*np.arctan(q),rtol=1e-8)
