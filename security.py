"""Security-oriented input handling examples for repository investigation."""

def sanitize_user_message(message):
    """Remove control characters and escape angle brackets in user text."""
    cleaned = "".join(character for character in message if character.isprintable())
    return cleaned.replace("<", "&lt;").replace(">", "&gt;")


def redact_contact_details(message):
    """Mask simple email-like contact strings before displaying a message."""
    words = message.split()
    redacted = []
    for word in words:
        if "@" in word and "." in word:
            redacted.append("[redacted-email]")
        else:
            redacted.append(word)
    return " ".join(redacted)
