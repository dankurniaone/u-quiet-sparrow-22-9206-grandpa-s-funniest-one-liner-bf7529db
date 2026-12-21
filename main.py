import os

LINE = (
    "Changed my will Tuesday: whoever calls on Sundays gets the truck. "
    "Your cousin called twice today and mowed the lawn. It's Wednesday."
)


def write_to(directory):
    try:
        os.makedirs(directory, exist_ok=True)
        with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out:
        write_to(out)
    write_to("/output")
    write_to("./output")


if __name__ == "__main__":
    main()
