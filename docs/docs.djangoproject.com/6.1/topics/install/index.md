---
source_url: https://docs.djangoproject.com/en/6.1/topics/install/
source_hash: sha256:71f303331849feb2752d85b4e872e641f32fe7d00d6190dacd79b8c3fbc4c55a
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# 如何安装 Django

本文档将帮助你安装并运行 Django。

## 安装 Python

Django 是一个 Python Web 框架。详情请参见[我可以配合 Django 使用哪个 Python 版本？](https://docs.djangoproject.com/en/6.1/faq/install/#faq-python-version-support)。

请从 [https://www.python.org/downloads/](https://www.python.org/downloads/) 或通过操作系统的包管理器获取最新版本的 Python。

> **Windows 上的 Python**
>
> 如果你刚开始接触 Django 并且使用 Windows，[如何在 Windows 上安装 Django](https://docs.djangoproject.com/en/6.1/howto/windows/) 可能对你有用。

## 安装 Apache 和 `mod_wsgi`

如果你只是想试用 Django，可以跳到下一节；Django 自带一个轻量的 Web 服务器，可用于测试，因此在准备好在生产环境部署 Django 之前，你无需设置 Apache。

如果你想在生产站点上使用 Django，请使用 [Apache](https://httpd.apache.org/) 配合 [mod_wsgi](https://modwsgi.readthedocs.io/en/develop/)。mod_wsgi 以两种模式之一运行：嵌入式模式或守护进程模式。在嵌入式模式下，mod_wsgi 类似于 mod_perl——它把 Python 嵌入 Apache 中，并在服务器启动时将 Python 代码加载进内存。代码在整个 Apache 进程的生命周期内驻留内存，这相比其他服务器布置方式能带来显著的性能提升。在守护进程模式下，mod_wsgi 会派生一个独立的守护进程来处理请求。该守护进程可以以不同于 Web 服务器的用户身份运行，这可能会提升安全性。守护进程可以在不重启整个 Apache Web 服务器的情况下重启，这可能会让你刷新代码库的过程更加平滑。请查阅 mod_wsgi 文档，判断哪种模式适合你的环境。请确保已安装 Apache 并启用了 mod_wsgi 模块。Django 可配合任何支持 mod_wsgi 的 Apache 版本使用。

安装好 mod_wsgi 之后，如何配置它请参见[如何使用 mod_wsgi 配合 Django](https://docs.djangoproject.com/en/6.1/howto/deployment/wsgi/modwsgi/)。

如果出于某种原因你无法使用 mod_wsgi，别担心：Django 支持许多其他部署选项。其中之一是 [uWSGI](https://docs.djangoproject.com/en/6.1/howto/deployment/wsgi/uwsgi/)；它能与 [nginx](https://nginx.org/) 配合得很好。此外，Django 遵循 WSGI 规范（[**PEP 3333**](https://peps.python.org/pep-3333/)），因此可以在多种服务器平台上运行。

## 让数据库运行起来

如果你打算使用 Django 的数据库 API 功能，就需要确保有一个数据库服务器正在运行。Django 支持多种不同的数据库服务器，并官方支持 [PostgreSQL](https://www.postgresql.org/)、[MariaDB](https://mariadb.org/)、[MySQL](https://www.mysql.com/)、[Oracle](https://www.oracle.com/) 和 [SQLite](https://www.sqlite.org/)。

如果你在开发一个小项目，或者某个不打算部署到生产环境的东西，SQLite 通常是最佳选择，因为它不需要运行单独的服务器。不过，SQLite 与其他数据库有许多差异，因此如果你在做较为重要的项目，建议使用你计划在生产环境中使用的同一个数据库来开发。

除了官方支持的数据库之外，还有[由第三方提供的后端](https://docs.djangoproject.com/en/6.1/ref/databases/#third-party-notes)，可让你在 Django 中使用其他数据库。

要使用 SQLite 之外的数据库，你需要确保安装了合适的 Python 数据库绑定：

- 如果你使用 PostgreSQL，需要 [psycopg](https://www.psycopg.org/psycopg3/) 或 [psycopg2](https://www.psycopg.org/) 包。更多细节请参阅 [PostgreSQL 说明](https://docs.djangoproject.com/en/6.1/ref/databases/#postgresql-notes)。
- 如果你使用 MySQL 或 MariaDB，需要一个 [DB API 驱动](https://docs.djangoproject.com/en/6.1/ref/databases/#mysql-db-api-drivers)，例如 `mysqlclient`。详情请参见 [MySQL 后端说明](https://docs.djangoproject.com/en/6.1/ref/databases/#mysql-notes)。
- 如果你使用 SQLite，可能想读一读 [SQLite 后端说明](https://docs.djangoproject.com/en/6.1/ref/databases/#sqlite-notes)。
- 如果你使用 Oracle，需要安装 [oracledb](https://oracle.github.io/python-oracledb/)，但请阅读 [Oracle 后端说明](https://docs.djangoproject.com/en/6.1/ref/databases/#oracle-notes)，了解 Oracle 与 `oracledb` 各自支持的版本。
- 如果你使用非官方的第三方后端，请查阅其提供的文档以了解任何额外要求。

并确保 [`DATABASES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATABASES) 字典中 `'default'` 项下的以下键与你的数据库连接配置一致：

- [`ENGINE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATABASE-ENGINE) – 可以是 `'django.db.backends.sqlite3'`、`'django.db.backends.postgresql'`、`'django.db.backends.mysql'` 或 `'django.db.backends.oracle'`。其他后端也[可用](https://docs.djangoproject.com/en/6.1/ref/databases/#third-party-notes)。
- [`NAME`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-NAME) – 你的数据库名称。如果你使用 SQLite，数据库将是计算机上的一个文件。这种情况下，`NAME` 应当是完整的绝对路径，包括该文件的文件名。你无需事先创建任何东西；数据库文件会在需要时自动创建。默认值 `BASE_DIR / 'db.sqlite3'` 会把该文件存放在你的项目目录中。

> **适用于 SQLite 之外的数据库**
>
> 如果你不使用 SQLite 作为数据库，还必须添加 [`USER`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-USER)、[`PASSWORD`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-PASSWORD) 和 [`HOST`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-HOST) 等额外配置。更多细节请参见 [`DATABASES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATABASES) 的参考文档。
>
> 另外，请确保到这一步为止你已经创建了数据库。可以在数据库的交互式提示符中用 “`CREATE DATABASE database_name;`” 来完成。

如果你打算使用 Django 的 `manage.py migrate` 命令为你的模型自动创建数据库表（前提是已先安装 Django 并创建了项目），就需要确保 Django 在你所使用的数据库中有创建和修改表的权限；如果你打算手动创建表，可以授予 Django `SELECT`、`INSERT`、`UPDATE` 和 `DELETE` 权限。创建具有这些权限的数据库用户后，你需要在项目的配置文件中填写相关细节，详情请参见 [`DATABASES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATABASES)。

如果你使用 Django 的[测试框架](../testing/index.md)来测试数据库查询，Django 还需要有创建测试数据库的权限。

## 安装 Django 代码

安装说明会略有不同，取决于你安装的是发行版自带的包、下载最新的官方发行版，还是获取最新的开发版本。

### 用 `pip` 安装官方发行版

这是安装 Django 的推荐方式。

1. 安装 [pip](https://pip.pypa.io/)。最简单的方式是使用[独立的 pip 安装器](https://pip.pypa.io/en/latest/installation/)。如果你的发行版已经安装了 `pip`，若它已过时你可能需要更新它。如果它已过时，你会知道，因为安装将无法进行。
2. 看看 [venv](https://docs.python.org/3/tutorial/venv.html)。这个工具提供隔离的 Python 环境，比在系统范围内安装包更实用。它还允许在没有管理员权限的情况下安装包。[贡献者教程](https://docs.djangoproject.com/en/6.1/intro/contributing/)演示了如何创建虚拟环境。
3. 创建并激活虚拟环境后，输入命令：

   **Linux/macOS**

   ```console
   $ python -m pip install Django
   ```

   **Windows**

   ```text
   ...\> py -m pip install Django
   ```

### 安装发行版自带的包

查看[特定发行版的说明](https://docs.djangoproject.com/en/6.1/misc/distributions/)，看看你的平台/发行版是否提供官方的 Django 包/安装器。发行版提供的包通常支持依赖项的自动安装和受支持的升级路径；不过，这些包很少会包含 Django 的最新发行版。

### 安装开发版本

> **跟踪 Django 的开发进度**
>
> 如果你决定使用 Django 的最新开发版本，就要密切关注[开发时间线](https://code.djangoproject.com/timeline)，并留意[即将发布的版本的发行说明](https://docs.djangoproject.com/en/6.1/releases/#development-release-notes)。这有助于你及时了解可能想使用的新功能，以及更新 Django 副本时需要对代码做出的任何改动。（对于稳定发行版，所有必要的改动都记录在发行说明中。）

如果你希望偶尔用最新的缺陷修复和改进来更新你的 Django 代码，请按以下说明操作：

1. 确保已安装 [Git](https://git-scm.com/)，并且能在 shell 中运行它的命令。（在 shell 提示符下输入 `git help` 来测试。）
2. 像这样检出 Django 的主开发分支：

   **Linux/macOS**

   ```console
   $ git clone https://github.com/django/django.git
   ```

   **Windows**

   ```text
   ...\> git clone https://github.com/django/django.git
   ```

   这会在你当前目录中创建一个 `django` 目录。
3. 确保 Python 解释器能加载 Django 的代码。最方便的做法是使用虚拟环境和 [pip](https://pip.pypa.io/)。[贡献者教程](https://docs.djangoproject.com/en/6.1/intro/contributing/)演示了如何创建虚拟环境。
4. 设置并激活虚拟环境后，运行以下命令：

   **Linux/macOS**

   ```console
   $ python -m pip install -e django/
   ```

   **Windows**

   ```text
   ...\> py -m pip install -e django\
   ```

   这会让 Django 的代码可被导入，也会使 `django-admin` 实用命令可用。换句话说，你已一切就绪！

当你想要更新 Django 源代码副本时，在 `django` 目录内运行 `git pull` 命令。这样做时，Git 会下载所有改动。
