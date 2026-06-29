import numpy as np
from config import *  # noqa: F401, F403

def create_sensor_array():

    arc_length = (NUM_SENSORS - 1) * SPACING

    theta = arc_length / RADIUS

    angles = np.linspace(-theta/2,
                         theta/2,
                         NUM_SENSORS)

    x = RADIUS * np.sin(angles)

    y = RADIUS * np.cos(angles)

    sensors = np.column_stack((x, y))

    return sensors