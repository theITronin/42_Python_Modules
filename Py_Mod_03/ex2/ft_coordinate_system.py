import math


def convert_input(arg: str) -> float | None:
    try:
        return (round(float(arg), 1))
    except ValueError as e:
        print(f"Error on parameter '{arg}': {e}")
    return None


def calculate_distance(c1: tuple[float, float, float],
                       c2: tuple[float, float, float]) -> float:
    return (round(math.sqrt(
        ((c1[0] - c2[0]) ** 2) +
        ((c1[1] - c2[1]) ** 2) +
        ((c1[2] - c2[2]) ** 2)), 4))


def get_player_pos() -> tuple[float, float, float]:
    while (True):
        input_str: str = input("Enter new coordinates"
                               "as floats in format 'x,y,z': ")
        input_lst: list[str] = input_str.split(",")
        if (len(input_lst) != 3):
            print("Invalid syntax")
            continue
        coords = tuple(coord for arg in input_lst
                       if (coord := convert_input(arg)) is not None)
        if (len(coords) != 3):
            continue
        return (coords)


def main() -> None:
    print("=== Game Coordinate System ===")
    print("\nGet the first set of coordinates")
    coords = get_player_pos()
    print(f"Got a first tuple: {coords}")
    print(f"It includes: X={coords[0]}, Y={coords[1]}, Z={coords[2]}")
    print(f"Distance to center: {calculate_distance(coords, (0, 0, 0))}")
    print("\nGet the second set of coordinates")
    coords2 = get_player_pos()
    print("Distance between the 2 sets of coordinates: "
          f"{calculate_distance(coords, coords2)}")


if __name__ == "__main__":
    main()
