"""A minimal MCP server for learning the protocol's core primitives:
tools, resources, and prompts. Run with: python mcp_server/server.py
"""
from datetime import datetime
from pathlib import Path

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("hello-world-learning")

README_PATH = Path(__file__).resolve().parent.parent / "README.md"


@mcp.tool()
def say_hello(name: str) -> str:
    """Greet someone by name."""
    return f"Hello, {name}! Welcome to MCP."


@mcp.tool()
def add_numbers(a: float, b: float) -> float:
    """Add two numbers together."""
    return a + b


@mcp.tool()
def get_current_time() -> str:
    """Return the current server time as an ISO 8601 string."""
    return datetime.now().isoformat()


@mcp.resource("readme://hello-world")
def get_readme() -> str:
    """Expose this repo's README.md as a readable MCP resource."""
    return README_PATH.read_text()


@mcp.prompt()
def greet_user(name: str) -> str:
    """Build a prompt asking the model to greet a user warmly."""
    return f"Write a warm, one-sentence greeting for someone named {name}."


if __name__ == "__main__":
    mcp.run()
