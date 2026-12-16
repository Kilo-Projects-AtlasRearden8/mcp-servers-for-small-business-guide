# STATUS

## What was built

A beginner manual and three file-based MCP (Model Context Protocol) servers for small businesses, published by Asdale Dynamics, LLC. The servers connect AI assistants to local invoices, inventory, and customer notes with no cloud, no monthly fees, and no coding required.

## Contents

- `idea.md` — idea quality-gate record (VERDICT: BUILD)
- `README.md` — project overview, Usage section with copy-paste commands, credit to Asdale Dynamics, LLC
- `LICENSE` — MIT License, Copyright (c) 2026 Asdale Dynamics, LLC
- `STATUS.md` — this file
- `servers/mcp_base.py` — dependency-free MCP stdio server base class
- `servers/invoice_server.py` — list/add/get/mark-paid invoices in `data/invoices.json`
- `servers/inventory_server.py` — list/add/adjust-stock/low-stock in `data/inventory.json`
- `servers/customer_notes_server.py` — list/add customer, add note, get customer, search notes in `data/customers.json`
- `samples/*.json` — example data files to copy into `data/`
- `tests/` — offline pytest suite (10 tests)
- `docs/` — beginner manual, 6 guides, 3,937 words total, with working local links
- `static/index.html` — static HTML site explaining MCP for small businesses
- `.gitignore` — Python cache, pytest cache, runtime data, env files

## How to run it

```bash
cd /path/to/mcp-servers-for-small-business-guide
python3 --version        # Python 3.8+ required
mkdir -p data
cp samples/invoices.json data/invoices.json
python3 servers/invoice_server.py data/invoices.json
```

Then connect an MCP-capable AI assistant:

```bash
python3 /full/path/to/servers/invoice_server.py /full/path/to/data/invoices.json
```

Or test directly from the terminal:

```bash
printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"initialize"}' \
  '{"jsonrpc":"2.0","id":2,"method":"tools/list"}' | python3 servers/invoice_server.py data/invoices.json
```

## Verification results

- `python3 -m pytest` — **10 passed** (invoice: 4, inventory: 3, customer notes: 3), runs fully offline, no network access
- End-to-end smoke tests — invoice server (initialize, tools/list, list_invoices by status) and inventory server (low_stock correctly flags All-Purpose Cleaner at 3 on hand vs. min_stock 10) both return correct JSON-RPC responses against sample data
- All local doc links verified to resolve to existing files in docs/ and static/
- README improved with warmer beginner-friendly tone, problem statement, who-this-is-for, concrete assistant examples, manual terminal test, and data-safety guidance
- No stubs, TODOs, or placeholder content found in code or docs (grep matches for "secrets" are prose only)
- No `.github/workflows` files created
- No secrets, API keys, or personal data in any file (sample data uses example.com emails and 555 phone numbers)

## Known gaps

- `data/*.json` is gitignored (runtime data only); example data lives in `samples/` and must be copied into `data/` before first use
- Connecting to an AI assistant requires an MCP-capable assistant or client; setup is assistant-specific and documented per server in `docs/`
- Servers write to local JSON files; no built-in authentication or multi-user access control (single-user local tool by design)
- HTML site links to `.md` docs as local files (viewable in any editor or rendered on GitHub)
