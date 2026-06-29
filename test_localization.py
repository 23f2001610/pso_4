import numpy as np

from sensor_geometry import create_sensor_array
from localization import predict_arrival_times

sensors = create_sensor_array()

food = np.array([0.0, 0.02])

tof = predict_arrival_times(food, sensors)

print(tof)