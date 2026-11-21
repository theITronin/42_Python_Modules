class GardenError(Exception):
    def __init__(self, message: str = "Garden system error!") -> None:
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message: str = "The plant is wilting!") -> None:
        super().__init__(message)


def water_plant(plant_name: str) -> None:
    if (plant_name == str.capitalize(plant_name)):
        print(f"Watering {plant_name}: [OK]")
    else:
        raise (PlantError)


def test_plant_name(plants: list[str]) -> None:
    print("Opening watering system")
    try:
        for plant in plants:
            water_plant(plant)
    except PlantError as e:
        print(f"Caught PlantError: {e}")
        print(".. ending tests and returning to main")
        return
    finally:
        print("Closing watering system")


if __name__ == "__main__":
    print("=== Garden Watering System ===")
    print("\nTesting valid plants...")
    test_plant_name(["Tomato", "Lettuce", "Carrots"])

    print("\nTesting invalid plants...")
    test_plant_name(["Tomato", "lettuce", "carrots"])
    print("\nCleanup always happens, even with errors!")
