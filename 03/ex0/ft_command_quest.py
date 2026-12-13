import sys


def main() -> None:
    print("=== Command Quest ===")
    length = len(sys.argv)
    print(f"Program name: {sys.argv[0]}")
    if length - 1 != 0:
        print(f"Arguments received: {length - 1}")
    i = 1
    while i < length:
        print(f"Argument {i}: {sys.argv[i]}")
        i += 1
    if i == 1:
        print("No arguments provided!")
    print(f"Total arguments: {length}")


if __name__ == "__main__":
    main()
