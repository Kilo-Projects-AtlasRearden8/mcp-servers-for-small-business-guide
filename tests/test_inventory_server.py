"""Offline tests for the inventory MCP server."""

import json
import os
import tempfile

import pytest

from conftest import start_server, send, stop_server

SERVER = "inventory_server.py"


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
    send(proc, "initialize", message_id=1)
    yield proc, data_path
    stop_server(proc)


def test_initialize(client):
    proc, _ = client
    response = send(proc, "tools/list", message_id=2)
    names = [tool["name"] for tool in response["result"]["tools"]]
    assert names == ["list_inventory", "add_item", "adjust_stock", "low_stock"]


def test_add_and_list_item(client):
    proc, path = client
    send(
        proc,
        "tools/call",
        {
            "name": "add_item",
            "arguments": {
                "name": "Test Item",
                "sku": "TST-1",
                "quantity": 5,
                "min_stock": 2,
                "location": "Shelf A",
            },
        },
        message_id=3,
    )
    response = send(proc, "tools/call", {"name": "list_inventory", "arguments": {}}, message_id=4)
    payload = json.loads(response["result"]["content"][0]["text"])
    assert payload["count"] == 1
    assert payload["items"][0]["sku"] == "TST-1"


def test_adjust_stock_and_low_stock(client):
    proc, path = client
    send(
        proc,
        "tools/call",
        {"name": "add_item", "arguments": {"name": "Widget", "quantity": 1, "min_stock": 5}},
        message_id=5,
    )
    send(
        proc,
        "tools/call",
        {"name": "adjust_stock", "arguments": {"id": "1", "change": 3}},
        message_id=6,
    )
    response = send(proc, "tools/call", {"name": "low_stock", "arguments": {}}, message_id=7)
    payload = json.loads(response["result"]["content"][0]["text"])
    assert payload["count"] == 1
    assert payload["items"][0]["quantity"] == 4
