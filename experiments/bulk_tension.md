# From a bulk field to the two-wire potential

## Where the radius comes from

Let W be an extra potential per unit mass, with g the magnitude of its gradient.
For a homogeneous gradient energy proportional to the p-th power of g in D spatial dimensions, radial flux conservation outside an isolated spherical source gives

$$r^{D-1}g^{p-1}\propto M.$$

Flat speed requires $rg$ constant, hence $p=D$. Requiring $rg\propto\sqrt M$ then gives $p=D=3$ within this family. In particular,

$$4\pi r^2\frac{g^3}{12\pi G a_0}=2\pi r\frac{r g^3}{6\pi G a_0}.$$

The radial weight in the earlier planar energy is exactly the ratio of the spherical shell and ring measures, with the corresponding normalization. Equivalence of radial problems requires equal mass per radial interval. A flat disk needs a separate solution.

## A local family and an outer boundary criterion

Take a fixed distant boundary and vary the energy
$$E=\int [F_n(g)+\rho W]d^3x,\qquad
F_n(g)=\frac{1}{4\pi G a_0}\int_0^g \frac{t^2}{(1-t/a_0)^n}\,dt.$$
Use $n=0$ without a cap or $n>0$ with $0\le g<a_0$. The field flux is
$$\mathbf J=a_0\frac{s^2}{(1-s)^n}\frac{\nabla W}{g},\quad s=g/a_0,\qquad
\nabla\cdot\mathbf J=4\pi G\rho,$$
with zero flux at zero gradient. The energy is convex. Its coefficients contain no source center or total mass. Newtonian gravity is added separately.

For a point mass put $r_c=\sqrt{GM/a_0}$ and $K=a_0 r_c$. Then $s^2/(1-s)^n=(r_c/r)^2$. Expanding the positive branch gives
$$v_{\rm total}^2=K[1+(1-n/2)r_c/r+O((r_c/r)^2)].$$
If we require the leading Newtonian tail to cancel, this family selects **n = 2**. This extra condition is stronger than asymptotic flatness. Many other response functions have the same first correction. The cap and functional family remain hypotheses.

## Exact disk solution

Use the displaced-center construction of [Brada and Milgrom](https://arxiv.org/abs/astro-ph/9407071). Put $D=\sqrt{R^2+(a+|z|)^2}$ and choose $W'(D)=a_0 s$ where $s^2/(1-s)^n=(r_c/D)^2$. Then $\mathbf J=GM\nabla D/D^2$ has zero divergence in either open half-space. Across the plane its normal jump is $2GMa/(R^2+a^2)^{3/2}=4\pi G\Sigma$, exactly the Kuzmin disk source.

For n = 2 the positive solution integrates directly to
$$g=\frac{K}{D+r_c},\qquad W=K\ln\frac{D+r_c}{L_*},\qquad
v_{\rm extra}^2=\frac{K R^2}{D(D+r_c)}\quad (z=0).$$
This recovers the two-wire potential with b equal to the transition radius. For n = 0 the corresponding potential is the one-wire logarithm of D. Both give $v_\infty^4=GMa_0$. The acceleration scale remains an input.

The cubic operator is familiar from deep MOND. For n = 1 in these aligned geometries the total field magnitude h satisfies $g_N=h^2/(a_0+h)$, the [simple MOND interpolation](https://arxiv.org/abs/astro-ph/0506723). The algebra uses full one-sided gradients before projecting onto the disk. General disks need a nonlinear field solve. This extra-field model also differs from the earlier disk_qumond.py projection. No fluid motion, physical medium or ATG dynamics has been established.

## SPARC check

Run python experiments/bulk_tension.py. The script checks flux, jump, interpolation and wire identities. It uses the existing cuts and takes $a=R_e/\sqrt{3}$ by identifying the half-light and Kuzmin half-mass radii. No speeds are fitted. The original control uses $a=r_c$. The catalog rows retain the catalog Newtonian curve and approximate only the extra field by a Kuzmin source. The kuzmin rows use that same idealized disk for both fields.

| Typical absolute speed error | All | Transition | Outer |
|---|---:|---:|---:|
| Original | 9.46% | 12.71% | 8.84% |
| Catalog plus n = 2 | 9.27% | 11.13% | 8.94% |
| Kuzmin for both fields, n = 2 | 12.11% | 15.48% | 10.27% |

Each entry is the median of within-galaxy median absolute fractional errors. Transition covers half to one transition radius, excluding the upper bound. Outer starts at three transition radii. The paired CSV reports 10,000 galaxy bootstrap draws for the change in these medians in percentage points. All three 95% percentile intervals include zero. Reuse of the sample and model selection limit inference. The catalog improvement over the original comes entirely from changing a. The derivation supplies a possible field law for that curve. The decisive remaining test is to solve this nonlinear equation for the same reconstructed stars and gas that generate the Newtonian field.
