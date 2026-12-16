# Servers Overview: Invoices, Inventory, and Customer Notes

This guide introduces the three example MCP servers included in this project, explains what each one does, and shows how they fit together for a small business. All three are published by Asdale Dynamics, LLC under the MIT License.

## The three servers at a glance

| Server | File | What it manages | Data file |
|--------|------|-----------------|-----------|
| Invoice server | `servers/invoice_server.py` | Invoices, customers, amounts, payment status | `data/invoices.json` |
| Inventory server | `servers/inventory_server.py` | Stock levels, SKUs, reorder alerts | `data/inventory.json` |
| Customer notes server | `servers/customer_notes_server.py` | Customer contacts and dated notes | `data/customers.json` |

Each server is a single Python script. It needs no internet connection, no API key, and no installation beyond Python itself. You run it on your own computer, and it reads from and writes to one JSON file in a `data/` folder next to the project.

## Invoice server

The invoice server helps you keep billing records where your AI assistant can see them. It exposes four tools:

* **list_invoices** — shows all invoices, optionally filtered by status (`unpaid` or `paid`).
* **add_invoice** — creates a new invoice with a customer name, date, amount, and line items.
* **get_invoice** — returns one invoice by its ID number.
* **mark_paid** — marks an invoice as paid.

### Example workflow

Imagine you run a cleaning business. At the end of the week you ask your AI assistant:

> "List my unpaid invoices and draft a polite reminder email to each customer."

The assistant calls the invoice server's `list_invoices` tool with status `unpaid`, receives the list (customer names, dates, amounts), and writes the emails. When a customer pays, you say:

> "Mark invoice 3 as paid."

The assistant calls `mark_paid`, and your `data/invoices.json` file is updated. No spreadsheets opened, no rows retyped.

## Inventory server

The inventory server tracks what you have on hand and warns you when to reorder. It exposes four tools:

* **list_inventory** — shows every item with its SKU, quantity, and location.
* **add_item** — adds a new stock item.
* **adjust_stock** — increases or decreases an item's quantity (you can use a negative number when something sells or gets used).
* **low_stock** — lists only items at or below their minimum stock level.

### Example workflow

You order cleaning supplies once a month. Before placing the order you ask:

> "What supplies are running low?"

The assistant calls `low_stock` and replies with a short shopping list: all-purpose cleaner is at 3 units with a minimum of 10, so it goes on the order. After the delivery arrives you say:

> "I just received 12 bottles of all-purpose cleaner."

The assistant calls `adjust_stock` with a change of `+12`, and your inventory file stays accurate.

## Customer notes server

The customer notes server keeps contact information and a dated history of conversations with each customer. It exposes five tools:

* **list_customers** — shows all customers.
* **add_customer** — adds a new customer with name, email, and phone.
* **add_note** — adds a dated note to a customer's record.
* **get_customer** — returns one customer with all their notes.
* **search_notes** — searches every customer's notes for a word or phrase.

### Example workflow

After a visit you tell your assistant:

> "Add a note for customer 1: prefers early morning appointments, has a golden retriever."

Later, before scheduling visits for the week you ask:

> "Which customers mentioned dogs?"

The assistant calls `search_notes` with the query `dog` and finds every customer whose notes mention a dog, so you can plan accordingly.

## How the servers work together

None of these servers talk to each other automatically — each one owns its own JSON file. That is intentional: it keeps each tool small, understandable, and safe. But your AI assistant can use more than one server in a single conversation. For example:

> "Add a new customer from today's invoice, then check whether the supplies on that invoice are in stock."

The assistant could call the invoice server to read the new invoice, the customer notes server to add the customer, and the inventory server to check stock — all in one reply.

## Where the data lives

All data is stored in plain JSON files under `data/`:

* `data/invoices.json`
* `data/inventory.json`
* `data/customers.json`

JSON is just plain text, so you can open these files in any text editor, back them up to a USB drive, or copy them to another computer. The `samples/` folder contains example data files you can copy into `data/` to try things out before entering your own business information.

## Requirements

To run these servers you need:

* Python 3.8 or newer (no extra packages required)
* An AI assistant or MCP client that can connect to a local stdio server

That is it. No Node.js, no cloud account, no credit card.

## Next steps

Read the individual setup guides:

* [Invoice Server](03-invoice-server.md)
* [Inventory Server](04-inventory-server.md)
* [Customer Notes Server](05-customer-notes-server.md)

Or print the [Setup Checklist](06-setup-checklist.md) and work through it step by step.

Credit: Written by Dylan Asdale for Asdale Dynamics, LLC. Published under the MIT License.
