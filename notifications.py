"""Notification message preparation for ticket events."""

from helpdesk.models import summarize_ticket

def build_confirmation(ticket):
    """Build the confirmation message shown after ticket creation."""
    summary = summarize_ticket(ticket)
    return f"Your support request was created: {summary}"


def build_status_update(ticket, note):
    """Build a status update for a ticket."""
    return f"Update for {ticket['ticket_id']}: {note}"


def notify_customer(ticket, message):
    """Simulate sending a notification without using an external service."""
    customer_message = build_confirmation(ticket)
    return {
        "recipient": ticket["customer_id"],
        "message": message or customer_message,
        "sent": True,
    }
