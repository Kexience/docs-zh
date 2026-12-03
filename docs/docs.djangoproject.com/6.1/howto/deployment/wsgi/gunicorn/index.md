---
source_url: https://docs.djangoproject.com/en/6.1/howto/deployment/wsgi/gunicorn/
source_hash: sha256:5e7e0684c074c7b6a78f819687a758006783737b2c842ebb51a9e88bbdd95f72
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 如何配合 Gunicorn 使用 Django

[Gunicorn](https://gunicorn.org/)（“Green Unicorn”）是一个用于 UNIX 的纯 Python WSGI 服务器。它没有依赖，可以用 `pip` 安装。

## 安装 Gunicorn

通过运行 `python -m pip install gunicorn` 来安装 gunicorn。更多细节请参阅 [gunicorn 文档](https://gunicorn.org/)。

## 在 Gunicorn 中把 Django 作为通用 WSGI 应用运行

安装 Gunicorn 后，会有一个 `gunicorn` 命令可用，它启动 Gunicorn 服务器进程。gunicorn 最简单的调用方式是传入包含名为 `application` 的 WSGI 应用对象的模块位置，对于典型的 Django 项目，它看起来像这样：

```bash
gunicorn myproject.wsgi
```

这会启动一个运行一个线程、监听 `127.0.0.1:8000` 的进程。它要求你的项目位于 Python 路径上；确保这一点最简单的方法是在与 `manage.py` 文件相同的目录下运行此命令。

更多提示请参阅 Gunicorn 的[部署文档](https://gunicorn.org/deploy/)。
