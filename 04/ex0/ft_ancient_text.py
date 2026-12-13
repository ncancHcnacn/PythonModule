import sys


def main() -> None:
    if len(sys.argv) == 1:
        print("Usage: ft_ancient_text.py <file>")
        return
    print(f"=== Cyber Archives Recovery ===\nAccessing file '{sys.argv[1]}'")
    try:
        file = open(sys.argv[1], "r")
    except FileNotFoundError as error:
        print(f"Error opening file '{sys.argv[1]}': {error}")
        return
    except PermissionError as error:
        print(f"Error opening file '{sys.argv[1]}': {error}")
        return
    except IsADirectoryError as error:
        print(f"Error opening gile '{sys.argv[1]}': {error}")
        return
    print("---\n")
    content = file.read()
    print(content)
    print("---")
    file.close()
    print(f"File '{sys.argv[1]}' closed.")


if __name__ == "__main__":
    main()
