class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


def water_plant(plant_name: str) -> None:
    plant_name_cpy = plant_name
    plant_name_cpy = plant_name_cpy.capitalize()
    if plant_name == plant_name_cpy:
        print(f"Watering {plant_name}: [OK]")
        return
    else:
        raise PlantError(f"Invalid plant name to water: '{plant_name}'")
        return


def test_watering_system_valid() -> None:
    print("Opening watering system")
    try:
        water_plant("Rose")
        water_plant("Tomato")
        water_plant("Sunflower")
    except PlantError as error:
        print(f"Caught PlantError: {error}")
        return
    finally:
        print("Closing watering system\n")
        return


def test_watering_system_invalid() -> None:
    print("Opening watering system")
    try:
        water_plant("Rose")
        water_plant("tomato")
        water_plant("sunflower")
    except PlantError as error:
        print(f"Caught PlantError: {error}")
        return
    finally:
        print(".. ending tests and returning to main")
        print("Closing watering system\n")
        return


def main() -> None:
    print("=== Garden Watering System ===\n")
    print("Testing valid plants...")
    test_watering_system_valid()
    print("Testing invalid plants...")
    test_watering_system_invalid()
    print("\nCleanup always happens, even with errors!")


if __name__ == "__main__":
    main()
