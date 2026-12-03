---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/gis/install/
source_hash: sha256:202bb7ab634efacc347ebdcef41594874a137b13648e4ddaa8508f1ed9cf384c
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# GeoDjango 安装

## 概述

一般来说，GeoDjango 的安装需要：

1. [Python 和 Django](#django)
2. [空间数据库](#spatial-database)
3. [地理空间库](geolibs/index.md#geolibs-list)

各项需求的细节和安装说明都在下面的章节中提供。此外，还有针对以下平台的专用说明：

- [macOS](#macos)
- [Windows](#windows)

> **使用源码**
>
> 由于 GeoDjango 利用了开源地理空间软件技术中的最新成果，因此需要较新版本的这些库。如果你的平台没有可用的二进制软件包，可能就需要从源码安装。从源码编译这些库时，请严格遵循说明，尤其是如果你是初学者。

## 需求

### Python 和 Django

由于 GeoDjango 是随 Django 一起提供的，安装细节请参阅 Django 的[安装说明](../../../../topics/install/index.md#installing-official-release)。

### 空间数据库

PostgreSQL（配合 PostGIS）、MySQL、Oracle 和 SQLite（配合 SpatiaLite）是目前支持的空间数据库。

> **备注**
>
> 推荐使用 PostGIS，因为它是最成熟、功能最丰富的开源空间数据库。

GeoDjango 安装所需的地理空间库取决于所使用的空间数据库。下面列出了每个受支持数据库后端所需的库、支持的版本以及任何注意事项：

| 数据库 | 所需库 | 支持的版本 | 备注 |
|---|---|---|---|
| PostgreSQL | GEOS、GDAL、PROJ、PostGIS | 15+ | 需要 PostGIS。 |
| MySQL | GEOS、GDAL | 8.4+ | [功能有限](../db-api/index.md#mysql-spatial-limitations)。 |
| Oracle | GEOS、GDAL | 19+ | 不支持 XE。 |
| SQLite | GEOS、GDAL、PROJ、SpatiaLite | 3.37.0+ | 需要 SpatiaLite 4.3+ |

关于 PostgreSQL/PostGIS/GEOS/GDAL 可能的组合，另见 OSGeo Wiki 上的[这个对比矩阵](https://trac.osgeo.org/postgis/wiki/UsersWikiPostgreSQLPostGIS)。

## 安装

### 地理空间库

- 安装地理空间库

### 数据库安装

- 安装 PostGIS
- 安装 SpatiaLite

### [`DATABASES`](../../../settings/index.md#std-setting-DATABASES) 配置

把 [`ENGINE`](../../../settings/index.md#std-setting-DATABASE-ENGINE) 配置设为某个[空间后端](../db-api/index.md#spatial-backends)。

### 将 `django.contrib.gis` 添加到 [`INSTALLED_APPS`](../../../settings/index.md#std-setting-INSTALLED_APPS)

与其他 Django contrib 应用一样，你*只*需要把 [`django.contrib.gis`](../index.md#module-django.contrib.gis) 添加到配置中的 [`INSTALLED_APPS`](../../../settings/index.md#std-setting-INSTALLED_APPS)。这样做是为了能够定位 `gis` 模板——如果不这样做，诸如地理管理后台或 KML 站点地图之类的功能将无法正常工作。

## 疑难解答

如果你在这里找不到问题的解决办法，那就参与社区吧！你可以：

- 在 [GeoDjango](https://forum.djangoproject.com/c/internals/geodjango/13) 论坛上提问。
- 如果你认为存在 bug，请在 [Django trac](https://code.djangoproject.com/newticket) 上提交工单。请务必提供问题的完整描述、所使用的版本，并把组件指定为 “GIS”。

### 库的环境配置

到目前为止，安装 GeoDjango 时最常见的问题是找不到外部的共享库（例如 GEOS 和 GDAL 的库）。[[1]](#id22) 通常，这个问题的原因是操作系统不知道从源码构建的库所安装的目录。

一般来说，可以通过设置环境变量按用户设置库路径，或者为整个系统配置库路径。

#### `LD_LIBRARY_PATH` 环境变量

用户可以设置该环境变量来定制自己想要使用的库路径。从源码构建的软件通常安装在 `/usr/local/lib` 目录。因此，`/usr/local/lib` 需要包含在 `LD_LIBRARY_PATH` 变量中。例如，用户可以在自己的 bash 配置文件中加入以下内容：

```bash
export LD_LIBRARY_PATH=/usr/local/lib
```

#### 设置系统库路径

在 GNU/Linux 系统上，通常会有一个位于 `/etc/ld.so.conf` 的文件，它可以包含来自另一个目录（例如 `/etc/ld.so.conf.d`）中文件的其他路径。以 root 用户身份，在 `ld.so.conf` 的新行中添加自定义库路径（例如 `/usr/local/lib`）。下面是这样做的一个*示例*：

```bash
$ sudo echo /usr/local/lib >> /etc/ld.so.conf
$ sudo ldconfig
```

对于 OpenSolaris 用户，可以使用 `crle` 工具修改系统库路径。不带任何选项运行 `crle` 可以查看当前配置，使用 `crle -l` 可以设置新的库路径。修改系统库路径时请*极其*小心：

```bash
# crle -l $OLD_PATH:/usr/local/lib
```

#### 安装 `binutils`

GeoDjango 使用（来自 Python `ctypes.util` 模块的）`find_library` 函数来发现库。`find_library` 例程使用一个名为 `objdump` 的程序（属于 `binutils` 软件包）来验证 GNU/Linux 系统上的共享库。因此，如果你的 Linux 系统上没有安装 `binutils`，那么即使你的库路径设置正确、地理空间库也构建得完美无缺，Python 的 ctypes 也可能找不到你的库。

在 Debian 和 Ubuntu 系统上，可以使用以下命令安装 `binutils` 软件包：

```bash
$ sudo apt-get install binutils
```

同样，在 Red Hat 和 CentOS 系统上：

```bash
$ sudo yum install binutils
```

## 平台专用说明

### macOS

由于 macOS 上有各种各样的打包系统，用户有几种不同的方式来安装 GeoDjango。这些方式是：

- [Postgres.app](#postgresapp)（最简单，推荐）
- [Homebrew](#homebrew)
- [Fink](#fink)
- [MacPorts](#macports)
- [从源码构建](geolibs/index.md#build-from-source)

本节还包含从 Python Software Foundation 提供的软件包安装升级版 [Python](#macos-python) 的说明，不过这不是必需的。

#### Python

虽然 macOS 自带 Python，但用户可以使用 Python Software Foundation 提供的[框架安装程序](https://www.python.org/ftp/python/)。使用安装程序的一个好处是，macOS 自带的 Python 可以保持“原封不动”以供应操作系统内部使用。

> **备注**
>
> 你需要修改 `.profile` 文件中的 `PATH` 环境变量，以便在命令行输入 `python` 时使用新版本的 Python：
>
> ```bash
> export PATH=/Library/Frameworks/Python.framework/Versions/Current/bin:$PATH
> ```

#### Postgres.app

[Postgres.app](https://postgresapp.com/) 是一个独立的 PostgreSQL 服务器，包含 PostGIS 扩展。你还需要用 [Homebrew](#homebrew) 安装 `gdal`。

安装 Postgres.app 之后，把以下内容添加到你的 `.bash_profile`，这样你就能从命令行运行该软件包的程序了。把 `X.Y` 替换为你所安装的 Postgres.app 中 PostgreSQL 的版本：

```bash
export PATH=$PATH:/Applications/Postgres.app/Contents/Versions/X.Y/bin
```

你可以在终端提示符下输入 `which psql` 来检查路径是否设置正确。

#### Homebrew

[Homebrew](https://brew.sh/) 提供了从源码构建二进制文件和软件包的“配方”。它为运行 macOS 的 Macintosh 计算机提供了 GeoDjango 前置条件的配方。由于 Homebrew 仍然从源码构建软件，因此需要 [Xcode](https://developer.apple.com/xcode/)。

摘要：

```bash
$ brew install postgresql
$ brew install postgis
$ brew install gdal
```

##### Fink

[Kurt Schwehr](https://schwehr.blogspot.com/) 十分友好地为 [Fink](https://www.finkproject.org/) 软件包系统的用户创建了 GeoDjango 软件包。[有多个不同的软件包可用](https://pdb.finkproject.org/pdb/browse.php?summary=django-gis)（从 `django-gis` 开始），取决于你想使用哪个 Python 版本。

#### MacPorts

可以使用 [MacPorts](https://www.macports.org/) 在运行 macOS 的计算机上安装 GeoDjango 的前置条件。由于 MacPorts 仍然从源码构建软件，因此需要 [Xcode](https://developer.apple.com/xcode/)。

摘要：

```bash
$ sudo port install postgresql15-server
$ sudo port install geos
$ sudo port install proj6
$ sudo port install postgis3
$ sudo port install gdal
```

> **备注**
>
> 你还需要修改 `.profile` 中的 `PATH`，以便可以从命令行访问 MacPorts 程序：
>
> ```bash
> export PATH=/opt/local/bin:/opt/local/lib/postgresql15/bin
> ```
>
> 此外，添加 `DYLD_FALLBACK_LIBRARY_PATH` 配置，以便 Python 能够找到这些库：
>
> ```bash
> export DYLD_FALLBACK_LIBRARY_PATH=/opt/local/lib:/opt/local/lib/postgresql15
> ```

### Windows

为了在 Windows 上安装 GeoDjango，请按顺序依次完成以下各节。在本教程中，我们将安装每个应用的 64 位版本。

#### Python

安装 64 位版本的 Python。更多信息请参见[安装 Python](../../../../howto/windows/index.md)。

#### PostgreSQL

从 [EnterpriseDB](https://www.enterprisedb.com) 网站下载最新的 [PostgreSQL 15.x 安装程序](https://www.enterprisedb.com/downloads/postgres-postgresql-downloads)。下载后运行安装程序，按照屏幕上的指引操作，并保留默认选项，除非你清楚更改它们的后果。

> **备注**
>
> PostgreSQL 安装程序会创建一个新的 `postgres` 数据库超级用户。系统会提示你设置一次 password——请务必记住它！

安装程序完成后，它会询问是否“Launch Stack Builder at exit?”——请保持勾选，因为安装 [PostGIS](#postgisasb) 需要它。

> **备注**
>
> 如果安装成功，PostgreSQL 服务器会作为 Windows 服务在每次系统启动时于后台运行。会创建一个 PostgreSQL 15 开始菜单组，其中包含 Application Stack Builder（ASB）以及“SQL Shell”的快捷方式，后者会启动一个 `psql` 命令窗口。

#### PostGIS

在 Stack Builder 中（要在安装程序之外运行，请依次点击 开始 ‣ PostgreSQL 15 ‣ Application Stack Builder），从下拉菜单中选择端口 5432 上的 PostgreSQL 15 (x64) 并点击下一步。展开 Categories ‣ Spatial Extensions 菜单树，为 PostgreSQL 15 选择 PostGIS X.Y。

点击下一步后，系统会提示你确认所选软件包和“Download directory”。再次点击下一步，这会下载 PostGIS，然后会要求你点击下一步以开始 PostGIS 安装程序。安装过程中选择默认选项。安装过程包含四个是/否对话框，四个的默认选项都是“No”。

#### OSGeo4W

[OSGeo4W 安装程序](https://trac.osgeo.org/osgeo4w/)帮助安装 GeoDjango 所需的 PROJ、GDAL 和 GEOS 库。首先，下载 [OSGeo4W 安装程序](https://trac.osgeo.org/osgeo4w/)并运行它。选择 Express Web-GIS Install 并点击下一步。在“Select Packages”列表中，确保选中 GDAL。如果还有其他软件包默认被启用，GeoDjango 并不需要它们，可以放心取消勾选。点击下一步并接受许可协议后，软件包会被自动下载并安装，之后你就可以退出安装程序了。

#### 修改 Windows 环境

要使用 GeoDjango，你需要把你的 OSGeo4W 目录添加到 Windows 系统的 `Path` 中，并创建 `GDAL_DATA` 和 `PROJ_LIB` 环境变量。下面这组命令可以在 `cmd.exe` 中执行，用来完成这些设置。完成后请重启设备，以便新的环境变量被识别：

```bat
set OSGEO4W_ROOT=C:\OSGeo4W
set GDAL_DATA=%OSGEO4W_ROOT%\apps\gdal\share\gdal
set PROJ_LIB=%OSGEO4W_ROOT%\share\proj
set PATH=%PATH%;%OSGEO4W_ROOT%\bin
reg ADD "HKLM\SYSTEM\CurrentControlSet\Control\Session Manager\Environment" /v Path /t REG_EXPAND_SZ /f /d "%PATH%"
reg ADD "HKLM\SYSTEM\CurrentControlSet\Control\Session Manager\Environment" /v GDAL_DATA /t REG_EXPAND_SZ /f /d "%GDAL_DATA%"
reg ADD "HKLM\SYSTEM\CurrentControlSet\Control\Session Manager\Environment" /v PROJ_LIB /t REG_EXPAND_SZ /f /d "%PROJ_LIB%"
```

> **备注**
>
> 执行这些命令需要管理员权限。为此，请以管理员身份运行命令提示符并输入上面的命令。你需要注销并重新登录，设置才会生效。

> **备注**
>
> 如果你自定义了 OSGeo4W 的安装目录，那么你需要相应地修改 `OSGEO4W_ROOT` 变量。

#### 安装 Django 并设置数据库

在你的系统上[安装 Django](../../../../topics/install/index.md#installing-official-release)。建议你为每个创建的项目建立一个[虚拟环境](https://docs.python.org/3/tutorial/venv.html)。

#### psycopg

`psycopg` Python 模块提供了 Python 与 PostgreSQL 数据库之间的接口。`psycopg` 可以在你的 Python 虚拟环境中通过 pip 安装：

```doscon
...\> py -m pip install psycopg
```

脚注

[[1](#id5)] GeoDjango 使用 `ctypes.util` 中的 [`find_library()`](https://docs.python.org/3/library/ctypes.html#ctypes.util.find_library) 例程来定位共享库。
