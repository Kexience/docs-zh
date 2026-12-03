---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/gis/model-api/
source_hash: sha256:84afb2e6a0eda8dc13ccb9fd11990f677a3579923e3ccf35619660a3fde5ab90
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# GeoDjango 模型 API

本文探讨 GeoDjango 模型 API 的细节。在本节中，我们将以一个 [ZIP 编码](https://en.wikipedia.org/wiki/ZIP_code)和一个[数字高程模型](https://en.wikipedia.org/wiki/Digital_elevation_model)的地理模型作为示例：

```python
from django.contrib.gis.db import models

class Zipcode(models.Model):
    code = models.CharField(max_length=5)
    poly = models.PolygonField()

class Elevation(models.Model):
    name = models.CharField(max_length=100)
    rast = models.RasterField()
```

## 空间字段类型

空间字段由一系列几何字段类型和一个栅格字段类型组成。每种几何字段类型都对应 OpenGIS Simple Features 规范 [[1]](#fnogc)。栅格数据则没有这样的标准。

### `GeometryField`

**class GeometryField[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/fields.py#L250)**

几何字段的基类。

### `PointField`

**class PointField[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/fields.py#L363)**

存储 [`Point`](../geos/index.md#django.contrib.gis.geos.Point)。

### `LineStringField`

**class LineStringField[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/fields.py#L370)**

存储 [`LineString`](../geos/index.md#django.contrib.gis.geos.LineString)。

### `PolygonField`

**class PolygonField[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/fields.py#L377)**

存储 [`Polygon`](../geos/index.md#django.contrib.gis.geos.Polygon)。

### `MultiPointField`

**class MultiPointField[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/fields.py#L384)**

存储 [`MultiPoint`](../geos/index.md#django.contrib.gis.geos.MultiPoint)。

### `MultiLineStringField`

**class MultiLineStringField[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/fields.py#L391)**

存储 [`MultiLineString`](../geos/index.md#django.contrib.gis.geos.MultiLineString)。

### `MultiPolygonField`

**class MultiPolygonField[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/fields.py#L398)**

存储 [`MultiPolygon`](../geos/index.md#django.contrib.gis.geos.MultiPolygon)。

### `GeometryCollectionField`

**class GeometryCollectionField[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/fields.py#L405)**

存储 [`GeometryCollection`](../geos/index.md#django.contrib.gis.geos.GeometryCollection)。

### `RasterField`

**class RasterField[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/fields.py#L425)**

存储 [`GDALRaster`](../gdal/index.md#django.contrib.gis.gdal.GDALRaster)。

`RasterField` 目前只为 PostGIS 后端实现。

默认情况下，`RasterField` 把 [`editable`](../../../models/fields/index.md#django.db.models.Field.editable) 设置为 `False`，此时它不能被包含在 [`ModelForm`](../../../../topics/forms/modelforms/index.md#django.forms.ModelForm) 中。在把它包含进表单之前，请参见[栅格安全性注意事项](../gdal/index.md#raster-security)并实现自定义校验。

Django 5.2.20 中的变更：

新增了把 `editable` 默认设为 `False` 的行为。

## 空间字段选项

除了 Django 模型字段可用的常规[字段选项](../../../models/fields/index.md#common-model-field-options)之外，空间字段还有以下额外选项。它们全都是可选的。

### `srid`

**BaseSpatialField.srid**

把几何字段的 SRID [[2]](#fnogcsrid)（空间参考系统标识）设置为给定值。默认为 4326（也称为 [WGS84](https://en.wikipedia.org/wiki/WGS84)，单位是经度和纬度的度数）。

把 SRID 设置为 `-1` 会禁用保存几何时的自动 SRID 转换。所赋几何的 SRID 会被设为 `-1`，丢弃它原本具有的任何显式 SRID。

#### 选择 SRID

为你的模型选择合适的 SRID 是开发者应当仔细考虑的重要决定。SRID 是一个整数说明符，对应用于解释空间数据库中数据的投影系统。[[3]](#fnsrid) 投影系统为指定某个位置的坐标提供了上下文。虽然[大地测量学](https://en.wikipedia.org/wiki/Geodesy)的细节超出了本文档的范围，但总体问题是地球是球形的，而地球的表示（例如纸质地图、Web 地图）并不是。

大多数人都熟悉用纬度和经度来引用地球表面的某个位置。然而，纬度和经度是角度，不是距离。换言之，平面上两点之间的最短路径是直线，而曲面（例如地球）上两点之间的最短路径是[大圆](https://en.wikipedia.org/wiki/Great_circle)的一段*弧*。[[4]](#fnthematic)

因此，要得到平面单位（例如公里和英里）下的距离，需要额外的计算。使用地理坐标系统可能在以后给开发者带来麻烦。例如，SpatiaLite 无法使用地理坐标系统执行几何之间的距离计算，比如构造一个查询来找出以 WGS84 存储的某个县边界 5 英里范围内的所有点。[[5]](#fndist)

地球表面的一部分可以投影到二维平面，也就是笛卡尔平面上。投影坐标系统对于特定区域的应用特别方便，例如，如果你知道数据库只会涉及[北堪萨斯](https://spatialreference.org/ref/epsg/2796/)的几何，那么你可以考虑使用该区域专用的投影系统。此外，投影坐标系统以笛卡尔单位（例如米或英尺）定义，便于计算距离。

> **备注**
>
> 如果你希望在 PostGIS 中对 WGS84 下的非点几何执行任意的距离查询，并且想要可接受的性能，请启用 [`GeometryField.geography`](#django.contrib.gis.db.models.GeometryField.geography) 关键字，以便改用[地理数据库类型](#geography-type)。

其他资源：

- [spatialreference.org](https://spatialreference.org/)：一个空间参考系统数据库。
- [州平面坐标系统](https://web.archive.org/web/20080302095452/http://welcome.warnercnr.colostate.edu/class_info/nr502/lg3/datums_coordinates/spcs.html)：介绍美国所使用的各种投影系统的网站。你遇到的许多美国空间数据都会是其中某个坐标系统，而不是 WGS84 这样的地理坐标系统。

### `spatial_index`

**BaseSpatialField.spatial_index**

默认为 `True`。为给定的几何字段创建空间索引。

> **备注**
>
> 这与 `db_index` 字段选项不同，因为空间索引的创建方式与常规数据库索引不同。具体来说，空间索引通常使用 R-Tree 的变体创建，而常规数据库索引通常使用 B-Tree。

## 几何字段选项

几何字段还有更多可用的选项。以下所有选项都是可选的。

### `dim`

**GeometryField.dim**

该选项可用于自定义几何字段的坐标维度。默认设置为 2，用于表示二维几何。对于支持它的空间后端，可以设为 3 以支持三维。

> **备注**
>
> 目前 3D 支持仅限于 PostGIS 和 SpatiaLite 后端。

### `geography`

**GeometryField.geography**

如果设为 `True`，该选项会创建一个 geography 类型而不是 geometry 类型的数据库列。更多细节请参阅下面的[地理类型](#geography-type)一节。

> **备注**
>
> 地理支持仅限于 PostGIS，并且会强制 SRID 为 4326。

### `max_geom_collections`

**GeometryField.max_geom_collections**

该选项会被转发给为该模型字段生成的[`form field`（表单字段）](../forms-api/index.md#django.contrib.gis.forms.Field.max_geom_collections)，用于限制提交的 WKB/WKT 输入中几何集合的嵌套深度，超过限制就会抛出 [`ValueError`](https://docs.python.org/3/builtins/exceptions.html#ValueError)。由于空间字段赋值是延迟的，在访问值时也会进行检查，例如在保存实例时，但从数据库读取时不检查。默认为 `198`。

#### 地理类型

地理类型为以地理坐标（例如 WGS84 经度/纬度）表示的空间要素提供原生支持。[[6]](#fngeography) 与几何类型使用的平面不同，地理类型对其数据使用球面表示。在地理列上执行的距离和测量操作会自动采用大圆弧计算并返回线性单位。换言之，当对两个 geography 调用 `ST_Distance` 时，返回的是以米为单位的值（而在 WGS84 的 geometry 列上调用则返回度数）。

由于地理计算涉及更多数学运算，地理类型只能使用 PostGIS 空间查找的一个子集。实际上，这意味着除[距离查找](../geoquerysets/index.md#distance-lookups)之外，地理列只能使用以下额外的[空间查找](../geoquerysets/index.md#spatial-lookups)：

- [`bboverlaps`](../geoquerysets/index.md#std-fieldlookup-bboverlaps)
- [`coveredby`](../geoquerysets/index.md#std-fieldlookup-coveredby)
- [`covers`](../geoquerysets/index.md#std-fieldlookup-covers)
- [`intersects`](../geoquerysets/index.md#std-fieldlookup-intersects)

如果你需要使用不支持 geography 类型作为输入的空间查找或聚合，可以在查询中使用 [`Cast`](../../../models/database-functions/index.md#django.db.models.functions.Cast) 数据库函数把地理列转换为几何类型：

```python
from django.contrib.gis.db.models import PointField
from django.db.models.functions import Cast

Zipcode.objects.annotate(geom=Cast("geography_field", PointField())).filter(
    geom__within=poly
)
```

更多信息可以参见 PostGIS 文档中关于[何时使用 geography 数据类型而非 geometry 数据类型](https://postgis.net/docs/using_postgis_dbmanagement.html#PostGIS_GeographyVSGeometry)的有用章节。

脚注

[[1](#id3)] OpenGIS Consortium, Inc.，[Simple Feature Specification For SQL](https://www.ogc.org/standard/sfs/)。[[2](#id4)] *参见同上*，第 2.3.8 章，第 39 页（Geometry Values and Spatial Reference Systems）。[[3](#id7)] 通常，SRID 整数对应一个 EPSG（[European Petroleum Survey Group](https://epsg.org/)）标识符。不过，它也可能与空间数据库空间参考系统表中定义的自定义投影相关联。[[4](#id8)] Terry A. Slocum、Robert B. McMaster、Fritz C. Kessler 与 Hugh H. Howard，*Thematic Cartography and Geographic Visualization*（Prentice Hall，第 2 版），第 7.1.3 章。[[5](#id9)] 该限制不适用于 PostGIS。[[6](#id17)] 更多细节请参阅 [PostGIS Geography Type](https://postgis.net/docs/using_postgis_dbmanagement.html#PostGIS_Geography) 文档。
