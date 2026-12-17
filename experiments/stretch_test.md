# Testing the physical radial stretch

The spherical candidate is a spatial metric with radial ruler length
$d\ell=S\,dR$, areal radius $R$, and $S=\sqrt{1+(R/r_c)^2}$.
The force law in the proposed Newtonian model conserves flux per unit visible
mass. This note tests two consequences. The spacetime completion below assumes
minimal coupling of stars and photons. ATG supplies the length formula, while
both physical identifications are additional assumptions.

## An extension to disks

Let $U$ be the isolated Newtonian potential of the baryons, zero at infinity,
and $K=\sqrt{GMa_0}$. Stretch the normal to its equipotential surfaces by
$S=\sqrt{1+(K/|U|)^2}$, leaving tangent directions unchanged. This particular
choice recovers the spherical stretch outside a point source. Where the
gradient is nonzero the Cartesian spatial metric is
$h_{ij}=\delta_{ij}+(S^2-1)n_i n_j$ with $n=\nabla U/|\nabla U|$.
Working away from critical points suffices for the midplane test. Set
$d\Phi=S(U)dU$. This is integrable and
$\sqrt{\det h}\,h^{-1}\nabla\Phi=\nabla U$, so the divergence gives the
original baryonic mass per coordinate volume. This convention keeps the
mass of each coordinate volume fixed under the deformation. In the
axisymmetric reflection-symmetric midplane the azimuthal metric stays
$R^2$ and circular motion gives $v_c^2=R\partial_R\Phi=S v_b^2$.

We integrated $v_b^2/R$ inward from the last tabulated radius using all
catalog baryonic contributions, with a monopole exterior
$U(R_{last})=-GM/R_{last}$. This tail and the use of the catalog's
Euclidean mass reconstruction are approximations. The calculation is a
specified candidate extension, not a uniqueness result or a refit of the
photometry in a new metric. Scores in stretch_scores.csv use the existing
149-galaxy selection and galaxy-weighted medians.

## A light-ray test independent of the disk extension

Use the static spherical spacetime
$ds^2=-N(R)^2c^2dt^2+S(R)^2dR^2+R^2d\Omega^2$.
For circular timelike geodesics the physical speed obeys
$v_c^2/c^2=d\ln N/d\ln R$. Thus $N$ increases in the orbital region and
changes very little over a factor of two in radius at galaxy speeds.
For a null geodesic with turning point $R_p$, its unsigned azimuthal rate is

$$
\left|\frac{d\phi}{dR}\right|=
\frac{S(R)}{R\sqrt{(R N(R_p)/(R_p N(R)))^2-1}}.
$$

This follows from the conserved energy and angular momentum of the ray.
For an increasing lapse the constant-lapse integral is a lower bound.
From $2R_p$ to $R_p$ and back to $2R_p$, the sweep for $R_p=3r_c$ is at least

$$
2\int_0^{\pi/3}\sqrt{1+9\sec^2 u}\,du
=8.185\ \mathrm{rad}\quad\text{(approximately)}.
$$

The sweep is about 469 degrees, versus 120 degrees in flat space.
This is an azimuthal sweep over a finite annulus, not an observed image
separation. If the exterior is smoothly matched to an asymptotically flat
region with a single turning point, the two exterior legs add positive
sweep. Total unwrapped deflection (sweep minus pi) then exceeds 289 degrees.
The interior result does not rely on continuing the stretch to infinity.
The physical radial metric is already far from flat at ordinary galaxy
radii. This prediction conflicts in scale with conventional galaxy lensing
(see [Wambsganss, section 3.4](https://pmc.ncbi.nlm.nih.gov/articles/PMC5567250/)).
An auxiliary field geometry or a different coupling to light is a different
physical model and would require its own lensing law.
