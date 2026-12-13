import sys


def parse_value(argv: str) -> int | None:
    try:
        value = int(argv)
        return value
    except ValueError:
        print(f"Invalid parameter: '{argv}'")
        return None


def main() -> None:
    print("=== Player Score Analytics ===")
    if len(sys.argv) < 2:
        print("No scores provided. Usage: python3 ft_score_analytics.py"
              " <score1> <score2> ...")
        return
    tab: list[int] = []
    for arg in sys.argv[1:]:
        value = parse_value(arg)
        if value is not None:
            tab.append(value)
    if len(tab) < 1:
        print("No scores provided. Usage: python3 ft_score_analytics.py"
              " <score1> <score2> ...")
        return
    print(f"Scores processed: {tab}")
    print(f"Total players: {len(tab)}")
    print(f"Total score: {sum(tab)}")
    print(f"Average score: {sum(tab) / len(tab)}")
    print(f"High score: {max(tab)}")
    print(f"Low score: {min(tab)}")
    print(f"Score range: {max(tab) - min(tab)}")


if __name__ == "__main__":
    main()
