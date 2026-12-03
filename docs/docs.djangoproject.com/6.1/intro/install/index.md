---
source_url: https://docs.djangoproject.com/en/6.1/intro/install/
source_hash: sha256:b296b40e039b4ab4ac86534518c5a3a5b78aaf884e851a2fa3a782f708b1d837
translated_at: 2026-12-03T16:06:17+08:00
translation_version: 1
---

# 快速安装指南

使用 Django 之前，你需要先把它装好。我们有一份[完整的安装指南](https://docs.djangoproject.com/en/6.1/topics/install/)，涵盖了所有可能的情况；而本指南会带你走一条最小化的安装路线，足够你在跟着入门部分学习时使用。

## 安装 Python

作为一个 Python Web 框架，Django 需要 Python。详情见[我该给 Django 配哪个 Python 版本？](https://docs.djangoproject.com/en/6.1/faq/install/#faq-python-version-support)。Python 自带一个轻量级数据库 [SQLite](https://www.sqlite.org/)，所以你现在还不需要配置数据库。

请从 [https://www.python.org/downloads/](https://www.python.org/downloads/) 或者你的操作系统包管理器获取最新版本的 Python。

在 shell 里输入 `python`，就可以验证 Python 是否已安装；你应该会看到类似这样的输出：

```pycon
Python 3.x.y
[GCC 4.x] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>>
```

## 配置数据库

只有当你打算使用 PostgreSQL、MariaDB、MySQL 或 Oracle 这类“大型”数据库引擎时，才需要做这一步。要安装这类数据库，请参考[数据库安装信息](https://docs.djangoproject.com/en/6.1/topics/install/#database-installation)。

## 安装 Django

安装 Django 有三种方式：

- [安装官方发行版](https://docs.djangoproject.com/en/6.1/topics/install/#installing-official-release)。对大多数用户来说，这是最好的选择。
- 安装[由你的操作系统发行版提供的](https://docs.djangoproject.com/en/6.1/topics/install/#installing-distribution-package) Django 版本。
- [安装最新的开发版](https://docs.djangoproject.com/en/6.1/topics/install/#installing-development-version)。这个选项适合那些想要最新最酷特性、也不怕运行全新代码的爱好者。开发版里可能会遇到新的 bug，但报告它们有助于 Django 的开发。另外，与最新稳定版相比，第三方包的新版本更可能与开发版不兼容。

> **永远要以你所使用的 Django 版本对应的文档为准！**
>
> 如果你执行的是前面两种方式之一，请留意文档里标注为**开发版新增**的部分。这个说法标记的是仅在 Django 开发版中可用的特性，它们很可能在官方发行版里用不了。

## 验证

要验证 Python 能否找到 Django，请在 shell 里输入 `python`，然后在 Python 提示符下尝试导入 Django：

```text
>>> import django
>>> print(django.get_version())
6.1
```

你安装的可能是另一个版本的 Django。

## 就这样！

就这样——你现在可以[继续看教程](../tutorial01/index.md)了。
