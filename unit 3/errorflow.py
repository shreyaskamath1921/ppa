def average_speed(distance_text, time_text):
    try:
        speed = float(distance_text) / float(time_text)
    except ValueError:
        print("Enter numbers only.")
    except ZeroDivisionError:
        print("Time cannot be zero.")
    else:
        print(f"Speed: {speed:.2f} m/s")
    finally:
        print("Sensor released.")


def set_heading(degrees):
    if not 0 <= degrees < 360:
        raise ValueError("Heading must be between 0 and 359 degrees.")
    print("Heading:", degrees)


def get_percentage(prompt):
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Enter a whole number.")
        else:
            if 0 <= value <= 100:
                return value
            print("Enter a number from 0 to 100.")


if __name__ == "__main__":
    for distance, duration in [("100", "20"), ("100", "0"), ("abc", "20")]:
        average_speed(distance, duration)
    for heading in (90, 400):
        try:
            set_heading(heading)
        except ValueError as error:
            print(error)
    print("Battery:", get_percentage("Enter battery percentage: "))
