# Downloader MCP

O servidor FastMCP usa stdio. A ferramenta `baixar_video(url)` baixa um vídeo
com yt-dlp e devolve o caminho absoluto em `downloads/<id>.<extensão>`.
Aceita links do YouTube e youtu.be. Ignora playlists associadas ao vídeo
e recusa transmissões em andamento ou agendadas.

Este projeto foi criado com inteligência artificial usando um único prompt.

## Uso no PowerShell

O cliente inicia o servidor automaticamente. Sem argumentos, lista as ferramentas.
Para baixar, substitua a URL da segunda linha pelo link do vídeo.

```powershell
.\.venv\Scripts\python.exe client.py
.\.venv\Scripts\python.exe client.py "https://www.youtube.com/watch?v=ID_DO_VIDEO"
```

## Instalação em outra máquina

Use Python 3.12 e Node.js 24 no PATH. A dependência imageio-ffmpeg fornece
o FFmpeg para juntar áudio e vídeo. Na pasta do projeto, execute

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
codex mcp add youtube-downloader -- "$PWD\.venv\Scripts\python.exe" "$PWD\server.py"
```
