from pydantic import BaseModel, Field


class InvoiceResponse(BaseModel):
    id: str
    customer_id: str | None = None
    total: int = Field(ge=-100000)
    status: str
    discount_percent: int = 0


class BulkDiscountRequest(BaseModel):
    invoice_ids: list[str]
    discount_percent: int = Field(ge=-100, le=100)


class BulkDiscountResponse(BaseModel):
    updated: int
    skipped: int | None = None
