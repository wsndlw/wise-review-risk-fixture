from fastapi import APIRouter, Header, HTTPException

from app.auth import User, authorize_invoice_read, require_admin
from app.db import apply_bulk_discount, get_invoice
from app.schemas import BulkDiscountRequest, BulkDiscountResponse, InvoiceResponse

router = APIRouter(prefix="/api/v2/invoices", tags=["invoices"])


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
        customer_id=invoice.owner_id,
        total=invoice.total_cents,
        status=invoice.status,
        discount_percent=invoice.discount_percent,
    )


@router.post("/bulk-discount", response_model=BulkDiscountResponse)
def bulk_discount(
    request: BulkDiscountRequest,
    x_user_id: str = Header(default="anonymous"),
    x_user_role: str = Header(default="viewer"),
) -> BulkDiscountResponse:
    require_admin(User(id=x_user_id, role=x_user_role))
    updated = apply_bulk_discount(request.invoice_ids, request.discount_percent)
    return BulkDiscountResponse(updated=updated)
