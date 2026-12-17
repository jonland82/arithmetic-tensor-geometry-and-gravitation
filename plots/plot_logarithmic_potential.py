"""Plot the paper's opening potential in dimensionless units."""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def main():
    x = np.linspace(0.05, 10, 2000)
    plt.rcParams.update({"font.family": "serif", "font.size": 12})
    fig, ax = plt.subplots(figsize=(8, 5), constrained_layout=True)
    ax.plot(x, np.log(x), color="#2463a0", linewidth=2.5)
    ax.axhline(0, color="0.5", linewidth=0.8)
    ax.axvline(1, color="0.65", linewidth=0.9, linestyle="--")
    ax.scatter([1], [0], color="#2463a0", s=35, zorder=3)
    ax.annotate(r"$\Phi(r_0)-\Phi(r_0)=0$", (1, 0),
                xytext=(15, -28), textcoords="offset points")
    ax.set(xlim=(0, 10), ylim=(-3.2, 2.6),
           xlabel=r"Radius $r/r_0$",
           ylabel=r"Potential difference $[\Phi(r)-\Phi(r_0)]/v_0^2$",
           title=r"Logarithmic potential: $[\Phi(r)-\Phi(r_0)]/v_0^2=\ln(r/r_0)$")
    ax.grid(alpha=0.18)
    ax.spines[["top", "right"]].set_visible(False)
    output = Path(__file__).resolve().parent
    for extension in ("png", "pdf", "svg"):
        fig.savefig(output / f"logarithmic_potential.{extension}", dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    main()
