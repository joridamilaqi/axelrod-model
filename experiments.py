"""Experiments on Axelrod's model: how grid size affects convergence time and cultural diversity.

Usage:
    python experiments.py time      # iterations and interactions vs. grid size
    python experiments.py regions   # number of distinct cultures vs. grid size
    python experiments.py latex     # print initial and final grid as LaTeX matrices

Figures are saved in the `figures/` folder.
"""

import argparse
import os
import random

import matplotlib.pyplot as plt
import numpy as np

from utility import (
    check_cells_interaction,
    create_matrix,
    get_k,
    get_r,
    interaction,
    number_of_regions,
    transform_matrix,
    transform_matrix_to_color,
)

FIGURES_DIR = "figures"


def run_simulation(L, f, t):
    """Run one simulation until convergence.

    Returns the number of iterations, the number of successful interactions
    and the final grid.
    """
    matrix = create_matrix(L, f, t)
    iteration_count = 0
    interaction_count = 0
    while True:
        iteration_count += 1
        k = get_k(matrix)
        r = get_r(k, matrix)
        if interaction(k, r):
            interaction_count += 1
            k.copy_trait(r)
        if check_cells_interaction(matrix):
            break
    return iteration_count, interaction_count, matrix


def save_figure(name):
    os.makedirs(FIGURES_DIR, exist_ok=True)
    path = os.path.join(FIGURES_DIR, name)
    plt.savefig(path, dpi=150, bbox_inches="tight")
    print(f"Saved {path}")


def experiment_time(sizes, runs, f, t):
    """Average iterations and interactions needed to converge, for each grid size."""
    iterations_mean, interactions_mean = [], []
    for L in sizes:
        iterations, interactions = [], []   # reset for every grid size
        for _ in range(runs):
            n_iter, n_inter, _ = run_simulation(L, f, t)
            iterations.append(n_iter)
            interactions.append(n_inter)
        iterations_mean.append(np.mean(iterations))
        interactions_mean.append(np.mean(interactions))
        print(f"L={L}: {iterations_mean[-1]:.0f} iterations, "
              f"{interactions_mean[-1]:.0f} interactions (mean of {runs} runs)")

    plt.figure()
    plt.plot(sizes, iterations_mean, marker="o", label="Iterations")
    plt.plot(sizes, interactions_mean, marker="o", label="Interactions")
    plt.grid()
    plt.xlabel("Width of territory (L)")
    plt.ylabel("Simulated time")
    plt.title(f"Average iterations and interactions to convergence (f={f}, t={t})")
    plt.legend()
    save_figure("time_vs_size.png")
    plt.show()


def experiment_regions(sizes, runs, f, t):
    """Average number of distinct cultures left at convergence, for each grid size."""
    cultures_mean = []
    for L in sizes:
        cultures = [number_of_regions(run_simulation(L, f, t)[2]) for _ in range(runs)]
        cultures_mean.append(np.mean(cultures))
        print(f"L={L}: {cultures_mean[-1]:.2f} distinct cultures (mean of {runs} runs)")

    plt.figure()
    plt.plot(sizes, cultures_mean, marker="o")
    plt.grid()
    plt.xlabel("Width of territory (L)")
    plt.ylabel("Average number of distinct cultures")
    plt.title(f"Cultural diversity at convergence (f={f}, t={t})")
    save_figure("cultures_vs_size.png")
    plt.show()


def matrix_to_latex(matrix):
    """Return the grid's cultural vectors as a LaTeX bmatrix."""
    rows = [" & ".join(map(str, row)) for row in transform_matrix(matrix)]
    return "\\begin{bmatrix}\n" + " \\\\\n".join(rows) + "\n\\end{bmatrix}"


def experiment_latex(L, f, t):
    """Print the initial and final grid as LaTeX and show both images."""
    matrix = create_matrix(L, f, t)
    print("Initial grid:\n" + matrix_to_latex(matrix))
    initial_image = transform_matrix_to_color(transform_matrix(matrix))

    # run on the same grid, so we can compare before and after
    iteration_count = 0
    while not check_cells_interaction(matrix):
        iteration_count += 1
        k = get_k(matrix)
        r = get_r(k, matrix)
        if interaction(k, r):
            k.copy_trait(r)
    print(f"\nFinal grid after {iteration_count} iterations:\n" + matrix_to_latex(matrix))

    fig, (ax_start, ax_end) = plt.subplots(1, 2, figsize=(8, 4))
    ax_start.imshow(initial_image)
    ax_start.set_title("Initial state")
    ax_end.imshow(transform_matrix_to_color(transform_matrix(matrix)))
    ax_end.set_title("Final state")
    for ax in (ax_start, ax_end):
        ax.axis("off")
    save_figure("latex_example.png")
    plt.show()


def main():
    parser = argparse.ArgumentParser(description="Experiments on Axelrod's model")
    parser.add_argument("experiment", choices=["time", "regions", "latex"])
    parser.add_argument("--f", type=int, default=5, help="cultural features (default 5)")
    parser.add_argument("--t", type=int, default=15, help="traits per feature (default 15)")
    parser.add_argument("--max-size", type=int, default=11, help="largest grid width L (default 11)")
    parser.add_argument("--runs", type=int, default=10, help="simulations per grid size (default 10)")
    parser.add_argument("--seed", type=int, default=100, help="random seed (default 100)")
    args = parser.parse_args()

    random.seed(args.seed)
    np.random.seed(args.seed)
    sizes = list(range(2, args.max_size + 1))

    if args.experiment == "time":
        experiment_time(sizes, args.runs, args.f, args.t)
    elif args.experiment == "regions":
        experiment_regions(sizes, args.runs, args.f, args.t)
    else:
        experiment_latex(L=10, f=args.f, t=10)


if __name__ == "__main__":
    main()
