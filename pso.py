import numpy as np
from config import *

class Particle:

    def __init__(self):

        # Random position
        self.position = np.array([
            np.random.uniform(X_MIN, X_MAX),
            np.random.uniform(Y_MIN, Y_MAX)
        ])

        # Velocity
        self.velocity = np.zeros(2)

        # Personal best
        self.best_position = self.position.copy()
        self.best_cost = np.inf

        # Current cost
        self.cost = np.inf


def run_pso(cost_function):

    # -----------------------------
    # Create swarm
    # -----------------------------

    swarm = [Particle() for _ in range(N_PARTICLES)]

    global_best_position = None
    global_best_cost = np.inf

    history = []

    # -----------------------------
    # Evaluate initial population
    # -----------------------------

    for particle in swarm:

        particle.cost = cost_function(particle.position)

        particle.best_cost = particle.cost
        particle.best_position = particle.position.copy()

        if particle.cost < global_best_cost:

            global_best_cost = particle.cost
            global_best_position = particle.position.copy()

    # -----------------------------
    # Main PSO Loop
    # -----------------------------

    for iteration in range(MAX_ITER):

        for particle in swarm:

            r1 = np.random.rand(2)
            r2 = np.random.rand(2)

            cognitive = C1 * r1 * (
                particle.best_position - particle.position
            )

            social = C2 * r2 * (
                global_best_position - particle.position
            )

            particle.velocity = (
                W * particle.velocity
                + cognitive
                + social
            )

            particle.position += particle.velocity

            # Keep inside search area

            particle.position[0] = np.clip(
                particle.position[0],
                X_MIN,
                X_MAX
            )

            particle.position[1] = np.clip(
                particle.position[1],
                Y_MIN,
                Y_MAX
            )

            particle.cost = cost_function(
                particle.position
            )

            # Personal Best

            if particle.cost < particle.best_cost:

                particle.best_cost = particle.cost
                particle.best_position = particle.position.copy()

            # Global Best

            if particle.cost < global_best_cost:

                global_best_cost = particle.cost
                global_best_position = particle.position.copy()

        history.append(global_best_cost)

        print(
            f"Iteration {iteration+1:3d} | Cost = {global_best_cost:.6e}"
        )

    return global_best_position, global_best_cost, history