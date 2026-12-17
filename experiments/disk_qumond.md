# Disk test of the two-wire QUMOND function

For each isolated axisymmetric galaxy, solve
$$\nabla^2\Phi=\nabla\cdot[\nu(|\nabla U|/a_0)\nabla U],\qquad
\nu(y)=1+y^{-1/2}-(1+y)^{-1/2},$$
with Newtonian baryonic potential U. The function follows from the
paper's exterior point-mass law. Its extension to arbitrary mass
distributions via QUMOND is a hypothesis. The 3D solve enforces a
curl-free physical force. Axisymmetry and reflection symmetry reduce
the independent spatial coordinates to radius and polar angle.

## Inputs and geometry

The sample, velocity cuts, mass-to-light factors and acceleration scale
are imported from wire_offset.py. Use all tabulated baryonic radii in
the reconstruction, then score the same 2700 selected measurements.
For each galaxy the combined disk and gas density is a nonnegative sum
of annuli Gaussian in log spherical radius. The angular density is
proportional to exp[-(cos(theta)/h)^2/2]. The fiducial h=0.10 is an
assumed opening ratio, not a measured vertical scale height. Gas and
stars share the same vertical profile. The bulge enclosed mass follows
the running maximum of its catalog spherical enclosed mass, with a
constant-density central continuation and finite total mass.
Nonnegative least squares matches the signed gas plus stellar disk
squared-speed contribution, with a soft penalty for missing the catalog
total mass and weak smoothing of the annular masses. No observed speed
is fit. Midplane forces constrain, but cannot uniquely determine, the
3D density. This run neglects external fields, warps and noncircular motion.

## Solver checks

Expand the Newtonian density and projected extra force in even
Legendre modes. Solve each non-monopole Poisson equation on a logarithmic
radial mesh with distant boundaries. Obtain the radial monopole directly
from integrated mass or the angle-averaged flux. Project the angular
divergence by integration by parts. The default uses 600 radial nodes
and harmonics up to degree 40. Refinement to 900 and degree 64 changes
95% of scored speeds by less than 0.021%. In the analytic razor-thin
Kuzmin test with degree 64, the maximum extra-force error is 1.59% for
0.5 < R/a < 30. A razor-thin source converges more slowly in angle.
Every scored fiducial prediction has positive squared speed.

The galaxy-weighted typical difference between reconstructed and catalog
Newtonian speeds is 0.52% overall and 0.15% near the transition.
Using catalog midplane Newtonian speeds plus only the reconstructed extra
force gives a 12.82% transition underestimate. Opening ratios of 0.05
and 0.20 give 14.28% and 12.94% underestimates, respectively. These are
sensitivity tests, not an uncertainty distribution over real galaxies.

## Reproduction

Run python experiments/disk_qumond.py, then python experiments/disk_transition.py.
Scores use the manuscript's median of within-galaxy median fractional
speed errors. The transition sign comparison uses each galaxy's median
observed-to-original speed ratio versus its median disk-to-original
speed ratio. The columns baseline, algebraic, disk, thin, thick, fine,
and catalog_plus_extra in the predictions file are predicted/observed
speed ratios. Geometry and observational uncertainties are not marginalized.
