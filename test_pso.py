import numpy as np

from pso import run_pso

# Simple test function

def sphere(x):

    return np.sum(x**2)

best, cost, history = run_pso(sphere)

print()

print(best)

print(cost)