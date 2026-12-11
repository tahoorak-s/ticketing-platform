"""Rule-based classification of support messages."""

def classify_issue(message):
    """Classify a message into billing, technical, or general support."""
    text = message.lower()
    if any(word in text for word in ("invoice", "payment", "refund", "charge")):
        return "billing"
    if any(word in text for word in ("error", "crash", "login", "password", "bug")):
        return "technical"
    return "general"


def calculate_priority(message, customer):
    """Assign priority using message urgency and customer subscription."""
    text = message.lower()
    if "urgent" in text or "cannot access" in text:
        return "high"
    if customer and customer.get("plan") == "premium":
        return "medium"
    return "normal"
