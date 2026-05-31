from fastapi import FastAPI

from app.routes.invoices import router as invoice_router

app = FastAPI(title="Invoice API")
app.include_router(invoice_router)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
