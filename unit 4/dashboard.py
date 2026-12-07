from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

folder = Path(__file__).parent
log = pd.read_csv(folder / "mission_log.csv")
fleet = pd.read_csv(folder / "fleet_log.csv")
fleet["used"] = fleet["battery_start"] - fleet["battery_end"]

fig, axes = plt.subplots(2, 2, figsize=(9, 6))
axes[0, 0].plot(log["t_s"] / 60, log["battery_pct"])
axes[0, 0].set(title="Battery during mission", xlabel="Time (min)", ylabel="Battery (%)")
axes[0, 1].plot(log["x_m"], log["y_m"])
axes[0, 1].set(title="Trajectory", xlabel="X (m)", ylabel="Y (m)")
counts = fleet.groupby("robot")["mission"].count()
axes[1, 0].bar(counts.index, counts.to_numpy())
axes[1, 0].set(title="Missions per robot", ylabel="Missions")
for robot_type, group in fleet.groupby("type"):
    axes[1, 1].scatter(group["duration_min"], group["used"], label=robot_type)
axes[1, 1].set(title="Battery used", xlabel="Duration (min)", ylabel="Battery used (%)")
axes[1, 1].legend()
fig.suptitle("Mission dashboard")
fig.tight_layout()
fig.savefig("dashboard.png", dpi=110)
plt.close(fig)
print("Saved dashboard.png")

weather = pd.read_csv(folder / "lab_weather.csv", parse_dates=["timestamp"])
weather["temp_c"] = weather["temp_c"].interpolate()
weather["date"] = weather["timestamp"].dt.normalize()
daily = weather.groupby("date").agg(low=("temp_c", "min"), high=("temp_c", "max"),
                                     rain=("rain_mm", "sum"))
fig, axes = plt.subplots(3, 1, figsize=(8, 8))
axes[0].plot(weather["timestamp"], weather["temp_c"])
axes[0].set(title="Temperature readings", ylabel="Temperature (C)")
axes[1].fill_between(daily.index, daily["low"].to_numpy(), daily["high"].to_numpy(), alpha=0.4)
axes[1].set(title="Daily temperature range", ylabel="Temperature (C)")
axes[2].bar(daily.index, daily["rain"])
axes[2].set(title="Daily rain", ylabel="Rain (mm)")
for axis in axes:
    axis.tick_params(axis="x", labelrotation=25)
fig.tight_layout()
fig.savefig("weather_dashboard.png", dpi=110)
plt.close(fig)
print("Saved weather_dashboard.png")
