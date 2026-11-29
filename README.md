# Axelrod Model of Cultural Dissemination

An agent-based simulation of **Axelrod's model of cultural dissemination** (1997), written in Python.

The model explores a simple question: *if people become more similar when they interact, why don't all differences eventually disappear?* Agents on a grid share cultural traits with their neighbours, and the simulation shows how local interactions can lead either to a single shared culture or to stable, separate cultural regions.

![Initial vs final grid](screenshot.png)

## How the model works

- The world is an **L × L grid**; each cell contains an individual.
- Each individual has **f cultural features**, and each feature can take one of **t traits**.
- At every step:
  1. a random individual *k* is selected;
  2. one of its neighbours *r* (up, down, left, right; no wrap-around at the edges) is chosen among those that are not already identical to *k*;
  3. they interact with a probability equal to their **cultural similarity** (the share of features they have in common);
  4. if they interact, *k* copies one trait from *r* on a feature where they differ.
- The simulation stops when no pair of neighbours can interact any more: every pair is either identical or has nothing in common.

## Project structure

| File | Description |
|------|-------------|
| `main.py` | Runs the simulation and shows the grid as it evolves |
| `Individuo.py` | The `Individuo` class (an agent and its cultural traits) |
| `utility.py` | Grid creation, neighbour selection, interaction and stopping rules, colour mapping of cultures |
| `experiments.py` | Experiments on how grid size affects convergence time and cultural diversity |

## Getting started

```bash
git clone https://github.com/joridamilaqi/axelrod-model.git
cd axelrod-model
pip install -r requirements.txt
python main.py
```

## Parameters

You can change these at the top of `main.py`:

| Parameter | Default | Meaning |
|-----------|---------|---------|
| `L` | 4 | Side length of the grid |
| `f` | 5 | Number of cultural features per individual |
| `t` | 5 | Number of possible traits per feature |
| `SEED` | 100 | Seed for reproducible runs |
| `PLOT_EVERY` | 100 | How often the live plot is refreshed |

## Output

- A live window showing the grid as it evolves (each colour represents a culture), refreshed every `PLOT_EVERY` iterations
- A final figure comparing the initial and the converged grid, saved as `screenshot.png`
- The number of iterations needed to converge and the number of distinct cultures left, printed to the console

## Experiments

`experiments.py` runs many simulations for grid widths from 2 to `--max-size` and averages the results. Figures are saved in `figures/`.

```bash
python experiments.py time      # iterations and interactions needed to converge vs. grid size
python experiments.py regions   # distinct cultures left at convergence vs. grid size
python experiments.py latex     # initial and final 10x10 grid as LaTeX matrices
```

Options: `--f`, `--t`, `--max-size`, `--runs`, `--seed` (run `python experiments.py -h` for details). Large grids take a while, because convergence time grows quickly with L.

![Iterations and interactions vs. grid size](figures/time_vs_size.png)

## Reference

Axelrod, R. (1997). *The Dissemination of Culture: A Model with Local Convergence and Global Polarization.* Journal of Conflict Resolution, 41(2), 203–226.

## License

This project is released under the MIT License.
