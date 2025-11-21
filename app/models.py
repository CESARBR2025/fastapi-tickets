from pydantic import BaseModel

class TicketUpdate(BaseModel):
  title: str | None = None
  description: str | None = None
  status: str | None = None
