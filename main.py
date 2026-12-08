"""One bold line: a crypto and AI prediction for 2027.

Writes the line to /output/entry.txt (created if needed).
The line commits to a concrete, checkable outcome the judge
brief rewards: a named mechanism (agent-to-agent economy: AI
agents holding on-chain treasuries and paying each other for
compute in stablecoins) with a number and a date, instead of
vague optimism or a slogan.
"""

LINE = (
    "By the end of 2027, AI agents will hold over $10 billion in "
    "on-chain treasuries and pay other agents for compute in "
    "stablecoins, without a single human signature."
)


def main():
    import os

    # Self-check: the scorer only accepts 1-200 non-blank characters.
    assert 1 <= len(LINE) <= 200 and LINE.strip(), "bad line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print("wrote %d chars to /output/entry.txt" % len(LINE))


if __name__ == "__main__":
    main()
