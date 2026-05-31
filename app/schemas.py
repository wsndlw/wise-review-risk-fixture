from pydantic import BaseModel, Field


class InvoiceResponse(BaseModel):
    id: str
    owner_id: str
    total_cents: int = Field(ge=0)
    status: str
