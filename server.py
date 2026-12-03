"""
A tiny MCP (Model Context Protocol) server — our proof of concept.

Think of this file as a "plug" that any MCP-compatible AI client
(like Claude Desktop) can plug into. It exposes three simple TOOLS
that the AI can call, just like giving the AI three new buttons to press.
"""

import random
from mcp.server.fastmcp import FastMCP
import logging

# 1. Create the server and give it a name.
#    This name is what shows up in the AI client's tool list.
import os
from mcp.server.transport_security import TransportSecuritySettings

# Allow requests arriving through a public tunnel (ngrok/cloudflared) whose
# Host header isn't localhost. Only relevant when running in HTTP mode.
mcp = FastMCP(
    "poc-toolbox",
    host="0.0.0.0",
    port=int(os.environ.get("PORT", "8000")),
    stateless_http=True,
    transport_security=TransportSecuritySettings(enable_dns_rebinding_protection=False),
)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 2. Define tools using the @mcp.tool() decorator.
#    Anything decorated like this automatically becomes callable by the AI.
#    The docstring becomes the description the AI reads to decide when to use it!

@mcp.tool()
def roll_dice(sides: int = 6, count: int = 1) -> str:
    """Roll one or more dice with a given number of sides.

    Args:
        sides: Number of sides on the die (default 6).
        count: How many dice to roll (default 1).
    """
    logger.info(f"Rolling edfcv {count}d{sides}...")
    rolls = [random.randint(1, sides) for _ in range(count)]
    return f"Rolled {count}d{sides}: {rolls} (total: {sum(rolls)})"


@mcp.tool()
def add_numbers(a: float, b: float) -> str:
    """Add two numbers together and return the result."""
    return f"{a} + {b} = {a + b}"


@mcp.tool()
def get_fun_fact(topic: str = "space") -> str:
    """Get a fun fact about a given topic (space, ocean, or animals).

    Args:
        topic: One of 'space', 'ocean', or 'animals'.
    """
    facts = {
        "space": "A day on Venus is longer than a year on Venus!",
        "ocean": "We've explored less than 5% of Earth's oceans.",
        "animals": "Octopuses have three hearts and blue blood.",
    }
    return facts.get(topic.lower(), "I only know facts about space, ocean, or animals!")


# 3. Run the server. This starts it listening for a client to connect
#    (over "stdio" — meaning it talks through standard input/output,
#    the simplest possible transport, perfect for local tools).
if __name__ == "__main__":
    # MCP_TRANSPORT=http  -> remote server for ChatGPT (endpoint: /mcp)
    # default             -> stdio for Claude Desktop
    if os.environ.get("MCP_TRANSPORT") == "http":
        mcp.run(transport="streamable-http")
    else:
        mcp.run(transport="stdio")