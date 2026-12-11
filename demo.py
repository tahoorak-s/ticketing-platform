"""Small executable example that exercises the main helpdesk workflows."""

from helpdesk.tickets import create_ticket, update_ticket, close_ticket
from helpdesk.reports import generate_support_report, export_ticket_summaries

def run_demo():
    """Create, update, close, and report on sample support tickets."""
    first = create_ticket(
        "T-1001", "C100",
        "URGENT: I cannot access my account after a login error."
    )
    second = create_ticket(
        "T-1002", "C200",
        "Please check my invoice payment and refund status."
    )
    update_ticket(
        "T-1002",
        "Please urgently review the payment charge on my invoice."
    )
    close_ticket("T-1001", "Password reset instructions were provided.")
    return {
        "created_ticket_ids": [first["ticket_id"], second["ticket_id"]],
        "report": generate_support_report(),
        "summaries": export_ticket_summaries(),
    }


if __name__ == "__main__":
    print(run_demo())
