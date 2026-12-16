"""Shared helpers for running and talking to the stdio MCP test servers."""

import json
import os
import subprocess
import sys

SERVERS_DIR = os.path.join(os.path.dirname(__file__), "..", "servers")


def start_server(script_name, data_path):
    proc = subprocess.Popen(
        [sys.executable, os.path.join(SERVERS_DIR, script_name), data_path],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        text=True,
    )
    return proc


def send(proc, method, params=None, message_id=1):
    message = {"jsonrpc": "2.0", "id": message_id, "method": method}
    if params is not None:
        message["params"] = params
    proc.stdin.write(json.dumps(message) + "\n")
    proc.stdin.flush()
    line = proc.stdout.readline()
    assert line, f"Server closed stdout for {method}"
    return json.loads(line)


def stop_server(proc):
    proc.stdin.close()
    proc.terminate()
    proc.wait(timeout=5)
