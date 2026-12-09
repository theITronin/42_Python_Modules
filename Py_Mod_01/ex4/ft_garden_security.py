class Plant:
    def __init__(self, name: str, height: float, age_days: int) -> None:
        self._name = name
        if (height < 0):
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
            self._height = 0.0
            self._age_days = age_days
        elif (age_days < 0):
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
            self._age_days = 0
            self._height = height
        else:
            self._height = height
            self._age_days = age_days

    def show(self) -> None:
        print(
            f"{self._name}: {round(self._height, 1)}cm, "
            f"{self._age_days} days old"
        )

    def grow(self, height_increase: float) -> None:
        self._height += height_increase

    def age(self, age_increase: int) -> None:
        self._age_days += age_increase

    def set_height(self, new_height: float) -> None:
        if (new_height < 0):
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
            return
        else:
            self._height = new_height
            print(f"Height updated: {new_height}cm")

    def set_age(self, new_age: int) -> None:
        if (new_age < 0):
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
            return
        else:
            self._age_days = new_age
            print(f"Age updated: {new_age} days")

    def get_height(self) -> float:
        return (self._height)

    def get_age(self) -> int:
        return (self._age_days)


if __name__ == "__main__":
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15.0, 10)
    print("Plant created: ", end="")
    rose.show()
    print()
    rose.set_height(25)
    rose.set_age(30)
    print()
    rose.set_height(-25)
    rose.set_age(-30)
    print()
    print("Current state: ", end="")
    rose.show()
