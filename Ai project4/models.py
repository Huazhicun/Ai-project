from pydantic import BaseModel

class TicketCategory(BaseModel):
    department: str
    urgency: str

class TicketSummary(BaseModel):
    issue_summary: str
    root_cause: str
    suggested_action: str
    sentiment: str

class TicketReply(BaseModel):
    reply: str