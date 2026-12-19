from unittest import IsolatedAsyncioTestCase
from unittest.mock import patch

from fastmcp import Client
from fastmcp.exceptions import ToolError

from server import mcp, video_url


class SearchTests(IsolatedAsyncioTestCase):
    @patch("server.YoutubeDL")
    async def test_search_without_download(self, downloader):
        extract = downloader.return_value.__enter__.return_value.extract_info
        extract.return_value = {"entries": [
            None, {"id": "invalid"},
            {"id": "abcdefghijk", "title": "Aula", "uploader": "Canal"},
        ]}
        async with Client(mcp) as client:
            response = await client.call_tool("pesquisar_videos", {"consulta": " aula "})
        extract.assert_called_once_with("ytsearch5:aula", download=False)
        self.assertEqual(response.structured_content["result"], [{
            "titulo": "Aula", "canal": "Canal", "duracao_segundos": None,
            "url": video_url("https://youtu.be/abcdefghijk"),
        }])

    @patch("server.YoutubeDL")
    async def test_invalid_search(self, downloader):
        async with Client(mcp) as client:
            for args in ({"consulta": " "}, {"consulta": "a", "limite": 0},
                         {"consulta": "a", "limite": 21}):
                with self.subTest(args=args), self.assertRaises(ToolError):
                    await client.call_tool("pesquisar_videos", args)
        downloader.assert_not_called()
