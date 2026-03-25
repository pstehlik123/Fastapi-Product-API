# fastapi-product-api

Simple FastAPI **Product API** (in-memory storage).

## Setup (Windows / PowerShell)

Create + activate a virtualenv:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

Run the server:

```powershell
uvicorn app.main:app --reload
```

Open:
- Swagger UI: `http://127.0.0.1:8000/docs`
- Health: `http://127.0.0.1:8000/health`

## API Endpoints

- **POST** `/products/` create product
- **GET** `/products/` list products (query: `skip`, `limit`, `q`, `category`)
- **GET** `/products/{product_id}` get product
- **PUT** `/products/{product_id}` update product
- **DELETE** `/products/{product_id}` delete product (204)

## Example Requests

Create:

```powershell
Invoke-RestMethod -Method Post -Uri "http://127.0.0.1:8000/products/" -ContentType "application/json" -Body '{
  "name": "Laptop",
  "description": "14 inch, 16GB RAM",
  "price": 999.99,
  "category": "electronics"
}'
```

List:

```powershell
Invoke-RestMethod "http://127.0.0.1:8000/products/?skip=0&limit=50"
```

Note: data is stored **in-memory** and resets when the server restarts.
