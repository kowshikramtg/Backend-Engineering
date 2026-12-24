from datetime import datetime
from enum import Enum

from pydantic import BaseModel, ConfigDict, EmailStr, Field
from websockets.protocol import OPEN

# ticket categories
class TicketCategory(str, Enum):
    HARDWARE = "Hardware"
    SOFTWARE = "Software"
    NETWORK = "Network"
    ACCOUNT = "Account"
    OTHER = "Other"

# ticket priorities
class TicketPriority(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    CRITICAL = "Critical"

# ticket status
class TicketStatus(str, Enum):
    OPEN = "OPEN"
    IN_PROGRESS = "IN_PROGRESS"
    RESOLVED = "RESOLVED"
    CLOSED = "CLOSED"

# request schema
class TicketCreate(BaseModel):
    model_config = ConfigDict(extra = "forbid")

    employee_name: str = Field(min_length=2, max_length=100)
    employee_email: EmailStr
    title: str = Field(min_length=3, max_length=150)
    description:str = Field(min_length=5)
    category: TicketCategory
    priority: TicketPriority

# update schema
class TicketUpdate(BaseModel):
    model_config = ConfigDict(extra='forbid')

    priority: TicketPriority | None = None
    status: TicketStatus | None = None
    description: str | None = Field(default=None, min_length=5)

# response schema
class TicketResponse(BaseModel):
    ticket_id: str
    employee_name: str
    employee_email: EmailStr
    title:str
    description: str
    category: TicketCategory
    priority: TicketPriority
    status: TicketStatus
    created_at: datetime
    updated_at: datetime
    
