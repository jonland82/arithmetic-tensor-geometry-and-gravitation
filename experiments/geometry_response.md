# A disk correction to the static funnel

## Reproducing disk-response.tex

From the repository root run the following scripts in order using Python
with NumPy, pandas, SciPy and Matplotlib. The input files are the SPARC
catalog and Rotmod_LTG.zip in experiments/sparc_data.

    python experiments/wire_offset.py
    python experiments/plot_static_funnel.py
    python experiments/extra_acceleration.py
    python experiments/fit_profile.py
    python experiments/geometry_response.py
    python experiments/disk_figures.py
    pdflatex disk-response.tex
    pdflatex disk-response.tex

The plot_static_funnel script also reads nonlinear_disk_predictions.csv
and ic719_comparison.csv for its standalone comparison. The paper uses
only its static_funnel_bins.csv output. The three figure PDFs in plots/
are sufficient to compile the manuscript without rerunning the analysis.

## Motivation

The empirical green curve calls for more inward acceleration near and
inside the transition. Copying its tail would change the limiting squared
speed to (0.80776 x 1.13493 / 1.2) K, about 0.764 K. We instead retain
the outer normalization and change how the matter distribution enters.

## Construction

Use the exact Kuzmin solution in section 4 of [the field paper](../nonlinear-field.pdf).
Let x = R/rc, h = a Re/rc, d = sqrt(x^2+h^2), mu = x/d. Here Re is the
observed half-light radius and mu projects a displaced central force onto
the radial direction. Set y = gb/a0 from the Newtonian stars and gas.
The ideal disk gives yK = mu/d^2. Define

    F = ((1-c) yK + c y) / mu
    u = sqrt(F)
    g_extra / a0 = mu u/(1+u)
    v_pred^2 = v_b^2 + R g_extra

This uses the n=2 field response in the paper. The effective flux F
interpolates between the ideal disk and the catalog radial force divided
by the same projection. This interpolation and the use of a single
projection for real galaxies are new assumptions. No 3D flux equation
was solved here. General disks need not have aligned fields.

When y = yK, any c recovers x/[d(d+1)] exactly. With h=1 this is the
original funnel. Equivalently F = 1/d^2 + c(y-yK)/mu. The first-order
change in g_extra/a0 at fixed h is c(y-yK)/(2 uK (1+uK)^2), uK=1/d.
The adjustment can have either sign and follows local baryonic structure.
For an isolated finite source with y asymptotic to 1/x^2, mu tends to
one and x g_extra/a0 tends to one, giving the original limiting speed.
Use only positive radial baryonic fields as in the original sample.

## Evidence and limits

Run python experiments/geometry_response.py with the saved offset,
extra acceleration and empirical profile tables. The label blend denotes
this model. The median fold coefficients are a=0.431 and c=0.761.
These are descriptive. Each reported prediction uses the coefficients
from the other four galaxy folds. Each training galaxy contributes its
mean squared log speed residual equally. The green function is refitted
to training-bin medians with the original scatter weights in each fold.
The plot uses the earlier full-data green curve as a visual target only.

Controls include a constant changed core, a tilted diagonal with an
offsetting reduction of the fixed length, projection alone, and a
modified response denominator. The size column reuses the original
half-light scaling fits. The projected column fixes a=1/sqrt(3), c=1.
The blend has the smallest typical acceleration percentage error among
these candidates. The projected control has a smaller typical speed
error, while the tilted diagonal has slightly smaller RMS log speed error.

Across 149 galaxies, typical absolute acceleration percentage error
falls from 32.59 to 27.19 and transition speed bias from -7.79 to -0.50
percent. The inner acceleration error remains 74.57 percent. Relative
errors can be large when the inferred extra acceleration is near zero.
Typical absolute acceleration error falls from 0.101 to 0.092 in units
of 1e-10 m/s^2. Statistics use medians within galaxies then across them.

The paired bootstrap uses 10,000 whole-galaxy draws with fixed predictions.
The 95% interval for change in acceleration error versus the original
is [-10.51,-0.70] percentage points. Against the size rule it is
[-5.05,1.64]. Speed improvement versus the original is uncertain.
The intervals omit refitting, catalog systematics and model selection.
The same sample guided development, so these are exploratory results.
