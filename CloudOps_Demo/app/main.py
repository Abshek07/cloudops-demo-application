from fastapi import FastAPI, Query
from app.pricing import delivery_fee

app = FastAPI(title="Order Service", version="1.0")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/checkout")
def checkout(subtotal: int = Query(ge=0, le=1000000)):
    """Quote in whole rupees. Orders of ₹500 and above qualify for free delivery."""
    fee = delivery_fee(subtotal)
    return {"subtotal": subtotal, "delivery": fee, "total": subtotal + fee}
