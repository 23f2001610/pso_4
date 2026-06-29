# -----------------------------
# Physical Parameters
# -----------------------------
import numpy as np
NUM_SENSORS = 32

RADIUS = 48e-3          # 48 mm
SPACING = 1.8083e-3     # 1.8083 mm

SPEED_SOUND = 1500      # m/s

DT = 1.9593e-8          # Sampling interval (seconds)

# -----------------------------
# PSO Parameters
# -----------------------------

N_PARTICLES = 50

MAX_ITER = 200

W = 0.7

C1 = 2.0

C2 = 2.0

# Search area (meters)

X_MIN = -0.05
X_MAX = 0.05

Y_MIN = 0.00
Y_MAX = 0.08