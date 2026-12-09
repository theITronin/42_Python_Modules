class Plant:
    class Stats():
        def __init__(self) -> None:
            self.grow_count: int = 0
            self.age_count: int = 0
            self.show_count: int = 0

        def log_grow(self) -> None:
            self.grow_count += 1

        def log_age(self) -> None:
            self.age_count += 1

        def log_show(self) -> None:
            self.show_count += 1

        def show(self) -> None:
            print(
                f"Stats: {self.grow_count} grow, {self.age_count} age, "
                f"{self.show_count} show"
            )

    def __init__(self, name: str, height: float, age_days: int) -> None:
        self._name = name
        self.stats: Plant.Stats = self.Stats()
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
        self.stats.log_show()
        print(
            f"{self._name}: {round(self._height, 1)}cm, "
            f"{self._age_days} days old"
        )

    def grow(self, height_increase: float) -> None:
        self.stats.log_grow()
        self._height += height_increase

    def age(self, age_increase: int) -> None:
        self.stats.log_age()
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

    @staticmethod
    def is_older_than_year(days: int) -> bool:
        return (days > 365)

    @classmethod
    def anonymous_plant(cls) -> "Plant":
        return (cls("Unknown plant", 0.0, 0))


class Flower(Plant):
    def __init__(self, name: str, height: float, age_days: int,
                 color: str) -> None:
        super().__init__(name, height, age_days)
        self.color = color
        self.bloomed: bool = False

    def bloom(self) -> None:
        self.bloomed = True

    def show(self) -> None:
        super().show()
        print(f"Color: {self.color}")
        if (self.bloomed is False):
            print(f"{self._name} has not bloomed yet")
        else:
            print(f"{self._name} is blooming beautifully!")


class Seed(Flower):
    def __init__(self, name: str, height: float, age_days: int,
                 color: str, seeds: int = 0) -> None:
        super().__init__(name, height, age_days, color)
        self.seeds = seeds

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self.seeds}")

    def grow(self, height_increase: float) -> None:
        super().grow(height_increase)
        if (self.bloomed is False):
            self.seeds += 1

    def age(self, age_increase: int) -> None:
        super().age(age_increase)
        if (self.bloomed is False):
            self.seeds += age_increase


class Tree(Plant):
    class TreeStats(Plant.Stats):
        def __init__(self) -> None:
            super().__init__()
            self.shade_count: int = 0

        def log_shade(self) -> None:
            self.shade_count += 1

        def show(self) -> None:
            super().show()
            print(f"{self.shade_count} shade")

    def __init__(self, name: str, height: float, age_days: int,
                 trunk_diameter: float) -> None:
        super().__init__(name, height, age_days)
        self.stats: Tree.TreeStats = self.TreeStats()
        self.trunk_diameter: float = trunk_diameter

    def produce_shade(self) -> None:
        self.stats.log_shade()
        print(
            f"Tree {self._name} now produces a shade of "
            f"{self._height}cm long and {self.trunk_diameter}cm wide."
        )

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}cm")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, age_days: int,
                 harvest_season: str, nutritional_value: int = 0) -> None:
        super().__init__(name, height, age_days)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def grow(self, height_increase: float) -> None:
        super().grow(height_increase)
        self.nutritional_value += 1

    def age(self, age_increase: int) -> None:
        super().age(age_increase)
        self.nutritional_value += age_increase

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {self.nutritional_value}")


def display_plant_stats(plant: Plant) -> None:
    plant.stats.show()


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year-old")
    Plant.is_older_than_year(30)
    Plant.is_older_than_year(400)

    print("\n=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    print("[statistics for Rose]")
    display_plant_stats(rose)
    print("[asking the rose to grow and bloom]")
    rose.grow(8)
    rose.bloom()
    rose.show()
    print("[statistics for Rose]")
    display_plant_stats(rose)

    print("\n=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    print("[statistics for Oak]")
    display_plant_stats(oak)
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    print("[statistics for Oak]")
    display_plant_stats(oak)

    print("\n=== Seed")
    sunflower = Seed("Sunflower", 80.0, 45, "yellow")
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.grow(30)
    sunflower.age(20)
    sunflower.bloom()
    sunflower.show()
    print("[statistics for Sunflower]")
    display_plant_stats(sunflower)

    print("\n=== Anonymous")
    anonymous = Plant.anonymous_plant()
    anonymous.show()
    print("[statistics for Unknown plant]")
    display_plant_stats(anonymous)
