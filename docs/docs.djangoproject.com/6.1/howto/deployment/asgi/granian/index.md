---
source_url: https://docs.djangoproject.com/en/6.1/howto/deployment/asgi/granian/
source_hash: sha256:800072d60c93f9a5dcdb1c1b8734226ebb41aa7698999a25e29de8ca15cf3054
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 如何配合 Granian 使用 Django

[Granian](https://github.com/emmett-framework/granian) 是一个基于 Rust 的高性能 Python 应用 HTTP 服务器，支持 ASGI 和 WSGI 接口。

## 安装 Granian

你可以用 `pip` 安装 Granian：

```bash
python -m pip install granian
```

## 在 Granian 中运行 Django

安装 Granian 后，会有一个 `granian` 命令可用，它用于运行 ASGI 应用。调用 Granian 时需要传入包含 ASGI 应用对象的模块位置，后面跟上应用的名称（以冒号分隔），并使用 `--interface asgi` 选项。

对于典型的 Django 项目，调用 Granian 看起来像这样：

```bash
granian myproject.asgi:application --interface asgi
```

这会启动一个监听 `127.0.0.1:8000` 的进程。它要求你的项目位于 Python 路径上；为确保这一点，请在与 `manage.py` 文件相同的目录下运行此命令。

关于更高级的用法，请阅读 [Granian 文档](https://github.com/emmett-framework/granian)。
