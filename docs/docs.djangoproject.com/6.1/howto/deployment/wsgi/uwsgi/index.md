---
source_url: https://docs.djangoproject.com/en/6.1/howto/deployment/wsgi/uwsgi/
source_hash: sha256:f1d17dab66bd1c93c149f5cece3c8df2d74a40608f450ad2613a62a5bd88d0f1
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 如何配合 uWSGI 使用 Django

[uWSGI](https://uwsgi-docs.readthedocs.io/) 是一个用纯 C 编写、快速、自愈且对开发者／系统管理员友好的应用容器服务器。

> **参见**
>
> uWSGI 文档提供了一份[教程](https://uwsgi.readthedocs.io/en/latest/tutorials/Django_and_nginx.html)，涵盖 Django、nginx 和 uWSGI（众多种可能的部署方案之一）。下面的文档侧重于如何把 Django 与 uWSGI 集成。

## 前提条件：uWSGI

uWSGI wiki 描述了多种[安装过程](https://uwsgi-docs.readthedocs.io/en/latest/Install.html)。使用 Python 包管理器 pip，你可以用一条命令安装任意 uWSGI 版本。例如：

```console
# Install current stable version.
$ python -m pip install uwsgi
```

### uWSGI 模型

uWSGI 以客户端-服务器模型运行。你的 Web 服务器（例如 nginx、Apache）与一个 `django-uwsgi` “worker” 进程通信，以提供动态内容。

### 为 Django 配置并启动 uWSGI 服务器

uWSGI 支持多种配置进程的方式。参见 uWSGI 的[配置文档](https://uwsgi.readthedocs.io/en/latest/Configuration.html)。

下面是一个启动 uWSGI 服务器的示例命令：

```bash
uwsgi --chdir=/path/to/your/project \
    --module=mysite.wsgi:application \
    --env DJANGO_SETTINGS_MODULE=mysite.settings \
    --master --pidfile=/tmp/project-master.pid \
    --socket=127.0.0.1:49152 \      # can also be a file
    --processes=5 \                 # number of worker processes
    --uid=1000 --gid=2000 \         # if root, uwsgi can drop privileges
    --harakiri=20 \                 # respawn processes taking more than 20 seconds
    --max-requests=5000 \           # respawn processes after serving 5000 requests
    --vacuum \                      # clear environment on exit
    --home=/path/to/virtual/env \   # optional path to a virtual environment
    --daemonize=/var/log/uwsgi/yourproject.log      # background the process
```

这假定你有一个名为 `mysite` 的顶层项目包，并且在其中有一个 `mysite/wsgi.py` 模块，包含一个 WSGI `application` 对象。如果你用较新版本的 Django 运行过 `django-admin startproject mysite`（用你自己的项目名替换 `mysite`），就会得到这种布局。如果这个文件不存在，你需要创建它。关于应该放进这个文件的默认内容以及还能添加什么，参见[如何用 WSGI 部署](../index.md)文档。

这里与 Django 相关的选项有：

- `chdir`：需要位于 Python 导入路径上的目录路径——即包含 `mysite` 包的目录。
- `module`：要使用的 WSGI 模块——大概是 [`startproject`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-startproject) 创建的 `mysite.wsgi` 模块。
- `env`：大概至少应包含 [`DJANGO_SETTINGS_MODULE`](../../../../topics/settings/index.md#envvar-DJANGO_SETTINGS_MODULE)。
- `home`：你的项目虚拟环境的可选路径。

示例 ini 配置文件：

```ini
[uwsgi]
chdir=/path/to/your/project
module=mysite.wsgi:application
master=True
pidfile=/tmp/project-master.pid
vacuum=True
max-requests=5000
daemonize=/var/log/uwsgi/yourproject.log
```

示例 ini 配置文件用法：

```bash
uwsgi --ini uwsgi.ini
```

> **修复文件上传时的 `UnicodeEncodeError`**
>
> 如果你在文件名包含非 ASCII 字符时上传文件遇到 `UnicodeEncodeError`，请确保 uWSGI 被配置为接受非 ASCII 文件名，方法是把下面这行加到 `uwsgi.ini` 中：
>
> ```ini
> env = LANG=en_US.UTF-8
> ```
>
> 详情参见 Unicode 参考指南的[文件](https://docs.djangoproject.com/en/6.1/ref/unicode/#unicode-files)一节。

关于启动、停止和重新加载 uWSGI worker 的信息，参见 uWSGI 文档中[管理 uWSGI 进程](https://uwsgi-docs.readthedocs.io/en/latest/Management.html)的部分。
