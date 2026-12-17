# Two-wire weak metric for one isolated galaxy

## Inputs and field equations

Use the baryonic density in ordinary three-dimensional coordinates and its
total mass M. The galaxy center and isolation of the source are assumed.
The paper supplies the auxiliary cost H = 1 + sqrt(1 + (r/rc)^2). Adopt its
physical coupling W = K ln(H/Href), rc = sqrt(GM/a0), K = sqrt(GMa0).
Extend W spherically off the disk plane. The constant Href fixes an
irrelevant potential zero within the local weak-field domain.

Let the quasistatic isotropic metric be

$$ ds^2=-(1+2\Phi/c^2)c^2dt^2+(1-2\Psi/c^2)d\mathbf{x}^2. $$

Here is one explicit effective field law. Extremize the spatial functional
over the two potentials at fixed baryonic distribution and fixed W:

$$ I=\int d^3x\left[-\frac{2\nabla\Phi\cdot\nabla\Psi-|\nabla\Psi|^2
                 -2\nabla\Phi\cdot\nabla W}{8\pi G}-\rho_b\Phi\right]. $$

Variation in Phi gives the modified flux equation
$\nabla^2(\Psi-W)=4\pi G\rho_b$. Variation in Psi gives
$\nabla^2(\Phi-\Psi)=0$. For a regular isolated system with no externally
imposed harmonic contributions, fixing the local potential zero gives
$\Phi=\Psi=U_b+W$, where $\nabla^2 U_b=4\pi G\rho_b$.
Use matching at large radius for an absolute spacetime metric. The
logarithmic potential itself cannot be normalized to zero at infinity.

The added gradient term is a postulate. Integrating it by parts writes it
as an effective density coupling $-\Phi\nabla^2 W/(4\pi G)$ up to a surface
term. That is exactly the spherical effective halo in the paper. This is
a static field functional with an externally prescribed source, not a
generally covariant dynamical action for matter and geometry. In particular
varying the baryons would also vary W. It does not establish matter
conservation, a many-galaxy rule, or an origin for the constant a0.

## Two observables

On the midplane a circular orbit has $v_c^2=R\partial_R\Phi$, reproducing
equation (5) of the manuscript with its measured disk contribution. For a ray
of impact parameter b, the first-order deflection is the line integral of the
transverse gradient of $\Phi+\Psi$ divided by $c^2$. For the spherical extra
potential this gives the inward bending magnitude

$$ \alpha_W(b)=\frac{2K}{c^2}\int_{-\infty}^{\infty}
  \frac{b}{b^2+z^2}\left[1-\frac{1}{\sqrt{1+(b^2+z^2)/r_c^2}}\right]dz
  =\frac{4K}{c^2}\arctan(b/r_c). $$

Put $z=b\tan\theta$ to evaluate the integral. The baryonic term is added
from the projected baryonic distribution. For a point mass it is
$4GM/(bc^2)$. The result is a physical deflection rather than an observed
image separation. The analytic expression uses the ideal isolated profile
along the line of sight. A cosmological or finite-radius matching changes
the far-tail contribution. For a cutoff much larger than b its effect on
the extra deflection is small. For the 112 km/s plateau in the manuscript,
the asymptotic extra deflection is approximately 0.18 arcsec.

The effective mass density defined above produces these same two observables
in linearized GR with negligible anisotropic stress. There is no way to
distinguish these descriptions using these two observables alone.
More generally, keeping $\Phi=U_b+W$ and choosing $\Psi=U_b+\eta W$ leaves
every predicted circular speed unchanged and multiplies the extra deflection
by $(1+\eta)/2$. Every value of eta is compatible with the same wire cost.
The effective field law selected eta=1. This is a constructive demonstration
of which information is absent from the ATG cost rule.

## Comparison

weak_metric_lensing.py uses the four all-morphology effective masses and
lensing-derived speeds of [Mistele et al., Table 2](https://astroweb.case.edu/ssm/papers/Mistele_2024_ApJL_969_L3.pdf),
for 50 to 300 kpc. We compare the asymptotic prediction at fixed a0 with
those amplitudes. The effective masses are designed for stacking this
fourth-power law. For a point source at each bin's effective mass, even
at 50 kpc the finite-radius speed correction is at most 0.65 percent. This
is a scale check, not an exact convolution with the survey selection.
The quoted observational speed errors are statistical. Stellar mass-to-light
systematics (0.1 dex in the source paper), gas masses, lensing deprojection,
and isolation affect interpretation. No slip or mass parameter was fitted.
The large-radius comparison tests the mass normalization and the adopted
metric coupling. It has limited sensitivity to the arctangent turnover.
The script independently checks the deflection integral by quadrature.

For the sum of metric potentials in lensing see [Blake et al.](https://academic.oup.com/mnras/article/456/3/2806/1102790).
