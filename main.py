import os

LINE = (
    "I swear it's the last one: a tiny package whose only job is warning me "
    "when the previous 400 packages — installed so I'd never write a date "
    "parser — quietly stop being maintained."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
