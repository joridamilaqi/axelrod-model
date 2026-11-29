import random
import numpy as np
from Individuo import Individuo
import matplotlib.pyplot as plt


def create_matrix(L, f, t):
    matrix = []
    for x in range(L):
        row = []
        for y in range(L):
            row.append(Individuo(x, y, f, t))
        matrix.append(row)
    return np.array(matrix)


def transform_matrix(matrix):
    L = len(matrix)
    new_matrix = []
    for x in range(L):
        row = []
        for y in range(L):
            row.append(matrix[x][y].feature)
        new_matrix.append(row)
    return np.array(new_matrix)


def get_k(matrix):
    r = random.randint(0, len(matrix) - 1)
    c = random.randint(0, len(matrix) - 1)
    return matrix[r, c]


def get_neighbors(k, matrix):
    neighbors = []
    for dr, dc in [(-1, 0), (0, 1), (1, 0), (0, -1)]:
        r, c = k.x + dr, k.y + dc
        if 0 <= r < len(matrix) and 0 <= c < len(matrix):
            neighbors.append(matrix[r, c])
    return neighbors


def get_r(k, matrix):
    neighbors = get_neighbors(k, matrix)
    different = [n for n in neighbors if n.feature != k.feature]
    if not different:
        return random.choice(neighbors)
    return random.choice(different)


def get_Nsimilarity(k, r):
    n = 0
    for i in range(len(k.feature)):
        if k.feature[i] == r.feature[i]:
            n += 1
    return n


def interaction(k, r):
    prob = get_Nsimilarity(k, r) / len(k.feature)
    if prob == 1:
        return False
    return random.uniform(0, 1) < prob


def check_cells_interaction(matrix):
    L = len(matrix)
    for i in range(L):
        for j in range(L):
            k = matrix[i, j]
            for neighbor in get_neighbors(k, matrix):
                if cells_interaction(k, neighbor):
                    return False
    return True


def cells_interaction(k, r):
    prob = get_Nsimilarity(k, r) / len(k.feature)
    if prob == 1 or prob == 0:
        return False
    return True


def integers_to_colors(array_of_integers, cmap_name='turbo'):
    cmap = plt.get_cmap(cmap_name)
    return cmap(array_to_n(array_of_integers))


def transform_matrix_to_color(matrix):
    L = len(matrix)
    new_matrix = []
    for x in range(L):
        row = []
        for y in range(L):
            row.append(integers_to_colors(matrix[x][y]))
        new_matrix.append(row)
    return np.array(new_matrix)


def array_to_n(array):
    hash_value = abs(hash(tuple(array)))
    large_number = 10 ** 18
    return (hash_value % large_number) / large_number


def number_of_regions(matrix):
    dictionary = {}
    for row in transform_matrix(matrix):
        for element in row:
            i = array_to_n(element)
            if i not in dictionary:
                dictionary[i] = 0
    return len(dictionary)
