import argparse
import asyncio
import json
import sys
from pathlib import Path

from fastmcp import Client
from fastmcp.client.transports import StdioTransport


async def main():
    parser = argparse.ArgumentParser()
    action = parser.add_mutually_exclusive_group()
    action.add_argument("url", nargs="?")
    action.add_argument("--pesquisar", metavar="TERMO")
    parser.add_argument("--limite", type=int, default=5, choices=range(1, 21), metavar="1-20")
    args = parser.parse_args()
    server = Path(__file__).with_name("server.py").resolve()
    transport = StdioTransport(command=sys.executable, args=[str(server)])
    async with Client(transport) as client:
        if args.pesquisar is not None:
            result = await client.call_tool(
                "pesquisar_videos", {"consulta": args.pesquisar, "limite": args.limite}
            )
            print(json.dumps(result.structured_content["result"], ensure_ascii=False, indent=2))
        elif args.url:
            result = await client.call_tool("baixar_video", {"url": args.url})
            print(result.content[0].text)
        else:
            tools = await client.list_tools()
            print("Conectado. Ferramentas:", [tool.name for tool in tools])


if __name__ == "__main__":
    asyncio.run(main())
