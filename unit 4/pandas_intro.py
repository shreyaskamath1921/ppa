import pandas as pd

battery = pd.Series({"R1": 88, "R2": 64, "R3": 92}, name="battery")
print(battery)
print("By label:", battery["R2"])
print("By position:", battery.iloc[0])
print(battery[battery > 70])

fleet = pd.DataFrame({
    "robot": ["R1", "R2", "R3", "D1"],
    "battery": [88, 64, 92, 43],
    "speed": [0.6, 0.4, 0.8, 4.5],
})
print(fleet)
print("Shape:", fleet.shape)
print("Columns:", list(fleet.columns))
print(fleet["battery"].describe())
print("Mean speed:", fleet["speed"].mean())
