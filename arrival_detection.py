import numpy as np
from scipy.signal import hilbert, find_peaks
from scipy.ndimage import gaussian_filter1d
from config import DT

# --------------------------------------------------------
# Detect arrivals from one RF signal
# --------------------------------------------------------

def detect_arrivals(signal,
                    num_peaks=4,
                    sigma=3,
                    threshold_ratio = 0.08):

    # Hilbert envelope
    envelope = np.abs(hilbert(signal))

    # Smooth the envelope
    envelope = gaussian_filter1d(envelope, sigma)

    # Threshold
    threshold = threshold_ratio * np.max(envelope)

    peaks, properties = find_peaks(
        envelope,
        height=threshold,
        distance=20
    )

    if len(peaks) == 0:
        return np.array([]), envelope

    # Keep strongest peaks
    heights = properties["peak_heights"]

    idx = np.argsort(heights)[::-1]

    idx = idx[:num_peaks]

    peaks = np.sort(peaks[idx])

    return peaks, envelope


# --------------------------------------------------------
# Detect arrivals from ALL sensors
# --------------------------------------------------------

def detect_all_arrivals(data):

    nSensors = data.shape[0]

    arrival_matrix = np.full((nSensors, 4), np.nan)

    envelopes = []

    for sensor in range(nSensors):

        peaks, env = detect_arrivals(data[sensor])

        envelopes.append(env)

        n = min(len(peaks), 4)

        arrival_matrix[sensor, :n] = peaks[:n]

    arrival_time = arrival_matrix * DT

    return arrival_matrix, arrival_time, envelopes