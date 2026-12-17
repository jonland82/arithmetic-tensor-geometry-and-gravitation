# Solving the nonlinear two-wire field for SPARC disks

The test asks whether the extra-field energy in bulk_tension.md still predicts the rotation curves when the Newtonian and extra fields see the same extended source. Run python experiments/nonlinear_disk.py followed by python experiments/nonlinear_scores.py.

## Source

We retain the cuts and units of wire_offset.py and the annular reconstruction of disk_qumond.py. The latter now optionally returns the source before applying any modified gravity. The signed catalog gas and stellar disk squared speeds constrain a combined nonnegative annular mass profile. The bulge is spherical. No observed rotation speed enters the mass optimization. The measured speeds and their errors enter selection and scoring. The reconstruction is nonunique, and an assumed common angular thickness for stars and gas is a simplification. These are inferred sources, not direct three-dimensional mass measurements.

## Flux solution

Use units of transition radius, total catalog mass, and acceleration a0. The extra potential W is in units of K. Write g for the dimensionless gradient magnitude. The selected n = 2 equation is

$$\nabla\cdot J=4\pi\rho,\qquad J=\frac{g}{(1-g)^2}\nabla W.$$

In the upper hemisphere let $u=\ln r$, $\mu=\cos\theta$ and $j=r^2 J$. Let L be the enclosed mass integrated from the plane to angular coordinate $\mu$. For our smooth sources L equals the disk mass inside r times its normalized angular cumulative profile plus the bulge mass inside r times $\mu$. We solve for a scalar H with

$$j_r=H_\mu,\qquad j_\theta=(H_u-L_u)/\sqrt{1-\mu^2}.$$

With H zero on the plane and equal to total enclosed mass on the axis, this enforces the divergence constraint and reflection symmetry. In the razor-thin test L includes the entire disk mass inside r immediately above the plane, which supplies the required nonzero vertical flux there.

The inverse law is $r\nabla W=j/(\sqrt{|j|}+|j|/r)$. Minimize the integral over u and mu of the radial primitive of this vector function in j-space. Varying H imposes zero curl of the inverse field. Free H at the distant radial limits gives equipotential end surfaces. This procedure allows the flux to differ from the Newtonian field. Applying a scalar boost to that field pointwise would generally violate zero curl.

Use linear triangles averaged over both diagonal choices, with a mesh concentrated toward the plane. Damped Newton steps solve the banded positive Hessian system. A floor of $10^{-10}$ inside the square root regularizes vanishing flux. The stopping diagnostic is the maximum absolute discrete gradient component with constant integration factors removed. The plane value of the radial flux uses the first angular interval. Add the resulting radial squared-speed contribution to the reconstructed Newtonian term at each catalog radius.

## Checks and interpretation

The Kuzmin test uses unit disk scale and compares the extra force to the exact two-wire solution between 0.5 and 30 scale lengths. Maximum relative errors are 0.45% and 0.32% on the two test grids. For the galaxy run, increasing radial nodes from 360 to 600, angular intervals from 24 to 40 and Newtonian harmonic degree from 40 to 56 changes the median predicted speed by 0.018% in absolute relative terms. The 95th percentile is 0.81% and the maximum is 2.58%. This comparison includes refitting the source. The overall error rounds to 9.18% on both meshes.

All model columns in nonlinear_disk_predictions.csv from RAR onward are predicted speed divided by measured speed. Bulk uses angular width 0.10 in mu. Thin and thick use 0.05 and 0.20. Catalog substitutes the tabulated Newtonian contribution while retaining the nonlinear extra field. Light_wire uses the earlier Kuzmin approximation for the extra field with light radius divided by sqrt(3). Original sets the disk scale to the transition radius. RAR is the empirical radial acceleration relation of the earlier papers.

In nonlinear_disk_scores.csv, P is the median across galaxies of each galaxy's median absolute percentage speed error. Bias uses signed errors. E is the median within-galaxy RMS logarithmic error in dex. Regions are split at 0.5, 1 and 3 transition radii. Overall scores are computed anew per galaxy across all its radii. They are not averages of regional scores. Delta is bulk P minus the row model's P. Low and high are the 2.5 and 97.5 percentiles for 10,000 paired resamples of whole galaxies. The sample has been reused for model development. These intervals omit source and observational systematics.

## Result

All 596 solves reached the residual target of 1e-7 and gave positive total squared speeds at every scored radius. The fiducial solve achieves P = 9.18% across 149 galaxies and 2,700 points. The change from the light-based wire approximation is -0.09 percentage points (paired 95% interval -1.31 to +1.97). Only 69 of 149 galaxies improve. The logarithmic error increases from 0.0502 to 0.0553 dex.

The transition bias returns to -6.79% across 105 galaxies, versus -0.58% in the light-based wire approximation. It remains -7.02% on the refined grid, -7.06% for the thin disk, -6.30% for the thick disk and -6.45% with the catalog Newtonian contribution. The tested thickness changes and Newtonian reconstruction errors therefore appear insufficient to explain the shortfall. Outer P is 9.13%, versus 8.94% in the light-based wire model. The small overall difference does not establish a predictive advantage.
