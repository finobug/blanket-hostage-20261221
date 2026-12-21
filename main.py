#!/usr/bin/env python3
"""Funniest one-line excuse for hitting snooze — software-update angle."""

LINE = (
    "Alarm, give me five more minutes: my brain is installing today's "
    "update, and restarting now will corrupt the one file that gets "
    "me up — motivation."
)


def validate(line: str) -> str:
    """Guard the bounty constraints: one sentence, at most 200 chars."""
    assert line == line.strip(), "no leading/trailing whitespace"
    assert "\n" not in line, "must be a single line"
    assert len(line) <= 200, "must fit the 200-character limit"
    assert line.endswith("."), "must be a complete sentence"
    assert line.count(".") == 1, "must be exactly one sentence"
    return line


def main() -> None:
    print(validate(LINE))


if __name__ == "__main__":
    main()
