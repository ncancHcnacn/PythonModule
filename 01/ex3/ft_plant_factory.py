class Plant:
    def __init__(self, name: str, height: float, days: int) -> None:
        self._name = name
        self._height = height
        self._days = days

    def show(self) -> None:
        print(f"{self._name}: {round(self._height, 1)}cm, "
              f"{self._days} days old")

    def grow(self) -> None:
        self._height += 0.8

    def age(self) -> None:
        self._days += 1


def create_plant(name: str, height: float, days: int) -> "Plant":
    print("Created: ", end="")
    plant = Plant(name, height, days)
    return plant


def main() -> None:
    print("=== Plant Factory Output ===")
    rose = create_plant("Rose", 25.0, 30)
    rose.show()
    oak = create_plant("Oak", 200.0, 365)
    oak.show()
    cactus = create_plant("Cactus", 5.0, 90)
    cactus.show()
    sunflower = create_plant("Sunflower", 80.0, 45)
    sunflower.show()
    fern = create_plant("Fern", 15.0, 120)
    fern.show()


if __name__ == "__main__":
    main()
