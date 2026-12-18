# Does circulation improve the nonlinear disk prediction?

Run `python experiments/vortex.py` using the saved nonlinear disk predictions.
The script recovers the baseline speed v0 from its stored predicted/observed
ratio and observed speed. It fits two shared parameters per extension.
The observations enter the loss, never the circulation profile.

Let K = sqrt(G M a0), rc = sqrt(G M / a0), z = r/(s rc), t = z^2.
For the light variants replace rc in z by the half-light radius.
Here s is a fitted scale and a is a nonnegative amplitude.

## Circulation in the orbital action

Postulate a planar Lagrangian per unit mass
L = (rdot^2 + r^2 phidot^2)/2 - Phi0(r) - r A(r) phidot.
For positive circular speed, v^2 = v0^2 + v D with D = d(r A)/dr.
Use v = D/2 + sqrt(v0^2 + D^2/4). The chosen sign favors the observed
rotation direction. Reversing the relative direction reverses D in this
speed equation. This gives a test with counterrotating tracers at equal
radius. A scalar potential alone predicts equal speed magnitudes.

| Model | r A / (a sqrt(K) s rc) | D / (a sqrt(K)) |
|---|---|---|
| soft | t/(1+t) | 2z/(1+t)^2 |
| gaussian | 1-exp(-t) | 2z exp(-t) |
| ring | 2[1-(1+t)exp(-t)] | 4z^3 exp(-t) |

The Gaussian describes the curl of A. The field is prescribed, with no
equation for generation by matter, backreaction or self-consistent fluid
evolution. These are hypothetical couplings added to the nonlinear field.

## Controls

For the pressure proxy take swirl proportional to z/(1+t). Radial pressure
balance dp/dr = density times swirl squared divided by r gives a pressure
deficit proportional to 1/(1+t) relative to infinity. Treating this as
extra load on the unscreened linear interface and integrating r times the
deficit gives delta(v^2) = a K log(1+t), absorbing constants into a.
This hybrid proxy eventually destroys the plateau for any positive a.

The scalar control adds delta(v^2) = 4 a K t/(1+t)^2, equivalently
delta(Phi) = -2 a K/(1+t). It peaks in squared speed at z=1 and preserves
the limiting speed. Neither control is derived from ATG.

## Evaluation

Five folds hold out entire galaxies. Each training galaxy has equal total
weight in mean squared natural log speed error. The robust variant uses
pseudo-Huber loss with scale 0.05. Bounds are 0 to 1 for a and 0.15 to 6
for s. Fits, held-out speed ratios and regional scores are saved as CSV.
P is the median across galaxies of median absolute percentage speed error.
The paired 95% intervals resample galaxies 5,000 times with predictions
fixed. They omit refitting, model selection and catalog uncertainty.

| Model | P overall | Transition bias | Transition P | Outer P |
|---|---:|---:|---:|---:|
| Nonlinear field | 9.18 | -6.79 | 13.27 | 9.13 |
| Gaussian robust | 9.13 | +1.12 | 11.43 | 9.04 |
| Scalar | 8.80 | +0.73 | 10.43 | 9.77 |

All values are percentages. Transition covers 0.5 <= r/rc < 1 and outer
covers r/rc >= 3. Median fold parameters (a,s) are (0.210,1.740) for
Gaussian robust and (0.140,1.168) for scalar. The scalar robust fit also
rounds to 8.80% overall. Both approaches reduce mean squared log error,
but both intervals for overall P change include zero. Gaussian with ordinary
least squares gives 9.48% overall. The preferred fit depends on the loss.
These comparisons reuse the development sample and do not identify a vortex.
