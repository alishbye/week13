import asyncio
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():

    server_path = Path(__file__).parent / "mcp_server.py"

    server_params = StdioServerParameters(
        command=sys.executable,
        args=[str(server_path)]
    )

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            tools = await session.list_tools()

            print("\nAvailable MCP Tools:")

            for tool in tools.tools:
                print(tool.name, tool.description)

            result = await session.call_tool(
                "check_prerequisites",
                {
                    "student_id": "S101",
                    "course_id": "CS401"
                }
            )

            print("\nMCP Tool Result:")

            for item in result.content:

                if hasattr(item, "text"):
                    print(item.text)
                else:
                    print(item)


if __name__ == "__main__":
    asyncio.run(main())