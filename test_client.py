"""
A minimal MCP CLIENT — this plays the role that Claude Desktop / Claude Code
plays in real life: it connects to our server, asks "what tools do you have?",
and then calls one.
"""

import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():
    # Tell the client how to start our server (just run "python server.py")
    import sys
    server_params = StdioServerParameters(
        command=sys.executable,  # use the same Python interpreter (our venv)
        args=["server.py"],
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            # Handshake with the server
            await session.initialize()

            # 1. Discover available tools (like reading a restaurant menu)
            tools_response = await session.list_tools()
            print("=== Tools discovered on the server ===")
            for tool in tools_response.tools:
                print(f"  - {tool.name}: {tool.description}")

            # 2. Call the dice-rolling tool
            print("\n=== Calling roll_dice(sides=20, count=2) ===")
            result = await session.call_tool("roll_dice", {"sides": 20, "count": 2})
            print(" ", result.content[0].text)

            # 3. Call the add_numbers tool
            print("\n=== Calling add_numbers(a=7, b=35) ===")
            result = await session.call_tool("add_numbers", {"a": 7, "b": 35})
            print(" ", result.content[0].text)

            # 4. Call the fun fact tool
            print("\n=== Calling get_fun_fact(topic='ocean') ===")
            result = await session.call_tool("get_fun_fact", {"topic": "ocean"})
            print(" ", result.content[0].text)


if __name__ == "__main__":
    asyncio.run(main())