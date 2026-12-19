"""Fake secrets for tests, built at runtime.

Never write a realistic-looking secret as a plain string in source code: GitHub's push
protection and our own scanner would (rightly) flag it. Concatenating pieces keeps the
source file clean while the running test still sees a value with the right shape.
"""


def fake_aws_key() -> str:
    return "AKIA" + "FAKE" * 3 + "0" * 4  # AKIA + 16 chars


def fake_github_token() -> str:
    return "ghp_" + "FAKE" * 9  # ghp_ + 36 chars


def fake_private_key_header() -> str:
    return "-----BEGIN " + "RSA " + "PRIVATE KEY" + "-----"
