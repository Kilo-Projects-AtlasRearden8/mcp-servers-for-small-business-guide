"""File-based MCP server for small-business inventory.

Reads and writes a local JSON data file (default: data/inventory.json).
Exposes tools: list_inventory, add_item, adjust_stock, low_stock.
Run:  python3 servers/inventory_server.py [data-file.json]
"""

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from mcp_base import MCPServer

DATA_DEFAULT = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "data", "inventory.json"
)


def load_data(path):
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as handle:
        data = json.load(handle)
    return data if isinstance(data, list) else []


def save_data(path, items):
    directory = os.path.dirname(os.path.abspath(path))
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(items, handle, indent=2)


def next_id(items):
    if not items:
        return "1"
    return str(max(int(item.get("id", 0)) for item in items) + 1)


def find_item(items, item_id):
    for item in items:
        if str(item.get("id")) == str(item_id):
            return item
    return None


def cmd_list_inventory(arguments, path):
    items = load_data(path)
    items = sorted(items, key=lambda i: int(i.get("id", 0)))
    return json.dumps({"count": len(items), "items": items}, indent=2)


def cmd_add_item(arguments, path):
    items = load_data(path)
    item = {
        "id": next_id(items),
        "name": arguments.get("name", ""),
        "sku": arguments.get("sku", ""),
        "quantity": int(arguments.get("quantity", 0)),
        "min_stock": int(arguments.get("min_stock", 0)),
        "location": arguments.get("location", ""),
    }
    items.append(item)
    save_data(path, items)
    return json.dumps({"ok": True, "item": item}, indent=2)


def cmd_adjust_stock(arguments, path):
    items = load_data(path)
    item = find_item(items, arguments.get("id"))
    if item is None:
        return json.dumps({"ok": False, "error": f"Item {arguments.get('id')} not found"})
    change = int(arguments.get("change", 0))
    item["quantity"] = max(0, int(item.get("quantity", 0)) + change)
    save_data(path, items)
    return json.dumps({"ok": True, "item": item}, indent=2)


def cmd_low_stock(arguments, path):
    items = load_data(path)
    low = [
        item
        for item in items
        if int(item.get("quantity", 0)) <= int(item.get("min_stock", 0))
    ]
    low = sorted(low, key=lambda i: int(i.get("id", 0)))
    return json.dumps({"count": len(low), "items": low}, indent=2)


def main():
    data_path = sys.argv[1] if len(sys.argv) > 1 else DATA_DEFAULT
    server = MCPServer(
        name="asdale-inventory-server",
        version="1.0.0",
        instructions="Track small-business inventory in a local JSON file.",
    )
    server.register_tool(
        "list_inventory",
        "List all inventory items.",
        {"type": "object", "properties": {}, "additionalProperties": False},
        lambda args: cmd_list_inventory(args, data_path),
    )
    server.register_tool(
        "add_item",
        "Add a new inventory item.",
        {
            "type": "object",
            "properties": {
                "name": {"type": "string"},
                "sku": {"type": "string"},
                "quantity": {"type": "integer"},
                "min_stock": {"type": "integer"},
                "location": {"type": "string"},
            },
            "required": ["name"],
            "additionalProperties": False,
        },
        lambda args: cmd_add_item(args, data_path),
    )
    server.register_tool(
        "adjust_stock",
        "Increase or decrease an item's quantity (change can be negative).",
        {
            "type": "object",
            "properties": {
                "id": {"type": "string"},
                "change": {"type": "integer"},
            },
            "required": ["id", "change"],
            "additionalProperties": False,
        },
        lambda args: cmd_adjust_stock(args, data_path),
    )
    server.register_tool(
        "low_stock",
        "List items at or below their minimum stock level.",
        {"type": "object", "properties": {}, "additionalProperties": False},
        lambda args: cmd_low_stock(args, data_path),
    )
    server.run()


if __name__ == "__main__":
    main()
