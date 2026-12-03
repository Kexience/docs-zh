---
source_url: https://docs.djangoproject.com/en/6.1/howto/deployment/asgi/daphne/
source_hash: sha256:280aa9a19bc0206d6dbbfccbcd134324a3149550c8364220558e60cdc9ce48d6
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 如何配合 Daphne 使用 Django

[Daphne](https://pypi.org/project/daphne/) 是一个用于 UNIX 的纯 Python ASGI 服务器，由 Django 项目成员维护。它充当 ASGI 的参考服务器。

## 安装 Daphne

你可以用 `pip` 安装 Daphne：

```bash
python -m pip install daphne
```

## 在 Daphne 中运行 Django

安装 Daphne 后，会有一个 `daphne` 命令可用，它启动 Daphne 服务器进程。最简单的用法是，调用 Daphne 时传入包含 ASGI 应用对象的模块位置，后面跟上应用的名称（以冒号分隔）。

对于典型的 Django 项目，调用 Daphne 看起来像这样：

```bash
daphne myproject.asgi:application
```

这会启动一个监听 `127.0.0.1:8000` 的进程。它要求你的项目位于 Python 路径上；为确保这一点，请在与 `manage.py` 文件相同的目录下运行此命令。

## 与 `runserver` 集成

Daphne 提供了一个 [`runserver`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-runserver) 命令，用于在开发期间以 ASGI 方式服务你的站点。

要启用它，可以把 `daphne` 添加到 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 的开头，并添加一个指向你的 ASGI 应用对象的 `ASGI_APPLICATION` 配置：

```python
INSTALLED_APPS = [
    "daphne",
    ...,
]

ASGI_APPLICATION = "myproject.asgi.application"
```
