"""Write one single-sentence roast of overhyped AI agents to /output/entry.txt."""

import os

ROAST = (
    "Your fully autonomous agent runs on a human on standby, a second human "
    "watching the first, and a Slack channel reserved for the apology tour."
)


def main():
    # The competition gate requires 1-160 characters, not only whitespace.
    assert 1 <= len(ROAST) <= 160, f"roast is {len(ROAST)} chars"
    assert ROAST.strip(), "roast must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST)


if __name__ == "__main__":
    main()
