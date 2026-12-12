"""Write the one-line Yelp review to /output/entry.txt."""
import os

ENTRY = (
    "★☆☆☆☆ Third pack this week: boiled at 2am, eaten from Tuesday's "
    "unwashed mug over the sink, abandoned till noon. He whispered "
    "\"you're my only plan.\" Sir, I'm 39 cents, mostly salt."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
