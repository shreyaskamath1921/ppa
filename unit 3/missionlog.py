from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    log = Path(folder) / "mission.log"
    with log.open("w", encoding="utf-8") as file:
        file.write("mission started\nwaypoint 1 reached\n")
    with log.open("a", encoding="utf-8") as file:
        file.write("waypoint 2 reached\n")
    with log.open(encoding="utf-8") as file:
        print(file.read(), end="")
        file.seek(0)
        print("First line:", file.readline().strip())
        print("Remaining lines:", file.readlines())
    print("Split lines:", log.read_text(encoding="utf-8").splitlines())
