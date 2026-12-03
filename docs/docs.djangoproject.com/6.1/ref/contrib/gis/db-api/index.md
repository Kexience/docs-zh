---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/gis/db-api/
source_hash: sha256:2cda58008e427ee531eaa35210f604f142cf534a06abff2d81dfe6a471a8641f
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# GeoDjango 数据库 API

## 空间后端

GeoDjango 目前提供以下空间数据库后端：

- `django.contrib.gis.db.backends.postgis`
- `django.contrib.gis.db.backends.mysql`
- `django.contrib.gis.db.backends.oracle`
- `django.contrib.gis.db.backends.spatialite`

### MySQL 空间功能限制

Django 支持在现代 MySQL 版本中对真实几何体执行空间函数。不过，这些空间函数不如 PostGIS 等其他后端那么丰富。

### 栅格支持

`RasterField` 目前只为 PostGIS 后端实现。空间查找可用于栅格字段，但空间数据库函数和聚合未对栅格字段实现。

## 创建并保存带有几何字段的模型

下面是一个创建几何对象的示例（假设使用 `Zipcode` 模型）：

```pycon
>>> from zipcode.models import Zipcode
>>> z = Zipcode(code=77096, poly="POLYGON(( 10 10, 10 20, 20 20, 20 15, 10 10))")
>>> z.save()
```

