"""Agent assignment and service-level calculations."""

from helpdesk.storage import available_agents

def assign_agent(category, ticket_id):
    """Choose an agent for the category using a repeatable ticket rule."""
    agents = available_agents(category)
    numeric_part = sum(ord(character) for character in ticket_id)
    return agents[numeric_part % len(agents)]


def check_sla(priority, customer):
    """Calculate a target response time based on priority and plan."""
    if priority == "high":
        return 1
    if customer and customer.get("plan") == "premium":
        return 4
    return 24
