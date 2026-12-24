# Built from a clean tree of the base commit. Its tests run on a tree mounted at /src, as server's own CI runs them.
FROM ghcr.io/music-assistant/base:1.7.5
ENV URLLIB3_NO_OVERRIDE=1 UV_NO_CACHE=1 UV_COMPILE_BYTECODE=1
RUN apt-get update && apt-get install -y --no-install-recommends git build-essential && rm -rf /var/lib/apt/lists/*
COPY --from=ghcr.io/astral-sh/uv:0.11.7 /uv /bin/
COPY . /build
WORKDIR /build
RUN uv pip install --system --index-strategy unsafe-best-match .[test] -r requirements_all.txt
# PyAV built against the base image's own ffmpeg
RUN uv pip install --system --force-reinstall --no-deps /usr/local/share/pyav-wheels/av-*.whl
# Only the mounted tree may be imported as music_assistant
RUN uv pip uninstall --system music-assistant && rm -rf /build
# aiolibdatachannel doesn't link libstdc++ itself
ENV LD_PRELOAD=libstdc++.so.6
WORKDIR /src
