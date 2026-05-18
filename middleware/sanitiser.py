import bleach


BLOCKED_PATTERNS = [
    "ignore previous instructions",
    "system prompt",
    "reveal prompt",
    "bypass security",
    "<script>",
    "</script>",
    "drop table",
    "select * from"
]


def sanitise_input(text):

    if not text:
        return None

    # Remove HTML tags
    cleaned = bleach.clean(
        text,
        tags=[],
        strip=True
    )

    lower_text = cleaned.lower()

    # Detect prompt injection patterns
    for pattern in BLOCKED_PATTERNS:

        if pattern in lower_text:

            return None

    return cleaned