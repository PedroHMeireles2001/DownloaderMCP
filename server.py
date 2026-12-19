import re
from pathlib import Path
from typing import Annotated, TypedDict
from urllib.parse import parse_qs, urlsplit

import imageio_ffmpeg
from fastmcp import FastMCP
from fastmcp.exceptions import ToolError
from pydantic import Field
from yt_dlp import YoutubeDL
from yt_dlp.utils import DownloadError

mcp = FastMCP("Youtube seacher and downloader")
DOWNLOADS = Path(__file__).resolve().parent / "downloads"


def video_url(url: str) -> str:
    """Reconstrói a URL usando apenas o ID, descartando playlists e rastreamento."""
    parsed = urlsplit(url.strip())
    path = parsed.path.strip("/").split("/")
    video_id = ""
    if parsed.hostname in {"youtu.be", "www.youtu.be"} and len(path) == 1:
        video_id = path[0]
    elif parsed.hostname in {"youtube.com", "www.youtube.com", "m.youtube.com", "music.youtube.com"}:
        if path == ["watch"]:
            video_id = parse_qs(parsed.query).get("v", [""])[0]
        elif len(path) == 2 and path[0] in {"shorts", "embed", "live"}:
            video_id = path[1]
    if parsed.scheme not in {"https", "http"} or not re.fullmatch(r"[\w-]{11}", video_id, re.ASCII):
        raise ToolError("Informe a URL de um vídeo do YouTube.")
    return f"https://www.youtube.com/watch?v={video_id}"


class Video(TypedDict):
    titulo: str
    canal: str | None
    duracao_segundos: float | None
    url: str


@mcp.tool
def pesquisar_videos(consulta: str, limite: Annotated[int, Field(ge=1, le=20)] = 5) -> list[Video]:
    """Pesquisa vídeos no YouTube sem baixar arquivos. Retorna até 20 resultados."""
    consulta = consulta.strip()
    if not consulta:
        raise ToolError("Informe um termo de pesquisa.")
    options = {
        "extract_flat": True,
        "quiet": True,
        "logtostderr": True,
        "socket_timeout": 15,
        "extractor_retries": 1,
    }
    try:
        with YoutubeDL(options) as ydl:
            info = ydl.extract_info(f"ytsearch{limite}:{consulta}", download=False)
    except DownloadError as exc:
        raise ToolError(f"Erro ao pesquisar no YouTube: {exc}") from exc

    videos = []
    for entry in info["entries"]:
        if not entry or not re.fullmatch(r"[A-Za-z0-9_-]{11}", entry.get("id") or ""):
            continue
        videos.append({
            "titulo": entry.get("title") or entry["id"],
            "canal": entry.get("channel") or entry.get("uploader"),
            "duracao_segundos": entry.get("duration"),
            "url": f"https://www.youtube.com/watch?v={entry['id']}",
        })
    return videos


@mcp.tool
def baixar_video(url: str) -> str:
    """Baixa um vídeo do YouTube pela URL e retorna o caminho local do arquivo."""
    target = video_url(url)
    DOWNLOADS.mkdir(exist_ok=True)
    options = {
        "outtmpl": str(DOWNLOADS / "%(id)s.%(ext)s"),
        "noplaylist": True,
        "quiet": True,
        "noprogress": True,
        "logtostderr": True,
        "js_runtimes": {"node": {}},
        "ffmpeg_location": imageio_ffmpeg.get_ffmpeg_exe(),
        "match_filter": reject_live,
    }
    try:
        with YoutubeDL(options) as ydl:
            info = ydl.extract_info(target, download=True)
            if not info:
                raise ToolError("Vídeo indisponível.")
            path = Path(info.get("filepath") or ydl.prepare_filename(info))
    except DownloadError as exc:
        raise ToolError(str(exc)) from exc
    if not path.is_file() or not path.stat().st_size:
        raise ToolError("O download não gerou um arquivo de vídeo.")
    return str(path)


def reject_live(info, *, incomplete=False):
    if info.get("is_live") or info.get("live_status") == "is_upcoming":
        raise ToolError("Escolha um vídeo já gravado.")


if __name__ == "__main__":
    mcp.run(transport="stdio", show_banner=False)
