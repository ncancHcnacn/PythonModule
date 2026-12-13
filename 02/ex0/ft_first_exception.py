def input_temperature(temp_str: str | None) -> int | None:
    print(f"Input data is '{temp_str}'")
    err_msg = "Caught input_temperature error: "
    try:
        if temp_str is None:
            raise ValueError("temp_str is None")
        user_input = int(temp_str)
        print(f"Temperature is now {user_input}°C")
        return user_input
    except ValueError as error:
        print(f"{err_msg}{error}")
    return None


def test_temperature() -> None:
    print("=== Garden Temperature ===\n")
    input_temperature("25")
    print("")
    input_temperature("abc")
    print("")
    input_temperature(None)
    print("")
    input_temperature("-42")
    print("")
    print("All tests completed - program didn't crash!")


def main() -> None:
    test_temperature()


if __name__ == "__main__":
    main()
