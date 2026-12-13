def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        operation_number = int("oupsi")
    elif operation_number == 1:
        3 / 0
    elif operation_number == 2:
        open("oupsi.txt")
    elif operation_number == 3:
        operation_number = "oupsi" + 42
    else:
        return


def test_error_types() -> None:

    print("=== Garden Error Types Demo ===")
    for i in range(5):
        print(f"Testing operation {i}...")
        try:
            garden_operations(i)
        except ValueError as error:
            print(f"Caught ValueError: {error}")
        except ZeroDivisionError as error:
            print(f"Caught ZeroDivisionError: {error}")
        except FileNotFoundError as error:
            print(f"Caught FileNotFoundError: {error}")
        except TypeError as error:
            print(f"Caught TypeError: {error}")
        else:
            print("Operation completed successfully")
    print("\nAll error types tested successfully!")


def main() -> None:
    test_error_types()


if __name__ == "__main__":
    main()
