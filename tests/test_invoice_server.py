"""Offline tests for the invoice MCP server."""

import json
import os
import tempfile

import pytest

from conftest import start_server, send, stop_server

SERVER = "invoice_server.py"


@pytest.fixture
def data_path():
    fd, path = tempfile.mkstemp(suffix=".json")
    os.close(fd)
    with open(path, "w") as handle:
        json.dump([], handle)
    yield path
    os.remove(path)


@pytest.fixture
def client(data_path):
    proc = start_server(SERVER, data_path)
    response = send(proc, "initialize", message_id=1)
    assert response["result"]["serverInfo"]["name"] == "asdale-invoice-server"
    yield proc, data_path
    stop_server(proc)


def test_initialize(client):
    proc, _ = client
    response = send(proc, "tools/list", message_id=2)
    names = [tool["name"] for tool in response["result"]["tools"]]
    assert names == ["list_invoices", "add_invoice", "get_invoice", "mark_paid"]


def test_add_and_list_invoice(client):
    proc, path = client
    send(
        proc,
        "tools/call",
        {
            "name": "add_invoice",
            "arguments": {
                "customer": "Test Customer",
                "date": "2026-10-01",
                "amount": 42.50,
                "items": [{"description": "Test job", "quantity": 1, "price": 42.50}],
            },
        },
        message_id=3,
    )
    response = send(proc, "tools/call", {"name": "list_invoices", "arguments": {}}, message_id=4)
    payload = json.loads(response["result"]["content"][0]["text"])
    assert payload["count"] == 1
    assert payload["invoices"][0]["customer"] == "Test Customer"


def test_get_and_mark_paid(client):
    proc, path = client
    send(
        proc,
        "tools/call",
        {
            "name": "add_invoice",
            "arguments": {
                "customer": "Another Customer",
                "date": "2026-10-02",
                "amount": 10.00,
            },
        },
        message_id=5,
    )
    response = send(
        proc,
        "tools/call",
        {"name": "get_invoice", "arguments": {"id": "1"}},
        message_id=6,
    )
    payload = json.loads(response["result"]["content"][0]["text"])
    assert payload["ok"] is True
    assert payload["invoice"]["status"] == "unpaid"

    send(
        proc,
        "tools/call",
        {"name": "mark_paid", "arguments": {"id": "1"}},
        message_id=7,
    )
    response = send(proc, "tools/call", {"name": "list_invoices", "arguments": {"status": "paid"}}, message_id=8)
    payload = json.loads(response["result"]["content"][0]["text"])
    assert payload["count"] == 1


def test_unknown_tool_returns_error(client):
    proc, _ = client
    response = send(
        proc,
        "tools/call",
        {"name": "no_such_tool", "arguments": {}},
        message_id=9,
    )
    assert "error" in response
