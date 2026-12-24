from app.schemas.ticket import TicketResponse

# centralized in-memory ticket storage

tickets: dict[str, TicketResponse] = {}