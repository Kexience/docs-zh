---
source_url: https://docs.djangoproject.com/en/6.1/howto/windows/
source_hash: sha256:c5a436d5f2390f9268181de86e0ad0d9fc852873846ac6403e67a324dc0fa4ab
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 如何在 Windows 上安装 Django

本文档将指导你在 Windows 上安装 Python 3.15 和 Django。它还给出了搭建虚拟环境的说明，虚拟环境能让处理 Python 项目更轻松。本指南面向使用 Django 项目的初学者，并不代表为 Django 本身开发改动时应当如何安装 Django。

本指南中的步骤已在 Windows 10 上测试过。在其他版本上，步骤应当是类似的。你需要熟悉 Windows 命令提示符的用法。

## 安装 Python

Django 是一个 Python Web 框架，因此需要在你机器上安装 Python。撰写本文时，Python 3.15 是最新版本。

要在你的机器上安装 Python，请访问 [https://www.python.org/downloads/](https://www.python.org/downloads/)。该网站应当会提供一个下载最新 Python 版本的按钮。下载可执行安装程序并运行它。勾选“Install launcher for all users (recommended)”旁边的复选框，然后点击“Install Now”。

安装完成后，打开命令提示符，执行下面的命令，检查 Python 版本与你安装的版本是否一致：

```doscon
...\> py --version
```

> **无法识别或找不到 `py`**
>
> 取决于你安装 Python 的方式（例如通过 Microsoft Store 安装），命令提示符里可能没有 `py` 命令。
>
> 那么你在输入命令时就需要用 `python` 代替 `py`。

> **另见**
>
> 更多细节参见 [在 Windows 上使用 Python](https://docs.python.org/3/using/windows.html) 文档。

## 关于 `pip`

[pip](https://pypi.org/project/pip/) 是 Python 的包管理器，Python 安装程序默认就会包含它。它可以帮助你安装和卸载 Python 包（比如 Django！）。在接下来的安装步骤中，我们将用 `pip` 从命令行安装 Python 包。

## 搭建虚拟环境

为你创建的每个 Django 项目提供一个专用环境是最佳实践。在 Python 生态中有许多管理环境和包的选择，其中一些在 [Python 文档](https://packaging.python.org/guides/tool-recommendations/) 中被推荐。Python 本身自带 [venv](https://docs.python.org/3/tutorial/venv.html) 用于管理环境，本指南将使用它。

要为你的项目创建虚拟环境，请打开一个新的命令提示符，切换到你想创建项目的文件夹，然后输入：

```doscon
...\> py -m venv project-name
```

如果 `project-name` 文件夹还不存在，这会创建它并搭好虚拟环境。要激活该环境，请运行：

```doscon
...\> project-name\Scripts\activate
```

虚拟环境会被激活，你会在命令提示符旁边看到“(project-name)”作为标识。每次新开一个命令提示符，你都需要重新激活该环境。

## 安装 Django

在虚拟环境中，用 `pip` 就能轻松安装 Django。

在命令提示符中，确认虚拟环境已激活，然后执行以下命令：

```doscon
...\> py -m pip install Django
```

这会下载并安装最新的 Django 发行版。

安装完成后，你可以在命令提示符中执行 `django-admin --version` 来验证 Django 是否安装成功。

关于配合 Django 安装数据库的信息，参见[让数据库运行起来](../../topics/install/index.md#database-installation)。

## 彩色终端输出

一项改善使用体验的功能为终端增加了彩色（而非单色）输出。在现代终端中，这对 CMD 和 PowerShell 都应当有效。如果由于某种原因需要禁用它，请把环境变量 [`DJANGO_COLORS`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#envvar-DJANGO_COLORS) 设为 `nocolor`。

在较老的 Windows 版本或传统终端上，必须安装 [colorama](https://pypi.org/project/colorama/) 0.4.6 及以上版本才能启用语法着色：

```doscon
...\> py -m pip install "colorama >= 0.4.6"
```

关于颜色设置的更多信息，参见[语法着色](https://docs.djangoproject.com/en/6.1/ref/django-admin/#syntax-coloring)。

## 常见陷阱

- 如果无论给 `django-admin` 什么参数，它都只显示帮助文本，那很可能是 Windows 中的文件关联出了问题。检查一下 `PATH` 中是否有不止一个用于运行 Python 脚本的环境变量。这种情况通常发生在安装了不止一个 Python 版本时。
- 如果你通过代理连接互联网，运行 `py -m pip install Django` 命令可能会出问题。请在命令提示符中按如下方式设置代理配置的环境变量：

  ```doscon
  ...\> set http_proxy=http://username:password@proxyserver:proxyport
  ...\> set https_proxy=https://username:password@proxyserver:proxyport
  ```
- 一般而言，Django 假定 I/O 使用 `UTF-8` 编码。如果你的系统设置为使用其他编码，可能会出问题。较新版本的 Python 允许设置 [`PYTHONUTF8`](https://docs.python.org/3/using/cmdline.html#envvar-PYTHONUTF8) 环境变量来强制使用 `UTF-8` 编码。Windows 10 还提供了系统级设置：在系统设置的“语言 ‣ 管理语言设置 ‣ 更改系统区域设置”中勾选 `Use Unicode UTF-8 for worldwide language
  support`。
