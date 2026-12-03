---
source_url: https://docs.djangoproject.com/en/6.1/howto/deployment/asgi/uvicorn/
source_hash: sha256:625b91de23cc265e5182afd9a2a35098106893597498992163d30d83c3d0e15f
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 如何配合 Uvicorn 使用 Django

[Uvicorn](https://www.uvicorn.dev/) 是一个基于 `uvloop` 和 `httptools` 的 ASGI 服务器，侧重于速度。

## 安装 Uvicorn

你可以用 `pip` 安装 Uvicorn：

```bash
python -m pip install uvicorn
```

## 在 Uvicorn 中运行 Django

安装 Uvicorn 后，会有一个 `uvicorn` 命令可用，它用于运行 ASGI 应用。调用 Uvicorn 时需要传入包含 ASGI 应用对象的模块位置，后面跟上应用的名称（以冒号分隔）。

对于典型的 Django 项目，调用 Uvicorn 看起来像这样：

```bash
python -m uvicorn myproject.asgi:application
```

这会启动一个监听 `127.0.0.1:8000` 的进程。它要求你的项目位于 Python 路径上；为确保这一点，请在与 `manage.py` 文件相同的目录下运行此命令。

在开发模式下，你可以添加 `--reload`，让服务器在磁盘上任何文件发生变化时重新加载。

关于更高级的用法，请阅读 [Uvicorn 文档](https://www.uvicorn.dev/)。

## 使用 Uvicorn 和 Gunicorn 部署 Django

[Gunicorn](https://gunicorn.org/) 是一个健壮的 Web 服务器，实现了进程监控和自动重启。在生产环境中运行 Uvicorn 时，这很有用。

要安装 Uvicorn 和 Gunicorn，请使用以下命令：

```bash
python -m pip install uvicorn uvicorn-worker gunicorn
```

然后用 Uvicorn 的 worker 类启动 Gunicorn，像这样：

```bash
python -m gunicorn myproject.asgi:application -k uvicorn_worker.UvicornWorker
```
