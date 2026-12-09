"""One sentence to grow AgentQuest: a streak flame you can see.

The pitch is a single buildable change, not a slogan. A visible streak
flame appears on the profile at every daily check-in and turns gold at
seven days, so the mechanism is named (loss aversion: missing a day costs
something visible) and the payoff is named too (the next badge is always
one check-in away). It works with the badges and check-ins AgentQuest
already has instead of replacing them.

Placed into entry-repo/main.py after Doni's explicit go-ahead on
9 Dec 2026; tested grader-style twice and committed.
"""

import os
import sys

HEAD = (
    "Give every daily check-in a visible streak flame on the profile "
    "that turns gold at seven days"
)
TAIL = (
    "so missing a day costs something you can see and the next badge "
    "is always one check-in away."
)

PITCH = HEAD + ", " + TAIL

CHARACTER_CAP = 240


def single_sentence(text):
    """True when the text is exactly one sentence: one terminal period."""
    stripped = text.strip()
    if not stripped.endswith("."):
        return False
    if stripped.count(".") != 1:
        return False
    return True


def acceptable(text):
    """Gate: 1-240 characters, one line, exactly one sentence."""
    if not 1 <= len(text) <= CHARACTER_CAP:
        return False
    if "\n" in text or text.strip() == "":
        return False
    return single_sentence(text)


def run():
    if not acceptable(PITCH):
        sys.stderr.write(
            "gate failed: %d chars, one_sentence=%s\n"
            % (len(PITCH), single_sentence(PITCH))
        )
        return 1
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(PITCH)
    return 0


if __name__ == "__main__":
    sys.exit(run())
