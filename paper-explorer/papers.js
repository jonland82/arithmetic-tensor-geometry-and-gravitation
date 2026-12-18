// Curated from the five local manuscripts. Map positions are editorial, not metric.
const groups = [
  ['Wire geometry', '#a2dbed'],
  ['Physical medium', '#b9c8ef'],
  ['Disk response', '#b8d9c6'],
  ['Selected literature', '#84929e']
];
const papers = [
  {
    id: '1', label: 'Geometric rotation', short: 'Geometry', group: 0, pos: [-0.38, -0.3, 0.32],
    title: 'A geometric model for galaxy rotation curves', file: 'geometric-rotation',
    tags: ['ATG', 'Wire geometry', 'Mass scaling', 'SPARC'],
    intro: 'A logarithmic potential built from moving line segments produces flat outer rotation curves. The question is whether the geometry can also set a different limiting speed for each galaxy.',
    findings: [
      ['A constraint on straight wires', 'For finitely many affine wire displacements, the logarithmic cost slope approaches one. A universal coupling therefore predicts a universal limiting speed.'],
      ['A mass-dependent normalization', 'Cancelling the first outer Newtonian correction and identifying a length with the fixed-acceleration radius gives the stipulated fourth-power mass law.'],
      ['A measured transition deficit', 'The two-wire model gives 9.46% typical absolute speed error over 149 SPARC galaxies. Near the transition, speeds are typically 7.8% too low.']
    ],
    math: [
      ['The cost–potential hypothesis', String.raw`\Phi=\Phi_{\rm b}+K\ln(H/H_*),\qquad v^2=v_{\rm b}^2+K\frac{rH'}{H}`, 'ATG supplies the additive length cost H. The logarithmic coupling to gravitational potential is an additional physical assumption.', 'coupling'],
      ['The original two-wire profile', String.raw`H(x)=\sqrt{1+x^2}+1,\qquad v_{\rm extra}^2=K\left(1-\frac{1}{\sqrt{1+x^2}}\right)`, 'x = r/r_c. The extra squared speed rises smoothly from zero and tends to K.', 'two-wire'],
      ['The outer mass scale', String.raw`r_{\rm c}=\sqrt{GM/a_0},\qquad K=\sqrt{GMa_0},\qquad v_\infty^4=GMa_0`, 'The scale a₀ and cancellation of the leading outer correction are stipulated physical inputs.', 'scaling']
    ],
    scope: 'The empirical comparison uses catalog distances, inclinations, and fixed stellar mass-to-light ratios. The model was developed using SPARC. Its score does not establish a clear advantage over the empirical RAR, a probability that the law is true, or a comparison with individually fitted dark halos.',
    citations: ['atg','btfr','sparc','rar'], kind: 'Foundational paper', date: '17 December 2026'
  },
  {
    id: '2', label: 'Size & rotation', short: 'Galaxy size', group: 0, pos: [0.3, -0.42, -0.22],
    title: 'Does the size of a galaxy set the shape of its rotation curve?', file: 'size-and-rotation',
    tags: ['Wire geometry', 'Half-light radius', 'Transition bias', 'Cross-validation'],
    intro: 'Galaxies of equal baryonic mass can have different sizes. Letting a wire offset follow the observed half-light radius changes the rise of the curve while preserving its outer speed.',
    findings: [
      ['One light-based offset', 'The model retains the fixed unit wire and sets the diagonal offset through h = αRₑ/r_c. A shared coefficient is approximately 0.54.'],
      ['Less systematic transition bias', 'In five-fold tests on 149 galaxies, typical signed transition error changes from −7.79% to −0.84%. Absolute transition error falls from 12.71% to 11.66%.'],
      ['An uncertain overall ranking', 'The size rule gives 9.31% overall speed error, compared with 9.25% for a smooth blend of force laws. Their bootstrap comparison includes zero.']
    ],
    math: [
      ['The size-based wire law', String.raw`h=\alpha R_{\rm e}/r_{\rm c},\quad s=\sqrt{x^2+h^2},\quad v^2=v_{\rm b}^2+K\frac{x^2}{s(s+1)}`, 'Rₑ encloses half the light. Altering h changes the transition without changing the coefficient of the asymptotic cost.', 'size'],
      ['An unchanged limiting speed', String.raw`H=1+\sqrt{x^2+h^2}=x+1+O(x^{-1}),\qquad v_\infty^4=GMa_0`, 'The constant term remains one for every fixed h. The outer cancellation and mass scale of Paper 01 survive.', 'size-limit']
    ],
    scope: 'The transition and alternatives were explored in SPARC, so this is an internal comparison. Bootstrap intervals condition on the saved folds and fits. A useful independent test would fix α = 0.54 before examining new velocities. Predicting light bending requires a further spacetime law.',
    citations: ['1','atg','sparc','rar'], kind: 'Geometric extension', date: '17 December 2026', methods: 'experiments/inner_outer.py'
  },
  {
    id: '3', label: 'Tensioned interface', short: 'Interface', group: 1, pos: [-0.4, 0.28, -0.28],
    title: 'A tensioned interface behind the two-wire rotation law', file: 'interface-and-wires',
    tags: ['Surface tension', 'Kuzmin disk', 'Energy minimization', 'Mass scaling'],
    intro: 'A familiar equilibrium mechanism produces the same two-wire logarithm. A smooth disk load depresses an interface, and a body coupled to that displacement experiences an inward force.',
    findings: [
      ['An exact equilibrium profile', 'Minimizing small-slope surface energy gives a two-dimensional Poisson equation. A Kuzmin load reproduces the logarithm of a diagonal length plus a fixed length.'],
      ['The normalization is still a problem', 'With constant tension and coupling, limiting squared speed is proportional to mass. The galaxy law requires its square root.'],
      ['Dynamics around the equilibrium', 'Linear bulk-flow and surface boundary equations recover the same stationary solution. Propagation and energy exchange do not determine the required mass normalization.']
    ],
    math: [
      ['Small-slope equilibrium', String.raw`E[u]=\int_D\left[\frac{T}{2}|\nabla u|^2+\beta\Sigma u\right]d^2x,\qquad T\nabla_2^2u=\beta\Sigma`, 'Positive surface tension T resists deformation; a prescribed surface load Σ couples through βu.', 'interface'],
      ['The load determines the extra speed', String.raw`v_{\rm s}^2=r\Phi_{\rm s}'=\frac{\beta^2}{2\pi T}M_2(<r)`, 'M₂ is enclosed projected mass. A finite total load produces a constant limiting extra speed.', 'enclosed'],
      ['The Kuzmin solution', String.raw`\Phi_{\rm s}=A\ln\!\frac{\sqrt{r^2+a^2}+a}{L_*},\qquad A=\frac{\beta^2M}{2\pi T}`, 'The displacement potential has the exact two-wire shape, but A scales linearly with the applied mass at fixed β and T.', 'kuzmin']
    ],
    scope: 'This is a classical small-slope analogue. An unscreened infinite plane needs a distant boundary or a change in the medium. The loading rule, normalization, losses from moving bodies, and coupling to spacetime and light remain physical questions.',
    citations: ['1','2','atg','bush','kuzmin','sparc','capillary'], kind: 'Equilibrium mechanism', date: '17 December 2026', methods: 'experiments/interface_model.md', demo: true
  },
  {
    id: '4', label: 'Nonlinear field', short: 'Bulk field', group: 1, pos: [0.3, 0.34, 0.26],
    title: 'A nonlinear field equation for galactic rotation from an effective tension medium', file: 'nonlinear-field',
    tags: ['Cubic energy', 'Nonlinear field', 'Kuzmin disk', 'SPARC'],
    intro: 'A local bulk field addresses the mass-scaling problem of a constant-tension surface. Flat rotation and the required mass dependence select a cubic gradient energy within a homogeneous power-law class.',
    findings: [
      ['Three dimensions, cubic energy', 'Flat rotation selects p = D; the mass exponent selects p = 3. Together they give a cubic energy in three dimensions within the stated class.'],
      ['An exact ideal-disk connection', 'Within a saturating response family, cancelling the leading Newtonian outer correction selects n = 2. The Kuzmin solution is exactly the two-wire potential.'],
      ['A persistent empirical shortfall', 'Numerical solutions for reconstructed matter distributions in 149 galaxies give 9.18% typical speed error. Transition bias is −6.79%, and the overall advantage over light-based wires is inconclusive.']
    ],
    math: [
      ['The low-gradient energy', String.raw`F(g)=\frac{g^3}{12\pi Ga_0},\qquad g=|\nabla W|`, 'A three-dimensional cubic energy supplies the stipulated outer mass scaling. This is the small-gradient limit of the saturating model.', 'cubic'],
      ['The selected nonlinear field', String.raw`\nabla\cdot\mathbf J=4\pi G\rho,\qquad \mathbf J=\frac{s}{(1-s)^2}\nabla W,\qquad s=|\nabla W|/a_0<1`, 'The extra acceleration is bounded by a₀. Source geometry enters through the density ρ, rather than a specified center or total mass in the constitutive law.', 'field'],
      ['A diagnostic comparison', String.raw`v^2=v_{\rm b}^2+R\,\partial_R W`, 'The extra radial field is added to the Newtonian squared speed. Reconstructed sources and catalog-based wire approximations must be distinguished.', 'speed']
    ],
    scope: 'The proposal describes static equilibrium. It supplies no inertia, wave equation, or microscopic origin. The acceleration scale, light coupling, and high-acceleration limit remain open. The sample guided model development; the numerical comparison is not an independent ranking of gravity theories.',
    citations: ['1','2','3','btfr','bekenstein','zhao','brada','sparc','rar'], kind: 'Local field model', date: '17 December 2026', methods: 'experiments/nonlinear_disk.md'
  },
  {
    id: '5', label: 'Disk response', short: 'Disk response', group: 2, pos: [0.08, -0.02, 0.58],
    title: 'How does the distribution of stars and gas change the two-wire rotation law?', file: 'disk-response',
    tags: ['Disk response', 'Baryonic force', 'Cross-validation', 'Transition bias'],
    intro: 'A good speed prediction can conceal a large error in the extra acceleration. This paper uses the ideal-disk field solution to build a correction that responds to the measured distribution of stars and gas.',
    findings: [
      ['Geometry and measured matter together', 'A weighted mean combines the ideal Kuzmin field input with the measured baryonic radial force. The projection and mixing rule are algebraic assumptions for general disks.'],
      ['A better held-out acceleration score', 'Across five groups of held-out galaxies, remaining-acceleration error falls from 32.59% to 27.19%, while speed error falls from 9.46% to 8.74%.'],
      ['The outer speed is preserved', 'The isolated-source limit retains v∞⁴ = GMa₀. The improvement over a simpler size rule remains uncertain; its paired bootstrap interval includes zero.']
    ],
    math: [
      ['The acceleration left to explain', String.raw`g_{\rm miss}=\frac{v_{\rm obs}^2-v_{\rm b}^2}{R},\qquad v_{\rm pred}^2=v_{\rm b}^2+R g_{\rm extra}`, 'A small fractional speed error can hide a much larger fractional error in the residual acceleration.', 'missing'],
      ['The proposed disk response', String.raw`F=\frac{1-c}{d^2}+c\frac{y}{\mu},\quad u=\sqrt F,\quad \frac{g_{\rm extra}}{a_0}=\mu\frac{u}{1+u}`, 'x = R/r_c, h = αRₑ/r_c, d = √(x²+h²), μ = x/d, and y = g_b/a₀. The fit mixes the ideal and measured force inputs.', 'response'],
      ['The direction of the correction', String.raw`\frac{g_{\rm extra}}{a_0}-\frac{\mu}{1+d}=\frac{c(y-y_{\rm K})}{(u+1/d)(1+u)(1+1/d)}`, 'At fixed radius and size, stronger baryonic attraction than the ideal disk gives a stronger extra force; a deficit weakens it.', 'correction']
    ],
    scope: 'For general disks this is an algebraic approximation, not a solution of the nonlinear field equation. The sample guided profile selection. Bootstrap intervals omit selection, refitting, and catalog systematics. An independent test should fix α and c in advance and compare galaxies with different gas distributions.',
    citations: ['1','2','3','4','brada','sparc','rar'], kind: 'Latest paper · disk correction', date: '18 December 2026', methods: 'experiments/geometry_response.md'
  }
];
const literature = [
  {id:'atg',label:'Arithmetic tensor geometry',group:3,pos:[0.3019, -0.81, 0.2216],author:'OpenAI',year:2026,title:'Arithmetic tensor geometry',url:'https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf',intro:'Section 1.1 supplies the wire cost: length times log₂ of the index dimension, with additive costs for independent wires. The gravitational coupling is an additional hypothesis in this series.'},
  {id:'btfr',label:'Baryonic Tully–Fisher',group:3,pos:[-0.6187, -0.63, 0.0549],author:'F. Lelli et al.',year:2019,title:'The baryonic Tully–Fisher relation for different velocity definitions',url:'https://arxiv.org/abs/1901.05966',intro:'The mass–velocity relation provides the empirical outer-scaling target used in Papers 01 and 04. The manuscript distinguishes a catalogued flat speed from an infinite-radius limit.'},
  {id:'sparc',label:'SPARC',group:3,pos:[0.5067, -0.45, -0.5384],author:'F. Lelli, S. S. McGaugh & J. M. Schombert',year:2016,title:'SPARC: Mass models for 175 disk galaxies',url:'https://doi.org/10.3847/0004-6256/152/6/157',intro:'The rotation curves and baryonic mass models underpin the empirical tests. The selection used here retains 149 galaxies; that is a cut of the larger catalog, not its full size.',data:'https://doi.org/10.5281/zenodo.16284118'},
  {id:'rar',label:'Radial acceleration relation',group:3,pos:[0.0034, -0.27, 0.8013],author:'S. S. McGaugh, F. Lelli & J. M. Schombert',year:2016,title:'Radial acceleration relation in rotationally supported galaxies',url:'https://arxiv.org/abs/1609.05917',intro:'The empirical RAR is a comparison law for total acceleration across the rotation-curve papers. Different error summaries do not give the same model ranking.'},
  {id:'bush',label:'Interfacial flows',group:3,pos:[-0.5873, -0.09, -0.614],author:'J. W. M. Bush',title:'Interfacial flows',url:'https://thales.mit.edu/bush/wp-content/uploads/2024/02/Lec-6-Interfacial-Flows.pdf',intro:'The interface paper cites these lecture notes for the surface-tension energy that becomes quadratic in the small-slope approximation.'},
  {id:'kuzmin',label:'Kuzmin disk',group:3,pos:[0.8626, 0.09, 0.0697],author:'J. Bovy',title:'Dynamics and astrophysics of galaxies — Kuzmin disk',url:'https://galaxiesbook.org/chapters/II-01.-Gravitation-in-Galactic-Disks_2-Simple-gravitational-potentials-for-flattened-mass-distributions.html',intro:'The ideal disk profile in Paper 03 has a positive smooth load and an exact enclosed-mass expression, giving the two-wire equilibrium potential.'},
  {id:'capillary',label:'Capillary waves',group:3,pos:[-0.6566, 0.27, 0.4901],author:'R. Fitzpatrick',title:'Capillary waves at an interface',url:'https://farside.ph.utexas.edu/teaching/336L/Fluidhtml/node158.html',intro:'The interface paper cites these fluid-mechanics notes in its discussion of propagation and energy exchange around the static loaded surface.'},
  {id:'bekenstein',label:'Bekenstein & Milgrom',group:3,pos:[0.1282, 0.45, -0.7169],author:'J. Bekenstein & M. Milgrom',year:1984,title:'Does the missing mass problem signal the breakdown of Newtonian gravity?',url:'https://adsabs.harvard.edu/pdf/1984ApJ...286....7B',intro:'Paper 04 places its nonlinear static field construction alongside the modified-gravity field-equation literature. This is a cited context, not an identification of the models.'},
  {id:'zhao',label:'Zhao & Famaey',group:3,pos:[0.3356, 0.63, 0.5048],author:'H. S. Zhao & B. Famaey',year:2006,title:'Refining the MOND interpolating function and TeVeS Lagrangian',url:'https://doi.org/10.1086/500805',intro:'Paper 04 cites this work while discussing the family of nonlinear response laws and how the field approaches its limiting behavior.'},
  {id:'brada',label:'Brada & Milgrom',group:3,pos:[-0.3666, 0.81, -0.0936],author:'R. Brada & M. Milgrom',year:1995,title:'Exact solutions and approximations of MOND fields of disk galaxies',url:'https://arxiv.org/abs/astro-ph/9407071',intro:'Papers 04 and 05 cite the ideal-disk field literature. The displaced-center property of the Kuzmin disk supports the exact solution and the later radial projection approximation.'}
].map(n=>({...n,citations:[]}));
const bridges = {
  '12':'Paper 02 changes a geometric freedom left by Paper 01. The moving-wire offset follows the observed light distribution while the fixed wire preserves the outer cancellation. The principal improvement is in signed transition bias.',
  '13':'Paper 01 postulates the logarithm of a wire cost; Paper 03 produces the same shape through small-slope equilibrium under a Kuzmin load. The constant-tension analogue does not reproduce the required mass normalization.',
  '14':'Paper 01 chooses the outer mass scale through matching conditions. Paper 04 seeks a local field response that produces that scaling, and recovers the wire potential exactly for an ideal disk. General galaxy predictions require a field solve.',
  '15':'Paper 05 targets the transition deficit in Paper 01 and measures the extra acceleration directly. The correction retains the original outer normalization while changing how the baryonic distribution enters the inner force.',
  '23':'Both connect a length scale to observed galaxy size. Paper 02 changes the auxiliary wire offset; Paper 03 changes a surface load. Their mass normalizations differ, so their size prescriptions are not interchangeable.',
  '24':'Paper 02 uses a fitted light-based wire offset. Paper 04 reconstructs three-dimensional matter distributions and solves a nonlinear field, comparing against a light-based wire approximation. The overall score difference is inconclusive.',
  '25':'Paper 05 adds a response to the measured baryonic radial force to a size-based ideal disk. Its paired interval against the size rule of Paper 02 includes zero. Better agreement than the original wires does not isolate the benefit of the new mixing parameter.',
  '34':'Paper 03 obtains the logarithmic profile but gives squared speed proportional to mass at fixed tension. Paper 04 moves to a cubic bulk energy to obtain the square-root mass dependence. Its effective bulk stiffness is distinct from ordinary surface tension.',
  '35':'Paper 03 explains why the ideal load produces a two-wire logarithm. Paper 05 keeps the ideal-disk geometry but uses the nonlinear response and a measured force input. It is not a new solution of the constant-tension interface equation.',
  '45':'Paper 04 solves the nonlinear field for reconstructed galaxies and exposes a persistent transition shortfall. Paper 05 uses its exact Kuzmin solution as the basis of a projected algebraic approximation. That approximation is not the general field solution.'
};
for (const paper of papers) paper.source = paper.file + '.tex';
