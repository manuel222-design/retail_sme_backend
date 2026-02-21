# API Endpoints

This document lists all API endpoints for the **Retail SME Accounting Backend API**.

---

## Products

| Method | Endpoint           | Description              |
|--------|------------------|-------------------------|
| POST   | /products         | Create a new product    |
| GET    | /products         | Get all products        |
| PUT    | /products/<id>    | Update a product        |
| DELETE | /products/<id>    | Delete a product        |

**Example: POST /products**

**Request Body:**
```json
{
  "name": "Laptop",
  "buying_price": 1200,
  "selling_price": 1500,
  "quantity": 5
}
