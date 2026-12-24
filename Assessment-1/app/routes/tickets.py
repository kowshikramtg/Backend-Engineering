from fastapi import APIRouter, status, HTTPException
from app.services.ticket_service import (
    create_ticket, 
    get_all_tickets,
    get_ticket_by_id,
    get_employee_tickets
)

from app.schemas.ticket import (
    TicketCreate,
    TicketResponse,
    TicketPriority,
    TicketStatus,
    TicketCategory
)

router = APIRouter(
    prefix="/tickets",
    tags=["Tickets"]
)

@router.post(
    "",
    response_model=TicketResponse,
    status_code=status.HTTP_201_CREATED
)
def create_new_ticket(ticket_data: TicketCreate):
    new_ticket = create_ticket(ticket_data)
    return new_ticket


@router.get(
    "",
    response_model = list[TicketResponse],
    status_code=status.HTTP_200_OK
)
def retrieve_tickets(
    priority: TicketPriority | None = None,
    status: TicketStatus | None = None,
    category: TicketCategory | None = None
):
    return get_all_tickets(priority, status, category)



@router.get(
    "/{ticket_id}",
    response_model=TicketResponse
)
def retrieve_ticket(ticket_id: str):
    ticket = get_ticket_by_id(ticket_id)

    if ticket is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Ticket with ID {ticket_id} not found"
        )
    return ticket


@router.get(
    "/employees/{email}/tickets",
    response_model = list[TicketResponse]
)
def retrieve_employee_tickets(email: str):
    return get_employee_tickets(email)