[`GEOSGeometry`](../geos/index.md#django.contrib.gis.geos.GEOSGeometry) 对象也可以用来保存几何模型：

```pycon
>>> from django.contrib.gis.geos import GEOSGeometry
>>> poly = GEOSGeometry("POLYGON(( 10 10, 10 20, 20 20, 20 15, 10 10))")
>>> z = Zipcode(code=77096, poly=poly)
>>> z.save()
```

此外，如果 `GEOSGeometry` 与字段所处的坐标系统不同（SRID 值不同），它会被隐式转换为模型字段的 SRID，使用的是空间数据库的转换过程：

```pycon
>>> poly_3084 = GEOSGeometry(
...     "POLYGON(( 10 10, 10 20, 20 20, 20 15, 10 10))", srid=3084
... )  # SRID 3084 is 'NAD83(HARN) / Texas Centric Lambert Conformal'
>>> z = Zipcode(code=78212, poly=poly_3084)
>>> z.save()
>>> from django.db import connection
>>> print(
...     connection.queries[-1]["sql"]
... )  # printing the last SQL statement executed (requires DEBUG=True)
INSERT INTO "geoapp_zipcode" ("code", "poly") VALUES (78212, ST_Transform(ST_GeomFromWKB('\\001 ... ', 3084), 4326))
```

因此，几何参数可以通过 `GEOSGeometry` 对象、WKT（Well Known Text [[1]](#fnwkt)）、HEXEWKB（PostGIS 特有——使用十六进制表示的 WKB 几何体 [[2]](#fnewkb)）以及 GeoJSON（参见 [**RFC 7946**](https://datatracker.ietf.org/doc/html/rfc7946.html)）传入。本质上，如果输入不是 `GEOSGeometry` 对象，几何字段会尝试根据输入创建 `GEOSGeometry` 实例。

有关创建 [`GEOSGeometry`](../geos/index.md#django.contrib.gis.geos.GEOSGeometry) 对象的更多信息，请参阅 [GEOS 教程](../geos/index.md#geos-tutorial)。

## 创建并保存带有栅格字段的模型

在创建栅格模型时，栅格字段会使用惰性求值把输入隐式转换为 [`GDALRaster`](../gdal/index.md#django.contrib.gis.gdal.GDALRaster)。因此，栅格字段几乎接受 [`GDALRaster`](../gdal/index.md#django.contrib.gis.gdal.GDALRaster) 构造函数所接受的任何输入。

下面是一个从栅格文件 `volcano.tif` 创建栅格对象的示例（假设使用 `Elevation` 模型）：

```pycon
>>> from elevation.models import Elevation
>>> dem = Elevation(name="Volcano", rast="/path/to/raster/volcano.tif")
>>> dem.save()
```

[`GDALRaster`](../gdal/index.md#django.contrib.gis.gdal.GDALRaster) 对象也可以用来保存栅格模型：

```pycon
>>> from django.contrib.gis.gdal import GDALRaster
>>> rast = GDALRaster(
...     {
...         "width": 10,
...         "height": 10,
...         "name": "Canyon",
...         "srid": 4326,
...         "scale": [0.1, -0.1],
...         "bands": [{"data": range(100)}],
...     }
... )
>>> dem = Elevation(name="Canyon", rast=rast)
>>> dem.save()
```

注意，这等价于：

```pycon
>>> dem = Elevation.objects.create(
...     name="Canyon",
...     rast={
...         "width": 10,
...         "height": 10,
...         "name": "Canyon",
...         "srid": 4326,
...         "scale": [0.1, -0.1],
...         "bands": [{"data": range(100)}],
...     },
... )
```

[`GDALRaster`](../gdal/index.md#django.contrib.gis.gdal.GDALRaster) 原本可以接受、而 [`RasterField`](../model-api/index.md#django.contrib.gis.db.models.RasterField) 唯一拒绝的输入，是未使用默认 `"MEM"` 驱动的 `dict` 对象或 JSON 字符串：

```pycon
>>> dem = Elevation.objects.create(
...     name="Canyon",
...     rast={
...         "driver": "tif",
...         "name": "canyon.tif",
...         "width": 10,
...         "height": 10,
...         "srid": 4326,
...         "scale": [0.1, -0.1],
...         "bands": [{"data": range(100)}],
...     },
... )
Traceback (most recent call last):
...
GDALException: Only in-memory (MEM) data definitions can be assigned to
RasterField (got: 'tif'). Wrap the definition in GDALRaster() to use
another driver.
```

这一预防措施使得误处理用户提供的 `dict` 对象和 JSON 字符串变得更困难，但它并不能防止所有可能的安全隐患。在接受不可信输入之前，请参阅[栅格安全注意事项](../gdal/index.md#raster-security)。

Django 5.2.20 中的变更：

`dict` 对象和 JSON 字符串被限制为只能使用 `"MEM"` 驱动。

## 空间查找

GeoDjango 的查找类型可以与 `filter()`、`exclude()` 等任何管理器方法一起使用。不过，GeoDjango 特有的查找类型只能用于空间字段。

对“普通”字段（例如 [`CharField`](../../../models/fields/index.md#django.db.models.CharField)）的过滤可以与对地理字段的过滤链式组合。地理查找在两侧都接受几何体和栅格输入，而且在大多数情况下输入类型可以自由混用。不过，与对模型字段的赋值不同，在查找中，`bytes`、`str`、[`pathlib.Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path) 和 `dict` 等类型必须用 [`GDALRaster`](../gdal/index.md#django.contrib.gis.gdal.GDALRaster) 包裹，以表明可以接受文件写入或网络抓取的可能性。原因请参见[栅格安全注意事项](../gdal/index.md#raster-security)。

下面描述地理查找的一般结构。完整参考见[空间查找参考](../geoquerysets/index.md#spatial-lookups)。

### 几何查找

使用几何体的地理查询采用以下一般形式（假设使用 [GeoDjango 模型 API](../model-api/index.md) 中的 `Zipcode` 模型）：

```text
>>> qs = Zipcode.objects.filter(<field>__<lookup_type>=<parameter>)
>>> qs = Zipcode.objects.exclude(...)
```

例如：

```pycon
>>> qs = Zipcode.objects.filter(poly__contains=pnt)
>>> qs = Elevation.objects.filter(poly__contains=rst)
```

在此例中，`poly` 是地理字段，[`contains`](../geoquerysets/index.md#std-fieldlookup-gis-contains) 是空间查找类型，`pnt` 是参数（可以是 [`GEOSGeometry`](../geos/index.md#django.contrib.gis.geos.GEOSGeometry) 对象，也可以是 GeoJSON、WKT 或 HEXEWKB 字符串），而 `rst` 是一个 [`GDALRaster`](../gdal/index.md#django.contrib.gis.gdal.GDALRaster) 对象。

### 栅格查找

栅格查找的语法与几何体的语法类似。唯一的区别是可以额外指定一个波段索引作为输入。如果没有指定波段索引，默认使用第一个波段（索引 `0`）。在这种情况下，语法与几何查找的语法完全相同。

要指定波段索引，可以在查找的两侧各指定一个额外参数。在左侧使用双下划线语法传入波段索引。在右侧可以指定一个由栅格和波段索引组成的元组。

由此，涉及栅格的查找具有以下一般形式（假设使用 [GeoDjango 模型 API](../model-api/index.md) 中的 `Elevation` 模型）：

```text
>>> qs = Elevation.objects.filter(<field>__<lookup_type>=<parameter>)
>>> qs = Elevation.objects.filter(<field>__<band_index>__<lookup_type>=<parameter>)
>>> qs = Elevation.objects.filter(<field>__<lookup_type>=(<raster_input, <band_index>)
```

例如：

```pycon
>>> qs = Elevation.objects.filter(rast__contains=geom)
>>> qs = Elevation.objects.filter(rast__contains=rst)
>>> qs = Elevation.objects.filter(rast__1__contains=geom)
>>> qs = Elevation.objects.filter(rast__contains=(rst, 1))
>>> qs = Elevation.objects.filter(rast__1__contains=(rst, 1))
```

在该示例的左侧，`rast` 是地理栅格字段，[`contains`](../geoquerysets/index.md#std-fieldlookup-gis-contains) 是空间查找类型。在右侧，`geom` 是几何体输入，`rst` 是一个 [`GDALRaster`](../gdal/index.md#django.contrib.gis.gdal.GDALRaster) 对象。前两个查询中波段索引默认为 `0`，其他查询中则设置为 `1`。

尽管所有空间查找都可以在两侧使用栅格对象，但并非所有底层运算符都原生接受栅格输入。在运算符期望几何体输入的情况下，栅格会被自动转换为几何体。在解释查找结果时，记住这一点很重要。

[兼容性表格](#spatial-lookup-compatibility)中列出了所有查找的栅格支持类型。涉及栅格的查找目前只适用于 PostGIS 后端。

## 距离查询

### 简介

使用空间数据进行距离计算很棘手，因为不幸的是地球并不是平的。由于 PostGIS 的限制，某些使用地理坐标系统中字段的距离查询可能必须以不同方式表达。更多细节请参见[选择 SRID](../model-api/index.md#selecting-an-srid)部分。

### 距离查找

*可用性*：PostGIS、MariaDB、MySQL、Oracle、SpatiaLite、PGRaster（原生）

以下距离查找可用：

- [`distance_lt`](../geoquerysets/index.md#std-fieldlookup-distance_lt)
- [`distance_lte`](../geoquerysets/index.md#std-fieldlookup-distance_lte)
- [`distance_gt`](../geoquerysets/index.md#std-fieldlookup-distance_gt)
- [`distance_gte`](../geoquerysets/index.md#std-fieldlookup-distance_gte)
- [`dwithin`](../geoquerysets/index.md#std-fieldlookup-dwithin)（MariaDB 和 MySQL 除外）

> **注意**
>
> 如果要*测量*距离而不是对距离进行查询，请使用 [`Distance`](../functions/index.md#django.contrib.gis.db.models.functions.Distance) 函数。

距离查找接受一个元组参数，包含：

1. 用于计算基础距离的几何体或栅格；以及
2. 一个数字或包含距离的 [`Distance`](../measure/index.md#django.contrib.gis.measure.Distance) 对象。

如果使用 [`Distance`](../measure/index.md#django.contrib.gis.measure.Distance) 对象，它可以用任何单位表示（生成的 SQL 会使用转换为字段单位的单位）；否则，数值参数会被假定为字段的单位。

> **注意**
>
> 在 PostGIS 中，`ST_Distance_Sphere` *不会*限制地理距离查询所使用的几何类型。[[3]](#fndistsphere15) 然而，这些查询可能耗时很长，因为必须为查询中的*每一*行即时计算大圆距离。这是因为传统几何字段上的空间索引无法被使用。
>
> 要在 WGS84 距离查询上获得好得多的性能，可以考虑在数据库中改用[地理列](../model-api/index.md#geography-type)，因为它们在距离查询中能够使用自己的空间索引。你可以在字段定义中设置 `geography=True` 来告诉 GeoDjango 使用地理列。

例如，假设我们有一个 `SouthTexasCity` 模型（来自 [GeoDjango 距离测试](https://github.com/django/django/blob/main/tests/gis_tests/distapp/models.py)），它使用适用于得克萨斯州南部城市的*投影*坐标系统：

```python
from django.contrib.gis.db import models

class SouthTexasCity(models.Model):
    name = models.CharField(max_length=30)
    # A projected coordinate system (only valid for South Texas!)
    # is used, units are in meters.
    point = models.PointField(srid=32140)
```

那么可以按如下方式执行距离查询：

```pycon
>>> from django.contrib.gis.geos import GEOSGeometry
>>> from django.contrib.gis.measure import D  # ``D`` is a shortcut for ``Distance``
>>> from geoapp.models import SouthTexasCity
# Distances will be calculated from this point, which does not have to be projected.
>>> pnt = GEOSGeometry("POINT(-96.876369 29.905320)", srid=4326)
# If numeric parameter, units of field (meters in this case) are assumed.
>>> qs = SouthTexasCity.objects.filter(point__distance_lte=(pnt, 7000))
# Find all Cities within 7 km, > 20 miles away, and > 100 chains away (an obscure unit)
>>> qs = SouthTexasCity.objects.filter(point__distance_lte=(pnt, D(km=7)))
>>> qs = SouthTexasCity.objects.filter(point__distance_gte=(pnt, D(mi=20)))
>>> qs = SouthTexasCity.objects.filter(point__distance_gte=(pnt, D(chain=100)))
```

栅格查询的工作方式相同，只需把几何字段 `point` 替换为栅格字段，或把 `pnt` 对象替换为栅格对象，或者两者都替换。要在右侧指定栅格输入的波段索引，可以向查找传入一个三元组，如下所示：

```pycon
>>> qs = SouthTexasCity.objects.filter(point__distance_gte=(rst, 2, D(km=7)))
```

这样就会使用栅格 `rst` 中索引为 2 的波段（第三个波段）进行查找。

## 兼容性表格

### 空间查找

下表汇总了每种空间数据库后端可用的空间查找。PostGIS 栅格（PGRaster）查找分为[栅格查找细节](#spatial-lookup-raster)中描述的三类：原生支持 `N`、双向原生支持 `B` 和几何转换支持 `C`。

| 查找类型 | PostGIS | Oracle | MariaDB | MySQL [[4]](#id9) | SpatiaLite | PGRaster |
|---|---|---|---|---|---|---|
| [`bbcontains`](../geoquerysets/index.md#std-fieldlookup-bbcontains) | X |  | X | X | X | N |
| [`bboverlaps`](../geoquerysets/index.md#std-fieldlookup-bboverlaps) | X |  | X | X | X | N |
| [`contained`](../geoquerysets/index.md#std-fieldlookup-contained) | X |  | X | X | X | N |
| [`contains`](../geoquerysets/index.md#std-fieldlookup-gis-contains) | X | X | X | X | X | B |
| [`contains_properly`](../geoquerysets/index.md#std-fieldlookup-contains_properly) | X |  |  |  |  | B |
| [`coveredby`](../geoquerysets/index.md#std-fieldlookup-coveredby) | X | X | X (≥ 12.0.1) | X | X | B |
| [`covers`](../geoquerysets/index.md#std-fieldlookup-covers) | X | X |  | X | X | B |
| [`crosses`](../geoquerysets/index.md#std-fieldlookup-crosses) | X |  | X | X | X | C |
| [`disjoint`](../geoquerysets/index.md#std-fieldlookup-disjoint) | X | X | X | X | X | B |
| [`distance_gt`](../geoquerysets/index.md#std-fieldlookup-distance_gt) | X | X | X | X | X | N |
| [`distance_gte`](../geoquerysets/index.md#std-fieldlookup-distance_gte) | X | X | X | X | X | N |
| [`distance_lt`](../geoquerysets/index.md#std-fieldlookup-distance_lt) | X | X | X | X | X | N |
| [`distance_lte`](../geoquerysets/index.md#std-fieldlookup-distance_lte) | X | X | X | X | X | N |
| [`dwithin`](../geoquerysets/index.md#std-fieldlookup-dwithin) | X | X |  |  | X | B |
| [`equals`](../geoquerysets/index.md#std-fieldlookup-equals) | X | X | X | X | X | C |
| [`exact`](../geoquerysets/index.md#std-fieldlookup-same_as) | X | X | X | X | X | B |
| [`geom_type`](../geoquerysets/index.md#std-fieldlookup-geom_type) | X | X (≥ 23c) | X | X | X |  |
| [`intersects`](../geoquerysets/index.md#std-fieldlookup-intersects) | X | X | X | X | X | B |
| [`isempty`](../geoquerysets/index.md#std-fieldlookup-isempty) | X |  |  |  | X |  |
| [`isvalid`](../geoquerysets/index.md#std-fieldlookup-isvalid) | X | X | X (≥ 12.0.1) | X | X |  |
| [`num_dimensions`](../geoquerysets/index.md#std-fieldlookup-num_dimensions) | X |  |  |  | X |  |
| [`overlaps`](../geoquerysets/index.md#std-fieldlookup-overlaps) | X | X | X | X | X | B |
| [`relate`](../geoquerysets/index.md#std-fieldlookup-relate) | X | X | X |  | X | C |
| [`same_as`](../geoquerysets/index.md#std-fieldlookup-same_as) | X | X | X | X | X | B |
| [`touches`](../geoquerysets/index.md#std-fieldlookup-touches) | X | X | X | X | X | B |
| [`within`](../geoquerysets/index.md#std-fieldlookup-within) | X | X | X | X | X | B |
| [`left`](../geoquerysets/index.md#std-fieldlookup-left) | X |  |  |  |  | C |
| [`right`](../geoquerysets/index.md#std-fieldlookup-right) | X |  |  |  |  | C |
| [`overlaps_left`](../geoquerysets/index.md#std-fieldlookup-overlaps_left) | X |  |  |  |  | B |
| [`overlaps_right`](../geoquerysets/index.md#std-fieldlookup-overlaps_right) | X |  |  |  |  | B |
| [`overlaps_above`](../geoquerysets/index.md#std-fieldlookup-overlaps_above) | X |  |  |  |  | C |
| [`overlaps_below`](../geoquerysets/index.md#std-fieldlookup-overlaps_below) | X |  |  |  |  | C |
| [`strictly_above`](../geoquerysets/index.md#std-fieldlookup-strictly_above) | X |  |  |  |  | C |
| [`strictly_below`](../geoquerysets/index.md#std-fieldlookup-strictly_below) | X |  |  |  |  | C |

### 数据库函数

下表汇总了每个空间后端可用的地理专用数据库函数。

| 函数 | PostGIS | Oracle | MariaDB | MySQL | SpatiaLite |
|---|---|---|---|---|---|
| [`Area`](../functions/index.md#django.contrib.gis.db.models.functions.Area) | X | X | X | X | X |
| [`AsGeoJSON`](../functions/index.md#django.contrib.gis.db.models.functions.AsGeoJSON) | X | X | X | X | X |
| [`AsGML`](../functions/index.md#django.contrib.gis.db.models.functions.AsGML) | X | X |  |  | X |
| [`AsKML`](../functions/index.md#django.contrib.gis.db.models.functions.AsKML) | X |  |  |  | X |
| [`AsSVG`](../functions/index.md#django.contrib.gis.db.models.functions.AsSVG) | X |  |  |  | X |
| [`AsWKB`](../functions/index.md#django.contrib.gis.db.models.functions.AsWKB) | X | X | X | X | X |
| [`AsWKT`](../functions/index.md#django.contrib.gis.db.models.functions.AsWKT) | X | X | X | X | X |
| [`Azimuth`](../functions/index.md#django.contrib.gis.db.models.functions.Azimuth) | X |  |  |  | X (LWGEOM/RTTOPO) |
| [`BoundingCircle`](../functions/index.md#django.contrib.gis.db.models.functions.BoundingCircle) | X | X |  |  | X (≥ 5.1) |
| [`Centroid`](../functions/index.md#django.contrib.gis.db.models.functions.Centroid) | X | X | X | X | X |
| [`ClosestPoint`](../functions/index.md#django.contrib.gis.db.models.functions.ClosestPoint) | X |  |  |  | X |
| [`Difference`](../functions/index.md#django.contrib.gis.db.models.functions.Difference) | X | X | X | X | X |
| [`Distance`](../functions/index.md#django.contrib.gis.db.models.functions.Distance) | X | X | X | X | X |
| [`Envelope`](../functions/index.md#django.contrib.gis.db.models.functions.Envelope) | X | X | X | X | X |
| [`ForcePolygonCW`](../functions/index.md#django.contrib.gis.db.models.functions.ForcePolygonCW) | X |  |  |  | X |
| [`FromWKB`](../functions/index.md#django.contrib.gis.db.models.functions.FromWKB) | X | X | X | X | X |
| [`FromWKT`](../functions/index.md#django.contrib.gis.db.models.functions.FromWKT) | X | X | X | X | X |
| [`GeoHash`](../functions/index.md#django.contrib.gis.db.models.functions.GeoHash) | X |  | X (≥ 12.0.1) | X | X (LWGEOM/RTTOPO) |
| [`GeometryDistance`](../functions/index.md#django.contrib.gis.db.models.functions.GeometryDistance) | X |  |  |  |  |
| [`GeometryType`](../functions/index.md#django.contrib.gis.db.models.functions.GeometryType) | X | X (≥ 23c) | X | X | X |
| [`Intersection`](../functions/index.md#django.contrib.gis.db.models.functions.Intersection) | X | X | X | X | X |
| [`IsEmpty`](../functions/index.md#django.contrib.gis.db.models.functions.IsEmpty) | X |  |  |  | X |
| [`IsValid`](../functions/index.md#django.contrib.gis.db.models.functions.IsValid) | X | X | X (≥ 12.0.1) | X | X |
| [`Length`](../functions/index.md#django.contrib.gis.db.models.functions.Length) | X | X | X | X | X |
| [`LineLocatePoint`](../functions/index.md#django.contrib.gis.db.models.functions.LineLocatePoint) | X |  |  |  | X |
| [`MakeValid`](../functions/index.md#django.contrib.gis.db.models.functions.MakeValid) | X |  |  |  | X (LWGEOM/RTTOPO) |
| [`MemSize`](../functions/index.md#django.contrib.gis.db.models.functions.MemSize) | X |  |  |  |  |
| [`NumDimensions`](../functions/index.md#django.contrib.gis.db.models.functions.NumDimensions) | X |  |  |  | X |
| [`NumGeometries`](../functions/index.md#django.contrib.gis.db.models.functions.NumGeometries) | X | X | X | X | X |
| [`NumPoints`](../functions/index.md#django.contrib.gis.db.models.functions.NumPoints) | X | X | X | X | X |
| [`Perimeter`](../functions/index.md#django.contrib.gis.db.models.functions.Perimeter) | X | X |  |  | X |
| [`PointOnSurface`](../functions/index.md#django.contrib.gis.db.models.functions.PointOnSurface) | X | X | X |  | X |
| [`Reverse`](../functions/index.md#django.contrib.gis.db.models.functions.Reverse) | X | X |  |  | X |
| [`Rotate`](../functions/index.md#django.contrib.gis.db.models.functions.Rotate) | X |  |  |  |  |
| [`Scale`](../functions/index.md#django.contrib.gis.db.models.functions.Scale) | X |  |  |  | X |
| [`SnapToGrid`](../functions/index.md#django.contrib.gis.db.models.functions.SnapToGrid) | X |  |  |  | X |
| [`SymDifference`](../functions/index.md#django.contrib.gis.db.models.functions.SymDifference) | X | X | X | X | X |
| [`Transform`](../functions/index.md#django.contrib.gis.db.models.functions.Transform) | X | X |  |  | X |
| [`Translate`](../functions/index.md#django.contrib.gis.db.models.functions.Translate) | X |  |  |  | X |
| [`Union`](../functions/index.md#django.contrib.gis.db.models.functions.Union) | X | X | X | X | X |

### 聚合函数

下表汇总了每个空间后端可用的 GIS 专用聚合函数。

| 聚合函数 | PostGIS | Oracle | MariaDB | MySQL | SpatiaLite |
|---|---|---|---|---|---|
| [`Collect`](../geoquerysets/index.md#django.contrib.gis.db.models.Collect) | X |  | X (≥ 12.0.1) | X (≥ 8.0.24) | X |
| [`Extent`](../geoquerysets/index.md#django.contrib.gis.db.models.Extent) | X | X |  |  | X |
| [`Extent3D`](../geoquerysets/index.md#django.contrib.gis.db.models.Extent3D) | X |  |  |  |  |
| [`MakeLine`](../geoquerysets/index.md#django.contrib.gis.db.models.MakeLine) | X |  |  |  | X |
| [`Union`](../geoquerysets/index.md#django.contrib.gis.db.models.Union) | X | X |  |  | X |

脚注

[[1](#id3)] *参见* Open Geospatial Consortium, Inc.，[OpenGIS Simple Feature Specification For SQL](https://portal.ogc.org/files/?artifact_id=829)，文档 99-049（1999 年 5 月 5 日），第 3.2.5 章，第 3-11 页（SQL Textual Representation of Geometry）。[[2](#id4)] *参见* [PostGIS EWKB、EWKT 与规范形式](https://postgis.net/docs/using_postgis_dbmanagement.html#EWKB_EWKT)，PostGIS 文档第 4.1.2 章。[[3](#id6)] *参见*关于 `ST_DistanceSphere` 的 [PostGIS 文档](https://postgis.net/docs/ST_DistanceSphere.html)。[[4](#id8)] 更多细节请参阅 [MySQL 空间功能限制](#mysql-spatial-limitations)部分。
