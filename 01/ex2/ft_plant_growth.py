class Plant:
    def __init__(self, name: str, height: float, days: int) -> None:
        self._name = name
        self._height = height
        self._days = days

    def show(self) -> None:
        print(f"{self._name}: {round(self._height, 1)}cm, ", end="")
        print(f"{self._days} days old")

    def grow(self) -> None:
        self._height += 0.8

    def age(self) -> None:
        self._days += 1


def main() -> None:
    print("=== Garden Plant Growth ===")
    rose = Plant("Rose", 25.0, 30)
    start_height = rose._height
    rose.show()
    for _ in range(1, 8, 1):
        print(f"=== Day {_} ===")
        rose.age()
        rose.grow()
        rose.show()
    print(f"Growth this week: {round(rose._height - start_height, 1)}cm")


if __name__ == "__main__":
    main()
