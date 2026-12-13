import random


def int_randomizer() -> int:
    return random.randrange(1, 1000)


def main() -> None:
    print("=== Game Data Alchemist ===\n")
    players: list = ["Nicolas", "Tom", "Corto", "alex", "Mathieu", "Zoe",
                     "Paul", "sam", "Alice", "Bob", "dylan", "Enzo",
                     "Charlie", "edouard", "nathan", "Nead", "Alexandru"]
    print(f"Initial list of players: {players}")
    all_cap: list[str] = [n.capitalize() for n in players]
    print(f"\nNew list with all names capitalized: {all_cap}")
    only_cap: list[str] = [n for n in players if n == n.capitalize()]
    print(f"\nNew list of capitalized names only: {only_cap}")
    dict_one: dict = {name: int_randomizer() for name in all_cap}
    print(f"\nScore dict: {dict_one}")
    avg = sum(dict_one.values()) / len(list(dict_one.values()))
    print(f"Score average is {round(avg, 2)}")
    dict_two: dict = {x: dict_one[x] for x in dict_one if dict_one[x] > avg}
    print(f"High scores: {dict_two}")


if __name__ == "__main__":
    main()
