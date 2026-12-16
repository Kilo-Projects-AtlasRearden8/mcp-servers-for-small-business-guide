# MCP Server Setup Checklist

Print this page and check off each step as you go. Written by Dylan Asdale for Asdale Dynamics, LLC.

## Before you begin

- [ ] I have this project folder on my computer
- [ ] I know how to open a terminal (Command Prompt, PowerShell, or Terminal)
- [ ] I have Python 3.8 or newer installed (`python3 --version` works)
- [ ] I have an MCP-capable AI assistant ready to connect (or I am practicing with the manual terminal tests first)

## Step 1: Get the project

- [ ] I am inside the `mcp-servers-for-small-business-guide` folder
- [ ] I can see the folders `servers/`, `docs/`, `samples/`, and `tests/`

## Step 2: Create the data folder

- [ ] I ran `mkdir -p data`
- [ ] I copied the sample files I want to try:

```bash
cp samples/invoices.json data/invoices.json
cp samples/inventory.json data/inventory.json
cp samples/customers.json data/customers.json
```

## Step 3: Invoice server

- [ ] I started it: `python3 servers/invoice_server.py data/invoices.json`
- [ ] I listed the tools (manual test worked)
- [ ] I listed unpaid invoices
- [ ] I added a test invoice, then marked it paid
- [ ] I stopped the server with `Ctrl+C`
- [ ] I connected my AI assistant and asked about unpaid invoices in plain English

## Step 4: Inventory server

- [ ] I started it: `python3 servers/inventory_server.py data/inventory.json`
- [ ] I ran `low_stock` and saw items below minimum
- [ ] I added a new item with `add_item`
- [ ] I changed a quantity with `adjust_stock`
- [ ] I checked `data/inventory.json` and saw the update saved
- [ ] I stopped the server with `Ctrl+C`

## Step 5: Customer notes server

- [ ] I started it: `python3 servers/customer_notes_server.py data/customers.json`
- [ ] I added a customer with `add_customer`
- [ ] I added a dated note with `add_note`
- [ ] I searched notes with `search_notes`
- [ ] I stopped the server with `Ctrl+C`

## Step 6: Connect your AI assistant (when ready)

- [ ] I copied the absolute path to each server script
- [ ] I copied the absolute path to each data file
- [ ] I added each server to my assistant using a stdio command like:

```bash
python3 /full/path/to/servers/invoice_server.py /full/path/to/data/invoices.json
```

- [ ] I asked a plain-English question and the assistant answered using my real data

## Ongoing habits

- [ ] I keep backups of the `data/` folder (USB drive, backup folder, or git)
- [ ] I review assistant-drafted invoices and emails before sending to customers
- [ ] I only store customer details I am comfortable keeping in a local file

## Where to get help

- [Overview of all three servers](02-servers-overview.md)
- [Invoice server guide](03-invoice-server.md)
- [Inventory server guide](04-inventory-server.md)
- [Customer notes server guide](05-customer-notes-server.md)

Credit: Asdale Dynamics, LLC — beginner-friendly AI education and tools. Published under the MIT License.
