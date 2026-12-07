class Robot:
    def __init__(self, name):
        self.name = name

    def move(self):
        return f"{self.name} moves."


class Rover(Robot):
    def move(self):
        return f"{self.name} drives on wheels."


class Drone(Robot):
    def __init__(self, name, altitude):
        super().__init__(name)
        self.altitude = altitude

    def move(self):
        return f"{self.name} flies at {self.altitude} metres."


if __name__ == "__main__":
    for robot in (Robot("R1"), Rover("Rover-1"), Drone("Drone-1", 20)):
        print(robot.move())
