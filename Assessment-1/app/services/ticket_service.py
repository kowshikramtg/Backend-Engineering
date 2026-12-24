from uuid import uuid4
from datetime import datetime, timezone

from app.schemas.ticket import (
    TicketCreate,
    TicketResponse,
    TicketCategory,
    TicketPriority,
    TicketStatus,
    TicketUpdate
)

from app.storage.memory import tickets


# creating tickets for every employee request
def create_ticket(ticket_data: TicketCreate) -> TicketResponse:
    ticket_id = f"TKT-{uuid4().hex[:8].upper()}"

    current_time = datetime.now(timezone.utc)

    new_ticket = TicketResponse(
        ticket_id = ticket_id,
        employee_name = ticket_data.employee_name,
        employee_email = ticket_data.employee_email,
        title=ticket_data.title,
        description = ticket_data.description,
        category=ticket_data.category,
        priority=ticket_data.priority,
        status=TicketStatus.OPEN,
        created_at=current_time,
        updated_at=current_time
    )
    tickets[ticket_id] = new_ticket
    return new_ticket



# retrieve tickets based on the filters provided by the user
def get_all_tickets(
    priority: TicketPriority | None = None,
    status: TicketStatus | None = None,
    category: TicketCategory | None = None
) -> list[TicketResponse]:

    result = list(tickets.values())

    if priority is not None:
        result = [
            ticket for ticket in result
            if ticket.priority == priority
        ]

    if status is not None:
        result = [
            ticket for ticket in result
            if ticket.status == status
        ]

    if category is not None:
        result = [
            ticket for ticket in result
            if ticket.category == category
        ]

    return result


def get_ticket_by_id(ticket_id: str) -> TicketResponse | None:
    return tickets.get(ticket_id)


def get_employee_tickets(email: str) -> list[TicketResponse]:
    return [
        ticket
        for ticket in tickets.values()
        if ticket.employee_email.lower() == email.lower()
    ]

# update ticket 
def update_ticket(
        ticket_id: str,
        update_data: TicketUpdate
) -> TicketResponse | None:
    ticket = tickets.get(ticket_id)

    if ticket is None:
        return None

    updates = update_data.model_dump(exclude_unset=True)
    if not updates:
        return ticket

    if any(value is None for value in updates.values()):
        raise ValueError("Update fields cannnot be null")

    updates["updated_at"] = datetime.now(timezone.utc)

    updated_ticket = ticket.model_copy(update=updates)

    tickets[ticket_id] = updated_ticket

    return updated_ticket


def delete_ticket(ticket_id: str) -> bool:
    if ticket_id not in tickets:
        return False

    del tickets[ticket_id]

    return True