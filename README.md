# Arithmetic Tensor Geometry & Gravitation

Inspired by OpenAI’s **Arithmetic Tensor Geometry**, this repository develops a two-wire model of gravity to explore whether geometry can explain galaxy rotation curves without invoking dark matter. Five papers trace the idea from a geometric construction to physical mechanisms and tests against the observed motions of stars and gas.

The central question is whether a simple rule for geometric cost can motivate a gravitational potential that explains both the nearly constant orbital speeds in the outskirts of disk galaxies and the way those speeds depend on baryonic mass. The repository contains the manuscripts, numerical experiments, data products, figures, and interactive tools used to investigate that question.

**[Landing page](https://jonland82.github.io/arithmetic-tensor-geometry-and-gravitation/)** · **[Paper explorer](https://jonland82.github.io/arithmetic-tensor-geometry-and-gravitation/paper-explorer/)** · **[Interactive surface demo](https://jonland82.github.io/arithmetic-tensor-geometry-and-gravitation/interface-demo/)**

By **J. R. Landers** · 2026

## The starting idea

In [Arithmetic Tensor Geometry](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf), a wire joining two tensor factors has a cost proportional to its length, and independent wires have additive costs. A diagonal wire and a fixed wire give the dimensionless cost

$$H(x)=\sqrt{1+x^2}+1,\qquad x=r/r_{\rm c}.$$

The gravitational hypothesis explored here is

$$\Phi=\Phi_{\rm b}+K\ln(H/H_*),\qquad v^2=v_{\rm b}^2+K\frac{d\ln H}{d\ln r}.$$

Here, $\Phi_{\rm b}$ and $v_{\rm b}^2$ describe the Newtonian contribution of stars and gas. The extra squared speed approaches $K$ at large radius. Choosing the mass scale through the matching conditions in the first paper gives $K=\sqrt{GMa_0}$ and the outer relation $v_\infty^4=GMa_0$.

ATG motivates the geometric cost. The logarithmic coupling to gravity, the acceleration scale, and the connection to a physical medium are additional hypotheses developed and tested in these papers.

## The five papers

Read in this order for the progression from geometry to the measured matter distribution. The [paper explorer](https://jonland82.github.io/arithmetic-tensor-geometry-and-gravitation/paper-explorer/) provides summaries, equations, citation links, and pair comparisons.

| | Paper | Question and result | Files |
| --- | --- | --- | --- |
| 01 | **A geometric model for galaxy rotation curves** | Establishes the straight-wire asymptotic constraint and introduces a mass-dependent normalization. The two-wire model gives 9.46% typical absolute speed error in 149 SPARC galaxies, with a systematic shortfall near the transition to flat rotation. | [PDF](geometric-rotation.pdf) · [LaTeX](geometric-rotation.tex) |
| 02 | **Does the size of a galaxy set the shape of its rotation curve?** | Ties the moving-wire offset to the half-light radius while preserving the limiting speed. In five-fold tests, typical signed transition error changes from −7.79% to −0.84%; the improvement in absolute error is smaller. | [PDF](size-and-rotation.pdf) · [LaTeX](size-and-rotation.tex) |
| 03 | **A tensioned interface behind the two-wire rotation law** | Shows that a Kuzmin load on a tensioned surface produces the exact two-wire logarithm through energy minimization. Constant tension reproduces the shape but gives the wrong mass scaling. | [PDF](interface-and-wires.pdf) · [LaTeX](interface-and-wires.tex) |
| 04 | **A nonlinear field equation for galactic rotation from an effective tension medium** | Develops a cubic bulk-energy model with the required outer mass scaling and solves its nonlinear field for reconstructed galaxy sources. Typical speed error is 9.18%, but the transition deficit persists and the overall advantage over a light-based wire approximation is inconclusive. | [PDF](nonlinear-field.pdf) · [LaTeX](nonlinear-field.tex) |
| 05 | **How does the distribution of stars and gas change the two-wire rotation law?** | Builds an algebraic disk correction from the ideal-disk field solution and the measured baryonic force. Held-out remaining-acceleration error falls from 32.59% to 27.19%, and speed error from 9.46% to 8.74%. The advantage over a simpler size rule remains uncertain. | [PDF](disk-response.pdf) · [LaTeX](disk-response.tex) |

## Experiments and analysis code

The Python scripts and their saved outputs live in [`experiments/`](experiments/). Companion Markdown notes explain the assumptions, numerical methods, and interpretation.

| Analysis | Code and notes |
| --- | --- |
| Original wire predictions, variable offsets, and size-based fits | [`wire_offset.py`](experiments/wire_offset.py) contains the shared SPARC reader, constants, selection cuts, scoring functions, and five-fold offset fits. [`inner_outer.py`](experiments/inner_outer.py) compares the size rule with blended force laws. |
| Loaded-interface realization and positive-load checks | [`interface_model.py`](experiments/interface_model.py) · [method note](experiments/interface_model.md) |
| Planar cubic energies and bulk response laws | [`cubic_tension.py`](experiments/cubic_tension.py) · [planar-energy note](experiments/cubic_tension.md) · [`bulk_tension.py`](experiments/bulk_tension.py) · [bulk-field note](experiments/bulk_tension.md) |
| Reconstructed disks under a QUMOND extension | [`disk_qumond.py`](experiments/disk_qumond.py) · [`disk_transition.py`](experiments/disk_transition.py) · [method note](experiments/disk_qumond.md). The reconstruction code is also used by the nonlinear field solver. |
| Nonlinear field solves, resolution checks, and scoring | [`nonlinear_disk.py`](experiments/nonlinear_disk.py) · [`nonlinear_scores.py`](experiments/nonlinear_scores.py) · [method note](experiments/nonlinear_disk.md) |
| Missing acceleration, empirical radial profiles, and the latest disk correction | [`extra_acceleration.py`](experiments/extra_acceleration.py) · [`fit_profile.py`](experiments/fit_profile.py) · [`geometry_response.py`](experiments/geometry_response.py) · [reproduction and method note](experiments/geometry_response.md) |
| Static-profile and manuscript figures | [`plot_static_funnel.py`](experiments/plot_static_funnel.py) · [`disk_figures.py`](experiments/disk_figures.py) |
| Circulation extensions and counterrotation in IC 719 | [`vortex.py`](experiments/vortex.py) · [circulation note](experiments/vortex.md) · [`counterrotation.py`](experiments/counterrotation.py) · [`ic719_full.py`](experiments/ic719_full.py) · [counterrotation note](experiments/counterrotation.md) |
| Physical radial stretching and a candidate weak metric for lensing | [`stretch_test.py`](experiments/stretch_test.py) · [stretch note](experiments/stretch_test.md) · [`weak_metric_lensing.py`](experiments/weak_metric_lensing.py) · [weak-metric note](experiments/weak_metric_lensing.md) |

The circulation, metric, and alternative-field experiments explore additional hypotheses; they are not all ingredients of the five-paper model sequence. Their notes specify what each test assumes.

Saved CSVs include per-radius predictions, fitted coefficients, regional scores, numerical checks, and paired comparisons. PNG and PDF files provide analysis figures. The publication figures are in [`plots/`](plots/), alongside a [script for the introductory logarithmic-potential plot](plots/plot_logarithmic_potential.py).

## Data and scoring

The included SPARC inputs are [`SPARC_Lelli2016c.mrt`](experiments/sparc_data/SPARC_Lelli2016c.mrt) and [`Rotmod_LTG.zip`](experiments/sparc_data/Rotmod_LTG.zip). See the [SPARC catalog paper](https://doi.org/10.3847/0004-6256/152/6/157) and [data archive](https://doi.org/10.5281/zenodo.16284118) for attribution and provenance.

The shared selection retains **2,700 measurements in 149 galaxies**, using quality flags 1–2, inclination at least 30°, positive radius and observed speed, positive net baryonic squared-speed contribution, and quoted speed errors no greater than 10%. Catalog distances and inclinations remain fixed.

The typical absolute speed error takes the median fractional error within each galaxy, then the median across galaxies. Other reported statistics include signed bias, RMS logarithmic speed error, and remaining-acceleration error. Their definitions and model inputs matter when comparing results. The size and disk-response fits hold out whole galaxies in five folds; paired bootstrap comparisons also resample whole galaxies.

## Reproduce the calculations

Run commands from the repository root. The analysis scripts use Python with NumPy, pandas, SciPy, Matplotlib, and threadpoolctl:

```sh
python -m pip install numpy pandas scipy matplotlib threadpoolctl
```

To regenerate the latest paper’s analysis and figures using the included saved nonlinear-disk and IC 719 prediction tables:

```sh
python experiments/wire_offset.py
python experiments/plot_static_funnel.py
python experiments/extra_acceleration.py
python experiments/fit_profile.py
python experiments/geometry_response.py
python experiments/disk_figures.py
```

See [`geometry_response.md`](experiments/geometry_response.md) for the pipeline and output interpretation. These commands regenerate analysis products in `experiments/` and the three disk-response figure PDFs in `plots/`.

To rerun the nonlinear galaxy field calculations rather than use the saved predictions:

```sh
python experiments/nonlinear_disk.py
python experiments/nonlinear_scores.py
```

The full field calculations use multiprocessing and are more computationally expensive than the table-based analyses. Numerical settings and convergence checks are documented in [`nonlinear_disk.md`](experiments/nonlinear_disk.md). For the size paper, run `wire_offset.py` followed by `inner_outer.py`; for the interface paper, run `interface_model.py`.

The compiled PDFs are included. To build the latest manuscript with a LaTeX installation, the included figure PDFs are sufficient:

```sh
pdflatex disk-response.tex
pdflatex disk-response.tex
```

A [source bundle for the latest paper](disk-response-source.zip) is also included.

## Website and interactive tools

- [`index.html`](index.html): the landing page and paper index.
- [`paper-explorer/`](paper-explorer/): a rotatable research map, citation graph, manuscript search, equations, comparisons, and a reproducible TF-IDF similarity matrix. See its [README](paper-explorer/README.md) for controls and maintenance.
- [`interface-demo/`](interface-demo/): an interactive loaded surface and rotation curve with controls for load, spread, tension, and inspected orbit.

The pages use static HTML, CSS, and JavaScript and run on GitHub Pages. Open their `index.html` files directly, or serve the repository locally:

```sh
python -m http.server 8000
```

Then visit [the landing page](http://localhost:8000/), [the paper explorer](http://localhost:8000/paper-explorer/), or [the surface demo](http://localhost:8000/interface-demo/). The explorer’s similarity scores can be regenerated with `python paper-explorer/similarity.py`, using only the Python standard library.

## What remains open

These are exploratory models tested largely on a sample that also guided their development. Recovering a flat curve does not by itself explain the mass scaling, establish a physical medium, or supply a complete spacetime theory. The manuscripts distinguish geometric results, physical assumptions, and empirical fits. Persistent transition errors, catalog systematics, light bending, and independent tests remain central to assessing the proposal.
