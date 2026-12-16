# Inventory Server: Step-by-Step Setup

This guide walks you through setting up the inventory MCP server so your AI assistant can see your stock levels and warn you when it is time to reorder. No coding experience required.

Written by Dylan Asdale for Asdale Dynamics, LLC. Published under the MIT License.

## What this server does

The inventory server (`servers/inventory_server.py`) tracks stock items in a local JSON file. It offers four tools:

* **list_inventory** — show every item with SKU, quantity, minimum stock level, and location
* **add_item** — add a new stock item
* **adjust_stock** — increase or decrease an item's quantity (use a negative number for sales or usage)
* **low_stock** — list only items at or below their minimum stock level

Your inventory lives in `data/inventory.json`.

## Step 0: Start in the project folder

```bash
cd /path/to/mcp-servers-for-small-business-guide
```

## Step 1: Check Python

```bash
python3 --version
```

Python 3.8 or newer is enough. No extra packages are required.

## Step 2: Prepare your data file

```bash
mkdir -p data
cp samples/inventory.json data/inventory.json
```

Open `data/inventory.json` in a text editor. Here is what the example data looks like:

```json
[
  {
    "id": "1",
    "name": "Microfiber Cloths",
    "sku": "CLOTH-01",
    "quantity": 45,
    "min_stock": 20,
    "location": "Supply closet - shelf A"
  },
  {
    "id": "2",
    "name": "All-Purpose Cleaner",
    "sku": "CLEAN-02",
    "quantity": 3,
    "min_stock": 10,
    "location": "Supply closet - shelf B"
  }
]
```

`quantity` is what you have on hand. `min_stock` is the level at which you want to reorder. In the example, All-Purpose Cleaner is already below its minimum — perfect for trying the `low_stock` tool.

Replace the example items with your own products when you are ready.

## Step 3: Start the server

```bash
python3 servers/inventory_server.py data/inventory.json
```

The server waits for requests and prints nothing to the screen. Press `Ctrl+C` to stop it.

## Step 4: Manual test

List everything in stock:

```bash
printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"initialize"}' \
  '{"jsonrpc":"2.0","id":2,"method":"tools/list"}' | python3 servers/inventory_server.py data/inventory.json
```

Find items that need reordering:

```bash
printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"initialize"}' \
  '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"low_stock","arguments":{}}}' | python3 servers/inventory_server.py data/inventory.json
```

With the sample data, this returns All-Purpose Cleaner (3 on hand, minimum 10).

## Step 5: Try adding and adjusting stock

Add a new item:

```bash
printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"initialize"}' \
  '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"add_item","arguments":{"name":"Spray Bottles","sku":"BOTTLE-09","quantity":50,"min_stock":15,"location":"Supply closet - shelf C"}}}' | python3 servers/inventory_server.py data/inventory.json
```

Use some stock (negative change):

```bash
printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"initialize"}' \
  '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"adjust_stock","arguments":{"id":"1","change":-10}}}' | python3 servers/inventory_server.py data/inventory.json
```

Each successful call writes the updated file to `data/inventory.json`, so your numbers stay current between sessions.

## Step 6: Connect an AI assistant

Point your MCP-capable assistant at:

```bash
python3 /full/path/to/mcp-servers-for-small-business-guide/servers/inventory_server.py /full/path/to/mcp-servers-for-small-business-guide/data/inventory.json
```

Then ask in plain English:

> "What supplies are running low?"
> "I used 10 microfiber cloths this week — update the stock."
> "Write a reorder email for everything below minimum stock."

## Safety and backups

The server can change quantities in your inventory file. Keep a backup copy of `data/inventory.json` before you enter real stock levels, and double-check `adjust_stock` changes (especially negative ones) against your actual shelves.

The server runs only on your computer and never uploads your data.

## Next steps

Continue with the [Customer Notes Server](05-customer-notes-server.md), or print the [Setup Checklist](06-setup-checklist.md).

Credit: Asdale Dynamics, LLC — beginner-friendly AI education and tools.
