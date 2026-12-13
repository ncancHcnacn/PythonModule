class Plant:
    class Stats:
        def __init__(self) -> None:
            self._n_grow = 0
            self._n_age = 0
            self._n_show = 0

        def count_grow(self) -> None:
            self._n_grow += 1

        def count_age(self) -> None:
            self._n_age += 1

        def count_show(self) -> None:
            self._n_show += 1

        def show(self) -> None:
            print(f"Stats: {self._n_grow} grow, ", end="")
            print(f"{self._n_age} age, {self._n_show} show")

    def __init__(self, name: str, height: float, days_old: int) -> None:
        self._name = name
        self._stats = Plant.Stats()
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            self._height = 0.0
        else:
            self._height = height
        if days_old < 0:
            print(f"{self._name}: Error, age can't be negative")
            self._days_old = 0
        else:
            self._days_old = days_old

    @staticmethod
    def one_year_bool(value: int) -> bool:
        return value > 365

    @classmethod
    def create_anym(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)

    def get_name(self) -> str:
        return self._name

    def get_stats(self) -> "Plant.Stats":
        return self._stats

    def show(self) -> None:
        self._stats.count_show()
        print(f"{self._name}: ", end="")
        print(f"{round(self._height, 1)}cm, ", end="")
        print(f"{self._days_old} days old")

    def grow(self) -> None:
        self._stats.count_grow()
        self._height += 10

    def age(self) -> None:
        self._stats.count_age()
        self._days_old += 1

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height
            print(f"Height updated: {round(height)}cm")

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._days_old = age
            print(f"Age updated: {age} days")

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._days_old


class Flower(Plant):
    def __init__(self, name: str, height: float, days_old: int,
                 color: str) -> None:
        super().__init__(name, height, days_old)
        self._color = color
        self._bloomed = False

    def bloom(self) -> None:
        self._bloomed = True

    def show(self) -> None:
        super().show()
        print(f" Color: {self._color}")
        if self._bloomed:
            print(f" {self._name} is blooming beautifully!")
        else:
            print(f" {self._name} has not bloomed yet")


class Seed(Flower):
    def __init__(self, name: str, height: float, days_old: int,
                 color: str) -> None:
        super().__init__(name, height, days_old, color)
        self._seed_nbr = 0

    def bloom(self) -> None:
        super().bloom()
        self._seed_nbr = 42

    def show(self) -> None:
        super().show()
        print(f" Seeds: {self._seed_nbr}")


class Tree(Plant):
    class TreeStats(Plant.Stats):
        def __init__(self) -> None:
            super().__init__()
            self._n_shade = 0

        def count_shade(self) -> None:
            self._n_shade += 1

        def show(self) -> None:
            super().show()
            print(f" {self._n_shade} shade")

    def __init__(self, name: str, height: float, days_old: int,
                 trunk_diameter: float) -> None:
        super().__init__(name, height, days_old)
        self._trunk_diameter = trunk_diameter
        self._tree_stats = Tree.TreeStats()
        self._stats = self._tree_stats

    def produce_shade(self) -> None:
        self._tree_stats.count_shade()
        print(f"Tree {self._name} now produces a shade of ", end="")
        print(f"{round(self._height, 1)}cm long and ", end="")
        print(f"{round(self._trunk_diameter, 1)}cm wide.")

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {round(self._trunk_diameter, 1)}cm")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, days_old: int,
                 harvest_season: str) -> None:
        super().__init__(name, height, days_old)
        self._harvest_season = harvest_season
        self._nutritional_value = 0.0

    def grow(self) -> None:
        super().grow()
        self._nutritional_value += 0.5

    def age(self) -> None:
        super().age()
        self._nutritional_value += 0.5

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self._harvest_season}")
        print(f" Nutritional value: {round(self._nutritional_value)}")


def display_stats(plant: Plant) -> None:
    print(f"[statistics for {plant.get_name()}]")
    plant.get_stats().show()


def main() -> None:
    print("=== Garden statistics ===")
    print("=== Check year-old")
    for _ in (30, 400):
        print(f"Is {_} days more than a year? -> "
              f"{Plant.one_year_bool(_)}")
    print("")
    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    display_stats(rose)
    print("[asking the rose to grow and bloom]")
    rose.grow()
    rose.bloom()
    rose.show()
    display_stats(rose)
    print("")
    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    display_stats(oak)
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    display_stats(oak)
    print("")
    print("=== Seed")
    sunflower = Seed("Sunflower", 80.0, 45, "yellow")
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.grow()
    sunflower.age()
    sunflower.bloom()
    sunflower.show()
    display_stats(sunflower)
    print("")
    print("=== Anonymous")
    anym = Plant.create_anym()
    anym.show()
    display_stats(anym)


if __name__ == "__main__":
    main()
