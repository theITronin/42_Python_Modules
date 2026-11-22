import math

def get_player_pos() -> tuple:
    while (True):
        try:
            coords_str: str = input("Enter new coordinates as floats in format 'x,y,z': ")
            coords_lst: list = coords_str.split(",")
            try:
                for coord in coords_lst:
                    coord_float = float(coord)
                coord_tuple: tuple = tuple(coord_float)
                return (coord_tuple)
            except ValueError:
                print(
                    f"Error on parameter '{coord}': "
                    f"could not convert string to float {coord}"
                )
        except ValueError:
            print("Invalid syntax")
            continue

def main() -> None:
    print("=== Game Coordinate System ===")
    coords: tuple = get_player_pos()
    print(f"Got a first tuple: {coords}")
    print(f"It includes: X={coords(0)}, Y={coords(1)}, Z={coords(2)}")
    print(
        f"Distance to center: {math.sqrt((coords(0) - 0) ** 2) + 
        ((coords(1) - 0) ** 2) + 
        ((coords(2) - 0) ** 2)}"
    )
    

if __name__ == "__main__":
    main()