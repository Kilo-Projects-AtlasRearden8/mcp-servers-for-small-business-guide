"""Minimal Model Context Protocol server over standard input/output.

Dependency-free MCP base class (Python standard library only) used by
the Asdale Dynamics small-business MCP server examples. Servers speak
JSON-RPC 2.0 on stdin/stdout and persist their data in local JSON files.
"""

import json
import sys

PROTOCOL_VERSION = "2025-06-12"


class MCPServer:
    """A tiny MCP server exposing tools over stdio."""

    def __init__(self, name, version, instructions):
        self.name = name
        self.version = version
        self.instructions = instructions
        self._tools = {}
        self._handlers = {}

    def register_tool(self, name, description, input_schema, handler):
        self._tools[name] = {
            "name": name,
            "description": description,
            "inputSchema": input_schema,
        }
        self._handlers[name] = handler

    def _initialize_result(self):
        return {
            "protocolVersion": PROTOCOL_VERSION,
            "capabilities": {"tools": {}},
            "serverInfo": {"name": self.name, "version": self.version},
        }

    def _handle(self, method, params):
        if method == "initialize":
            return self._initialize_result()
        if method == "tools/list":
            return {"tools": list(self._tools.values())}
        if method == "tools/call":
            tool_name = params.get("name")
            arguments = params.get("arguments") or {}
            handler = self._handlers.get(tool_name)
            if handler is None:
                raise ValueError(f"Unknown tool: {tool_name}")
            text = handler(arguments)
            return {"content": [{"type": "text", "text": text}]}
        raise ValueError(f"Unknown method: {method}")

    def _send(self, message_id, result):
        sys.stdout.write(
            json.dumps({"jsonrpc": "2.0", "id": message_id, "result": result})
            + "\n"
        )
        sys.stdout.flush()

    def _error(self, message_id, code, message):
        sys.stdout.write(
            json.dumps(
                {"jsonrpc": "2.0", "id": message_id, "error": {"code": code, "message": message}}
            )
            + "\n"
        )
        sys.stdout.flush()

    def run(self):
        for line in sys.stdin:
            line = line.strip()
            if not line:
                continue
            try:
                message = json.loads(line)
            except json.JSONDecodeError:
                continue
            message_id = message.get("id")
            method = message.get("method")
            params = message.get("params") or {}
            if message_id is None:
                # Client notification (e.g. notifications/initialized): no reply.
                continue
            try:
                result = self._handle(method, params)
                self._send(message_id, result)
            except Exception as exc:  # noqa: BLE001 - surface MCP errors to client
                self._error(message_id, -32603, str(exc))
