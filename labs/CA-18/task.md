# 🧪 Lab CA-17 — API-First: OpenAPI Contract Before Code

> 👥 **Group Exercise** &nbsp;|&nbsp; 🗂️ Topic: API-First Development · OpenAPI 3.0 &nbsp;|&nbsp; 📐 Artifacts: `shopfast-api.yaml`

---

## 📖 Context

ShopFast currently runs as a CLI application. The next step is exposing it as a REST API — but the team that will build the mobile app needs to know the API contract *before* the first endpoint is written. If the backend team writes the API and the mobile team writes against it at the same time, they will discover mismatches late, when they are expensive to fix.

The **API-First** approach solves this: the contract comes first. Before a single controller is coded, the team agrees on resource URLs, HTTP methods, request schemas, response schemas, and error codes. This contract becomes the single source of truth for both teams.

In this lab you write the ShopFast REST API as an OpenAPI 3.0 YAML specification. There is no implementation. The specification is the deliverable.

---

## ✅ Your Tasks

### 🗺️ Step 1 — Identify the Resources and Operations

Map the ShopFast domain concepts from the README to REST resources. For each operation the `ICheckoutService` and `IProductService` protocols expose, determine the HTTP method and URL that should represent it.

Fill in this table as a group before writing YAML:

| Operation | HTTP Method | URL | Request body | Success code |
|---|---|---|---|---|
| List all products | GET | `/products` | — | 200 |
| Get a single product | GET | `/products/{product_id}` | — | 200 |
| Create a basket | POST | `/baskets` | — | 201 |
| Add an item to a basket | PUT | `/baskets/{basket_id}/items` | `AddToBasketRequest` | 200 |
| Remove an item from a basket | DELETE | `/baskets/{basket_id}/items/{product_id}` | — | 204 |
| Check out a basket | POST | `/baskets/{basket_id}/checkout` | `CheckoutRequest` | 200 |

> 💡 **Tip:** REST conventions: `POST` creates a new resource and returns `201 Created`. `PUT` replaces or updates and returns `200 OK`. `DELETE` returns `204 No Content`. `GET` returns `200 OK` or `404 Not Found`.

---

### 📝 Step 2 — Write the OpenAPI 3.0 Document

Create `shopfast-api.yaml` in the project root. Start with the document structure and the info block:

```yaml
openapi: "3.0.3"

info:
  title: ShopFast API
  description: ALDI ShopFast online grocery checkout backend.
  version: "1.0.0"

servers:
  - url: http://localhost:8000
    description: Local development server
```

---

### 📦 Step 3 — Define the Schemas

In the `components/schemas` section, define the data shapes that appear in request and response bodies. Base them directly on the DTOs and the entities.

```yaml
components:
  schemas:

    Product:
      type: object
      required: [id, name, unit_price, category]
      properties:
        id:
          type: string
          example: "P001"
        name:
          type: string
          example: "ALDI Whole Milk 1L"
        unit_price:
          type: string
          format: decimal
          example: "0.89"
        category:
          type: string
          example: "Dairy"

    AddToBasketRequest:
      type: object
      required: [product_id, quantity]
      properties:
        product_id:
          type: string
          example: "P001"
        quantity:
          type: integer
          minimum: 1
          example: 2

    AddToBasketResponse:
      type: object
      properties:
        basket_id:
          type: string
        item_count:
          type: integer
        total_price:
          type: string
          format: decimal
        receipt_lines:
          type: array
          items:
            type: string

    CheckoutRequest:
      type: object
      properties:
        promotion_code:
          type: string
          example: "PERCENT10"

    CheckoutResponse:
      type: object
      properties:
        basket_id:
          type: string
        item_count:
          type: integer
        total_price:
          type: string
          format: decimal
        receipt_lines:
          type: array
          items:
            type: string

    Error:
      type: object
      required: [code, message]
      properties:
        code:
          type: integer
        message:
          type: string
```

---

### 🛤️ Step 4 — Define the Paths

Write a `paths` section for each of the six operations identified in Step 1. For each path, specify:

- The HTTP method
- A short `summary`
- `parameters` (path parameters, if any)
- `requestBody` (if applicable), referencing a schema from Step 3
- `responses` — at minimum the success response and relevant error responses (`400 Bad Request`, `404 Not Found`)

Example for the add-item endpoint:

```yaml
paths:
  /baskets/{basket_id}/items:
    put:
      summary: Add an item to a basket
      parameters:
        - name: basket_id
          in: path
          required: true
          schema:
            type: string
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/AddToBasketRequest"
      responses:
        "200":
          description: Item added successfully
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/AddToBasketResponse"
        "400":
          description: Invalid quantity or missing product
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/Error"
        "404":
          description: Basket or product not found
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/Error"
```

Write the remaining five paths following the same pattern.

---

### 🤝 Step 5 — Team Review and Sign-Off

Once the YAML is complete, review it as a group. Work through the following checklist:

- [ ] Every response that should return a resource body has a schema reference — no bare `200 OK` without content
- [ ] Every `404` case is documented — there should be one for product lookups and one for basket lookups
- [ ] The checkout endpoint documents what happens when the basket is empty (`400 Bad Request`)
- [ ] Field names in the YAML match the field names in the Python DTOs exactly — no renaming without a reason
- [ ] The `promotion_code` field on checkout is optional (not in `required`) — an empty basket that applies no promotion must still work

> 💡 **Tip:** Disagreements during the review are valuable. They surface assumptions that would otherwise only be discovered when the mobile and backend teams integrate. The cost of a discussion now is a fraction of the cost of a mismatch discovered in integration testing.

---

## 📦 Deliverable

1. 📄 `shopfast-api.yaml` — a valid OpenAPI 3.0 document covering all six endpoints with schemas, parameters, and error responses
2. ✅ The YAML passes validation (paste it into [editor.swagger.io](https://editor.swagger.io) and confirm no red errors)
3. ✅ The group has reviewed and signed off on: field names, HTTP status codes, optional vs. required fields, and error cases

---

> 📜 *An API contract agreed before the first line of implementation is worth more than a thousand lines of documentation written after the fact. It is the interface — and interfaces are where teams meet.*
