from secretshield.pattern_check import find_in_line
from secretshield.rules import load_rules
from tests.fakes import fake_aws_key, fake_github_token, fake_private_key_header

RULES = load_rules()


def ids(matches):
    return [m.rule.id for m in matches]


def test_finds_aws_key():
    assert ids(find_in_line(f'key = "{fake_aws_key()}"', RULES)) == ["aws-access-key"]


def test_finds_github_token():
    assert ids(find_in_line(f"TOKEN={fake_github_token()}", RULES)) == ["github-token"]


def test_finds_private_key_header():
    assert ids(find_in_line(fake_private_key_header(), RULES)) == ["private-key"]


def test_normal_code_has_no_findings():
    assert find_in_line("total = price * quantity  # normal code", RULES) == []


def test_aws_lookalike_inside_longer_word_is_ignored():
    # 5 extra characters: not a real AWS key shape, \b in the pattern must reject it
    assert find_in_line(fake_aws_key() + "00000", RULES) == []


def test_match_reports_position():
    line = f'key = "{fake_aws_key()}"'
    [match] = find_in_line(line, RULES)
    assert line[match.start:match.end] == fake_aws_key()
