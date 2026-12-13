import random


def display_achieves(achieves: set, msg: str) -> None:
    print(f"{msg}: ", end="")
    print(f"{achieves}")


def gen_player_achievements() -> set:
    achieves_set: set = {"Crafting Genius", "Strategist", "World Savior",
                         "Speed Runner", "Survivor", "Master Explorer",
                         "Treasure Hunter", "Unstoppable", "First Steps",
                         "Collector Supreme", "Untouchable", "Sharp Mind",
                         "Boss Slayer"}
    i = 0
    new_set = set()
    while i < len(achieves_set):
        new_set.add(random.choice(list(achieves_set)))
        i += 1
    return new_set


def main() -> None:
    print("=== Achievement Tracker System ===\n")
    player_alice: set = gen_player_achievements()
    player_bob: set = gen_player_achievements()
    player_charlie: set = gen_player_achievements()
    player_dylan: set = gen_player_achievements()

    display_achieves(player_alice, "Player Alice")
    display_achieves(player_bob, "Player Bob")
    display_achieves(player_charlie, "Player Charlie")
    display_achieves(player_dylan, "Player Dylan")
    achieves = set.union(player_alice, player_bob, player_charlie,
                         player_dylan)
    display_achieves(achieves, "\nAll distinct achievements")

    common = set.intersection(player_alice, player_bob,
                              player_charlie, player_dylan)
    display_achieves(common, "\nCommon achievements")

    only_alice = player_alice - player_bob - player_charlie - player_dylan
    display_achieves(only_alice, "\nOnly Alice has")
    only_bob = player_bob - player_alice - player_charlie - player_dylan
    display_achieves(only_bob, "Only Bob has")
    only_charlie = player_charlie - player_alice - player_bob - player_dylan
    display_achieves(only_charlie, "Only Charlie has")
    only_dylan = player_dylan - player_alice - player_bob - player_charlie
    display_achieves(only_dylan, "Only Dylan has")

    achieves.add("Hidden Path Finder")

    miss_alice = achieves - player_alice
    display_achieves(miss_alice, "\nAlice is missing")
    miss_bob = achieves - player_bob
    display_achieves(miss_bob, "Bob is missing")
    miss_charlie = achieves - player_charlie
    display_achieves(miss_charlie, "Charlie is missing")
    miss_dylan = achieves - player_dylan
    display_achieves(miss_dylan, "Dylan is missing")


if __name__ == "__main__":
    main()
