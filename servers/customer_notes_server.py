"""File-based MCP server for small-business customer notes.

Reads and writes a local JSON data file (default: data/customers.json).
Exposes tools: list_customers, add_customer, add_note, get_customer, search_notes.
Run:  python3 servers/customer_notes_server.py [data-file.json]
"""

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from mcp_base import MCPServer

DATA_DEFAULT = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "data", "customers.json"
)


def load_data(path):
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as handle:
        data = json.load(handle)
    return data if isinstance(data, list) else []


def save_data(path, customers):
    directory = os.path.dirname(os.path.abspath(path))
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(customers, handle, indent=2)


def next_id(customers):
    if not customers:
        return "1"
    return str(max(int(customer.get("id", 0)) for customer in customers) + 1)


def find_customer(customers, customer_id):
    for customer in customers:
        if str(customer.get("id")) == str(customer_id):
            return customer
    return None


def _now():
    from datetime import datetime

    return datetime.now().strftime("%Y-%m-%d")


def cmd_list_customers(arguments, path):
    customers = load_data(path)
    customers = sorted(customers, key=lambda c: int(c.get("id", 0)))
    return json.dumps({"count": len(customers), "customers": customers}, indent=2)


def cmd_add_customer(arguments, path):
    customers = load_data(path)
    customer = {
        "id": next_id(customers),
        "name": arguments.get("name", ""),
        "email": arguments.get("email", ""),
        "phone": arguments.get("phone", ""),
        "notes": [],
    }
    customers.append(customer)
    save_data(path, customers)
    return json.dumps({"ok": True, "customer": customer}, indent=2)


def cmd_add_note(arguments, path):
    customers = load_data(path)
    customer = find_customer(customers, arguments.get("id"))
    if customer is None:
        return json.dumps({"ok": False, "error": f"Customer {arguments.get('id')} not found"})
    note = {
        "date": arguments.get("date") or _now(),
        "text": arguments.get("text", ""),
    }
    customer.setdefault("notes", []).append(note)
    save_data(path, customers)
    return json.dumps({"ok": True, "customer": customer}, indent=2)


def cmd_get_customer(arguments, path):
    customers = load_data(path)
    customer = find_customer(customers, arguments.get("id"))
    if customer is None:
        return json.dumps({"ok": False, "error": f"Customer {arguments.get('id')} not found"})
    return json.dumps({"ok": True, "customer": customer}, indent=2)


def cmd_search_notes(arguments, path):
    customers = load_data(path)
    query = (arguments.get("query") or "").lower()
    matches = []
    for customer in customers:
        for note in customer.get("notes", []):
            if query in note.get("text", "").lower():
                matches.append(
                    {
                        "customer_id": customer.get("id"),
                        "customer_name": customer.get("name"),
                        "date": note.get("date"),
                        "text": note.get("text"),
                    }
                )
    matches = sorted(matches, key=lambda m: m["date"])
    return json.dumps({"count": len(matches), "matches": matches}, indent=2)


def main():
    data_path = sys.argv[1] if len(sys.argv) > 1 else DATA_DEFAULT
    server = MCPServer(
        name="asdale-customer-notes-server",
        version="1.0.0",
        instructions="Keep customer notes for a small business in a local JSON file.",
    )
    server.register_tool(
        "list_customers",
        "List all customers.",
        {"type": "object", "properties": {}, "additionalProperties": False},
        lambda args: cmd_list_customers(args, data_path),
    )
    server.register_tool(
        "add_customer",
        "Add a new customer.",
        {
            "type": "object",
            "properties": {
                "name": {"type": "string"},
                "email": {"type": "string"},
                "phone": {"type": "string"},
            },
            "required": ["name"],
            "additionalProperties": False,
        },
        lambda args: cmd_add_customer(args, data_path),
    )
    server.register_tool(
        "add_note",
        "Add a dated note to a customer.",
        {
            "type": "object",
            "properties": {
                "id": {"type": "string"},
                "text": {"type": "string"},
                "date": {"type": "string"},
            },
            "required": ["id", "text"],
            "additionalProperties": False,
        },
        lambda args: cmd_add_note(args, data_path),
    )
    server.register_tool(
        "get_customer",
        "Get one customer with their notes by id.",
        {
            "type": "object",
            "properties": {"id": {"type": "string"}},
            "required": ["id"],
            "additionalProperties": False,
        },
        lambda args: cmd_get_customer(args, data_path),
    )
    server.register_tool(
        "search_notes",
        "Search customer notes for a word or phrase.",
        {
            "type": "object",
            "properties": {"query": {"type": "string"}},
            "required": ["query"],
            "additionalProperties": False,
        },
        lambda args: cmd_search_notes(args, data_path),
    )
    server.run()


if __name__ == "__main__":
    main()
