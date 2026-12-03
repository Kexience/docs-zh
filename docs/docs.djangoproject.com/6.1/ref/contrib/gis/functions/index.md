---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/gis/functions/
source_hash: sha256:ca86d54611abcc767b83b65a14213dc6dbf26bef26c8a6aca6d80f4f553044e6
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 地理数据库函数

本页记录的这些函数让用户可以在 Django 的注解、聚合或过滤中使用地理数据库函数。

示例：

```pycon
>>> from django.contrib.gis.db.models.functions import Length
>>> Track.objects.annotate(length=Length("line")).filter(length__gt=100)
```

并非所有后端都支持所有函数，因此请参阅每个函数的文档，了解你的数据库后端是否支持你想使用的函数。如果你在不支持某个地理函数的后端上调用它，将会得到 `NotImplementedError` 异常。

## 测量

### `Area`

**class Area(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L159)**

*可用性*：MariaDB、[MySQL](https://dev.mysql.com/doc/refman/en/gis-polygon-property-functions.html#function_st-area)、Oracle、[PostGIS](https://postgis.net/docs/ST_Area.html)、SpatiaLite

接受单个地理字段或表达式，并以 [`Area`](../measure/index.md#django.contrib.gis.measure.Area) 度量返回该字段的面积。

不含 LWGEOM/RTTOPO 的 MySQL 和 SpatiaLite 不支持对地理 SRS 进行面积计算。

### `Distance`

**class Distance(*expr1*, *expr2*, *spheroid=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L312)**

*可用性*：MariaDB、[MySQL](https://dev.mysql.com/doc/refman/en/spatial-relation-functions-object-shapes.html#function_st-distance)、[PostGIS](https://postgis.net/docs/ST_Distance.html)、Oracle、SpatiaLite

接受两个地理字段或表达式，并以 [`Distance`](../measure/index.md#django.contrib.gis.measure.Distance) 对象返回它们之间的距离。在 MySQL 上，当坐标是大地坐标时，返回的是原始浮点值。

在支持大地坐标距离计算的后端上，会根据几何体的 SRID 值自动选择合适的后端函数（例如 PostGIS 上的 [ST_DistanceSphere](https://postgis.net/docs/ST_DistanceSphere.html)）。

当使用大地（角度）坐标计算距离时（默认的 WGS84（4326）SRID 就是这种情况），你可以设置 `spheroid` 关键字参数，决定计算应基于简单球体（精度较低、资源消耗较少）还是基于旋转椭球体（精度较高、资源消耗较多）。

在下面的示例中，计算了从霍巴特市到 `AustraliaCity` 查询集中每一个其他 [`PointField`](../model-api/index.md#django.contrib.gis.db.models.PointField) 的距离：

```pycon
>>> from django.contrib.gis.db.models.functions import Distance
>>> pnt = AustraliaCity.objects.get(name="Hobart").point
>>> for city in AustraliaCity.objects.annotate(distance=Distance("point", pnt)):
...     print(city.name, city.distance)
...
Wollongong 990071.220408 m
Shellharbour 972804.613941 m
Thirroul 1002334.36351 m
...
```

> **注意**
>
> 由于 `distance` 属性是一个 [`Distance`](../measure/index.md#django.contrib.gis.measure.Distance) 对象，你可以轻松地用自己选择的单位表示该值。例如，`city.distance.mi` 是以英里表示的距离值，`city.distance.km` 是以千米表示的距离值。用法细节和支持的单位列表请参见[测量对象](../measure/index.md)。

### `GeometryDistance`

**class GeometryDistance(*expr1*, *expr2*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L413)**

*可用性*：[PostGIS](https://postgis.net/docs/geometry_distance_knn.html)

接受两个地理字段或表达式，并返回它们之间的距离。当用于 [`order_by()`](../../../models/querysets/index.md#django.db.models.query.QuerySet.order_by) 子句时，它可以提供借助索引的最近邻结果集。

### `Length`

**class Length(*expression*, *spheroid=True*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L469)**

*可用性*：MariaDB、[MySQL](https://dev.mysql.com/doc/refman/en/gis-linestring-property-functions.html#function_st-length)、Oracle、[PostGIS](https://postgis.net/docs/ST_Length.html)、SpatiaLite

接受单个地理线串或多线串字段或表达式，并以 [`Distance`](../measure/index.md#django.contrib.gis.measure.Distance) 度量返回其长度。

在 PostGIS 和 SpatiaLite 上，当坐标是大地（角度）坐标时，你可以用 `spheroid` 关键字参数指定计算应基于简单球体（精度较低、资源消耗较少）还是基于旋转椭球体（精度较高、资源消耗较多）。

MySQL 不支持对地理 SRS 进行长度计算。

### `Perimeter`

**class Perimeter(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L541)**

*可用性*：[PostGIS](https://postgis.net/docs/ST_Perimeter.html)、Oracle、SpatiaLite

接受单个地理字段或表达式，并以 [`Distance`](../measure/index.md#django.contrib.gis.measure.Distance) 对象返回该几何字段的周长。

## 关系

### `Azimuth`

**class Azimuth(*point_a*, *point_b*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L182)**

*可用性*：[PostGIS](https://postgis.net/docs/ST_Azimuth.html)、SpatiaLite（LWGEOM/RTTOPO）

以弧度返回由给定点几何体所定义的线段的方位角，如果两点重合则返回 `None`。方位角是从正北算起的角度，顺时针为正：正北 = `0`；正东 = `π/2`；正南 = `π`；正西 = `3π/2`。

### `BoundingCircle`

**class BoundingCircle(*expression*, *num_seg=48*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L270)**

*可用性*：[PostGIS](https://postgis.net/docs/ST_MinimumBoundingCircle.html)、[Oracle](https://docs.oracle.com/en/database/oracle/oracle-database/21/spatl/SDO_GEOM-reference.html#GUID-82A61626-BB64-4793-B53D-A0DBEC91831A)、SpatiaLite 5.1+

接受单个地理字段或表达式，返回能够完全包含该几何体的最小圆形多边形。

`num_seg` 参数只在 PostGIS 上使用。

### `Centroid`

**class Centroid(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L289)**

*可用性*：MariaDB、[MySQL](https://dev.mysql.com/doc/refman/en/gis-polygon-property-functions.html#function_st-centroid)、[PostGIS](https://postgis.net/docs/ST_Centroid.html)、Oracle、SpatiaLite

接受单个地理字段或表达式，返回该几何体的 `centroid` 值。

### `ClosestPoint`

**class ClosestPoint(*expr1*, *expr2*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L293)**

*可用性*：[PostGIS](https://postgis.net/docs/ST_ClosestPoint.html)、SpatiaLite

接受两个地理字段或表达式，返回几何体 A 上距离几何体 B 最近的二维点。

### `Envelope`

**class Envelope(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L363)**

*可用性*：MariaDB、[MySQL](https://dev.mysql.com/doc/refman/en/gis-general-property-functions.html#function_st-envelope)、[Oracle](https://docs.oracle.com/en/database/oracle/oracle-database/21/spatl/spatial-operators-reference.html#GUID-ACED800F-3435-44AA-9606-D40934A23ED0)、[PostGIS](https://postgis.net/docs/ST_Envelope.html)、SpatiaLite

接受单个地理字段或表达式，返回表示该几何体边界框的几何体。

### `LineLocatePoint`

**class LineLocatePoint(*linestring*, *point*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L509)**

*可用性*：[PostGIS](https://postgis.net/docs/ST_LineLocatePoint.html)、SpatiaLite

返回一个 0 到 1 之间的浮点数，表示 `linestring` 上距离给定 `point` 最近的位置，以二维线长的比例表示。

### `PointOnSurface`

**class PointOnSurface(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L561)**

*可用性*：[PostGIS](https://postgis.net/docs/ST_PointOnSurface.html)、MariaDB、Oracle、SpatiaLite

接受单个地理字段或表达式，返回一个保证位于该字段表面上的 `Point` 几何体；否则返回 `None`。

## 运算

### `Difference`

**class Difference(*expr1*, *expr2*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L298)**

*可用性*：MariaDB、[MySQL](https://dev.mysql.com/doc/refman/en/spatial-operator-functions.html#function_st-difference)、[PostGIS](https://postgis.net/docs/ST_Difference.html)、Oracle、SpatiaLite

接受两个地理字段或表达式，返回几何差集，即几何体 A 中不与几何体 B 相交的部分。

### `Intersection`

**class Intersection(*expr1*, *expr2*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L421)**

*可用性*：MariaDB、[MySQL](https://dev.mysql.com/doc/refman/en/spatial-operator-functions.html#function_st-intersection)、[PostGIS](https://postgis.net/docs/ST_Intersection.html)、Oracle、SpatiaLite

接受两个地理字段或表达式，返回它们之间的几何交集。

### `SymDifference`

**class SymDifference(*expr1*, *expr2*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L613)**

*可用性*：MariaDB、[MySQL](https://dev.mysql.com/doc/refman/en/spatial-operator-functions.html#function_st-symdifference)、[PostGIS](https://postgis.net/docs/ST_SymDifference.html)、Oracle、SpatiaLite

接受两个地理字段或表达式，返回给定参数之间的几何对称差集（去掉交集后的并集）。

### `Union`

**class Union(*expr1*, *expr2*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L638)**

*可用性*：MariaDB、[MySQL](https://dev.mysql.com/doc/refman/en/spatial-operator-functions.html#function_st-union)、[PostGIS](https://postgis.net/docs/ST_Union.html)、Oracle、SpatiaLite

接受两个地理字段或表达式，返回两个几何体的并集。

## 编辑器

### `ForcePolygonCW`

**class ForcePolygonCW(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L367)**

*可用性*：[PostGIS](https://postgis.net/docs/ST_ForcePolygonCW.html)、SpatiaLite

接受单个地理字段或表达式，返回多边形/多多边形的修改版本，其中所有外环按顺时针方向定向，所有内环按逆时针方向定向。非多边形几何体原样返回。

### `MakeValid`

**class MakeValid(*expr*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L515)**

*可用性*：[PostGIS](https://postgis.net/docs/ST_MakeValid.html)、SpatiaLite（LWGEOM/RTTOPO）

接受一个地理字段或表达式，并尝试在不丢失任何输入顶点的情况下把该值转换为有效几何体。已经有效的几何体原样返回。简单的多边形可能变成多多边形，而且结果的维度可能低于输入。

### `Reverse`

**class Reverse(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L565)**

*可用性*：[PostGIS](https://postgis.net/docs/ST_Reverse.html)、Oracle、SpatiaLite

接受单个地理字段或表达式，返回坐标反转后的几何体。

### `Rotate`

Django 6.0 中的新功能。

**class Rotate(*expression*, *angle*, *origin=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L569)**

*可用性*：[PostGIS](https://postgis.net/docs/ST_Rotate.html)

围绕原点把几何体旋转指定的 `angle` 角度。还可以选择围绕由 `origin` 参数定义的点进行旋转。

### `Scale`

**class Scale(*expression*, *x*, *y*, *z=0.0*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L582)**

*可用性*：[PostGIS](https://postgis.net/docs/ST_Scale.html)、SpatiaLite

接受单个地理字段或表达式，返回坐标乘以 `x`、`y` 以及可选 `z` 参数后的几何体。

### `SnapToGrid`

**class SnapToGrid(*expression*, **args*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L594)**

*可用性*：[PostGIS](https://postgis.net/docs/ST_SnapToGrid.html)、SpatiaLite

接受单个地理字段或表达式，返回所有点都对齐到给定网格的几何体。几何体如何对齐到网格取决于给出的数值（浮点、整数或长整数）参数的个数。

| 参数个数 | 描述 |
|---|---|
| 1 | 一个尺寸，用于同时对齐 X 和 Y 网格。 |
| 2 | 用于对齐网格的 X 和 Y 尺寸。 |
| 4 | X、Y 尺寸以及相应的 X、Y 原点。 |

### `Transform`

**class Transform(*expression*, *srid*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L618)**

*可用性*：[PostGIS](https://postgis.net/docs/ST_Transform.html)、Oracle、SpatiaLite

接受一个地理字段或表达式以及一个 SRID 整数编码，返回转换为 `srid` 参数所指定空间参考系统的几何体。

> **注意**
>
> 某个整数 SRID 对应哪个空间参考系统可能取决于所使用的空间数据库。换句话说，Oracle 使用的 SRID 编号不一定与 PostGIS 使用的相同。

### `Translate`

**class Translate(*expression*, *x*, *y*, *z=0.0*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L629)**

*可用性*：[PostGIS](https://postgis.net/docs/ST_Translate.html)、SpatiaLite

接受单个地理字段或表达式，返回坐标按 `x`、`y` 以及可选 `z` 数值参数偏移后的几何体。

## 输入格式

### `FromWKB`

**class FromWKB(*expression*, *srid=0*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L371)**

*可用性*：MariaDB、[MySQL](https://dev.mysql.com/doc/refman/en/gis-wkb-functions.html#function_st-geomfromwkb)、Oracle、[PostGIS](https://postgis.net/docs/ST_GeomFromWKB.html)、SpatiaLite

根据[知名二进制（WKB）](https://en.wikipedia.org/wiki/Well-known_text_representation_of_geometry#Well-known_binary)表示创建几何体。可选的 `srid` 参数可用于指定结果几何体的 SRID。`srid` 在 Oracle 上会被忽略。

### `FromWKT`

**class FromWKT(*expression*, *srid=0*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L392)**

*可用性*：MariaDB、[MySQL](https://dev.mysql.com/doc/refman/en/gis-wkt-functions.html#function_st-geomfromtext)、Oracle、[PostGIS](https://postgis.net/docs/ST_GeomFromText.html)、SpatiaLite

根据[知名文本（WKT）](https://en.wikipedia.org/wiki/Well-known_text_representation_of_geometry)表示创建几何体。可选的 `srid` 参数可用于指定结果几何体的 SRID。`srid` 在 Oracle 上会被忽略。

## 输出格式

### `AsGeoJSON`

**class AsGeoJSON(*expression*, *bbox=False*, *crs=False*, *precision=8*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L188)**

*可用性*：MariaDB、[MySQL](https://dev.mysql.com/doc/refman/en/spatial-geojson-functions.html#function_st-asgeojson)、Oracle、[PostGIS](https://postgis.net/docs/ST_AsGeoJSON.html)、SpatiaLite

接受单个地理字段或表达式，返回该几何体的 [GeoJSON](https://geojson.org/) 表示。注意，结果不是完整的 GeoJSON 结构，而只是 GeoJSON 结构中 `geometry` 键的内容。另请参见 [GeoJSON 序列化器](../serializers/index.md)。

示例：

```pycon
>>> City.objects.annotate(json=AsGeoJSON("point")).get(name="Chicago").json
{"type":"Point","coordinates":[-87.65018,41.85039]}
```

| 关键字参数 | 描述 |
|---|---|
| `bbox` | 如果你希望返回的 GeoJSON 中包含边界框，请将其设置为 `True`。在 Oracle 上会被忽略。 |
| `crs` | 如果你希望返回的 GeoJSON 中包含坐标参考系统，请将其设置为 `True`。在 MySQL < 9.5、MariaDB 和 Oracle 上会被忽略。 |
| `precision` | 可用于指定 GeoJSON 表示中坐标的有效数字位数——默认值为 8。在 Oracle 上会被忽略。 |

### `AsGML`

**class AsGML(*expression*, *version=2*, *precision=8*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L212)**

*可用性*：Oracle、[PostGIS](https://postgis.net/docs/ST_AsGML.html)、SpatiaLite

接受单个地理字段或表达式，返回该几何体的[地理标记语言（GML）](https://en.wikipedia.org/wiki/Geography_Markup_Language)表示。

示例：

```pycon
>>> qs = Zipcode.objects.annotate(gml=AsGML("poly"))
>>> print(qs[0].gml)
<gml:Polygon srsName="EPSG:4326"><gml:OuterBoundaryIs>-147.78711,70.245363 ...
-147.78711,70.245363</gml:OuterBoundaryIs></gml:Polygon>
```

| 关键字参数 | 描述 |
|---|---|
| `precision` | 指定 GML 表示中坐标的有效数字位数——默认值为 8。在 Oracle 上会被忽略。 |
| `version` | 指定要使用的 GML 版本：2（默认）或 3。 |

### `AsKML`

**class AsKML(*expression*, *precision=8*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L235)**

*可用性*：[PostGIS](https://postgis.net/docs/ST_AsKML.html)、SpatiaLite

接受单个地理字段或表达式，返回该几何体的 [Keyhole 标记语言（KML）](https://developers.google.com/kml/documentation/)表示。

示例：

```pycon
>>> qs = Zipcode.objects.annotate(kml=AsKML("poly"))
>>> print(qs[0].kml)
<Polygon><outerBoundaryIs><LinearRing><coordinates>-103.04135,36.217596,0 ...
-103.04135,36.217596,0</coordinates></LinearRing></outerBoundaryIs></Polygon>
```

| 关键字参数 | 描述 |
|---|---|
| `precision` | 此关键字可用于指定 KML 表示中坐标的有效数字位数——默认值为 8。 |

### `AsSVG`

**class AsSVG(*expression*, *relative=False*, *precision=8*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L245)**

*可用性*：[PostGIS](https://postgis.net/docs/ST_AsSVG.html)、SpatiaLite

接受单个地理字段或表达式，返回该几何体的[可缩放矢量图形（SVG）](https://www.w3.org/Graphics/SVG/)表示。

| 关键字参数 | 描述 |
|---|---|
| `relative` | 如果设置为 `True`，路径数据将以相对移动的方式实现。默认为 `False`，即改用绝对移动。 |
| `precision` | 此关键字可用于指定 SVG 表示中坐标的有效数字位数——默认值为 8。 |

### `AsWKB`

**class AsWKB(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L260)**

*可用性*：MariaDB、[MySQL](https://dev.mysql.com/doc/refman/en/gis-format-conversion-functions.html#function_st-asbinary)、Oracle、[PostGIS](https://postgis.net/docs/ST_AsBinary.html)、SpatiaLite

接受单个地理字段或表达式，返回该几何体的[知名二进制（WKB）](https://en.wikipedia.org/wiki/Well-known_text_representation_of_geometry#Well-known_binary)表示。

示例：

```pycon
>>> bytes(City.objects.annotate(wkb=AsWKB("point")).get(name="Chelyabinsk").wkb)
b'\x01\x01\x00\x00\x00]3\xf9f\x9b\x91K@\x00X\x1d9\xd2\xb9N@'
```

### `AsWKT`

**class AsWKT(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L265)**

*可用性*：MariaDB、[MySQL](https://dev.mysql.com/doc/refman/en/gis-format-conversion-functions.html#function_st-astext)、Oracle、[PostGIS](https://postgis.net/docs/ST_AsText.html)、SpatiaLite

接受单个地理字段或表达式，返回该几何体的[知名文本（WKT）](https://en.wikipedia.org/wiki/Well-known_text_representation_of_geometry)表示。

示例：

```pycon
>>> City.objects.annotate(wkt=AsWKT("point")).get(name="Chelyabinsk").wkt
'POINT (55.137555 61.451728)'
```

### `GeoHash`

**class GeoHash(*expression*, *precision=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L396)**

*可用性*：MariaDB、[MySQL](https://dev.mysql.com/doc/refman/en/spatial-geohash-functions.html#function_st-geohash)、[PostGIS](https://postgis.net/docs/ST_GeoHash.html)、SpatiaLite（LWGEOM/RTTOPO）

接受单个地理字段或表达式，返回该几何体的 [GeoHash](https://en.wikipedia.org/wiki/Geohash) 表示。

`precision` 关键字参数控制结果中的字符数。

Django 6.0 中的变更：

新增了对 MariaDB 12.0.1+ 的支持。

## 杂项

### `IsEmpty`

**class IsEmpty(*expr*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L450)**

*可用性*：[PostGIS](https://postgis.net/docs/ST_IsEmpty.html)、SpatiaLite

接受一个地理字段或表达式，并测试该值是否为空几何体。如果其值为空则返回 `True`，否则返回 `False`。

Django 6.1 中的变更：

新增了对 SpatiaLite 的支持。

### `IsValid`

**class IsValid(*expr*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L460)**

*可用性*：MariaDB、[MySQL](https://dev.mysql.com/doc/refman/en/spatial-convenience-functions.html#function_st-isvalid)、[PostGIS](https://postgis.net/docs/ST_IsValid.html)、Oracle、SpatiaLite

接受一个地理字段或表达式，并测试该值的格式是否良好。如果其值为有效几何体则返回 `True`，否则返回 `False`。

Django 6.0 中的变更：

新增了对 MariaDB 12.0.1+ 的支持。

### `GeometryType`

Django 6.0 中的新功能。

**class GeometryType(*expr*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L427)**

*可用性*：[PostGIS](https://postgis.net/docs/GeometryType.html)、Oracle 23c+、MariaDB、MySQL、SpatiaLite

接受一个地理字段或表达式，返回其几何类型。

### `MemSize`

**class MemSize(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L519)**

*可用性*：[PostGIS](https://postgis.net/docs/ST_MemSize.html)

接受单个地理字段或表达式，返回该几何字段占用的内存大小（字节数）。

### `NumDimensions`

Django 6.1 中的新功能。

**class NumDimensions(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L525)**

*可用性*：[PostGIS](https://postgis.net/docs/ST_NDims.html)、SpatiaLite

接受单个几何字段或表达式，返回该几何体所使用的维度数量。

### `NumGeometries`

**class NumGeometries(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L531)**

*可用性*：MariaDB、[MySQL](https://dev.mysql.com/doc/refman/en/gis-geometrycollection-property-functions.html#function_st-numgeometries)、[PostGIS](https://postgis.net/docs/ST_NumGeometries.html)、Oracle、SpatiaLite

接受单个地理字段或表达式，如果该几何字段是集合（例如 `GEOMETRYCOLLECTION` 或 `MULTI*` 字段），则返回几何体的数量。对于单个几何体返回 1。

在 MySQL 上，对单个几何体返回 `None`。

### `NumPoints`

**class NumPoints(*expression*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/functions.py#L536)**

*可用性*：MariaDB、[MySQL](https://dev.mysql.com/doc/refman/en/gis-linestring-property-functions.html#function_st-numpoints)、[PostGIS](https://postgis.net/docs/ST_NPoints.html)、Oracle、SpatiaLite

接受单个地理字段或表达式，返回几何体中的点数。

在 MySQL 上，对任何非 `LINESTRING` 几何体返回 `None`。
