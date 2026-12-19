# Youtube seacher and downloader

O servidor FastMCP usa stdio. A ferramenta `pesquisar_videos(consulta, limite=5)`
pesquisa no YouTube sem baixar arquivos. Cada resultado inclui título, URL
e, quando disponíveis, canal e duração em segundos. O limite vai de 1 a 20.

A ferramenta `baixar_video(url)` baixa um vídeo
com yt-dlp e devolve o caminho absoluto em `downloads/<id>.<extensão>`.
Aceita links do YouTube e youtu.be. Ignora playlists associadas ao vídeo
e recusa transmissões em andamento ou agendadas.

Este projeto foi criado com inteligência artificial usando um único prompt.

## Uso no PowerShell

O cliente inicia o servidor automaticamente. Sem argumentos, lista as ferramentas.
Para baixar um dos resultados, use a URL retornada pela pesquisa na última linha.

```powershell
.\.venv\Scripts\python.exe client.py
.\.venv\Scripts\python.exe client.py --pesquisar "Python Brasil" --limite 3
.\.venv\Scripts\python.exe client.py "https://www.youtube.com/watch?v=ID_DO_VIDEO"
```

## Instalação em outra máquina

Use Python 3.12 e Node.js 24 no PATH. A dependência imageio-ffmpeg fornece
o FFmpeg para juntar áudio e vídeo. Na pasta do projeto, execute

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
codex mcp add Youtube-seacher-and-downloader -- "$PWD\.venv\Scripts\python.exe" "$PWD\server.py"
```
