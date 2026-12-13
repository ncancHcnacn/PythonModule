import sys


def display_file(path: str) -> None:
    try:
        file = open(path, "r")
    except FileNotFoundError as error:
        sys.stderr.write(f"Error opening file '{sys.argv[1]}': {error}")
        return
    except PermissionError as error:
        sys.stderr.write(f"Error opening file '{sys.argv[1]}': {error}")
        return
    except IsADirectoryError as error:
        sys.stderr.write(f"Error opening file '{sys.argv[1]}': {error}")
        return
    print(f"\n{file.read()}\n---")
    file.close()
    print(f"File '{path}' closed.\n")


def transform_file(path: str) -> str | None:
    new_content = ""
    try:
        file = open(path, "r")
    except FileNotFoundError as error:
        sys.stderr.write(f"Error opening file '{sys.argv[1]}': {error}")
        return None
    except PermissionError as error:
        sys.stderr.write(f"Error opening file '{sys.argv[1]}': {error}")
        return None
    except IsADirectoryError as error:
        sys.stderr.write(f"Error opening file '{sys.argv[1]}': {error}")
        return None
    for line in file:
        new_content += line.rstrip("\n") + "#\n"
    file.close()
    return new_content


def get_new_path() -> str | None:
    print("Enter new file name (or empty): ", end="")
    sys.stdout.flush()
    user_input = sys.stdin.readline().rstrip("\n")
    if user_input == "":
        return None
    else:
        return user_input


def data_saver(new_path: str, data: str) -> None:
    try:
        new_file = open(new_path, "w")
        new_file.write(data)
        new_file.close()
        print(f"Data saved in file '{new_path}'.")
        return
    except FileNotFoundError as error:
        sys.stderr.write(f"Error opening file '{sys.argv[1]}': {error}")
        return
    except PermissionError as error:
        sys.stderr.write(f"Error opening file '{sys.argv[1]}': {error}")
        return
    except IsADirectoryError as error:
        sys.stderr.write(f"Error opening file '{sys.argv[1]}': {error}")
        return


def main() -> None:
    if len(sys.argv) == 1:
        print(("Usage: ft_ancient_text.py <file>"))
        return
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing gile '{sys.argv[1]}'\n---")
    display_file(sys.argv[1])
    print("Transform data:\n---\n")
    new_content = transform_file(sys.argv[1])
    if new_content is None:
        print("Content is invalid")
        return
    print(f"{new_content}\n---")
    new_path = get_new_path()
    if new_path is None:
        print("Not saving data.")
        return
    else:
        print(f"Saving data to '{new_path}'.")
        data_saver(new_path, new_content)


if __name__ == "__main__":
    main()
