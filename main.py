# Imports
import numpy as np
from data_loader import load_data
from sensor_geometry import create_sensor_array
from arrival_detection import detect_all_arrivals
from localization import fitness
from pso import run_pso
import matplotlib.pyplot as plt
# -------------------------
# Load data
# -------------------------
data = load_data("Data324DeL.dat")

# -------------------------
# Create sensor geometry
# -------------------------
sensors = create_sensor_array()

# -------------------------
# Detect arrivals
# -------------------------
samples, arrival_times, envelopes = detect_all_arrivals(data)


# =====================================================
# PUT THE PSO LOOP HERE
# =====================================================

food_locations = []

for i in range(4):

    measured = arrival_times[:, i]

    cost_function = lambda p: fitness(
        p,
        measured,
        sensors
    )

    best_position, best_cost, history = run_pso(cost_function)

    food_locations.append(best_position)

food_locations = np.array(food_locations)

# =====================================================
# PRINT RESULTS
# =====================================================

print("\nEstimated Food Locations\n")

for i, food in enumerate(food_locations):

    print(f"Food {i+1}")

    print(f"X = {food[0]*1000:.2f} mm")

    print(f"Y = {food[1]*1000:.2f} mm\n")


    