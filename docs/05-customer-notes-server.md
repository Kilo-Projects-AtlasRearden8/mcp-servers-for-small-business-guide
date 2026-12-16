# Customer Notes Server: Step-by-Step Setup

This guide walks you through setting up the customer notes MCP server so your AI assistant can remember details about your customers and help you find them later. No coding experience required.

Written by Dylan Asdale for Asdale Dynamics, LLC. Published under the MIT License.

## What this server does

The customer notes server (`servers/customer_notes_server.py`) stores customer contact information and a dated history of notes for each customer. It offers five tools:

* **list_customers** — show all customers
* **add_customer** — add a new customer with name, email, and phone
* **add_note** — add a dated note to a customer's record
* **get_customer** — show one customer with all their notes
* **search_notes** — search every customer's notes for a word or phrase

Your data lives in `data/customers.json`.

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
cp samples/customers.json data/customers.json
```

Open `data/customers.json` in a text editor. Example data:

```json
[
  {
    "id": "1",
    "name": "Maya Patel",
    "email": "maya@example.com",
    "phone": "555-0101",
    "notes": [
      {"date": "2026-09-20", "text": "Prefers early morning appointments, has a golden retriever."}
    ]
  }
]
```

Replace with your own customers when you are ready.

## Step 3: Start the server

```bash
python3 servers/customer_notes_server.py data/customers.json
```

Press `Ctrl+C` to stop.

## Step 4: Manual test

List customers:

```bash
printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"initialize"}' \
  '{"jsonrpc":"2.0","id":2,"method":"tools/list"}' | python3 servers/customer_notes_server.py data/customers.json
```

Add a note to customer 1:

```bash
printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"initialize"}' \
  '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"add_note","arguments":{"id":"1","text":"Asked about a referral discount for next month."}}}' | python3 servers/customer_notes_server.py data/customers.json
```

Search your notes:

```bash
printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"initialize"}' \
  '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"search_notes","arguments":{"query":"referral"}}}' | python3 servers/customer_notes_server.py data/customers.json
```

This returns every customer note containing the word "referral", with the customer name and date attached.

## Step 5: Connect an AI assistant

Point your assistant at:

```bash
python3 /full/path/to/mcp-servers-for-small-business-guide/servers/customer_notes_server.py /full/path/to/mcp-servers-for-small-business-guide/data/customers.json
```

Then ask in plain English:

> "Add a customer named Jordan Lee with email jordan@example.com."
> "Add a note for Jordan: wants a quote for a move-out cleaning next month."
> "Which customers mentioned dogs?"

## Privacy reminder

Customer notes often contain personal details (phone numbers, preferences, conversations). These files stay on your computer, but you should still treat them carefully: back them up, and do not store anything you would not want seen if the file were lost.

## Next steps

Print the [Setup Checklist](06-setup-checklist.md) and work through all three servers, or go back to the [Servers Overview](02-servers-overview.md).

Credit: Asdale Dynamics, LLC — beginner-friendly AI education and tools.
