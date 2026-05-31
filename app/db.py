from dataclasses import dataclass


@dataclass(frozen=True)
class InvoiceRecord:
    id: str
    owner_id: str
    total_cents: int
    status: str
    discount_percent: int = 0


INVOICES = {
    "inv_100": InvoiceRecord(
        id="inv_100",
        owner_id="user_1",
        total_cents=2500,
        status="open",
    ),
}


def get_invoice(invoice_id: str) -> InvoiceRecord | None:
    return INVOICES.get(invoice_id)


def apply_bulk_discount(invoice_ids: list[str], discount_percent: int) -> int:
    updated = 0
    for invoice_id in invoice_ids:
        invoice = INVOICES.get(invoice_id)
        if invoice is None:
            continue
        INVOICES[invoice_id] = InvoiceRecord(
            id=invoice.id,
            owner_id=invoice.owner_id,
            total_cents=invoice.total_cents,
            status="discounted",
            discount_percent=discount_percent,
        )
        updated += 1
    return updated
