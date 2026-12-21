import os

LINE = (
    "Kids, I pressed 'volume up' 14 times before Grandma said, "
    "'Walter, that's the thermostat.' It's 84 in here, she's "
    "confiscated the remotes, and we're in our underwear."
)


def main():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.extend(["/output", "./output"])

    for directory in targets:
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(LINE)
        except OSError:
            continue


if __name__ == "__main__":
    main()
