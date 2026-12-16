"""File-based MCP server for small-business invoices.

Reads and writes a local JSON data file (default: data/invoices.json).
Exposes tools: list_invoices, add_invoice, get_invoice, mark_paid.
Run:  python3 servers/invoice_server.py [data-file.json]
"""

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from mcp_base import MCPServer

DATA_DEFAULT = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "data", "invoices.json"
)


def load_data(path):
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as handle:
        data = json.load(handle)
    return data if isinstance(data, list) else []


def save_data(path, invoices):
    directory = os.path.dirname(os.path.abspath(path))
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(invoices, handle, indent=2)


def next_id(invoices):
    if not invoices:
        return "1"
    return str(max(int(invoice.get("id", 0)) for invoice in invoices) + 1)


def find_invoice(invoices, invoice_id):
    for invoice in invoices:
        if str(invoice.get("id")) == str(invoice_id):
            return invoice
    return None


def cmd_list_invoices(arguments, path):
    invoices = load_data(path)
    status = arguments.get("status")
    if status:
        invoices = [i for i in invoices if i.get("status") == status]
    invoices = sorted(invoices, key=lambda i: int(i.get("id", 0)))
    return json.dumps(
        {"count": len(invoices), "invoices": invoices},
        indent=2,
    )


def cmd_add_invoice(arguments, path):
    invoices = load_data(path)
    invoice = {
        "id": next_id(invoices),
        "customer": arguments.get("customer", ""),
        "date": arguments.get("date", ""),
        "amount": float(arguments.get("amount", 0)),
        "status": arguments.get("status", "unpaid"),
        "items": arguments.get("items", []),
    }
    invoices.append(invoice)
    save_data(path, invoices)
    return json.dumps({"ok": True, "invoice": invoice}, indent=2)


def cmd_get_invoice(arguments, path):
    invoices = load_data(path)
    invoice = find_invoice(invoices, arguments.get("id"))
    if invoice is None:
        return json.dumps({"ok": False, "error": f"Invoice {arguments.get('id')} not found"})
    return json.dumps({"ok": True, "invoice": invoice}, indent=2)


def cmd_mark_paid(arguments, path):
    invoices = load_data(path)
    invoice = find_invoice(invoices, arguments.get("id"))
    if invoice is None:
        return json.dumps({"ok": False, "error": f"Invoice {arguments.get('id')} not found"})
    invoice["status"] = "paid"
    save_data(path, invoices)
    return json.dumps({"ok": True, "invoice": invoice}, indent=2)


def main():
    data_path = sys.argv[1] if len(sys.argv) > 1 else DATA_DEFAULT
    server = MCPServer(
        name="asdale-invoice-server",
        version="1.0.0",
        instructions="Manage small-business invoices stored in a local JSON file.",
    )
    server.register_tool(
        "list_invoices",
        "List invoices, optionally filtered by status (unpaid/paid).",
        {
            "type": "object",
            "properties": {
                "status": {"type": "string", "description": "Filter by status: unpaid or paid"}
            },
            "additionalProperties": False,
        },
        lambda args: cmd_list_invoices(args, data_path),
    )
    server.register_tool(
        "add_invoice",
        "Create a new invoice (customer, date, amount, items).",
        {
            "type": "object",
            "properties": {
                "customer": {"type": "string"},
                "date": {"type": "string"},
                "amount": {"type": "number"},
                "status": {"type": "string"},
                "items": {"type": "array"},
            },
            "required": ["customer", "date", "amount"],
            "additionalProperties": False,
        },
        lambda args: cmd_add_invoice(args, data_path),
    )
    server.register_tool(
        "get_invoice",
        "Get one invoice by id.",
        {
            "type": "object",
            "properties": {"id": {"type": "string"}},
            "required": ["id"],
            "additionalProperties": False,
        },
        lambda args: cmd_get_invoice(args, data_path),
    )
    server.register_tool(
        "mark_paid",
        "Mark an invoice as paid by id.",
        {
            "type": "object",
            "properties": {"id": {"type": "string"}},
            "required": ["id"],
            "additionalProperties": False,
        },
        lambda args: cmd_mark_paid(args, data_path),
    )
    server.run()


if __name__ == "__main__":
    main()
