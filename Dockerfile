FROM ghcr.io/astral-sh/uv:latest@sha256:63f073253f2826c7776cfd6072c08003422c4ada0ed87c7edc734ad2358f2c7f AS uv
FROM mcr.microsoft.com/dotnet/runtime:8.0-bookworm-slim@sha256:21b0f8ba67bef2f121781d17a8e21956aeaa2d8da8e4b5db0da1ea8f91e2b6a1 AS dotnet
FROM python:3.12-slim-bookworm@sha256:632b142d1919e68b62ff253ce73cec78dc0ea7ae7809f096f50e36311ac3d0b2 AS python-base

FROM python-base AS venv
WORKDIR /build
COPY pyproject.toml uv.lock ./
RUN --mount=type=cache,target=/root/.cache/uv \
    --mount=type=bind,from=uv,source=/uv,target=/bin/uv \
    UV_PROJECT_ENVIRONMENT=/opt/venv uv sync --locked --no-dev --link-mode copy

FROM python-base AS app
WORKDIR /app

RUN --mount=type=cache,target=/var/cache/apt,sharing=locked \
    --mount=type=cache,target=/var/lib/apt,sharing=locked \
    apt-get update && \
    apt-get install -y --no-install-recommends \
        ca-certificates libc6 libgcc-s1 libgssapi-krb5-2 libicu72 libssl3 libstdc++6 tzdata \
        locales fonts-noto-cjk fonts-noto-color-emoji && \
    sed -i 's/^# zh_CN.UTF-8/zh_CN.UTF-8/' /etc/locale.gen && locale-gen

COPY --from=dotnet /usr/share/dotnet /usr/share/dotnet
ENV TZ=Asia/Shanghai \
    LANG=zh_CN.UTF-8 \
    LANGUAGE=zh_CN.UTF-8 \
    LC_ALL=zh_CN.UTF-8 \
    DOTNET_ROOT=/usr/share/dotnet \
    VIRTUAL_ENV=/opt/venv \
    PATH="/opt/venv/bin:/usr/share/dotnet:$PATH"

COPY --from=venv /opt/venv /opt/venv
COPY bot.py ./
COPY src/ ./src/

ENTRYPOINT ["python3", "bot.py"]
