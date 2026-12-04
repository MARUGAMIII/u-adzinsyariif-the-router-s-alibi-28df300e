#!/usr/bin/env python3
"""The Router's Alibi - make.fun entry.

Writes one comedic line, in the voice of a WiFi router explaining why it
dropped the connection at the worst possible moment, to /output/entry.txt.
"""

import os

# Chosen among six candidates: the "could not commit" turn does double duty
# (marriage commitment vs. a connection that will not commit), the worst
# moment is concrete (wedding vows), and the router sounds like a person
# ducking responsibility rather than an error message.
ENTRY = "I dropped the connection the second you said 'I do' because even I could not commit to this marriage."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
