import asyncio
import sys
from pathlib import Path

from fastmcp import Client
from fastmcp.client.transports import StdioTransport


async def main():
    server = Path(__file__).with_name("server.py").resolve()
    transport = StdioTransport(command=sys.executable, args=[str(server)])
    async with Client(transport) as client:
        if len(sys.argv) == 1:
            tools = await client.list_tools()
            print("Conectado. Ferramentas:", [tool.name for tool in tools])
            return
        result = await client.call_tool("baixar_video", {"url": sys.argv[1]})
        print(result.content[0].text)


if __name__ == "__main__":
    asyncio.run(main())
