import numpy as np

def load_data(filename):
    data = np.loadtxt(filename, delimiter=",")

    print("Data Shape:", data.shape)

    return data