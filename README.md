# osubot

[![python](https://img.shields.io/badge/python-3.12-blue?logo=python&logoColor=edb641)](https://www.python.org/)
[![uv](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/uv/main/assets/badge/v0.json)](https://github.com/astral-sh/uv)

osubot component of [Bot7685](https://github.com/wyf7685/Bot7685)

## 容器镜像

`master` 上的源码、依赖或构建配置变更会发布 `ghcr.io/wyf7685/osubot`（`linux/amd64`）。也可在 Actions 选择 `master` 手动发布，勾选 `no_cache` 强制重建。通过 `sha-<commit>`、`build-<run_id>-<run_attempt>` 或 `latest` 查找版本，部署时使用任务摘要中的 `@sha256:…` 引用。

镜像内置 Python 3.12、.NET 8、中文字体、入口和插件。只读挂载 `/app/config`，持久化 `/app/data` 和 `/app/logs`，不要挂载源码或覆盖 `/app`。启动前确认 Milky 和与 `uv.lock` 版本匹配的远程 Playwright 已就绪。入口支持追加 `orm` 子命令。

```bash
docker build --platform linux/amd64 -t osubot:local .
```
