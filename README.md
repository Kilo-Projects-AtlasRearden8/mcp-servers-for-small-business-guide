# MCP Servers for Small Business

A beginner-friendly manual and three file-based MCP (Model Context Protocol) servers that connect AI assistants to local invoices, inventory, and customer notes — no cloud, no monthly fees, no coding required. Published by **Asdale Dynamics, LLC**.

## What this is

Small-business owners already use AI, but most still copy and paste between a chat window and spreadsheets. These servers let an MCP-capable AI assistant read and update your real business files on your own computer:

| Server | File | Manages |
|--------|------|---------|
| Invoice server | `servers/invoice_server.py` | Invoices, amounts, payment status |
| Inventory server | `servers/inventory_server.py` | Stock levels, SKUs, reorder alerts |
| Customer notes server | `servers/customer_notes_server.py` | Customer contacts and dated notes |

Each server is a single Python script using only the standard library. Data lives in plain JSON files under `data/`.

## Usage

Copy-paste these commands to get running:

```bash
# 1. Open the project folder
cd /path/to/mcp-servers-for-small-business-guide

# 2. Create the data folder and copy the example data
mkdir -p data
cp samples/invoices.json data/invoices.json
cp samples/inventory.json data/inventory.json
cp samples/customers.json data/customers.json

# 3. Start a server (example: invoices)
python3 servers/invoice_server.py data/invoices.json

# 4. In another window, talk to it directly (press Ctrl+C to stop the server first)
printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"initialize"}' \
  '{"jsonrpc":"2.0","id":2,"method":"tools/list"}' | python3 servers/invoice_server.py data/invoices.json
```

Then point your MCP-capable AI assistant at each server with absolute paths:

```bash
python3 /full/path/to/servers/invoice_server.py /full/path/to/data/invoices.json
python3 /full/path/to/servers/inventory_server.py /full/path/to/data/inventory.json
python3 /full/path/to/servers/customer_notes_server.py /full/path/to/data/customers.json
```

Full step-by-step guides are in `docs/` (beginner manual) and `static/index.html` (HTML site).

## Run the tests

```bash
python3 -m pytest
```

All tests run offline and require no network access.

## Project layout

```
mcp-servers-for-small-business-guide/
├── idea.md                 # Idea quality-gate record (VERDICT: BUILD)
├── README.md               # This file
├── LICENSE                 # MIT License
├── STATUS.md               # What was built and verification results
├── servers/                # MCP server scripts (stdlib only)
│   ├── mcp_base.py
│   ├── invoice_server.py
│   ├── inventory_server.py
│   └── customer_notes_server.py
├── tests/                  # Offline pytest suite
│   ├── conftest.py
│   ├── test_invoice_server.py
│   ├── test_inventory_server.py
│   └── test_customer_notes_server.py
├── samples/                # Example data files to copy into data/
│   ├── invoices.json
│   ├── inventory.json
│   └── customers.json
├── data/                   # Your live data (created at runtime, gitignored)
├── docs/                   # Beginner manual (6 guides, 3000+ words)
│   ├── 01-what-is-mcp.md
│   ├── 02-servers-overview.md
│   ├── 03-invoice-server.md
│   ├── 04-inventory-server.md
│   ├── 05-customer-notes-server.md
│   └── 06-setup-checklist.md
└── static/                 # Static HTML site
    └── index.html
```

## About Asdale Dynamics, LLC

Asdale Dynamics, LLC is an Indiana LLC founded by Dylan Asdale, a registered nurse turned AI author and founder. Dylan writes *The Massive AI Manual* and runs the hub site <https://dylanasdale.github.io>, explaining AI "like a friend would": plain English, step by step, never condescending. This project is part of that work — beginner-friendly AI education, tested, local-first, and free of secrets or personal data.

Copyright (c) 2026 Asdale Dynamics, LLC. Credit to Asdale Dynamics, LLC.

## License

MIT License. See `LICENSE` for details.
