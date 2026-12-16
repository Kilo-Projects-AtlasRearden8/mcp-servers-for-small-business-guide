# MCP Servers for Small Business

Connect your AI assistant to your own invoices, inventory, and customer notes — no cloud, no monthly fees, no coding required.

A beginner-friendly manual and three file-based MCP (Model Context Protocol) servers, published by **Asdale Dynamics, LLC**.

## The problem this solves

You already use AI to draft emails, write invoices, and plan orders. But your real business data — invoices, inventory counts, customer notes — lives in files on your own computer. So today you copy rows out of a spreadsheet, paste them into a chat window, copy the answer back, and retype it. It's slow, it creates typos, and your assistant never actually sees your real data.

These MCP servers change that. Each one is a small Python program that runs on your computer and lets an MCP-capable AI assistant read and update your local files directly. You stop copy-pasting by hand and start asking in plain English:

> "List my unpaid invoices and draft a reminder email for each customer."
>
> "What supplies are running low this month?"
>
> "Which customers mentioned dogs?"

## Who this is for

* Small-business owners who are comfortable with spreadsheets but not with code
* Readers of Asdale Dynamics, LLC beginner guides who want a practical, local-first way to use AI
* Anyone who wants their data to stay on their own computer instead of uploading it to the cloud

No programming experience is required. If you can copy-paste commands into a terminal, you can set this up.

## What's included

| Server | File | Manages |
|--------|------|---------|
| Invoice server | `servers/invoice_server.py` | Invoices, amounts, payment status |
| Inventory server | `servers/inventory_server.py` | Stock levels, SKUs, reorder alerts |
| Customer notes server | `servers/customer_notes_server.py` | Customer contacts and dated notes |

Each server is a single Python script using only Python's standard library. No extra packages to install. Your data lives in plain JSON files under `data/`, so you can open them in any text editor, back them up to a USB drive, or move them to another computer.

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
```

The server starts and waits for requests. It prints nothing to the screen — that's normal. To stop it, press `Ctrl+C`.

### Try it without an AI assistant

You don't need an AI assistant to verify the server works. Send it a message directly from the terminal:

```bash
printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"initialize"}' \
  '{"jsonrpc":"2.0","id":2,"method":"tools/list"}' \
  '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"list_invoices","arguments":{"status":"unpaid"}}}' | python3 servers/invoice_server.py data/invoices.json
```

You'll get back JSON listing your unpaid invoices with customer names and amounts — exactly what an assistant would use to draft reminder emails.

### Connect an AI assistant

Point your MCP-capable assistant at each server using absolute paths:

```bash
python3 /full/path/to/servers/invoice_server.py /full/path/to/data/invoices.json
python3 /full/path/to/servers/inventory_server.py /full/path/to/data/inventory.json
python3 /full/path/to/servers/customer_notes_server.py /full/path/to/data/customers.json
```

Once connected, ask in plain English:

* Invoices: "List my unpaid invoices and draft a polite reminder email to each customer."
* Inventory: "What supplies are running low? Write a reorder email for everything below minimum stock."
* Customer notes: "Add a note for customer 1: prefers early morning appointments. Then search my notes for anyone who mentioned dogs."

## Keep your data safe

Because the servers can write to your files:

* Keep a copy of the `data/` folder somewhere safe (a USB drive, a backup folder, or a git commit).
* Review assistant-drafted invoices and emails before sending anything to a customer.
* The servers never send your data over the internet. They only touch the file you point them at.

## Run the tests

```bash
python3 -m pytest
```

All 10 tests run offline and require no network access.

## Full beginner manual

Step-by-step guides are in `docs/`, and there's a printable setup checklist:

* [What is an MCP server?](docs/01-what-is-mcp.md)
* [Servers overview](docs/02-servers-overview.md)
* [Invoice server guide](docs/03-invoice-server.md)
* [Inventory server guide](docs/04-inventory-server.md)
* [Customer notes server guide](docs/05-customer-notes-server.md)
* [Setup checklist (printable)](docs/06-setup-checklist.md)

You can also open `static/index.html` in any web browser for an HTML version of the site.

## About Asdale Dynamics, LLC

Asdale Dynamics, LLC is an Indiana LLC founded by Dylan Asdale, a registered nurse turned AI author and founder. Dylan writes *The Massive AI Manual* and runs the hub site <https://dylanasdale.github.io>, explaining AI "like a friend would": plain English, step by step, never condescending. This project is part of that work — beginner-friendly AI education, tested, local-first, and free of secrets or personal data.

Credit to Asdale Dynamics, LLC.

Copyright (c) 2026 Asdale Dynamics, LLC.

## License

MIT License. See `LICENSE` for details.
