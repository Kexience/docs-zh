---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/gis/install/spatialite/
source_hash: sha256:d26a624ff00b68014690d8028133c7593b2c39f137a90199bf3e3e397ee4f495
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 安装 SpatiaLite

[SpatiaLite](https://www.gaia-gis.it/fossil/libspatialite/index) 为 SQLite 增加了空间支持，把它变成了一个功能完备的空间数据库。

首先，检查你是否可以从系统软件包或二进制文件中安装 SpatiaLite。

例如，在打包了 SpatiaLite 4.3+ 的基于 Debian 的发行版上，尝试安装 `libsqlite3-mod-spatialite` 软件包。对于更早的发行版，请安装 `spatialite-bin`。

对于 macOS，请遵循[下面的说明](#spatialite-macos)。

对于 Windows，你可以在 [Gaia-SINS](https://www.gaia-gis.it/gaia-sins/) 主页上找到二进制文件。

无论如何，你总是可以[从源码安装](#spatialite-source)。

## 从源码安装

在构建 SpatiaLite 之前，应当先安装 [GEOS 和 PROJ](../geolibs/index.md)。

### SQLite

首先检查 SQLite 是否编译了 [R*Tree 模块](https://www.sqlite.org/rtree.html)。运行 sqlite3 命令行界面并输入以下查询：

```sqlite3
sqlite> CREATE VIRTUAL TABLE testrtree USING rtree(id,minX,maxX,minY,maxY);
```

如果你得到错误，就必须从源码重新编译 SQLite。否则，跳过本节。

要从源码安装，请从 [SQLite 下载页面](https://www.sqlite.org/download.html)下载最新的 amalgamation 源码归档文件，并解压：

```bash
$ wget https://www.sqlite.org/YYYY/sqlite-amalgamation-XXX0000.zip
$ unzip sqlite-amalgamation-XXX0000.zip
$ cd sqlite-amalgamation-XXX0000
```

接下来，运行 `configure` 脚本——不过需要自定义 `CFLAGS` 环境变量，以便让 SQLite 知道要构建 R*Tree 模块：

```bash
$ CFLAGS="-DSQLITE_ENABLE_RTREE=1" ./configure
$ make
$ sudo make install
$ cd ..
```

### SpatiaLite 库（`libspatialite`）

从[下载页面](https://www.gaia-gis.it/gaia-sins/libspatialite-sources/)获取最新的 SpatiaLite 库源码包：

```bash
$ wget https://www.gaia-gis.it/gaia-sins/libspatialite-sources/libspatialite-X.Y.Z.tar.gz
$ tar xaf libspatialite-X.Y.Z.tar.gz
$ cd libspatialite-X.Y.Z
$ ./configure
$ make
$ sudo make install
```

> **备注**
>
> 对于从源码构建的 macOS 用户，SpatiaLite 库*和*工具都需要配置 `target`：
>
> ```bash
> $ ./configure --target=macosx
> ```

## macOS 专用说明

要安装 SpatiaLite 库和工具，macOS 用户可以使用 [Homebrew](https://brew.sh/)。

### Homebrew

[Homebrew](https://brew.sh/) 会代你处理所有与 SpatiaLite 相关的软件包，包括 SQLite、SpatiaLite、PROJ 和 GEOS。像这样安装它们：

```bash
$ brew update
$ brew install spatialite-tools
$ brew install gdal
```

最后，为了让 GeoDjango 能够找到 SpatiaLite 库，请把 `SPATIALITE_LIBRARY_PATH` 配置项设置为其路径。该路径位于你的 brew 安装路径中，你可以用以下命令查看：

```console
$ brew --prefix
/opt/homebrew
```

使用这个 brew 安装路径，可以像这样构造完整路径：

```python
SPATIALITE_LIBRARY_PATH = "/opt/homebrew/lib/mod_spatialite.dylib"
```
