"""Core ticket workflows: creation, update, assignment, and closure."""

from helpdesk.validation import validate_ticket
from helpdesk.storage import find_customer, save_ticket, get_ticket
from helpdesk.classification import classify_issue, calculate_priority
from helpdesk.routing import assign_agent, check_sla
from helpdesk.models import build_ticket_record
from helpdesk.notifications import notify_customer
from helpdesk.knowledge import search_knowledge_base, format_knowledge_suggestions
from helpdesk.security import sanitize_user_message, redact_contact_details

def create_ticket(ticket_id, customer_id, message):
    """Validate a request, classify it, assign an agent, save it, and notify the customer."""
    normalized = validate_ticket(customer_id, message)
    customer = find_customer(customer_id)
    safe_message = sanitize_user_message(normalized)
    safe_message = redact_contact_details(safe_message)
    category = classify_issue(safe_message)
    priority = calculate_priority(safe_message, customer)
    agent = assign_agent(category, ticket_id)
    ticket = build_ticket_record(
        ticket_id, customer_id, safe_message, category, priority, agent
    )
    ticket["response_target_hours"] = check_sla(priority, customer)
    ticket["suggestions"] = format_knowledge_suggestions(
        search_knowledge_base(safe_message)
    )
    save_ticket(ticket)
    notify_customer(ticket, "Your request has been received.")
    return ticket


def update_ticket(ticket_id, new_message):
    """Update an existing ticket and recalculate its category and priority."""
    ticket = get_ticket(ticket_id)
    if ticket is None:
        raise LookupError("Ticket not found.")
    normalized = validate_ticket(ticket["customer_id"], new_message)
    customer = find_customer(ticket["customer_id"])
    safe_message = sanitize_user_message(normalized)
    safe_message = redact_contact_details(safe_message)
    ticket["message"] = safe_message
    ticket["category"] = classify_issue(safe_message)
    ticket["priority"] = calculate_priority(safe_message, customer)
    ticket["assigned_agent"] = assign_agent(ticket["category"], ticket_id)
    ticket["response_target_hours"] = check_sla(ticket["priority"], customer)
    save_ticket(ticket)
    notify_customer(ticket, "Your support request was updated.")
    return ticket


def close_ticket(ticket_id, resolution_note):
    """Close a ticket after checking that it exists and recording its resolution."""
    ticket = get_ticket(ticket_id)
    if ticket is None:
        raise LookupError("Ticket not found.")
    ticket["status"] = "closed"
    ticket["resolution"] = resolution_note
    save_ticket(ticket)
    notify_customer(ticket, "Your support request has been closed.")
    return ticket
