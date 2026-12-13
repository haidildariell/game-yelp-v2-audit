"""One-line Yelp review from a game character about its player."""

LINE = (
    "1 star. He hoarded 99 healing potions 'for the real fight,' "
    "then died to a slime at 3 HP. The potions attended my funeral. Unopened."
)


def write_best_effort(path):
    """Write the review to one path, ignoring any filesystem failure."""
    try:
        import os

        folder = os.path.dirname(path)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        pass


def main():
    assert len(LINE) <= 199, "review must fit the one-line limit"
    write_best_effort("/output/entry.txt")
    write_best_effort("output/entry.txt")
    print(LINE)


if __name__ == "__main__":
    main()
