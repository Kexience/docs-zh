---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/gis/tutorial/
source_hash: sha256:0d3d66d48b5e5871c46dda115f25cb28d779c0f1847a73b18949b46853b98083
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# GeoDjango 教程

## 简介

GeoDjango 是 Django 内置的 contrib 模块，它把 Django 变成了一个世界级的地理 Web 框架。GeoDjango 力求尽可能简单地创建地理 Web 应用，例如基于位置的服务。它的特性包括：

- 用于 [OGC](https://www.ogc.org/) 几何和栅格数据的 Django 模型字段。
- 对 Django ORM 的扩展，用于查询和操作空间数据。
- 用于 GIS 几何和栅格操作、以及处理不同格式数据的松散耦合高层 Python 接口。
- 在管理后台中编辑几何字段。

本教程假定你熟悉 Django；因此，如果你完全是 Django 新手，请先阅读[常规教程](../../../../intro/tutorial01/index.md)以熟悉 Django。

> **备注**
>
> GeoDjango 在 Django 的要求之外还有额外要求——更多细节请参阅[安装文档](../install/index.md)。

本教程将引导你创建一个用于查看[世界边界](https://web.archive.org/web/20240123190237/https://thematicmapping.org/downloads/world_borders.php)的地理 Web 应用。[[1]](#id11) 本教程中使用的部分代码取自和/或受到 [GeoDjango 基础应用](https://code.google.com/archive/p/geodjango-basic-apps)项目的启发。[[2]](#id12)

> **备注**
>
> 请按顺序依次阅读教程各节，以获得分步说明。

## 准备工作

### 创建空间数据库

通常不需要特殊的设置，因此你可以像为任何其他项目那样创建数据库。我们为部分数据库提供了一些提示：

- [安装 PostGIS](../install/postgis/index.md)
- [安装 SpatiaLite](../install/spatialite/index.md)

### 创建新项目

使用标准的 `django-admin` 脚本创建一个名为 `geodjango` 的项目：

**Linux/macOS**

```console
$ django-admin startproject geodjango
```

**Windows**

```text
...\> django-admin startproject geodjango
```

这会初始化一个新项目。现在，在 `geodjango` 项目内创建一个 `world` Django 应用：

**Linux/macOS**

```console
$ cd geodjango
$ python manage.py startapp world
```

**Windows**

```text
...\> cd geodjango
...\> py manage.py startapp world
```

### 配置 `settings.py`

`geodjango` 项目的配置存储在 `geodjango/settings.py` 文件中。编辑数据库连接配置以匹配你的环境：

```python
DATABASES = {
    "default": {
        "ENGINE": "django.contrib.gis.db.backends.postgis",
        "NAME": "geodjango",
        "USER": "geo",
    },
}
```

此外，修改 [`INSTALLED_APPS`](../../../settings/index.md#std-setting-INSTALLED_APPS) 配置，加入 [`django.contrib.admin`](../../admin/index.md#module-django.contrib.admin)、[`django.contrib.gis`](../index.md#module-django.contrib.gis) 和 `world`（你刚创建的应用）：

```python
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "django.contrib.gis",
    "world",
]
```

## 地理数据

### 世界边界

世界边界数据可以在这个 [zip 文件](https://web.archive.org/web/20231220150759/https://thematicmapping.org/downloads/TM_WORLD_BORDERS-0.3.zip)中获取。在 `world` 应用中创建一个 `data` 目录，下载世界边界数据并解压。在 GNU/Linux 平台上，使用以下命令：

**Linux/macOS**

```console
$ mkdir world/data
$ cd world/data
$ wget https://web.archive.org/web/20231220150759/https://thematicmapping.org/downloads/TM_WORLD_BORDERS-0.3.zip
$ unzip TM_WORLD_BORDERS-0.3.zip
$ cd ../..
```

**Windows**

```text
...\> mkdir world\data
...\> cd world\data
...\> wget https://web.archive.org/web/20231220150759/https://thematicmapping.org/downloads/TM_WORLD_BORDERS-0.3.zip
...\> unzip TM_WORLD_BORDERS-0.3.zip
...\> cd ..\..
```

世界边界 ZIP 文件包含一组数据文件，统称为 [ESRI Shapefile](https://en.wikipedia.org/wiki/Shapefile)，它是最流行的地理空间数据格式之一。解压后，世界边界数据集包含以下扩展名的文件：

- `.shp`：保存世界边界几何的矢量数据。
- `.shx`：存储在 `.shp` 中的几何的空间索引文件。
- `.dbf`：用于保存非几何属性数据（例如整数和字符字段）的数据库文件。
- `.prj`：包含存储在 shapefile 中的地理数据的空间参考信息。

### 使用 `ogrinfo` 检查空间数据

GDAL 的 `ogrinfo` 工具允许检查 shapefile 或其他矢量数据源的元数据：

**Linux/macOS**

```console
$ ogrinfo world/data/TM_WORLD_BORDERS-0.3.shp
INFO: Open of `world/data/TM_WORLD_BORDERS-0.3.shp'
      using driver `ESRI Shapefile' successful.
1: TM_WORLD_BORDERS-0.3 (Polygon)
```

**Windows**

```text
...\> ogrinfo world\data\TM_WORLD_BORDERS-0.3.shp
INFO: Open of `world/data/TM_WORLD_BORDERS-0.3.shp'
      using driver `ESRI Shapefile' successful.
1: TM_WORLD_BORDERS-0.3 (Polygon)
```

`ogrinfo` 告诉我们该 shapefile 只有一个图层，并且该图层包含多边形数据。要了解更多信息，我们将指定图层名称并使用 `-so` 选项来只获取重要的摘要信息：

**Linux/macOS**

```console
$ ogrinfo -so world/data/TM_WORLD_BORDERS-0.3.shp TM_WORLD_BORDERS-0.3
INFO: Open of `world/data/TM_WORLD_BORDERS-0.3.shp'
      using driver `ESRI Shapefile' successful.

Layer name: TM_WORLD_BORDERS-0.3
Metadata:
  DBF_DATE_LAST_UPDATE=2008-07-30
Geometry: Polygon
Feature Count: 246
Extent: (-180.000000, -90.000000) - (180.000000, 83.623596)
Layer SRS WKT:
GEOGCRS["WGS 84",
    DATUM["World Geodetic System 1984",
        ELLIPSOID["WGS 84",6378137,298.257223563,
            LENGTHUNIT["metre",1]]],
    PRIMEM["Greenwich",0,
        ANGLEUNIT["degree",0.0174532925199433]],
    CS[ellipsoidal,2],
        AXIS["latitude",north,
            ORDER[1],
            ANGLEUNIT["degree",0.0174532925199433]],
        AXIS["longitude",east,
            ORDER[2],
            ANGLEUNIT["degree",0.0174532925199433]],
    ID["EPSG",4326]]
Data axis to CRS axis mapping: 2,1
FIPS: String (2.0)
ISO2: String (2.0)
ISO3: String (3.0)
UN: Integer (3.0)
NAME: String (50.0)
AREA: Integer (7.0)
POP2005: Integer64 (10.0)
REGION: Integer (3.0)
SUBREGION: Integer (3.0)
LON: Real (8.3)
LAT: Real (7.3)
```

**Windows**

```text
...\> ogrinfo -so world\data\TM_WORLD_BORDERS-0.3.shp TM_WORLD_BORDERS-0.3
INFO: Open of `world/data/TM_WORLD_BORDERS-0.3.shp'
      using driver `ESRI Shapefile' successful.

Layer name: TM_WORLD_BORDERS-0.3
Metadata:
  DBF_DATE_LAST_UPDATE=2008-07-30
Geometry: Polygon
Feature Count: 246
Extent: (-180.000000, -90.000000) - (180.000000, 83.623596)
Layer SRS WKT:
GEOGCRS["WGS 84",
    DATUM["World Geodetic System 1984",
        ELLIPSOID["WGS 84",6378137,298.257223563,
            LENGTHUNIT["metre",1]]],
    PRIMEM["Greenwich",0,
        ANGLEUNIT["degree",0.0174532925199433]],
    CS[ellipsoidal,2],
        AXIS["latitude",north,
            ORDER[1],
            ANGLEUNIT["degree",0.0174532925199433]],
        AXIS["longitude",east,
            ORDER[2],
            ANGLEUNIT["degree",0.0174532925199433]],
    ID["EPSG",4326]]
Data axis to CRS axis mapping: 2,1
FIPS: String (2.0)
ISO2: String (2.0)
ISO3: String (3.0)
UN: Integer (3.0)
NAME: String (50.0)
AREA: Integer (7.0)
POP2005: Integer64 (10.0)
REGION: Integer (3.0)
SUBREGION: Integer (3.0)
LON: Real (8.3)
LAT: Real (7.3)
```

这些详细的摘要信息告诉我们该图层中要素的数量（246）、数据的地理范围、空间参考系统（“SRS WKT”），以及每个属性字段的类型信息。例如，`FIPS: String (2.0)` 表示 `FIPS` 字符字段的最大长度为 2。类似地，`LON: Real (8.3)` 是一个浮点字段，最多容纳 8 位数字、保留三位小数。

## 地理模型

### 定义地理模型

既然你已经用 `ogrinfo` 检查了数据集，现在创建一个 GeoDjango 模型来表示这些数据：

```python
from django.contrib.gis.db import models

class WorldBorder(models.Model):
    # Regular Django fields corresponding to the attributes in the
    # world borders shapefile.
    name = models.CharField(max_length=50)
    area = models.IntegerField()
    pop2005 = models.IntegerField("Population 2005")
    fips = models.CharField("FIPS Code", max_length=2, null=True)
    iso2 = models.CharField("2 Digit ISO", max_length=2)
    iso3 = models.CharField("3 Digit ISO", max_length=3)
    un = models.IntegerField("United Nations Code")
    region = models.IntegerField("Region Code")
    subregion = models.IntegerField("Sub-Region Code")
    lon = models.FloatField()
    lat = models.FloatField()

    # GeoDjango-specific: a geometry field (MultiPolygonField)
    mpoly = models.MultiPolygonField()

    # Returns the string representation of the model.
    def __str__(self):
        return self.name
```

注意，`models` 模块是从 `django.contrib.gis.db` 导入的。

几何字段的默认空间参考系统是 WGS84（意味着 [SRID](https://en.wikipedia.org/wiki/SRID) 为 4326）——换言之，字段坐标是以度为单位的经度、纬度对。要使用不同的坐标系统，请用 `srid` 参数设置几何字段的 SRID。请使用表示该坐标系统 EPSG 代码的整数。

### 运行 `migrate`

定义模型之后，你需要把它与数据库同步。首先，创建一个数据库迁移：

**Linux/macOS**

```console
$ python manage.py makemigrations
Migrations for 'world':
  world/migrations/0001_initial.py:
    + Create model WorldBorder
```

**Windows**

```text
...\> py manage.py makemigrations
Migrations for 'world':
  world/migrations/0001_initial.py:
    + Create model WorldBorder
```

我们来看一下将为 `WorldBorder` 模型生成表的 SQL：

**Linux/macOS**

```console
$ python manage.py sqlmigrate world 0001
```

**Windows**

```text
...\> py manage.py sqlmigrate world 0001
```

该命令应当产生以下输出：

```sql
BEGIN;
--
-- Create model WorldBorder
--
CREATE TABLE "world_worldborder" (
    "id" bigint NOT NULL PRIMARY KEY GENERATED BY DEFAULT AS IDENTITY,
    "name" varchar(50) NOT NULL,
    "area" integer NOT NULL,
    "pop2005" integer NOT NULL,
    "fips" varchar(2) NOT NULL,
    "iso2" varchar(2) NOT NULL,
    "iso3" varchar(3) NOT NULL,
    "un" integer NOT NULL,
    "region" integer NOT NULL,
    "subregion" integer NOT NULL,
    "lon" double precision NOT NULL,
    "lat" double precision NOT NULL
    "mpoly" geometry(MULTIPOLYGON,4326) NOT NULL
)
;
CREATE INDEX "world_worldborder_mpoly_id" ON "world_worldborder" USING GIST ("mpoly");
COMMIT;
```

如果这看起来没问题，就运行 [`migrate`](../../../django-admin/index.md#django-admin-migrate) 在数据库中创建该表：

**Linux/macOS**

```console
$ python manage.py migrate
Operations to perform:
  Apply all migrations: admin, auth, contenttypes, sessions, world
Running migrations:
  ...
  Applying world.0001_initial... OK
```

**Windows**

```text
...\> py manage.py migrate
Operations to perform:
  Apply all migrations: admin, auth, contenttypes, sessions, world
Running migrations:
  ...
  Applying world.0001_initial... OK
```

## 导入空间数据

本节将向你展示如何通过 GeoDjango 模型，使用 [LayerMapping 数据导入工具](../layermapping/index.md)把世界边界 shapefile 导入数据库。

把数据导入空间数据库有许多不同的方式——除了 GeoDjango 内置的工具之外，你也可以使用以下工具：

- [ogr2ogr](https://gdal.org/programs/ogr2ogr.html)：随 GDAL 提供的命令行工具，可以把许多矢量数据格式导入 PostGIS、MySQL 和 Oracle 数据库。
- [shp2pgsql](https://postgis.net/docs/using_postgis_dbmanagement.html#shp2pgsql_usage)：随 PostGIS 提供的工具，用于把 ESRI shapefile 导入 PostGIS。

### GDAL 接口

前面你使用 `ogrinfo` 检查了世界边界 shapefile 的内容。GeoDjango 还包含一个对 GDAL 强大 OGR 库的 Pythonic 接口，它可以处理 OGR 支持的所有矢量数据源。

首先，启动 Django shell：

**Linux/macOS**

```console
$ python manage.py shell
```

**Windows**

```text
...\> py manage.py shell
```

如果你在教程前面下载了[世界边界](#worldborders)数据，那么你可以使用 Python 的 [`pathlib.Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path) 确定它的路径：

```pycon
>>> from pathlib import Path
>>> import world
>>> world_shp = Path(world.__file__).resolve().parent / "data" / "TM_WORLD_BORDERS-0.3.shp"
```

现在，使用 GeoDjango 的 [`DataSource`](../gdal/index.md#django.contrib.gis.gdal.DataSource) 接口打开世界边界 shapefile：

```pycon
>>> from django.contrib.gis.gdal import DataSource
>>> ds = DataSource(world_shp)
>>> print(ds)
/ ... /geodjango/world/data/TM_WORLD_BORDERS-0.3.shp (ESRI Shapefile)
```

数据源对象可以包含不同的地理空间要素图层；不过 shapefile 只允许有一个图层：

```pycon
>>> print(len(ds))
1
>>> lyr = ds[0]
>>> print(lyr)
TM_WORLD_BORDERS-0.3
```

你可以查看该图层的几何类型以及它包含多少要素：

```pycon
>>> print(lyr.geom_type)
Polygon
>>> print(len(lyr))
246
```

> **备注**
>
> 遗憾的是，shapefile 数据格式在几何类型方面无法做到更精确。这个 shapefile 和许多其他 shapefile 一样，实际上包含的是 `MultiPolygon` 几何，而不是 Polygon。在模型中使用更通用的字段类型很重要：GeoDjango 的 `MultiPolygonField` 会接受 `Polygon` 几何，但 `PolygonField` 不会接受 `MultiPolygon` 类型的几何。这就是上面定义的 `WorldBorder` 模型使用 `MultiPolygonField` 的原因。

[`Layer`](../gdal/index.md#django.contrib.gis.gdal.Layer) 还可能关联有一个空间参考系统。如果有，`srs` 属性会返回一个 [`SpatialReference`](../gdal/index.md#django.contrib.gis.gdal.SpatialReference) 对象：

```pycon
>>> srs = lyr.srs
>>> print(srs)
GEOGCS["WGS 84",
DATUM["WGS_1984",
    SPHEROID["WGS 84",6378137,298.257223563,
        AUTHORITY["EPSG","7030"]],
    AUTHORITY["EPSG","6326"]],
PRIMEM["Greenwich",0,
    AUTHORITY["EPSG","8901"]],
UNIT["degree",0.0174532925199433,
    AUTHORITY["EPSG","9122"]],
AXIS["Latitude",NORTH],
AXIS["Longitude",EAST],
AUTHORITY["EPSG","4326"]]
>>> srs.proj  # PROJ representation
'+proj=longlat +datum=WGS84 +no_defs'
```

这个 shapefile 使用的是流行的 WGS84 空间参考系统——换言之，数据使用以度为单位的经度、纬度对。

此外，shapefile 还支持可能包含额外数据的属性字段。下面是 World Borders 图层上的字段：

```pycon
>>> print(lyr.fields)
['FIPS', 'ISO2', 'ISO3', 'UN', 'NAME', 'AREA', 'POP2005', 'REGION', 'SUBREGION', 'LON', 'LAT']
```

下面的代码可以让你检查与每个字段关联的 OGR 类型（例如整数或字符串）：

```pycon
>>> [fld.__name__ for fld in lyr.field_types]
['OFTString', 'OFTString', 'OFTString', 'OFTInteger', 'OFTString', 'OFTInteger', 'OFTInteger64', 'OFTInteger', 'OFTInteger', 'OFTReal', 'OFTReal']
```

你可以迭代图层中的每个要素，并从要素的几何（通过 `geom` 属性访问）以及要素的属性字段（其**值**通过 `get()` 方法访问）中提取信息：

```pycon
>>> for feat in lyr:
...     print(feat.get("NAME"), feat.geom.num_points)
...
Guernsey 18
Jersey 26
South Georgia South Sandwich Islands 338
Taiwan 363
```

[`Layer`](../gdal/index.md#django.contrib.gis.gdal.Layer) 对象可以切片：

```pycon
>>> lyr[0:2]
[<django.contrib.gis.gdal.feature.Feature object at 0x2f47690>, <django.contrib.gis.gdal.feature.Feature object at 0x2f47650>]
```

也可以通过要素 ID 获取单个要素：

```pycon
>>> feat = lyr[234]
>>> print(feat.get("NAME"))
San Marino
```

边界几何可以导出为 WKT 和 GeoJSON：

```pycon
>>> geom = feat.geom
>>> print(geom.wkt)
POLYGON ((12.415798 43.957954,12.450554 ...
>>> print(geom.json)
{ "type": "Polygon", "coordinates": [ [ [ 12.415798, 43.957954 ], [ 12.450554, 43.979721 ], ...
```

### `LayerMapping`

要导入数据，请在 Python 脚本中使用 `LayerMapping`。在 `world` 应用中创建一个名为 `load.py` 的文件，内容如下：

```python
from pathlib import Path
from django.contrib.gis.utils import LayerMapping
from .models import WorldBorder

world_mapping = {
    "fips": "FIPS",
    "iso2": "ISO2",
    "iso3": "ISO3",
    "un": "UN",
    "name": "NAME",
    "area": "AREA",
    "pop2005": "POP2005",
    "region": "REGION",
    "subregion": "SUBREGION",
    "lon": "LON",
    "lat": "LAT",
    "mpoly": "MULTIPOLYGON",
}

world_shp = Path(__file__).resolve().parent / "data" / "TM_WORLD_BORDERS-0.3.shp"

def run(verbose=True):
    lm = LayerMapping(WorldBorder, world_shp, world_mapping, transform=False)
    lm.save(strict=True, verbose=verbose)
```

关于这段代码的几点说明：

- `world_mapping` 字典中的每个键都对应 `WorldBorder` 模型中的一个字段。值是数据将从其中加载的 shapefile 字段名。
- 几何字段的键 `mpoly` 是 `MULTIPOLYGON`，即 GeoDjango 将导入该字段所用的几何类型。即使是 shapefile 中的简单多边形，在插入数据库之前也会被自动转换为集合。
- shapefile 的路径不是绝对路径——换言之，如果你把 `world` 应用（连同 `data` 子目录）移动到其他位置，脚本仍然可用。
- `transform` 关键字被设为 `False`，因为 shapefile 中的数据不需要转换——它已经是 WGS84（SRID=4326）。

之后，从 `geodjango` 项目目录启动 Django shell：

**Linux/macOS**

```console
$ python manage.py shell
```

**Windows**

```text
...\> py manage.py shell
```

接下来，导入 `load` 模块，调用 `run` 例程，观察 `LayerMapping` 完成工作：

```pycon
>>> from world import load
>>> load.run()
```

### 试试 `ogrinspect`

现在你已经了解了如何定义地理模型并使用 [LayerMapping 数据导入工具](../layermapping/index.md)导入数据，还可以使用 [`ogrinspect`](../commands/index.md#django-admin-ogrinspect) 管理命令进一步自动化这个过程。[`ogrinspect`](../commands/index.md#django-admin-ogrinspect) 命令会内省 GDAL 支持的矢量数据源（例如 shapefile），并自动生成模型定义和 `LayerMapping` 字典。

该命令的一般用法如下：

**Linux/macOS**

```console
$ python manage.py ogrinspect [options] <data_source> <model_name> [options]
```

**Windows**

```text
...\> py manage.py ogrinspect [options] <data_source> <model_name> [options]
```

`data_source` 是 GDAL 支持的数据源的路径，`model_name` 是用于模型的名称。可以使用命令行选项进一步定义模型的生成方式。

例如，下面的命令几乎可以自动重现上面创建的 `WorldBorder` 模型和映射字典：

**Linux/macOS**

```console
$ python manage.py ogrinspect world/data/TM_WORLD_BORDERS-0.3.shp WorldBorder \
    --srid=4326 --mapping --multi
```

**Windows**

```text
...\> py manage.py ogrinspect world\data\TM_WORLD_BORDERS-0.3.shp WorldBorder \
    --srid=4326 --mapping --multi
```

关于上面给出的命令行选项的几点说明：

- `--srid=4326` 选项设置地理字段的 SRID。
- `--mapping` 选项告诉 `ogrinspect` 同时生成一个供 [`LayerMapping`](../layermapping/index.md#django.contrib.gis.utils.LayerMapping) 使用的映射字典。
- 指定 `--multi` 选项，以便地理字段是 [`MultiPolygonField`](../model-api/index.md#django.contrib.gis.db.models.MultiPolygonField) 而不仅仅是 [`PolygonField`](../model-api/index.md#django.contrib.gis.db.models.PolygonField)。

该命令产生以下输出，可以直接复制到 GeoDjango 应用的 `models.py` 中：

```python
# This is an auto-generated Django model module created by ogrinspect.
from django.contrib.gis.db import models

class WorldBorder(models.Model):
    fips = models.CharField(max_length=2)
    iso2 = models.CharField(max_length=2)
    iso3 = models.CharField(max_length=3)
    un = models.IntegerField()
    name = models.CharField(max_length=50)
    area = models.IntegerField()
    pop2005 = models.IntegerField()
    region = models.IntegerField()
    subregion = models.IntegerField()
    lon = models.FloatField()
    lat = models.FloatField()
    geom = models.MultiPolygonField(srid=4326)

# Auto-generated `LayerMapping` dictionary for WorldBorder model
worldborders_mapping = {
    "fips": "FIPS",
    "iso2": "ISO2",
    "iso3": "ISO3",
    "un": "UN",
    "name": "NAME",
    "area": "AREA",
    "pop2005": "POP2005",
    "region": "REGION",
    "subregion": "SUBREGION",
    "lon": "LON",
    "lat": "LAT",
    "geom": "MULTIPOLYGON",
}
```

## 空间查询

### 空间查找

GeoDjango 为 Django ORM 增加了空间查找。例如，你可以找出 `WorldBorder` 表中包含某个特定点的国家。首先，启动管理 shell：

**Linux/macOS**

```console
$ python manage.py shell
```

**Windows**

```text
...\> py manage.py shell
```

现在，定义一个感兴趣的点 [[3]](#id13)：

```pycon
>>> pnt_wkt = "POINT(-95.3385 29.7245)"
```

`pnt_wkt` 字符串表示经度 -95.3385 度、纬度 29.7245 度的点。该几何采用一种称为 Well Known Text（WKT）的格式，这是开放地理空间联盟（OGC）发布的标准。[[4]](#id14) 导入 `WorldBorder` 模型，并以 `pnt_wkt` 作为参数执行 `contains` 查找：

```pycon
>>> from world.models import WorldBorder
>>> WorldBorder.objects.filter(mpoly__contains=pnt_wkt)
<QuerySet [<WorldBorder: United States>]>
```

在这里，你获取到了一个只包含一个模型实例的 `QuerySet`：美国的边界（这正是你所期望的）。

类似地，你也可以使用 [GEOS 几何对象](../geos/index.md)。下面你可以把 `intersects` 空间查找与 `get` 方法结合使用，从而只获取圣马力诺的 `WorldBorder` 实例，而不是一个查询集：

```pycon
>>> from django.contrib.gis.geos import Point
>>> pnt = Point(12.4604, 43.9420)
>>> WorldBorder.objects.get(mpoly__intersects=pnt)
<WorldBorder: San Marino>
```

`contains` 和 `intersects` 查找只是可用查询的一部分——[GeoDjango 数据库 API](../db-api/index.md)文档有更多内容。

### 自动空间转换

执行空间查询时，如果几何位于不同的坐标系统中，GeoDjango 会自动转换它们。在下面的示例中，坐标将以 [EPSG SRID 32140](https://spatialreference.org/ref/epsg/32140/) 表示，这是一个**仅**适用于南得克萨斯的坐标系统，单位是**米**而不是度：

```pycon
>>> from django.contrib.gis.geos import GEOSGeometry, Point
>>> pnt = Point(954158.1, 4215137.1, srid=32140)
```

注意，`pnt` 也可以用 EWKT 构造，它是 WKT 的“扩展”形式，包含 SRID：

```pycon
>>> pnt = GEOSGeometry("SRID=32140;POINT(954158.1 4215137.1)")
```

GeoDjango 的 ORM 会自动把几何值包装进转换 SQL，使开发者能够在更高的抽象层次上工作：

```pycon
>>> qs = WorldBorder.objects.filter(mpoly__intersects=pnt)
>>> print(qs.query)  # Generating the SQL
SELECT "world_worldborder"."id", "world_worldborder"."name", "world_worldborder"."area",
"world_worldborder"."pop2005", "world_worldborder"."fips", "world_worldborder"."iso2",
"world_worldborder"."iso3", "world_worldborder"."un", "world_worldborder"."region",
"world_worldborder"."subregion", "world_worldborder"."lon", "world_worldborder"."lat",
"world_worldborder"."mpoly" FROM "world_worldborder"
WHERE ST_Intersects("world_worldborder"."mpoly", ST_Transform(%s, 4326))
>>> qs  # printing evaluates the queryset
<QuerySet [<WorldBorder: United States>]>
```

> **原生查询**
>
> 使用[原生查询](../../../../topics/db/sql/index.md)时，你必须包装几何字段，以便字段值能被 GEOS 识别：
>
> ```pycon
> >>> from django.db import connection
> >>> # or if you're querying a non-default database:
> >>> from django.db import connections
> >>> connection = connections["your_gis_db_alias"]
> >>> City.objects.raw(
> ...     "SELECT id, name, %s as point from myapp_city" % (connection.ops.select % "point")
> ... )
> ```
>
> 只有在你完全清楚自己在做什么时，才应该使用原生查询。

### 惰性几何

GeoDjango 以标准化的文本表示加载几何。首次访问几何字段时，GeoDjango 会创建一个 [`GEOSGeometry`](../geos/index.md#django.contrib.gis.geos.GEOSGeometry) 对象，从而暴露强大的功能，例如对流行地理空间格式的序列化属性：

```pycon
>>> sm = WorldBorder.objects.get(name="San Marino")
>>> sm.mpoly
<MultiPolygon object at 0x24c6798>
>>> sm.mpoly.wkt  # WKT
MULTIPOLYGON (((12.4157980000000006 43.9579540000000009, 12.4505540000000003 43.9797209999999978, ...
>>> sm.mpoly.wkb  # WKB (as Python binary buffer)
<read-only buffer for 0x1fe2c70, size -1, offset 0 at 0x2564c40>
>>> sm.mpoly.geojson  # GeoJSON
'{ "type": "MultiPolygon", "coordinates": [ [ [ [ 12.415798, 43.957954 ], [ 12.450554, 43.979721 ], ...
```

这包括访问 GEOS 库提供的所有高级几何操作：

```pycon
>>> pnt = Point(12.4604, 43.9420)
>>> sm.mpoly.contains(pnt)
True
>>> pnt.contains(sm.mpoly)
False
```

### 地理注解

GeoDjango 还提供一组地理注解，用于计算距离以及若干其他操作（交集、差集等）。参见[地理数据库函数](../functions/index.md)文档。

## 把你的数据放到地图上

### 地理管理后台

[Django 的管理应用](../../admin/index.md)支持编辑几何字段。

#### 基础

Django 管理后台允许用户在一个 JavaScript 滑动地图（由 [OpenLayers](https://openlayers.org/) 驱动）上创建和修改几何。

我们直接开始吧。在 `world` 应用中创建一个名为 `admin.py` 的文件，内容如下：

```python
from django.contrib.gis import admin
from .models import WorldBorder

admin.site.register(WorldBorder, admin.ModelAdmin)
```

接下来，编辑 `geodjango` 应用文件夹中的 `urls.py`，如下所示：

```python
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
]
```

创建一个管理后台用户：

**Linux/macOS**

```console
$ python manage.py createsuperuser
```

**Windows**

```text
...\> py manage.py createsuperuser
```

接下来，启动 Django 开发服务器：

**Linux/macOS**

```console
$ python manage.py runserver
```

**Windows**

```text
...\> py manage.py runserver
```

最后，在浏览器中访问 `http://localhost:8000/admin/`，并用你刚创建的用户登录。浏览任意一个 `WorldBorder` 条目——点击某个多边形并把顶点拖到所需位置，即可编辑边界。

#### `GISModelAdmin`

使用 [`GISModelAdmin`](../admin/index.md#django.contrib.gis.admin.GISModelAdmin) 时，GeoDjango 会在管理后台中使用 [OpenStreetMap](https://www.openstreetmap.org/) 图层。相比 [`ModelAdmin`](../../admin/index.md#django.contrib.admin.ModelAdmin)（它使用托管在 [OSGeo](https://www.osgeo.org/) 的 [Vector Map Level 0](http://web.archive.org/web/20201024202709/https://earth-info.nga.mil/publications/vmap0.html) WMS 数据集）所能提供的，这能提供更多上下文（包括街道和干道细节）。

必须安装 PROJ 的基准面平移文件（更多细节参见 [PROJ 安装说明](../install/geolibs/index.md#proj4)）。

如果你满足这一要求，那么就在 `admin.py` 文件中使用 `GISModelAdmin` 选项类：

```python
admin.site.register(WorldBorder, admin.GISModelAdmin)
```

脚注

[[1](#id1)] 特别感谢 [mastermaps.net](https://mastermaps.net/) 的 Bjørn Sandvik 提供并维护该数据集。[[2](#id2)] GeoDjango 基础应用由 Dane Springmeyer、Josh Livni 和 Christopher Schmidt 编写。[[3](#id7)] 这个点是[休斯顿大学法律中心](https://www.law.uh.edu/)。[[4](#id8)] Open Geospatial Consortium, Inc.，[OpenGIS Simple Feature Specification For SQL](https://www.ogc.org/standards/sfs)。
