"""Offline tests for the customer notes MCP server."""

import json
import os
import tempfile

import pytest

from conftest import start_server, send, stop_server

SERVER = "customer_notes_server.py"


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
    assert names == [
        "list_customers",
        "add_customer",
        "add_note",
        "get_customer",
        "search_notes",
    ]


def test_add_customer_add_note_and_get(client):
    proc, path = client
    send(
        proc,
        "tools/call",
        {"name": "add_customer", "arguments": {"name": "Test User", "email": "t@example.com"}},
        message_id=3,
    )
    send(
        proc,
        "tools/call",
        {
            "name": "add_note",
            "arguments": {"id": "1", "text": "Likes early morning appointments"},
        },
        message_id=4,
    )
    response = send(
        proc, "tools/call", {"name": "get_customer", "arguments": {"id": "1"}}, message_id=5
    )
    payload = json.loads(response["result"]["content"][0]["text"])
    assert payload["ok"] is True
    assert len(payload["customer"]["notes"]) == 1
    assert "early morning" in payload["customer"]["notes"][0]["text"]


def test_search_notes(client):
    proc, path = client
    send(
        proc,
        "tools/call",
        {"name": "add_customer", "arguments": {"name": "Jane Doe"}},
        message_id=6,
    )
    send(
        proc,
        "tools/call",
        {
            "name": "add_note",
            "arguments": {"id": "1", "text": "Asked about the garden fence quote"},
        },
        message_id=7,
    )
    response = send(
        proc,
        "tools/call",
        {"name": "search_notes", "arguments": {"query": "garden"}},
        message_id=8,
    )
    payload = json.loads(response["result"]["content"][0]["text"])
    assert payload["count"] == 1
