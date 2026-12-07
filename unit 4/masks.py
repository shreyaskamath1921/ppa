import numpy as np

sonar = np.array([120, 118, 125, 987, 122, 119, 1012, 121])
print("Slice:", sonar[2:5])
print("Reversed:", sonar[::-1])
print("Column:", np.arange(12).reshape(3, 4)[:, 1])
print("Glitches:", sonar[sonar > 500])
print("Clean readings:", sonar[sonar <= 500])
view = sonar[:3]
view[0] = 130
copy = sonar[:3].copy()
copy[0] = 140
print("Original after view and copy edits:", sonar)
readings = np.array([3.2, -0.4, 2.8, -1.1, 4.0])
readings[readings < 0] = 0
print("Nonnegative readings:", readings)
names = np.array(["R1", "R2", "R3", "D1", "D2"])
battery = np.array([88, 15, 42, 9, 67])
speed = np.array([0.6, 0.8, 0.0, 0.7, 0.5])
risky = (battery < 20) & (speed > 0.5)
idle = (speed == 0) | (battery < 10)
print("Risky robots:", names[risky])
print("Idle robots:", names[idle])
