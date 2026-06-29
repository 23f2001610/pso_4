import numpy as np
from config import SPEED_SOUND

def predict_arrival_times(food_position, sensor_positions):

    food_position = np.asarray(food_position)

    distances = np.linalg.norm(sensor_positions - food_position, axis=1)

    tof = distances / SPEED_SOUND

    return tof


def fitness(food_position,
            measured_arrivals,
            sensor_positions):

    predicted = predict_arrival_times(food_position,
                                  sensor_positions)

    valid = ~np.isnan(measured_arrivals)

    predicted = predicted[valid]
    measured = measured_arrivals[valid]

# Remove unknown emission time
    predicted -= np.min(predicted)
    measured -= np.min(measured)

    error = predicted - measured

    return np.sum(error**2)