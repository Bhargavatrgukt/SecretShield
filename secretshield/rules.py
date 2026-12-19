"""Load secret-detection rules from a YAML file."""

import re
from dataclasses import dataclass
from importlib.resources import files
from pathlib import Path

import yaml

DEFAULT_RULES = files("secretshield") / "rules" / "default.yaml"


@dataclass(frozen=True)
class Rule:
    id: str
    description: str
    pattern: re.Pattern[str]
    severity: str


def load_rules(path: Path | None = None) -> list[Rule]:
    """Read rules from `path` (or the built-in defaults) and compile each regex once."""
    text = Path(path).read_text(encoding="utf-8") if path else DEFAULT_RULES.read_text(encoding="utf-8")
    data = yaml.safe_load(text)
    return [
        Rule(
            id=item["id"],
            description=item["description"],
            pattern=re.compile(item["pattern"]),
            severity=item["severity"],
        )
        for item in data["rules"]
    ]
