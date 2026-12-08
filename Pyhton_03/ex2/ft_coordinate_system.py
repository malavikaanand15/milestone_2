import math

def player_pos() -> tuple[float, float, float]:
    while True:
        get_coord = input("Enter new coordinates as floats in format 'x,y,z': ")
        parts = get_coord.split(",")

        if len(parts) != 3:
            print("Invalid syntax")
            continue

        coords: list[float] = []
        valid = True

        for part in parts:
            cleaned = part.strip()
            try:
                coords.append(float(cleaned))
            except ValueError as err:
                print(f"Error on parameter '{cleaned}': {err}")
                valid = False
                break

        if valid:
            return (coords[0], coords[1], coords[2])


def calculate_distance() -> None:
    print("=== Game Coordinate System ===")

    x1, y1, z1 = player_pos()

    print(f"Got a first tuple: ({x1}, {y1}, {z1})")
    print(f"It includes: X={x1}, Y={y1}, Z={z1}")

    dist_centre = round(math.sqrt(x1**2 + y1**2 + z1**2), 4)

    print(f"Distance to center: {dist_centre}")
    print()
    print("Get a second set od coordinates")

    x2, y2, z2 = player_pos()
    distance_3d = round(math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2), 4)

    print(f"Distance between the 2 sets of coordinates: {distance_3d}")


if __name__ == "__main__":
    calculate_distance()
