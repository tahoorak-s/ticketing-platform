"""Input validation for incoming support requests."""

def normalize_message(message):
    """Trim whitespace and normalize repeated spaces in a customer message."""
    return " ".join(message.strip().split())


def validate_ticket(customer_id, message):
    """Validate required ticket fields and return a normalized message."""
    if not customer_id or not customer_id.strip():
        raise ValueError("A customer ID is required.")
    if not message or not message.strip():
        raise ValueError("A support message is required.")
    normalized = normalize_message(message)
    if len(normalized) < 8:
        raise ValueError("Please provide at least eight characters.")
    return normalized
