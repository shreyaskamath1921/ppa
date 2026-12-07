from pathlib import Path

import pandas as pd

folder = Path(__file__).parent
fleet = pd.read_csv(folder / "fleet_log.csv")
log = pd.read_csv(folder / "mission_log.csv")
fleet["used"] = fleet["battery_start"] - fleet["battery_end"]
print("Average battery use by type:")
print(fleet.groupby("type")["used"].mean().round(1))
print("Busiest robot:", fleet.groupby("robot")["mission"].count().idxmax())

print("Drone missions:", (fleet["type"] == "drone").sum())
risky = (fleet["battery_end"] < 35) & (fleet["distance_m"] > 5000)
print(fleet.loc[risky, ["mission", "robot", "distance_m", "battery_end", "status"]])
print(fleet.sort_values("distance_m", ascending=False).head(3))
print(fleet.sort_values(["robot", "duration_min"]).head(4))
print("Missing by column:", fleet.isna().sum())

battery = log["battery_pct"]
print("Fill with zero:", battery.fillna(0).tolist())
print("Fill with mean:", battery.fillna(battery.mean()).round(1).tolist())
print("Forward fill:", battery.ffill().tolist())
print("Interpolate:", battery.interpolate().tolist())
print("Rows without missing values:", len(log.dropna()))

print(fleet.groupby(["date", "type"])["distance_m"].sum().unstack(fill_value=0))
print(fleet["status"].value_counts())
bands = pd.cut(fleet["battery_end"], [0, 35, 60, 100],
               labels=["critical", "low", "ok"], include_lowest=True)
print(bands.value_counts(dropna=False))
summary = fleet.groupby("robot")["distance_m"].agg(["count", "mean", "sum"])
print(summary.sort_values("sum", ascending=False))
summary.to_csv("robot_summary.csv")
