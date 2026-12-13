class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


def checker_function(name: str | None, is_wilting: bool,
                     is_full: bool) -> None:
    if name is None:
        raise GardenError("There is no plant")
    if is_wilting is True:
        raise PlantError(f"The {name} plant is wilting!")
    if is_full is False:
        raise WaterError("Not enough water in the tank!")


def test_plant_error() -> None:
    print("Testing PlantError...")
    try:
        checker_function("Rose", True, True)
    except PlantError as error:
        print(f"Caught PlantError: {error}")


def test_water_error() -> None:
    print("\nTesting WaterError...")
    try:
        checker_function("Rose", False, False)
    except WaterError as error:
        print(f"Caught WaterError: {error}\n")


def test_both_errors() -> None:
    print("Testing catching all garden errors...")
    cases: list[tuple[str, bool, bool]] = [
        ("tomato", True, True),
        ("tomato", False, False),
    ]
    for name, is_wilting, is_full in cases:
        try:
            checker_function(name, is_wilting, is_full)
        except GardenError as error:
            print(f"Caught GardenError: {error}")


def main() -> None:
    print("=== Custom Garden Errors Demo ===\n")
    test_plant_error()
    test_water_error()
    test_both_errors()
    print("\nAll custom error types work correctly!")


if __name__ == "__main__":
    main()
