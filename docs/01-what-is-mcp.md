# What Is an MCP Server? (Plain English)

You have probably heard people talk about "connecting AI to your data." That sounds like something only a programmer could do, but the idea behind it is actually simple: give an AI assistant the ability to look at information stored on your own computer, instead of making you copy and paste by hand.

This guide explains what an MCP server is, why it matters for small businesses, and how the three example servers in this project work. No coding experience required.

## The problem: AI lives in a chat window, your business lives in files

Dylan Asdale, founder of Asdale Dynamics, LLC, writes books and guides that explain AI "like a friend would." One thing he hears again and again from small-business owners is this:

> "I use AI to draft invoices, write emails, and figure out what to order, but I still have to open my spreadsheet, copy rows, paste them into the chat, copy the answer back, and retype it into my files."

That copy-paste routine eats time, introduces typos, and means your assistant never actually sees your real invoices, inventory counts, or customer notes. It can only see what you remember to type in.

## MCP: a standard plug for AI and local files

MCP stands for Model Context Protocol. Think of it like a USB port for AI assistants.

Before USB, every device needed its own strange cable and connector. After USB, one plug worked for keyboards, mice, drives, and cameras. MCP does the same thing for AI: one standard way for an AI assistant to ask questions about data and take actions in tools, without every developer inventing their own custom connection.

An **MCP server** is a small program that speaks this standard. It sits on your own computer, holds onto a set of tools (for example, "list unpaid invoices" or "add a customer note"), and answers requests from an AI assistant that supports MCP. The assistant never sees your raw files directly — it asks the server, and the server replies with exactly what was asked for.

## Why this matters for small businesses

Most automation tools today are built for cloud apps: Zapier, Make, and similar services connect online accounts like Gmail, Shopify, or QuickBooks. They are powerful, but they cost monthly fees, and they cannot reach the files sitting on your own computer without complicated setup.

The servers in this guide are different:

* **Local-first.** Your invoices, inventory, and customer notes stay in JSON files on your own computer. Nothing is uploaded to the cloud.
* **No monthly fees.** The servers are free, open-source Python programs you run yourself.
* **No coding required to use them.** You set them up with copy-paste commands, and an MCP-capable AI assistant does the rest.

## What is in this guide

This manual walks through three file-based MCP servers published by Asdale Dynamics, LLC:

1. **Invoice server** (`servers/invoice_server.py`) — list, add, and mark invoices paid in a local JSON file.
2. **Inventory server** (`servers/inventory_server.py`) — track stock levels and get alerted when items run low.
3. **Customer notes server** (`servers/customer_notes_server.py`) — keep customer contact details and dated notes, and search through them.

Each server is a standalone Python script with no external dependencies. It reads and writes one JSON data file, so you can back it up, email it, or move it to another computer just like any other document.

## How an AI assistant uses one of these servers

Here is what the workflow looks like after setup, in plain steps:

1. You start the invoice server on your computer. It opens your `invoices.json` file and waits for requests.
2. Your MCP-capable AI assistant connects to the server and asks, "What tools do you have?"
3. The server replies: "I can list invoices, add invoices, get one invoice by ID, and mark invoices paid."
4. You tell the assistant: "Draft a follow-up email for Maya's unpaid invoices."
5. The assistant asks the server for unpaid invoices, receives the customer names and amounts, and writes the email. You never copy-pasted a single row.

## A quick note about privacy and safety

These servers only do what you explicitly ask them to do through their listed tools. They do not phone home, they do not require an API key, and they do not send your data anywhere. Asdale Dynamics, LLC does not collect or see your business data.

Because the servers can write to your files, treat them like any other tool that edits your business records: keep backups of your data files, and review changes before you send invoices to customers.

## Next steps

Continue to [Servers Overview](02-servers-overview.md) to see the three example servers side by side, or jump straight to the [setup checklist](06-setup-checklist.md) if you want to get running today.

Credit: This guide was written by Dylan Asdale for Asdale Dynamics, LLC, and is published under the MIT License.
