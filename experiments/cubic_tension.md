# Can a tension law predict the outer speed?

Write W = beta u for the extra potential, g = |grad W| and Sigma for a prescribed surface mass density. Fix a distant circular boundary and assume a regular axisymmetric solution. The enclosed load m(r) tends to total mass M. For energy

$$ E=\int [F(r,g)+\Sigma W]\,d^2x $$

variation at fixed source and boundary gives $2\pi r F_g(r,g)=m(r)$ on the outward-increasing branch. The extra squared speed is $q=r g$. The stiffness in displacement units is $T_{eff}=\beta^2 F_g/g$.

## A restriction on ordinary surfaces

If the material law depends on slope alone, a nonzero constant limit q requires
$F_g(g)/g\to M/(2\pi q)$ as g tends to zero outside the source. For a regular monotone response this limit is the same for every isolated load. Hence q is proportional to M. More generally a power energy $F\propto g^p$, p>1, gives $q\propto M^{1/(p-1)}r^{(p-2)/(p-1)}$. A flat curve needs p=2 and the square-root mass dependence needs p=3. Both cannot hold in this class. This argument concerns an ideal asymptotic unscreened regime.

## A radial energy that evades the restriction

Allow an explicit radius measured from the center. Choose

$$ F=\frac{r g^3}{6\pi G a_0}. $$

The factor r supplies the extra power of radius in the flux. The energy is convex in the gradient. It gives
$q^2=G a_0 m(r)$ and $T_{eff}=\beta^2 q/(2\pi G a_0)$.
Thus the effective tension approaches the required square-root mass dependence at large radius. Adding the Newtonian disk term yields $v^2=v_b^2+q$, with $v_\infty^4=GMa_0$ for a finite source. The exponents were chosen to meet both requirements. The empirical acceleration a0 and preferred center are inputs. This is a rule for isolated radial systems, with no translation-invariant medium or many-source dynamics derived here.

For the exact old wire shape $q=\sqrt{GMa_0}(1-a/\sqrt{r^2+a^2})$, this energy requires the enclosed load fraction to be the **square** of the original Kuzmin fraction. Its density is twice the original Kuzmin density times that fraction. This is positive away from the center but vanishes at the center, unlike a centrally peaked Kuzmin load. The required profile follows by inversion and would have to be justified independently.

## Exploratory alternatives

Let $K=\sqrt{GMa_0}$, $x=r/\sqrt{GM/a_0}$ and $f=m/M$.
The mixed model adds $M g^2/(4\pi)$ to F. Its positive solution obeys
$(q/K)^2+(q/K)/x=f$. This uses the total mass explicitly. The coefficient was chosen to cancel the leading Newtonian term for a Kuzmin scale equal to the transition radius, since $f=1-1/x+O(x^{-3})$ then gives $q/K=1-1/x+O(x^{-2})$.

The capped variant instead takes
$F=r\int_0^g t^2/(1-t/a_0)\,dt/(2\pi G a_0)$ for $g<a_0$.
It obeys $(q/K)^2+f(q/K)/x=f$. This version uses only local slope and explicit radius in the energy. Both variants approach the same outer scaling. The acceleration cap was tested after examining the cubic residuals.

## Scope of the numerical test

Run cubic_tension.py with the SPARC data from the preceding papers. The script checks the flux law numerically, then scores 2,700 measurements in 149 galaxies using the preceding cuts and median-per-galaxy convention. Load profiles are Kuzmin approximations set by the light radius divided by sqrt(3) (light) or by the mass scale (rc). The Newtonian term uses the observed baryonic contributions. The original and linear_light controls impose K by hand. All other models use the same fixed G and a0 with no galaxy velocity fits. The outputs give predicted-to-observed speed ratios and scores. These exploratory comparisons reuse SPARC. They do not test a measured gas-plus-star load profile or establish a statistical advantage.
