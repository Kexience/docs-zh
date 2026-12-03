---
source_url: https://docs.djangoproject.com/en/6.1/howto/deployment/wsgi/granian/
source_hash: sha256:c01d1f8ed921f7dc487e7a60fb7d8c2fda86f00caf76b908d4c8d8b1684de373
translated_at: 2026-12-03T18:24:39+08:00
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

安装 Granian 后，会有一个 `granian` 命令可用，它用于运行 WSGI 应用。调用 Granian 时需要传入包含名为 `application` 的 WSGI 应用对象的模块位置，并使用 `--interface wsgi` 选项。

对于典型的 Django 项目，调用 Granian 看起来像这样：

```bash
granian myproject.wsgi:application --interface wsgi
```

这会启动一个监听 `127.0.0.1:8000` 的进程。它要求你的项目位于 Python 路径上；为确保这一点，请在与 `manage.py` 文件相同的目录下运行此命令。

关于更高级的用法，请阅读 [Granian 文档](https://github.com/emmett-framework/granian)。
