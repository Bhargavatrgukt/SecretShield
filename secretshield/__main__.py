"""Command line entry point:  python -m secretshield scan <folder>

Exit codes (read by CI systems to decide pass/fail):
  0  no secrets found
  1  secrets found
  2  the scanner itself could not run, which must never count as "safe"
"""

import argparse
import sys
from pathlib import Path

from secretshield.rules import load_rules
from secretshield.scanner import Finding, scan_folder

EXIT_CLEAN, EXIT_FOUND, EXIT_ERROR = 0, 1, 2


def print_report(findings: list[Finding]) -> None:
    if not findings:
        print("No secrets found.")
        return
    for f in findings:
        print(f"[{f.severity}] {f.rule_id}")
        print(f"  File:   {f.file}")
        print(f"  Line:   {f.line}")
        print(f"  Value:  {f.redacted} ({f.length} characters)")
        print()
    print(f"{len(findings)} secret(s) found.")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="secretshield", description="Find leaked secrets.")
    sub = parser.add_subparsers(dest="command", required=True)
    scan = sub.add_parser("scan", help="scan a folder")
    scan.add_argument("path", type=Path, help="folder to scan")
    scan.add_argument("--rules", type=Path, help="custom rules YAML (default: built-in rules)")
    args = parser.parse_args(argv)

    if not args.path.is_dir():
        print(f"error: {args.path} is not a folder", file=sys.stderr)
        return EXIT_ERROR
    try:
        rules = load_rules(args.rules)
        findings = scan_folder(args.path, rules)
    except Exception as exc:  # any crash = "couldn't check", never "safe"
        print(f"error: scan failed: {exc}", file=sys.stderr)
        return EXIT_ERROR

    print_report(findings)
    return EXIT_FOUND if findings else EXIT_CLEAN


if __name__ == "__main__":
    sys.exit(main())
