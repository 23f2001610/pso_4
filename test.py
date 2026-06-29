from data_loader import load_data
from sensor_geometry import create_sensor_array

data = load_data("Data324DeL.dat")

sensors = create_sensor_array()

print()

print("Sensor Coordinates")

print(sensors)