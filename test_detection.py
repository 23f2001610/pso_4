import matplotlib.pyplot as plt

from data_loader import load_data
from arrival_detection import detect_all_arrivals

data = load_data("Data324DeL.dat")

samples, arrival_times, envelopes = detect_all_arrivals(data)

print(samples)

print()

print(arrival_times)
