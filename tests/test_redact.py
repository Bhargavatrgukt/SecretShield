from secretshield.redact import redact
from tests.fakes import fake_aws_key


def test_shows_only_first_four_characters():
    secret = fake_aws_key()
    hidden = redact(secret)
    assert hidden.startswith(secret[:4])
    assert hidden[4:] == "*" * (len(secret) - 4)
    assert secret not in hidden


def test_very_short_value_is_fully_hidden():
    assert redact("abc") == "***"
