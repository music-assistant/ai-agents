FROM python:3.14@sha256:98a634346dfdef97987d97a797084d88becf98d688e183c06e4e9b7289e080b8
RUN pip install --no-cache-dir --only-binary=:all: \
    pytest==9.1.1 music-assistant-models==1.1.263 aiohttp==3.14.5 \
    aiofiles==25.1.0 aiosqlite==0.22.1 awesomeversion==24.6.0 \
    ifaddr==0.2.0 getmac==0.9.6 pillow==13.0.0 zeroconf==0.151.5 \
    python-slugify==9.1.3 shortuuid==1.0.13 xmltodict==1.0.4 \
    defusedxml==0.7.1 mutagen==1.48.1 hass-client==1.4.1 pyjwt[crypto]==2.10.1 \
    'https://github.com/music-assistant/frontend/releases/download/2.17.402/music_assistant_frontend-2.17.402-py3-none-any.whl#sha256=c2ebd348273f384583d250ef57d0547da7cdf7451dacf7f2128617d2e55f947c'
RUN pip install --no-cache-dir --only-binary=:all: markdownify==1.2.3 \
    podcastparser==0.6.11 modern_colorthief==0.3.0 aiohttp-socks==0.12.0 \
    colorlog==6.12.0 numpy==2.3.5 aiohttp_asyncmdnsresolver==0.2.0 \
    aiodns==4.0.4 aiohttp-fast-zlib==0.3.0 certifi==2026.10.19 \
    chardet==7.7.0 uv==0.8.0
