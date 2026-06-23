# hello-world
The first repository

## MCP learning server

`mcp_server/server.py` is a minimal MCP server for learning the protocol. It
demonstrates the three core primitives:

- **Tools**: `say_hello`, `add_numbers`, `get_current_time`
- **Resource**: `readme://hello-world` (exposes this README)
- **Prompt**: `greet_user`

Run it:

```bash
pip install -r mcp_server/requirements.txt
python mcp_server/server.py
```

Or explore it interactively with the MCP Inspector:

```bash
mcp dev mcp_server/server.py
```
