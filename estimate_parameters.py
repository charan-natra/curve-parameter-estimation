import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import differential_evolution
import os

# Read the csv file
folder = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(folder, "xy_data.csv")

data = pd.read_csv(file_path)

# Arrange points in order
data = data.sort_values("x").reset_index(drop=True)

x = data["x"].values
y = data["y"].values

print("Total points:", len(x))

# Plot the given points
plt.figure(figsize=(8, 6))
plt.plot(x, y, color="green")
plt.title("Input Curve")
plt.xlabel("x")
plt.ylabel("y")
plt.grid()
plt.show()


def get_curve(t, theta, m, shift):

    theta = np.radians(theta)

    x_val = (t * np.cos(theta)
             - np.exp(m * np.abs(t)) *
             np.sin(0.3 * t) * np.sin(theta)
             + shift)

    y_val = (42
             + t * np.sin(theta)
             + np.exp(m * np.abs(t)) *
             np.sin(0.3 * t) * np.cos(theta))

    return x_val, y_val


def loss(params):

    theta, m, shift = params

    t = np.linspace(6, 60, len(x))

    pred_x, pred_y = get_curve(t, theta, m, shift)

    err = np.mean(np.abs(x - pred_x) +
                  np.abs(y - pred_y))

    return err


limits = [
    (0, 50),
    (-0.05, 0.05),
    (0, 100)
]

print("\nFinding the best parameters...\n")

ans = differential_evolution(
    loss,
    limits,
    maxiter=200,
    popsize=20,
    seed=42
)

theta, m, shift = ans.x

print("Estimated values")
print("----------------")
print("Theta =", round(theta, 6))
print("M =", round(m, 6))
print("X =", round(shift, 6))
print("Error =", round(ans.fun, 6))

t = np.linspace(6, 60, len(x))

px, py = get_curve(t, theta, m, shift)

plt.figure(figsize=(8, 6))

plt.scatter(x, y,
            color="red",
            s=8,
            label="Actual")

plt.plot(px, py,
         color="blue",
         linewidth=2,
         label="Predicted")

plt.xlabel("x")
plt.ylabel("y")
plt.title("Curve Fitting Result")
plt.legend()
plt.grid()
plt.axis("equal")
plt.show()