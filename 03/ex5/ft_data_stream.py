import random
from typing import Generator


def gen_event() -> Generator[tuple[str, str], None, None]:
    while 1 == 1:
        players: list = ["Alice", "Bob", "Nicolas", "Corto", "Alex", "Sam",
                         "Charlie", "Dylan", "Maxime", "Theo", "Nils",
                         "Pierre", "Hugo", "Eric", "Nathan", "Quentin"]
        events: list = ["Swim", "Eat", "Run", "Talk", "Speak", "Jump", "Cry",
                        "Fight", "Strike", "Sleep", "Cross", "Play", "Scream",
                        "Sprint", "Activate", "Crouch", "Wait", "Pull"]
        yield (random.choice(players), random.choice(events))


def display_list(lst: list) -> None:
    print(f"Remains in list: {lst}")


def create_list() -> list:
    lst: list = []
    gen = gen_event()
    for _ in range(0, 10, 1):
        duo = next(gen)
        lst.insert(_, duo)
    print(f"Built list of 10 events: {lst}")
    return lst


def consume_event(lst: list[str]) -> Generator[str, None, None]:
    while lst:
        to_remove = random.choice(lst)
        lst.remove(to_remove)
        yield to_remove


def main() -> None:
    print("=== Game Data Stream Processor ===")
    gen = gen_event()
    for _ in range(0, 1000, 1):
        player, event = next(gen)
        print(f"Event {_}: Player {player} did action {event}")
    lst: list[str] = create_list()
    for removes in consume_event(lst):
        print(f"Got event from list: {removes}")
        display_list(lst)


if __name__ == "__main__":
    main()
