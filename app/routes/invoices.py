from fastapi import APIRouter, Header, HTTPException

from app.auth import User, authorize_invoice_read
from app.db import get_invoice
from app.schemas import InvoiceResponse

router = APIRouter(prefix="/api/v1/invoices", tags=["invoices"])


@router.get("/{invoice_id}", response_model=InvoiceResponse)
def read_invoice(
    invoice_id: str,
    x_user_id: str = Header(),
    x_user_role: str = Header(default="viewer"),
) -> InvoiceResponse:
    invoice = get_invoice(invoice_id)
    if invoice is None:
        raise HTTPException(status_code=404, detail="invoice not found")
    authorize_invoice_read(User(id=x_user_id, role=x_user_role), invoice.owner_id)
    return InvoiceResponse(
        id=invoice.id,
        owner_id=invoice.owner_id,
        total_cents=invoice.total_cents,
        status=invoice.status,
    )
