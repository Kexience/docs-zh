---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/gis/install/geolibs/
source_hash: sha256:7e77e0e966cbecffc2726335b188d19a77894b2961bde1d247fd7b726ea89e80
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 安装地理空间库

## 地理空间库

GeoDjango 使用和/或提供以下开源地理空间库的接口：

| 程序 | 描述 | 是否必需 | 支持的版本 |
|---|---|---|---|
| [GEOS](../../geos/index.md#geos-overview) | 几何引擎开源版（Geometry Engine Open Source） | 是 | 3.14、3.13、3.12、3.11、3.10 |
| [PROJ](https://proj.org/) | 地图投影库 | 是（仅 PostgreSQL 和 SQLite） | 9.x、8.x、7.x、6.x |
| [GDAL](../../gdal/index.md#gdal-overview) | 地理空间数据抽象库 | 是 | 3.13、3.12、3.11、3.10、3.9、3.8、3.7、3.6、3.5、3.4、3.3 |
| [GeoIP](../../geoip2/index.md#geoip2-overview) | 基于 IP 的地理定位库 | 否 | 2 |
| [PostGIS](https://postgis.net/) | PostgreSQL 的空间扩展 | 是（仅 PostgreSQL） | 3.6、3.5、3.4、3.3、3.2 |
| [SpatiaLite](https://www.gaia-gis.it/gaia-sins/) | SQLite 的空间扩展 | 是（仅 SQLite） | 5.1、5.0、4.3 |

请注意，这些库更旧或更新的版本*或许*也能与 GeoDjango 完全兼容。效果可能因人而异。

> **备注**
>
> GeoDjango 对 GEOS、GDAL 和 GeoIP 的接口可以独立于 Django 使用。换言之，不需要数据库或配置文件——像平常那样从 [`django.contrib.gis`](../../index.md#module-django.contrib.gis) 导入即可。

在 Debian/Ubuntu 上，建议安装以下软件包，它们会直接或通过依赖关系安装所需的地理空间库：

```console
$ sudo apt-get install binutils libproj-dev gdal-bin
```

如果你使用 [macOS](../index.md#macos) 或 [Windows](../index.md#windows)，也请查阅对应平台的说明。

## 从源码构建

在 UNIX 和 GNU/Linux 系统上从源码安装时，请仔细遵循安装说明，并按给定顺序安装这些库。如果使用 MySQL 或 Oracle 作为空间数据库，则只需要 GEOS。

> **备注**
>
> 在 Linux 平台上，安装每个库之后可能需要运行 `ldconfig` 命令。例如：
>
> ```bash
> $ sudo make install
> $ sudo ldconfig
> ```

> **备注**
>
> macOS 用户必须安装 [Xcode](https://developer.apple.com/xcode/) 才能从源码编译软件。

### GEOS

GEOS 是一个用于执行几何运算的 C++ 库，也是 GeoDjango 默认使用的内部几何表示（它支撑着“惰性”几何）。具体来说，C API 库（例如 `libgeos_c.so`）由 Python 通过 ctypes 直接调用。

首先，从 GEOS 网站下载 GEOS 并解包源码归档文件：

```bash
$ wget https://download.osgeo.org/geos/geos-X.Y.Z.tar.bz2
$ tar xjf geos-X.Y.Z.tar.bz2
```

然后进入 GEOS 目录，创建 `build` 文件夹，并进入其中：

```bash
$ cd geos-X.Y.Z
$ mkdir build
$ cd build
```

接着构建并安装该软件包：

```bash
$ cmake -DCMAKE_BUILD_TYPE=Release ..
$ cmake --build .
$ sudo cmake --build . --target install
```

#### 疑难解答

##### 找不到 GEOS 库

当 GeoDjango 找不到 GEOS 时，会抛出这个错误：

```text
ImportError: Could not find the GEOS library (tried "geos_c"). Try setting GEOS_LIBRARY_PATH in your settings.
```

最常见的解决办法是正确配置你的[库环境设置](../index.md#libsettings)，*或者*在配置中设置 [GEOS_LIBRARY_PATH](#geoslibrarypath)。

如果使用的是 GEOS 的二进制软件包（例如在 Ubuntu 上），你可能需要[安装 binutils](../index.md#binutils)。

##### `GEOS_LIBRARY_PATH`

如果你的 GEOS 库位于非标准位置，或者你不想修改系统的库路径，那么可以在 Django 配置文件中添加 [`GEOS_LIBRARY_PATH`](../../geos/index.md#std-setting-GEOS_LIBRARY_PATH) 配置，值为 GEOS C 库的完整路径。例如：

```bash
GEOS_LIBRARY_PATH = '/home/bob/local/lib/libgeos_c.so'
```

> **备注**
>
> 该配置必须是 **C** 共享库的*完整*路径；换言之，你要用 `libgeos_c.so`，而不是 `libgeos.so`。

另见[我的日志里充满了与 GEOS 相关的错误](../../geos/index.md#geos-exceptions-in-logfile)。

### PROJ

[PROJ](https://proj.org/) 是一个把地理空间数据转换到不同坐标参考系统的库。

首先，下载 PROJ 源代码：

```bash
$ wget https://download.osgeo.org/proj/proj-X.Y.Z.tar.gz
```

……以及基准面平移文件（对 PROJ < 7.x 请下载 `proj-datumgrid-X.Y.tar.gz`）[[1]](#id8)：

```bash
$ wget https://download.osgeo.org/proj/proj-data-X.Y.tar.gz
```

接下来，解包源码归档文件，并把基准面平移文件解压到 `data` 子目录中。这一步必须在配置*之前*完成：

```bash
$ tar xzf proj-X.Y.Z.tar.gz
$ cd proj-X.Y.Z/data
$ tar xzf ../../proj-data-X.Y.tar.gz
$ cd ../..
```

对于 PROJ 9.x 及更高版本，发行版只支持使用 `CMake` 构建（参见 [PROJ RFC-7](https://proj.org/community/rfc/rfc-7.html#rfc7)）。

要使用 `CMake` 构建，请确保你的系统满足[构建要求](https://proj.org/install.html#build-requirements)。然后在 PROJ 目录中创建 `build` 文件夹并进入其中：

```bash
$ cd proj-X.Y.Z
$ mkdir build
$ cd build
```

最后，配置、编译并安装 PROJ：

```bash
$ cmake ..
$ cmake --build .
$ sudo cmake --build . --target install
```

### GDAL

[GDAL](https://gdal.org/) 是一个出色的开源地理空间库，支持读取大多数矢量和栅格空间数据格式。目前，GeoDjango 只支持 [GDAL 的矢量数据](../../gdal/index.md#gdal-vector-data)能力 [[2]](#id9)。在构建 GDAL 之前，应当先安装 [GEOS](#geosbuild) 和 [PROJ](#proj4)。

首先下载最新的 GDAL 发行版本并解包归档文件：

```bash
$ wget https://download.osgeo.org/gdal/X.Y.Z/gdal-X.Y.Z.tar.gz
$ tar xzf gdal-X.Y.Z.tar.gz
```

对于 GDAL 3.6.x 及更高版本，发行版只支持使用 `CMake` 构建。要使用 `CMake` 构建，请在 GDAL 目录中创建 `build` 文件夹并进入其中：

```bash
$ cd gdal-X.Y.Z
$ mkdir build
$ cd build
```

最后，配置、编译并安装 GDAL：

```bash
$ cmake -DCMAKE_BUILD_TYPE=Release ..
$ cmake --build .
$ sudo cmake --build . --target install
```

如果你遇到任何问题，请参阅下面的疑难解答一节以获取建议和解决方案。

#### 疑难解答

##### 找不到 GDAL 库

当 GeoDjango 找不到 GDAL 库时，请配置你的[库环境设置](../index.md#libsettings)，*或者*在配置中设置 [GDAL_LIBRARY_PATH](#gdallibrarypath)。

##### `GDAL_LIBRARY_PATH`

如果你的 GDAL 库位于非标准位置，或者你不想修改系统的库路径，那么可以在 Django 配置文件中添加 [`GDAL_LIBRARY_PATH`](../../gdal/index.md#std-setting-GDAL_LIBRARY_PATH) 配置，值为 GDAL 库的完整路径。例如：

```bash
GDAL_LIBRARY_PATH = '/home/sue/local/lib/libgdal.so'
```

脚注

[[1](#id4)] 基准面平移文件用于与某些投影之间进行数据转换。例如，[谷歌投影（900913 或 3857）](https://spatialreference.org/ref/epsg/3857/)的 PROJ 字符串需要只在额外的基准面平移文件中提供的 `null` 网格文件。现在安装这些平移文件，比以后调试它们缺失所导致的问题要容易得多。[[2](#id5)] 具体来说，GeoDjango 提供了对 [OGR](https://gdal.org/user/vector_data_model.html) 库的支持，它是 GDAL 的一个组件。
