from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

folder = Path(__file__).parent
log = pd.read_csv(folder / "mission_log.csv")
fleet = pd.read_csv(folder / "fleet_log.csv")

fig, ax = plt.subplots()
ax.plot(log["t_s"] / 60, log["battery_pct"], marker="o", label="Battery")
ax.axhline(20, color="red", linestyle="--", label="Low battery")
ax.set(xlabel="Time (min)", ylabel="Battery (%)", title="Battery during patrol")
ax.legend()
fig.savefig("battery_line.png", bbox_inches="tight")
plt.close(fig)

fig, ax = plt.subplots()
points = ax.scatter(log["x_m"], log["y_m"], c=log["speed_mps"], cmap="viridis")
ax.plot(log["x_m"].iloc[0], log["y_m"].iloc[0], "g^", label="Start")
ax.plot(log["x_m"].iloc[-1], log["y_m"].iloc[-1], "rs", label="End")
ax.set(xlabel="X (m)", ylabel="Y (m)", title="Patrol trajectory", aspect="equal")
ax.legend()
fig.colorbar(points, label="Speed (m/s)")
fig.savefig("trajectory.png", bbox_inches="tight")
plt.close(fig)

fig, (distance_ax, noise_ax) = plt.subplots(1, 2, figsize=(9, 4))
distance = fleet.groupby("robot")["distance_m"].sum() / 1000
distance_ax.bar(distance.index, distance.to_numpy())
distance_ax.set(title="Distance per robot", ylabel="Distance (km)")
noise = np.random.default_rng(3).normal(25, 1.5, 300)
noise_ax.hist(noise, bins=20, edgecolor="black")
noise_ax.set(title="Sensor temperature distribution", xlabel="Temperature (C)")
fig.tight_layout()
fig.savefig("bar_hist.png")
plt.close(fig)
print("Saved battery_line.png, trajectory.png, and bar_hist.png")
