class GardenError(Exception):
    def __init__(self, message: str = "Garden system error!") -> None:
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message: str = "The plant is wilting!") -> None:
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message: str = "Not enough water in the tank!") -> None:
        super().__init__(message)


def test_custom_errors() -> None:
    print("\nTesting PlantError...")
    try:
        raise (PlantError)
    except PlantError as e:
        print(f"Caught {e.__class__.__name__}: {e}")
    print("\nTesting WaterError...")
    try:
        raise (WaterError)
    except WaterError as e:
        print(f"Caught {e.__class__.__name__}: {e}")
    print("\nTesting catching all garden error...")
    try:
        raise (PlantError)
    except GardenError as e:
        print(f"Caught {e.__class__.__name__}: {e}")
    try:
        raise (WaterError)
    except GardenError as e:
        print(f"Caught {e.__class__.__name__}: {e}")
    print("\nAll custom error types work correctly!")


if __name__ == "__main__":
    print("=== Custom Garden Errors Demo ===")
    test_custom_errors()
