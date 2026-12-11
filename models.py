"""Data structures shared by the helpdesk application."""

def build_ticket_record(ticket_id, customer_id, message, category, priority, agent):
    """Create the standard dictionary representation of a support ticket."""
    return {
        "ticket_id": ticket_id,
        "customer_id": customer_id,
        "message": message,
        "category": category,
        "priority": priority,
        "assigned_agent": agent,
        "status": "open",
    }


def summarize_ticket(ticket):
    """Return a short human-readable summary of a ticket."""
    return (
        f"{ticket['ticket_id']} | {ticket['category']} | "
        f"{ticket['priority']} | {ticket['status']}"
    )
