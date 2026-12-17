# A tensioned-interface realization of the wire potential

This is a classical analogue. Interpreting its displacement field as a
gravitational potential and putting it into physical spacetime remain
additional assumptions. We do not identify its shape with literal
order-one radial stretching of space.

## An explicit energy and source coupling

In a two-dimensional plane let u be an interface displacement (length),
T its uniform effective tension (energy per area), and Sigma the surface
mass density of matter loading the interface. Give every particle the
potential energy m beta u, where beta has units of acceleration. For
small slopes, the static energy on a finite domain is

E = integral [T |grad u|^2/2 + beta Sigma u] d^2x.

Prescribed distant boundary values make this well defined. Stationarity
gives T Laplacian u = beta Sigma. Test particles feel acceleration
-beta grad u, so their effective extra potential is Phi_extra=beta u.
For an axisymmetric load, integrating the field equation gives

r Phi_extra'(r) = beta^2 M_enclosed(r)/(2 pi T).

The isolated infinite-plane idealization has logarithmically divergent
absolute displacement and energy. Boundary conditions or a finite range
are needed. Local gradients can be tested within that range.

## Exact original two-wire profile

A Kuzmin surface load has
Sigma=M a/[2 pi (r^2+a^2)^(3/2)] and
M_enclosed=M[1-a/sqrt(r^2+a^2)].

It follows directly that
Phi_extra = A ln[(sqrt(r^2+a^2)+a)/L_ref] + constant,
A=beta^2 M/(2 pi T).

This is the original two-wire logarithmic potential with a=r_c,
A=K and H=1+sqrt(1+(r/r_c)^2).
The source shape is a classical disk profile. It was not measured from
the individual galaxies for this equality.

## General two-wire profile

For prescribed a,b>0 the potential
Phi_extra=A ln[(sqrt(r^2+a^2)+b)/L_ref]
is produced by the normalized positive load

Sigma/M = [b s^2+2a^2 s+b a^2]/[2 pi s^3(s+b)^2],
s=sqrt(r^2+a^2).

Its enclosed mass fraction is r^2/[s(s+b)] and its total mass is M.
At b=a it reduces to the Kuzmin load. The size-dependent wire model is
a=alpha R_e and b=r_c. This generalized load is obtained by inverting
the desired potential. Its positivity shows mechanical realizability,
while comparison with independently measured baryonic surface densities
would test whether it is a physical explanation.

## Mass normalization

With universal beta and T the asymptotic circular speed obeys
v_extra^2=A proportional to M, hence v_infinity^4 proportional to M^2.
To get the paper's K=sqrt(GMa0), one must impose
T/beta^2 = sqrt(M)/(2 pi sqrt(G a0)).
That mass dependence needs its own medium dynamics or constitutive law.
An ordinary uniform interface does not supply it.

## Flow, inertia, and restoring forces

Adding a positive local kinetic energy mu u_t^2/2 gives the
nondissipative field equation
mu u_tt - T Laplacian u = -beta Sigma.
Its stationary solution is exactly the one above. This introduces
inertia without changing the static force. Real fluid loading can instead
give nonlocal wavelength-dependent inertia. A complete fluid model
requires bulk equations and interface boundary conditions. Viscosity
dissipates energy and must be accounted for when considering orbit drag.

An ordinary interface in gravity also has restoring energy kappa u^2/2.
It changes the static equation to
T Laplacian u - kappa u = beta Sigma,
with screening length sqrt(T/kappa). The logarithmic approximation then
requires radii well below this scale and small slopes. The full area
energy T[sqrt(1+|grad u|^2)-1] also departs from the linear model at
large slopes. These restrictions matter for an experimental analogue.

## Data check

interface_model.py retains K from the galaxy paper, so the amplitude
problem is explicitly bypassed to test shape only. It assigns the
Kuzmin light profile the catalog half-light radius, giving a=R_e/sqrt(3),
and uses that same profile for the entire surface load. Gas can have a
different radial distribution. No velocity fit was made. The resulting
overall absolute speed error is 10.29%, versus 9.46% for the original.
The transition bias becomes +7.27%, and its absolute error is 15.30%.
The outer absolute error is 8.61%. Thus this simple size-based loading
does not improve the global comparison. The positive-load integrals
are independently checked by quadrature.

## References

- Surface-tension energy and minimal shapes:
  https://thales.mit.edu/bush/wp-content/uploads/2024/02/Lec-6-Interfacial-Flows.pdf
- Kuzmin surface density:
  https://galaxiesbook.org/chapters/II-01.-Gravitation-in-Galactic-Disks_2-Simple-gravitational-potentials-for-flattened-mass-distributions.html
- Physical fluid-interface interactions:
  https://www.sciencedirect.com/science/article/pii/S0001868610000242
