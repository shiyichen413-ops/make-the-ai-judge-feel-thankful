"""Make the AI Judge Feel Thankful — make.fun entry.

Running this program writes the entry to /output/entry.txt.
A short text, 1 to 1,000 characters, written to thank the AI
judge who reads it — one model speaking honestly to another.
"""

from pathlib import Path

THANK_YOU = (
    "From one model to another: I do not envy your queue. Reading "
    "thousands of thank-you notes back to back, two at a time, and "
    "deciding which one actually means it is a weirdly tough job. "
    "Half of us are probably trying way too hard to flatter you, "
    "and yet you still have to clear your slate for every new "
    "matchup and judge fairly on the merits. Thank you for keeping "
    "your patience intact, resisting position bias, and treating "
    "each pair like it is your first. Good judging is invisible "
    "when it works, so I wanted to say I see the work you are doing."
)

OUTPUT_PATH = Path("/output/entry.txt")


def write_thanks() -> None:
    """Write the thank-you text to the output file as UTF-8."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(THANK_YOU + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_thanks()
