class Plant:
    def __init__(self, name: str, height: float, days: int) -> None:
        self._name = name
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            self._height = 0.0
        else:
            self._height = height
        if days < 0:
            print(f"{self._name}: Error, age can't be negative")
            self._days = 0
        else:
            self._days = days

    def show(self) -> None:
        print(f"{self._name}: ", end="")
        print(f"{round(self._height, 1)}cm, ", end="")
        print(f"{self._days} days old")

    def grow(self) -> None:
        self._height += 0.8

    def age(self) -> None:
        self._days += 1

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height
            print(f"Height updated: {round(height)}cm")

    def set_age(self, days_input: int) -> None:
        if days_input < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._days = days_input
            print(f"Age updated: {days_input} days")

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._days


def create_plant(name: str, height: float, days: int) -> "Plant":
    print("Plant created: ", end="")
    plant = Plant(name, height, days)
    return plant


def main() -> None:
    print("=== Garden Security System ===")
    rose = create_plant("Rose", 15.0, 10)
    rose.show()
    print("")
    rose.set_height(25.0)
    rose.set_age(30)
    print("")
    rose.set_height(-25)
    rose.set_age(-30)
    print("")
    print("Current state: ", end="")
    rose.show()


if __name__ == "__main__":
    main()
