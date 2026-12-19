"""Hide secrets so our own tool never becomes a leak."""

VISIBLE_CHARS = 4


def redact(value: str) -> str:
    """Keep the first few characters, replace the rest with stars.

    Values too short to safely show anything are hidden completely.
    """
    if len(value) <= VISIBLE_CHARS * 2:
        return "*" * len(value)
    return value[:VISIBLE_CHARS] + "*" * (len(value) - VISIBLE_CHARS)
