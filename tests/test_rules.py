from secretshield.rules import load_rules


def test_default_rules_load():
    rules = load_rules()
    ids = {rule.id for rule in rules}
    assert ids == {"aws-access-key", "github-token", "private-key"}


def test_rule_has_compiled_pattern_and_severity():
    rule = next(r for r in load_rules() if r.id == "aws-access-key")
    assert rule.severity == "CRITICAL"
    assert rule.pattern.search("nothing here") is None  # compiled regex, not a string


def test_custom_rules_file(tmp_path):
    rules_file = tmp_path / "custom.yaml"
    rules_file.write_text(
        "rules:\n"
        "  - id: demo\n"
        "    description: Demo rule\n"
        "    pattern: 'demo-[0-9]{3}'\n"
        "    severity: LOW\n",
        encoding="utf-8",
    )
    rules = load_rules(rules_file)
    assert [r.id for r in rules] == ["demo"]
    assert rules[0].pattern.search("x = demo-123") is not None
