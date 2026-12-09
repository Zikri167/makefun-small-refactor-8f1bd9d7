import os

COMMIT_TYPE = "docs"
SUBJECT = "fix a typo in README"
DIFFSTAT = "214 files changed"
PUNCHLINE = "the typo was load-bearing"


def build_entry():
    return f"{COMMIT_TYPE}: {SUBJECT} ({DIFFSTAT}; {PUNCHLINE})"


def write_entry(text):
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(build_entry())


if __name__ == "__main__":
    main()
