import math


def calculate_distance(c1: tuple, c2: tuple):
    return (round(math.sqrt(
        ((c1[0] - c2[0]) ** 2) + 
        ((c1[1] - c2[1]) ** 2) + 
        ((c1[2] - c2[2]) ** 2)),4))


def get_player_pos() -> tuple:
    while (True):
        coords_str: str = input("Enter new coordinates as floats in format 'x,y,z': ")
        coords_lst: list = coords_str.split(",")
        if (len(coords_lst) != 3):
            print("Invalid syntax")
            continue
        try:
            coord_float = [0] * 3
            i = 0
            for coord in coords_lst:
                coord_float[i] = float(coord)
                i += 1
            coord_tuple: tuple = tuple(coord_float)
            return (coord_tuple)
        except ValueError as e:
            print(f"Error on parameter '{coord}': {e}")


def main() -> None:
    print("=== Game Coordinate System ===")
    print("\nGet the first set of coordinates")
    coords: tuple = get_player_pos()
    print(f"Got a first tuple: {coords}")
    print(f"It includes: X={coords[0]}, Y={coords[1]}, Z={coords[2]}")
    print(f"Distance to center: {calculate_distance(coords, (0, 0, 0))}")
    print("\nGet the second set of coordinates")
    coords2: tuple = get_player_pos()
    print(f"Distance between the 2 sets of coordinates: {calculate_distance(coords, coords2)}")

if __name__ == "__main__":
    main()