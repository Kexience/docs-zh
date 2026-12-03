---
source_url: https://docs.djangoproject.com/en/6.1/howto/deployment/asgi/hypercorn/
source_hash: sha256:7f9aaf4df9c982ef5bff8d07e19aeea9f405de9ae8f0408d51ea3297b3cd113e
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 如何配合 Hypercorn 使用 Django

[Hypercorn](https://hypercorn.readthedocs.io/) 是一个支持 HTTP/1、HTTP/2 和 HTTP/3 的 ASGI 服务器，侧重于协议支持。

## 安装 Hypercorn

你可以用 `pip` 安装 Hypercorn：

```bash
python -m pip install hypercorn
```

## 在 Hypercorn 中运行 Django

安装 [Hypercorn](https://pypi.org/project/Hypercorn/) 后，会有一个 `hypercorn` 命令可用，它用于运行 ASGI 应用。调用 Hypercorn 时需要传入包含 ASGI 应用对象的模块位置，后面跟上应用的名称（以冒号分隔）。

对于典型的 Django 项目，调用 Hypercorn 看起来像这样：

```bash
hypercorn myproject.asgi:application
```

这会启动一个监听 `127.0.0.1:8000` 的进程。它要求你的项目位于 Python 路径上；为确保这一点，请在与 `manage.py` 文件相同的目录下运行此命令。

关于更高级的用法，请阅读 [Hypercorn 文档](https://hypercorn.readthedocs.io/)。
