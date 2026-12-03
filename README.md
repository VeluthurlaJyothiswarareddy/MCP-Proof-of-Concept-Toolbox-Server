# MCP Proof of Concept — Toolbox Server

A minimal Model Context Protocol (MCP) server + client to see the whole
handshake in action.

## What's in here

- `server.py` — the MCP **server**. Exposes 3 tools: `roll_dice`,
  `add_numbers`, `get_fun_fact`.
- `test_client.py` — a bare-bones MCP **client**. Connects to the server,
  lists its tools, and calls each one. This is a stand-in for what
  Claude Desktop does automatically when you connect a server.
- `requirements.txt` — pinned to `mcp<2` (the SDK had a breaking v2
  rename of `FastMCP` → `MCPServer`; this POC uses the widely-documented
  v1 `FastMCP` API).

## Run it yourself

```bash
python -m venv venv
./venv/bin/pip install -r requirements.txt
./venv/bin/python test_client.py
```

You should see the client discover all 3 tools and call each one.

## Connect it to real Claude Desktop (optional next step)

1. Open Claude Desktop's config file:
   - macOS: `~/Library/Application Support/Claude/claude_desktop_config.json`
   - Windows: `%APPDATA%\Claude\claude_desktop_config.json`
2. Add this server to it:

```json
{
  "mcpServers": {
    "poc-toolbox": {
      "command": "/absolute/path/to/venv/bin/python",
      "args": ["/absolute/path/to/server.py"]
    }
  }
}
```

3. Restart Claude Desktop. You'll see a 🔨 tools icon — click it and
   `roll_dice`, `add_numbers`, and `get_fun_fact` will be listed.
4. Just ask in chat: *"Roll two 20-sided dice for me"* — Claude will
   call your tool automatically and use the real result in its answer.

## Where to go next

- Add a tool that reads a **resource**, like a local file or a fake
  "database" (a Python dict is fine for practice).
- Try wiring up a **real API** (weather, a to-do list, etc.) instead of
  the mocked `get_fun_fact` data.
- Look at `mcp.server.fastmcp` docs for adding **prompts**, not just tools.


How to run the app:::::
cd mcp_demo
MCP_TRANSPORT=http ./venv/bin/python server.py
