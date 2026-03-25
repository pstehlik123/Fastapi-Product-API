"""
FastAPI Product API (Assignment-style example).

Key constraints/assumptions:
- Uses an **in-memory list** as storage (data resets on restart).
- Provides CRUD endpoints + basic filtering/pagination.
- Uses Pydantic models for validation and response shaping.
"""

from datetime import datetime
from typing import List, Optional

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field, validator

app = FastAPI(
    title="Product API",
    description="API für Produktverwaltung (Starter-Version)",
    version="0.1.0"
)

# In-memory "database" (Demo only):
# - list of products (responses)
# - auto-increment id counter
products_db: List["ProductResponse"] = []
_next_product_id = 1


# ---------- Pydantic Models ----------

class ProductBase(BaseModel):
    # Shared fields for products (used by create + response models).
    name: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=1000)
    price: float = Field(..., gt=0)
    category: str

    @validator("price")
    def price_must_be_positive(cls, v: float) -> float:
        # Additional guard (besides `gt=0`) to show custom validation.
        if v <= 0:
            raise ValueError("Preis muss positiv sein")
        return v


class ProductCreate(ProductBase):
    """Input-Modell für Produkt-Erstellung"""
    pass


class ProductUpdate(BaseModel):
    """Input-Modell für Produkt-Update (alle Felder optional)"""
    # Optional fields: only provided values will be applied (partial update behavior).
    name: Optional[str] = Field(None, max_length=200)
    description: Optional[str] = None
    price: Optional[float] = Field(None, gt=0)
    category: Optional[str] = None


class ProductResponse(ProductBase):
    """Output-Modell für API-Responses"""
    # Server-managed fields (not provided by the client).
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        # Pydantic v2 equivalent of `orm_mode=True` (keeps responses flexible).
        from_attributes = True


# ---------- Endpoints ----------

@app.get("/health")
async def health_check():
    # Simple health endpoint for monitoring / deployment checks.
    return {"status": "ok"}


def _get_product_or_404(product_id: int) -> ProductResponse:
    # Central helper to fetch a product or return a consistent 404 error.
    for p in products_db:
        if p.id == product_id:
            return p
    raise HTTPException(status_code=404, detail="Product not found")


@app.post("/products/", response_model=ProductResponse, status_code=201)
async def create_product(product: ProductCreate):
    """
    Erstellt ein neues Produkt.

    - **name**: Produktname (required)
    - **description**: Produktbeschreibung (optional)
    - **price**: Preis in Euro (required, > 0)
    - **category**: Kategorie (required)
    """
    global _next_product_id

    # Timestamps are generated server-side in UTC.
    now = datetime.utcnow()

    # Create a response model instance, then store it in-memory.
    created = ProductResponse(
        id=_next_product_id,
        name=product.name,
        description=product.description,
        price=product.price,
        category=product.category,
        created_at=now,
        updated_at=now,
    )

    # Increment id counter and persist.
    _next_product_id += 1
    products_db.append(created)
    return created


@app.get("/products/", response_model=List[ProductResponse])
async def list_products(
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
    q: Optional[str] = Query(None, min_length=1, max_length=200),
    category: Optional[str] = Query(None, min_length=1, max_length=200),
):
    # List products with:
    # - optional category filter (exact match)
    # - optional query `q` (case-insensitive search in name/description)
    # - pagination via skip/limit
    items = products_db
    if category is not None:
        items = [p for p in items if p.category == category]
    if q is not None:
        q_lower = q.lower()
        items = [
            p
            for p in items
            if q_lower in p.name.lower()
            or (p.description is not None and q_lower in p.description.lower())
        ]
    return items[skip : skip + limit]


@app.get("/products/{product_id}", response_model=ProductResponse)
async def get_product(product_id: int):
    # Fetch a single product by id (404 if missing).
    return _get_product_or_404(product_id)


@app.put("/products/{product_id}", response_model=ProductResponse)
async def update_product(product_id: int, patch: ProductUpdate):
    # Update an existing product.
    # Behavior: only provided fields are changed, others remain unchanged.
    existing = _get_product_or_404(product_id)

    # Pydantic v2 uses `model_dump`, v1 uses `dict`.
    data = (
        patch.model_dump(exclude_unset=True)
        if hasattr(patch, "model_dump")
        else patch.dict(exclude_unset=True)
    )

    # Create a new updated model instance (avoids mutating shared objects unexpectedly).
    updated = existing.model_copy(update=data) if hasattr(existing, "model_copy") else existing.copy(update=data)

    # Touch updated timestamp server-side.
    updated.updated_at = datetime.utcnow()

    # Persist the updated product back into the in-memory list.
    for idx, p in enumerate(products_db):
        if p.id == product_id:
            products_db[idx] = updated
            break

    return updated


@app.delete("/products/{product_id}", status_code=204)
async def delete_product(product_id: int):
    # Delete a product by id. Returns 204 No Content on success.
    existing = _get_product_or_404(product_id)
    products_db.remove(existing)
    return None