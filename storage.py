"""In-memory storage functions; no external database is required."""

_TICKETS = {}
_CUSTOMERS = {
    "C100": {"name": "Asha Rao", "plan": "premium", "email": "asha@example.test"},
    "C200": {"name": "Rohan Shah", "plan": "standard", "email": "rohan@example.test"},
}
_AGENTS = {
    "billing": ["Mira", "Dev"],
    "technical": ["Ishan", "Nina"],
    "general": ["Kavya", "Arjun"],
}

def find_customer(customer_id):
    """Look up a customer profile using its customer identifier."""
    return _CUSTOMERS.get(customer_id)


def save_ticket(ticket):
    """Persist a ticket in the in-memory ticket store."""
    _TICKETS[ticket["ticket_id"]] = ticket
    return ticket


def get_ticket(ticket_id):
    """Retrieve a ticket from the in-memory ticket store."""
    return _TICKETS.get(ticket_id)


def list_tickets():
    """Return all tickets currently stored by the demo application."""
    return list(_TICKETS.values())


def available_agents(category):
    """Return agents qualified for a ticket category."""
    return _AGENTS.get(category, _AGENTS["general"])
