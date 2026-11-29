import random

import matplotlib.pyplot as plt

from Individuo import Individuo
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

# --- Parameters -------------------------------------------------------------
SEED = 100          # random seed, for reproducible runs
L = 4               # side length of the grid (L x L individuals)
f = 5               # number of cultural features per individual
t = 5               # number of possible traits per feature
PLOT_EVERY = 100    # refresh the live plot every N iterations
OUTPUT_IMAGE = "screenshot.png"


def to_image(matrix):
    """Convert the grid of individuals into an RGBA image (one colour per culture)."""
    return transform_matrix_to_color(transform_matrix(matrix))


def main():
    random.seed(SEED)
    matrix = create_matrix(L, f, t)
    initial_image = to_image(matrix)

    # Live view: one window that updates while the simulation runs
    plt.ion()
    fig, ax = plt.subplots()
    live = ax.imshow(initial_image)
    ax.set_title("Iteration 0")
    ax.axis("off")
    plt.pause(0.5)

    iteration_count = 0
    while True:
        iteration_count += 1
        k: Individuo = get_k(matrix)
        r: Individuo = get_r(k, matrix)
        if interaction(k, r):
            k.copy_trait(r)

        if check_cells_interaction(matrix):
            break

        if iteration_count % PLOT_EVERY == 0:
            live.set_data(to_image(matrix))
            ax.set_title(f"Iteration {iteration_count}")
            plt.pause(0.01)

    plt.ioff()
    plt.close(fig)

    # Final figure: initial vs final grid, saved for the README
    fig, (ax_start, ax_end) = plt.subplots(1, 2, figsize=(8, 4))
    ax_start.imshow(initial_image)
    ax_start.set_title("Initial state")
    ax_end.imshow(to_image(matrix))
    ax_end.set_title(f"Final state ({iteration_count} iterations)")
    for ax in (ax_start, ax_end):
        ax.axis("off")
    fig.tight_layout()
    fig.savefig(OUTPUT_IMAGE, dpi=150)

    print(f"Converged after {iteration_count} iterations")
    print(f"Distinct cultures at the end: {number_of_regions(matrix)}")

    plt.show()


if __name__ == "__main__":
    main()
