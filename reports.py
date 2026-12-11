"""Reporting functions for support operations."""

from helpdesk.storage import list_tickets
from helpdesk.models import summarize_ticket

def generate_support_report():
    """Generate counts of open, closed, and high-priority support tickets."""
    tickets = list_tickets()
    open_count = sum(1 for ticket in tickets if ticket["status"] == "open")
    closed_count = sum(1 for ticket in tickets if ticket["status"] == "closed")
    high_priority_count = sum(1 for ticket in tickets if ticket["priority"] == "high")
    return {
        "total": len(tickets),
        "open": open_count,
        "closed": closed_count,
        "high_priority": high_priority_count,
    }


def export_ticket_summaries():
    """Return ticket summaries suitable for a simple CSV-like export."""
    tickets = list_tickets()
    return [summarize_ticket(ticket) for ticket in tickets]
