# Invoice Server: Step-by-Step Setup

This guide walks you through setting up the invoice MCP server, one small step at a time. It is written for people who are comfortable with spreadsheets but have never run a server before. If anything is unclear, that is on the guide, not on you.

Written by Dylan Asdale for Asdale Dynamics, LLC. Published under the MIT License.

## What this server does

The invoice server (`servers/invoice_server.py`) lets an MCP-capable AI assistant read and update invoices stored in a local JSON file. It offers four tools:

* **list_invoices** — list all invoices, or only unpaid / paid ones
* **add_invoice** — create a new invoice
* **get_invoice** — look up one invoice by its ID number
* **mark_paid** — mark an invoice as paid

Your invoices live in `data/invoices.json`, a plain text file you can open in any text editor.

## Step 0: Start in the project folder

Open your terminal (Command Prompt, PowerShell, or Terminal) and make sure you are in this project folder:

```bash
cd /path/to/mcp-servers-for-small-business-guide
```

You should see folders named `servers/`, `docs/`, `samples/`, and `tests/`.

## Step 1: Check that Python is available

Run:

```bash
python3 --version
```

You should see something like `Python 3.13.5`. If your computer says `command not found`, try `python --version` instead. If neither works, install Python 3 from python.org before continuing.

No additional packages are needed. These servers use only Python's standard library.

## Step 2: Prepare your data file

The server reads from a JSON file you choose. The easiest way to start is to copy the example data:

```bash
mkdir -p data
cp samples/invoices.json data/invoices.json
```

Open `data/invoices.json` in a text editor. You will see three example invoices for fictional businesses. Replace them with your own when you are ready, or keep them while you practice.

### What the data looks like

```json
[
  {
    "id": "1",
    "customer": "Maya's Home Cleaning",
    "date": "2026-10-01",
    "amount": 120.0,
    "status": "unpaid",
    "items": [
      {"description": "Weekly cleaning - 4 Bedroom house", "quantity": 1, "price": 120.0}
    ]
  }
]
```

Each invoice has an `id`, a `customer`, a `date`, an `amount`, a `status` (`unpaid` or `paid`), and a list of `items`.

## Step 3: Start the server

Run:

```bash
python3 servers/invoice_server.py data/invoices.json
```

The server will start and wait for requests. It will not print anything to the screen — that is normal. MCP servers communicate through standard input and output, which an AI assistant reads and writes behind the scenes.

To stop the server, press `Ctrl+C`.

## Step 4: Talk to the server (manual test)

You do not need an AI assistant to verify the server works. You can send it messages directly from the terminal. In one terminal window, start the server:

```bash
python3 servers/invoice_server.py data/invoices.json
```

In another window (or using your terminal's ability to pipe text), send an initialize message:

```bash
printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"initialize"}' \
  '{"jsonrpc":"2.0","id":2,"method":"tools/list"}' | python3 servers/invoice_server.py data/invoices.json
```

You should receive JSON replies. The second reply lists the four tools: `list_invoices`, `add_invoice`, `get_invoice`, and `mark_paid`.

### Try listing unpaid invoices

```bash
printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"initialize"}' \
  '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"list_invoices","arguments":{"status":"unpaid"}}}' | python3 servers/invoice_server.py data/invoices.json
```

The result shows your unpaid invoices with customer names and amounts — exactly what an AI assistant would use to draft reminder emails.

## Step 5: Connect an AI assistant

Connecting depends on which MCP-capable assistant you use (for example, an MCP-enabled desktop app or IDE). You will point it at a "stdio command" like this:

```bash
python3 /full/path/to/mcp-servers-for-small-business-guide/servers/invoice_server.py /full/path/to/mcp-servers-for-small-business-guide/data/invoices.json
```

Use absolute paths so the assistant can find the server and your data file no matter where it is launched from.

Once connected, you can ask in plain English:

> "List my unpaid invoices and draft a reminder email for each customer."

## Keeping your data safe

Because the server can write to your invoices file:

* Keep a copy of `data/invoices.json` somewhere safe (a USB drive, a cloud backup folder, or a git commit).
* Review the assistant's drafts before sending anything to a customer.
* The server never sends your data over the internet. It only touches the file you point it at.

## Troubleshooting

**`python3: command not found`**
Try `python --version`. If Python is not installed, download it from python.org.

**`No such file or directory: data/invoices.json`**
Run `mkdir -p data && cp samples/invoices.json data/invoices.json` first.

**The server starts but my assistant cannot connect**
Make sure you used absolute paths in the assistant's server configuration, and that the server process is running while you chat.

## Next steps

When you are comfortable with invoices, try the [Inventory Server](04-inventory-server.md) or the [Customer Notes Server](05-customer-notes-server.md). Print the [Setup Checklist](06-setup-checklist.md) to track your progress across all three.

Credit: Asdale Dynamics, LLC — beginner-friendly AI education and tools.
