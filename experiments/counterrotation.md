# Counterrotating stars in IC 719

Run python experiments/counterrotation.py using vortex_fits.csv. Positive
differences favor the secondary disk. From the two roots of the orbital
equation in vortex.md, the difference of circular speed magnitudes is
exactly D. The Gaussian parameters are the medians of the five robust
SPARC fits. The model supplies no orientation for a two-disk system.
The secondary-favored hypothesis predicts +D, the reverse predicts -D.

[Katkov et al. (2013)](https://doi.org/10.1088/0004-637X/769/2/105)
estimate 60 billion solar masses in stars and at least 0.7 billion in gas.
Use their sum as a proxy. [Pizzella et al. (2018)](https://www.mpe.mpg.de/~saglia/journals_pdf/pizzella2018.pdf)
give inclination 77 degrees and exponential light scales 1.5 and 1 kpc.
Their rounded summary speeds near 2 kpc give a 30 km/s gap. The profile
test instead uses approximate manual readings from both sides of Fig. 7
at matched radii. The script includes the readings. Treat differences of
a few km/s as unresolved. The separate CSV without the profile suffix
explores the text summary using hypothetical dispersions and gradients.

## Random motion

For a steady thin axisymmetric disk with negligible tilt and radial flow,
the radial moment equation gives U_i^2 + Q_i = v0^2 +/- D U_i, using
positive mean speed magnitudes U_i. This follows by averaging the radial
force, which is linear in signed azimuthal velocity. Subtracting eliminates
v0^2. Thus inferred D = U2 - U1 + (Q2 - Q1)/(U1 + U2).
Here Q = sigma_phi^2 [1 + (r/h + slope - 1)/b], with b = sigma_phi^2 /
sigma_R^2 constant and slope = -d ln(sigma_R^2)/d ln r. Estimate slopes
separately by log-linear fits. Approximate major-axis speeds and azimuthal
dispersions by dividing projected measurements by sin(i). This ignores
vertical motions, integration through the inclined disks and beam smearing.

| Radius (kpc) | Predicted D | Inferred D, b=0.5 | Inferred D, b=1 |
|---|---:|---:|---:|
| 1.5 | 7.5 | 20 | 20 |
| 2.0 | 9.9 | 8 | 10 |
| 2.5 | 12.3 | 6 | 9 |

Units are km/s. The observed central estimates trend downward while the
prediction rises. To estimate sensitivity, perturb each side independently
with Gaussian errors of 5 and 10 km/s for speeds and dispersions (Fig. 7),
refit slopes and use the resulting covariance to weight the profile.
In units of the predicted signal, the fitted amplitude is 0.16 with noise
SD 0.88 for b=0.5 and 0.60 with SD 0.57 for b=1. These are illustrative
noise scales, excluding figure reading, decomposition covariance, profile
assumptions and mass uncertainty. Neither case distinguishes zero from
one convincingly. No independent physical rule picks the sign here.

[Johnston et al.](https://academic.oup.com/mnras/article/428/2/1296/1006180)
report coadded flat-region speeds 143 and 118 km/s in NGC 4550. A common
Q coefficient of 1.96 times the respective projected dispersion squared
would erase that gap in projected units. This illustrates degeneracy only.
The coadded values are unsuitable for the matched-radius profile test.
