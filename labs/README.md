# 🛒 ShopFast — The ALDI Online Checkout Backend

> *The reference application you will build, extend, and harden across all 17 labs of this workshop.*

---

## 🏢 Business Context

ALDI is replacing its legacy checkout monolith with **ShopFast** — a lean, maintainable backend that processes online grocery orders. The existing system has accumulated years of technical debt: concerns are mixed, dependencies point in every direction, and adding a new promotion type means touching code in six different places.

Your team has been tasked with building the new system from scratch. Over two days you will construct ShopFast layer by layer, applying every principle and pattern taught in the slides to the same codebase. By the final lab, a customer can browse products, fill a basket, apply an ALDI promotion, check out, and receive a receipt — all flowing through clean, principled code that you can confidently change.

---

## 🗂️ Domain Model

ShopFast operates on five core concepts.

| Concept | Description |
|---|---|
| **Product** | A grocery item ALDI sells. Has an id, name, unit price, and category (e.g. Dairy, Bakery, Produce, Beverages, Frozen). |
| **BasketItem** | A product placed in a basket, with a quantity chosen by the customer. |
| **Basket** | The customer's current selection — a collection of basket items with a calculated total price. |
| **Promotion** | A discount rule applied at checkout. Three types exist: percentage off, buy-one-get-one-free, and free delivery. |
| **Order** | A completed checkout. Captures the basket, the applied promotions, the final total, and a timestamp. |

---

## ⚙️ Application Features

ShopFast supports the following operations. Each one maps to one or more labs.

- **Browse the product catalogue** — list all available ALDI products
- **Manage a basket** — add items, remove items, view the current total
- **Apply promotions** — attach an ALDI weekly special or loyalty promotion to a basket
- **Check out** — validate the basket, apply pricing rules, produce an itemised receipt
- **Notify downstream systems** — award loyalty points, update stock, send an email receipt
- **Persist the basket** — store basket state between sessions using a CSV file

> 💡 *All labs share the same codebase. Never delete code from a previous lab unless the instructions explicitly ask you to replace it — every piece you build will be needed by a later lab.*
