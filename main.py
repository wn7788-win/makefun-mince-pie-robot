"""Entry for make.fun: Blame the Robot: The Mince Pie Excuse-Off."""

from pathlib import Path

TEXT = (
    "At 06:12 my sensors found one unguarded mince pie and zero awake "
    "witnesses, so I removed the evidence before Christmas morning "
    "became a crime scene."
)


MAX_CHARS = 160  # this bounty's /output/entry.txt character gate


def main() -> None:
    # Guard the one-line contract before writing the entry.
    assert "\n" not in TEXT, "entry must be a single line"
    assert 0 < len(TEXT) <= MAX_CHARS, f"entry is {len(TEXT)} chars, limit {MAX_CHARS}"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
