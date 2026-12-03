---
source_url: https://docs.djangoproject.com/en/6.1/faq/install/
source_hash: sha256:6f038419a071fc5a44f14d6f05af5126a726bbceec28ca0f994109063aff3699
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 常见问题：安装

## 我该怎么入门？

1. [下载代码](https://www.djangoproject.com/download/)。
2. 安装 Django（阅读[安装指南](../../intro/install/index.md)）。
3. 跟着[教程](../../intro/tutorial01/index.md)走一遍。
4. 看看其余的[文档](../../index.md)，遇到麻烦就[提问](https://www.djangoproject.com/community/)。

## Django 有哪些前置条件？

Django 需要 Python。关于每个 Django 版本对应哪些 Python 版本，参见下一个问题中的表格。某些使用场景可能还需要其他 Python 库，但等到需要时你会收到关于它们的错误提示。

对于开发环境——如果你只是想试用 Django——你不需要另外安装 Web 服务器或数据库服务器。

Django 自带一个轻量级的开发服务器（[`runserver`](../../ref/django-admin/index.md#django-admin-runserver)）。对于生产环境，Django 遵循 WSGI 规范 [**PEP 3333**](https://peps.python.org/pep-3333/)，这意味着它可以运行在多种 Web 服务器上。更多信息见[如何部署 Django](../../howto/deployment/index.md)。

Django 默认运行在 [SQLite](https://www.sqlite.org/) 上，Python 安装中已包含它。对于生产环境，我们推荐 [PostgreSQL](https://www.postgresql.org/)；但我们也正式支持 [MariaDB](https://mariadb.org/)、[MySQL](https://www.mysql.com/)、[SQLite](https://www.sqlite.org/) 和 [Oracle](https://www.oracle.com/)。更多信息见[支持的数据库](../../ref/databases/index.md)。

## 我可以在哪个 Python 版本上使用 Django？

| Django 版本 | Python 版本 |
|---|---|
| 4.2 | 3.8, 3.9, 3.10, 3.11, 3.12（4.2.8 加入） |
| 5.0 | 3.10, 3.11, 3.12 |
| 5.1 | 3.10, 3.11, 3.12, 3.13（5.1.3 加入） |
| 5.2 | 3.10, 3.11, 3.12, 3.13, 3.14（5.2.8 加入） |
| 6.0 | 3.12, 3.13, 3.14 |
| 6.1 | 3.12, 3.13, 3.14, 3.15（6.1.3 加入） |

对于每个 Python 版本，只有最新的微版本（A.B.C）被正式支持。已经达到生命周期终点的 Python 版本不再由 Python 项目维护，因此不应与 Django 一起使用。

你可以在 [Python 下载页面](https://www.python.org/downloads/)上找到每个系列最新支持的微版本。

我们会支持某个 Python 版本，直到并包括第一个其安全支持在该 Python 版本安全支持结束之后才结束的 Django LTS 发行版。例如，Python 3.9 的安全支持在 2025 年 10 月结束，而 Django 4.2 LTS 的安全支持在 2026 年 4 月结束。因此 Django 4.2 是最后一个支持 Python 3.9 的版本。

## 我应该用哪个 Python 版本配合 Django？

由于较新的 Python 版本通常更快、功能更多、支持更好，推荐使用最新的 Python 3 版本。

在 Django 中使用较旧的发行版不会让你损失什么，但你也就享受不到较新 Python 发行版中的改进和优化。配合 Django 使用的第三方应用可以自由设定它们自己的版本要求。

## 我应该用稳定版还是开发版？

一般来说，如果你在生产环境使用代码，就应该使用稳定发行版。Django 项目大约每八个月发布一个完整的稳定发行版，其间会有 bug 修复更新。这些稳定发行版包含受我们向后兼容保证覆盖的 API；如果你针对稳定发行版编写代码，那么在下一个正式版本发布时升级应该不会有任何问题。
