def secure_archive(
    path: str,
    flag: str | int | None = None,
    content: str | None = None,
) -> tuple[bool, str]:
    if flag is None:
        return (False, "There is no flag.")
    if flag == 0:
        flag = "r"
    elif flag == 1:
        flag = "w"
    if flag == "r":
        print(f"Using 'secure_archive' to read from '{path}':")
        try:
            with open(path, str(flag)) as file:
                return (True, file.read())
        except FileNotFoundError as error:
            return (False, str(error))
        except PermissionError as error:
            return (False, str(error))
        except IsADirectoryError as error:
            return (False, str(error))
    elif flag == "w" or flag == "a":
        print(f"Using 'secure_archive' to write from '{path}':")
        try:
            with open(path, str(flag)) as file:
                file.write(content)
                return (True, "'Content successfully written to file'")
        except FileNotFoundError as error:
            return (False, str(error))
        except PermissionError as error:
            return (False, str(error))
        except IsADirectoryError as error:
            return (False, str(error))
    else:
        return (False, f"Invalid flag '{flag}'")


def main() -> None:
    print("=== Cyber Archives Security ===\n")
    duo = secure_archive("we.txt", 1, "Hello World")
    print(duo)
    duo = secure_archive("we.txt", "r", "we")
    print(duo)


if __name__ == "__main__":
    main()
