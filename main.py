import os

LINE = (
    "At 7:14 a.m. I replied 'ok' to the wrong group chat, so now 9 strangers "
    "in Ohio expect me to bring potato salad to a baby shower Saturday. "
    "Your grandma is making extra. Love, Grandpa"
)


def main():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.extend(["/output", "./output"])
    for target in targets:
        try:
            os.makedirs(target, exist_ok=True)
            with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(LINE)
        except Exception:
            pass


if __name__ == "__main__":
    main()
