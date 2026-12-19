"""Walk a folder and check every text file line by line."""

import os
from dataclasses import dataclass
from pathlib import Path

from secretshield.pattern_check import find_in_line
from secretshield.redact import redact
from secretshield.rules import Rule

SKIP_DIRS = {".git", ".venv", "venv", "node_modules", "__pycache__", ".pytest_cache"}
BINARY_SNIFF_BYTES = 8000


@dataclass(frozen=True)
class Finding:
    rule_id: str
    description: str
    severity: str
    file: str       # path relative to the scanned folder, with forward slashes
    line: int       # 1-based line number
    redacted: str   # never the real secret
    length: int


def is_binary(path: Path) -> bool:
    """Text files almost never contain a zero byte; binary files almost always do."""
    with path.open("rb") as f:
        return b"\x00" in f.read(BINARY_SNIFF_BYTES)


def scan_file(path: Path, root: Path, rules: list[Rule]) -> list[Finding]:
    findings = []
    relative = path.relative_to(root).as_posix()
    with path.open(encoding="utf-8", errors="replace") as f:
        for line_no, line in enumerate(f, start=1):
            for match in find_in_line(line, rules):
                secret = line[match.start:match.end]
                findings.append(
                    Finding(
                        rule_id=match.rule.id,
                        description=match.rule.description,
                        severity=match.rule.severity,
                        file=relative,
                        line=line_no,
                        redacted=redact(secret),
                        length=len(secret),
                    )
                )
    return findings


def scan_folder(root: Path, rules: list[Rule]) -> list[Finding]:
    root = Path(root)
    findings = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)  # don't descend into these
        for name in sorted(filenames):
            path = Path(dirpath) / name
            if path.is_file() and not is_binary(path):
                findings.extend(scan_file(path, root, rules))
    return findings
