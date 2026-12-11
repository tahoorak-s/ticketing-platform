"""Small knowledge-base search used to enrich support investigations."""

_ARTICLES = [
    {"title": "Reset account password", "keywords": ["password", "login"], "steps": "Use the password reset link and verify your email."},
    {"title": "Payment and invoice help", "keywords": ["payment", "invoice", "refund"], "steps": "Check the invoice status before requesting a refund."},
    {"title": "Troubleshoot application errors", "keywords": ["error", "crash", "bug"], "steps": "Record the error message and retry after clearing the local cache."},
]

def search_knowledge_base(message):
    """Find knowledge articles whose keywords appear in the customer message."""
    text = message.lower()
    matches = []
    for article in _ARTICLES:
        if any(keyword in text for keyword in article["keywords"]):
            matches.append(article)
    return matches


def format_knowledge_suggestions(articles):
    """Convert matched articles into concise suggestions."""
    return [f"{article['title']}: {article['steps']}" for article in articles]
