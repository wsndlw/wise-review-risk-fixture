from dataclasses import dataclass


@dataclass(frozen=True)
class InvoiceRecord:
    id: str
    owner_id: str
    total_cents: int
    status: str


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
