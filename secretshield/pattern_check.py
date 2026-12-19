"""Question 1 from the design doc: does this line match a known secret format?"""

from dataclasses import dataclass

from secretshield.rules import Rule


@dataclass(frozen=True)
class Match:
    rule: Rule
    start: int  # position in the line where the secret starts
    end: int    # position where it ends


def find_in_line(line: str, rules: list[Rule]) -> list[Match]:
    """Return every rule match in one line of text."""
    return [
        Match(rule=rule, start=m.start(), end=m.end())
        for rule in rules
        for m in rule.pattern.finditer(line)
    ]
