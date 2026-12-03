---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/gis/geos/
source_hash: sha256:9c4c4397a29a3d1c82bc773efe3ebc1b233c3a369830cdfd0dcd7c29d2d057cd
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# GEOS API

## 背景

### 什么是 GEOS？

[GEOS](https://libgeos.org/) 代表 **Geometry Engine - Open Source**，是一个 C++ 库，从 [Java Topology Suite](https://sourceforge.net/projects/jts-topo-suite/) 移植而来。GEOS 实现了 OpenGIS [Simple Features for SQL](https://www.ogc.org/standard/sfs/) 的空间谓词函数和空间算子。GEOS 现在是 OSGeo 项目，最初由加拿大维多利亚的 [Refractions Research](http://www.refractions.net/) 开发和维护。

### 特性

GeoDjango 为 GEOS 库实现了一个高层的 Python 封装，其特性包括：

- 一个 BSD 许可的 GEOS 几何例程接口，完全用 Python 借助 `ctypes` 实现。
- 与 GeoDjango 松散耦合。例如，[`GEOSGeometry`](#django.contrib.gis.geos.GEOSGeometry) 对象可以在 Django 项目/应用之外使用。换言之，无需设置 [`DJANGO_SETTINGS_MODULE`](../../../../topics/settings/index.md#envvar-DJANGO_SETTINGS_MODULE) 或使用数据库等。
- 可变性：[`GEOSGeometry`](#django.contrib.gis.geos.GEOSGeometry) 对象可以被修改。
- 经过跨平台测试。

## 教程

本节简要介绍并演示如何使用 [`GEOSGeometry`](#django.contrib.gis.geos.GEOSGeometry) 对象。

### 创建几何

可以通过几种方式创建 [`GEOSGeometry`](#django.contrib.gis.geos.GEOSGeometry) 对象。第一种是直接基于某种空间输入实例化该对象——下面的示例分别从 WKT、HEX、WKB 和 GeoJSON 创建同一个几何：

```pycon
>>> from django.contrib.gis.geos import GEOSGeometry
>>> pnt = GEOSGeometry("POINT(5 23)")  # WKT
>>> pnt = GEOSGeometry("010100000000000000000014400000000000003740")  # HEX
>>> pnt = GEOSGeometry(
...     memoryview(
...         b"\x01\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x14@\x00\x00\x00\x00\x00\x007@"
...     )
... )  # WKB
>>> pnt = GEOSGeometry(
...     '{ "type": "Point", "coordinates": [ 5.000000, 23.000000 ] }'
... )  # GeoJSON
```

另一种方式是使用你希望创建的特定几何类型的构造函数。例如，可以通过把 X 和 Y 坐标传入其构造函数来创建 [`Point`](#django.contrib.gis.geos.Point) 对象：

```pycon
>>> from django.contrib.gis.geos import Point
>>> pnt = Point(5, 23)
```

所有这些构造函数都接受关键字参数 `srid`。例如：

```pycon
>>> from django.contrib.gis.geos import GEOSGeometry, LineString, Point
>>> print(GEOSGeometry("POINT (0 0)", srid=4326))
SRID=4326;POINT (0 0)
>>> print(LineString((0, 0), (1, 1), srid=4326))
SRID=4326;LINESTRING (0 0, 1 1)
>>> print(Point(0, 0, srid=32140))
SRID=32140;POINT (0 0)
```

最后，还有 [`fromfile()`](#django.contrib.gis.geos.fromfile) 工厂方法，它可以返回从文件读取的 [`GEOSGeometry`](#django.contrib.gis.geos.GEOSGeometry) 对象：

```pycon
>>> from django.contrib.gis.geos import fromfile
>>> pnt = fromfile("/path/to/pnt.wkt")
>>> pnt = fromfile(open("/path/to/pnt.wkt"))
```

> **我的日志里充满了与 GEOS 相关的错误**
>
> 你发现很多 `TypeError` 或 `AttributeError` 异常填满了 Web 服务器的日志文件。这通常意味着你在某些 Python 模块的顶层创建了 GEOS 对象。于是，由于垃圾回收器中的竞态条件，你的模块可能在 GEOS 对象之前被垃圾回收。为避免这种情况，请在函数/方法的局部作用域内创建 [`GEOSGeometry`](#django.contrib.gis.geos.GEOSGeometry) 对象。

### 几何是 Pythonic 的

[`GEOSGeometry`](#django.contrib.gis.geos.GEOSGeometry) 对象是“Pythonic”的，换言之，可以用标准的 Python 约定访问、修改和迭代其组成部分。例如，你可以迭代 [`Point`](#django.contrib.gis.geos.Point) 中的坐标：

```pycon
>>> pnt = Point(5, 23)
>>> [coord for coord in pnt]
[5.0, 23.0]
```

对于任何几何对象，都可以使用 [`GEOSGeometry.coords`](#django.contrib.gis.geos.GEOSGeometry.coords) 属性以 Python 元组的形式获取几何坐标：

```pycon
>>> pnt.coords
(5.0, 23.0)
```

你可以使用标准的 Python 索引技巧获取/设置几何的组成部分。不过，返回的内容取决于对象的几何类型。例如，对 [`LineString`](#django.contrib.gis.geos.LineString) 索引会返回一个坐标元组：

```pycon
>>> from django.contrib.gis.geos import LineString
>>> line = LineString((0, 0), (0, 50), (50, 50), (50, 0), (0, 0))
>>> line[0]
(0.0, 0.0)
>>> line[-2]
(50.0, 0.0)
```

而对 [`Polygon`](#django.contrib.gis.geos.Polygon) 索引则会返回与该索引对应的环（一个 [`LinearRing`](#django.contrib.gis.geos.LinearRing) 对象）：

```pycon
>>> from django.contrib.gis.geos import Polygon
>>> poly = Polygon(((0.0, 0.0), (0.0, 50.0), (50.0, 50.0), (50.0, 0.0), (0.0, 0.0)))
>>> poly[0]
<LinearRing object at 0x1044395b0>
>>> poly[0][-2]  # second-to-last coordinate of external ring
(50.0, 0.0)
```

此外，几何的坐标/组成部分可以像 Python 列表一样被添加或修改：

```pycon
>>> line[0] = (1.0, 1.0)
>>> line.pop()
(0.0, 0.0)
>>> line.append((1.0, 1.0))
>>> line.coords
((1.0, 1.0), (0.0, 50.0), (50.0, 50.0), (50.0, 0.0), (1.0, 1.0))
```

几何支持类集合（set-like）运算符：

```pycon
>>> from django.contrib.gis.geos import LineString
>>> ls1 = LineString((0, 0), (2, 2))
>>> ls2 = LineString((1, 1), (3, 3))
>>> print(ls1 | ls2)  # equivalent to `ls1.union(ls2)`
MULTILINESTRING ((0 0, 1 1), (1 1, 2 2), (2 2, 3 3))
>>> print(ls1 & ls2)  # equivalent to `ls1.intersection(ls2)`
LINESTRING (1 1, 2 2)
>>> print(ls1 - ls2)  # equivalent to `ls1.difference(ls2)`
LINESTRING(0 0, 1 1)
>>> print(ls1 ^ ls2)  # equivalent to `ls1.sym_difference(ls2)`
MULTILINESTRING ((0 0, 1 1), (2 2, 3 3))
```

> **相等运算符不检查空间相等性**
>
> [`GEOSGeometry`](#django.contrib.gis.geos.GEOSGeometry) 的相等运算符使用 [`equals_exact()`](#django.contrib.gis.geos.GEOSGeometry.equals_exact)，而不是 [`equals()`](#django.contrib.gis.geos.GEOSGeometry.equals)，也就是说，它要求被比较的几何在相同位置具有相同坐标、并且 SRID 相同：
>
> ```pycon
> >>> from django.contrib.gis.geos import LineString
> >>> ls1 = LineString((0, 0), (1, 1))
> >>> ls2 = LineString((1, 1), (0, 0))
> >>> ls3 = LineString((1, 1), (0, 0), srid=4326)
> >>> ls1.equals(ls2)
> True
> >>> ls1 == ls2
> False
> >>> ls3 == ls2  # different SRIDs
> False
> ```

## 几何对象

### `GEOSGeometry`

**class GEOSGeometry(*geo_input*, *srid=None*, ***, *max_geom_collections=198*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/geos/geometry.py#L746)**

**参数：**

- **geo_input** – 几何输入值（字符串或 [`memoryview`](https://docs.python.org/3/builtins/stdtypes.html#memoryview)）
- **srid** ([*int*](https://docs.python.org/3/builtins/functions.html#int)) – 空间参考标识符
- **max_geom_collections** – 在拒绝解析之前允许的嵌套几何集合的最大数量

这是所有 GEOS 几何对象的基类。它基于给定的 `geo_input` 参数初始化，然后采用正确的几何子类（例如，`GEOSGeometry('POINT(1 1)')` 会创建一个 [`Point`](#django.contrib.gis.geos.Point) 对象）。

如果给出了 `srid` 参数，并且 `geo_input` 没有 SRID，则它会被设为所创建几何的 SRID。如果通过 `geo_input` 和 `srid` 参数提供了不同的 SRID，会抛出 `ValueError`：

```pycon
>>> from django.contrib.gis.geos import GEOSGeometry
>>> GEOSGeometry("POINT EMPTY", srid=4326).ewkt
'SRID=4326;POINT EMPTY'
>>> GEOSGeometry("SRID=4326;POINT EMPTY", srid=4326).ewkt
'SRID=4326;POINT EMPTY'
>>> GEOSGeometry("SRID=1;POINT EMPTY", srid=4326)
Traceback (most recent call last):
...
ValueError: Input geometry already has SRID: 1.
```

接受以下输入格式及其对应的 Python 类型：

| 格式 | 输入类型 |
|---|---|
| WKT / EWKT | `str` |
| HEX / HEXEWKB | `str` |
| WKB / EWKB | `memoryview` |
| [**GeoJSON**](https://datatracker.ietf.org/doc/html/rfc7946.html) | `str` |

对于 GeoJSON 格式，SRID 根据 `crs` 成员设置。如果没有提供 `crs`，SRID 默认为 4326。（`crs` 成员已从 GeoJSON 规范中[**移除**](https://datatracker.ietf.org/doc/html/rfc7946.html#section-4)，一些客户端认为它是无效的。）

> **不允许引用外部 `crs` 定义**
>
> 当发现对某个外部资源的 CRS 引用时，会在把输入转发给 GDAL 之前抛出 `SuspiciousOperation`。

Django 5.2.19 中的变更：

新增了针对外部坐标参考系统抛出 `SuspiciousOperation` 的行为。

**classmethod GEOSGeometry.from_gml(*gml_string*)**

根据给定的 GML 字符串构造一个 [`GEOSGeometry`](#django.contrib.gis.geos.GEOSGeometry)。

#### 属性

**GEOSGeometry.coords**

以元组形式返回几何的坐标。

**GEOSGeometry.dims**

返回几何的维度：

- 对 [`Point`](#django.contrib.gis.geos.Point) 和 [`MultiPoint`](#django.contrib.gis.geos.MultiPoint) 为 `0`
- 对 [`LineString`](#django.contrib.gis.geos.LineString) 和 [`MultiLineString`](#django.contrib.gis.geos.MultiLineString) 为 `1`
- 对 [`Polygon`](#django.contrib.gis.geos.Polygon) 和 [`MultiPolygon`](#django.contrib.gis.geos.MultiPolygon) 为 `2`
- 对空的 [`GeometryCollection`](#django.contrib.gis.geos.GeometryCollection) 为 `-1`
- 对非空的 [`GeometryCollection`](#django.contrib.gis.geos.GeometryCollection) 为其元素的最大维度

**GEOSGeometry.empty**

返回几何中的点集是否为空。

**GEOSGeometry.geom_type**

返回与几何类型对应的字符串。例如：

```pycon
>>> pnt = GEOSGeometry("POINT(5 23)")
>>> pnt.geom_type
'Point'
```

**GEOSGeometry.geom_typeid**

返回 GEOS 几何类型标识号。下表给出了每种几何类型的值：

| 几何 | ID |
|---|---|
| [`Point`](#django.contrib.gis.geos.Point) | 0 |
| [`LineString`](#django.contrib.gis.geos.LineString) | 1 |
| [`LinearRing`](#django.contrib.gis.geos.LinearRing) | 2 |
| [`Polygon`](#django.contrib.gis.geos.Polygon) | 3 |
| [`MultiPoint`](#django.contrib.gis.geos.MultiPoint) | 4 |
| [`MultiLineString`](#django.contrib.gis.geos.MultiLineString) | 5 |
| [`MultiPolygon`](#django.contrib.gis.geos.MultiPolygon) | 6 |
| [`GeometryCollection`](#django.contrib.gis.geos.GeometryCollection) | 7 |

**GEOSGeometry.num_coords**

返回几何中坐标的数量。

**GEOSGeometry.num_geom**

返回该几何中几何的数量。换言之，除几何集合外的任何对象都会返回 1。

**GEOSGeometry.hasz**

返回一个布尔值，指示几何是否具有 Z 维度。

**GEOSGeometry.hasm**

Django 6.0 中的新增功能。

返回一个布尔值，指示几何是否具有 M 维度。需要 GEOS 3.12。

**GEOSGeometry.ring**

返回一个布尔值，指示几何是否为 `LinearRing`。

**GEOSGeometry.simple**

返回一个布尔值，指示几何是否“简单”。一个几何是简单的，当且仅当它不自交（边界点除外）。例如，[`LineString`](#django.contrib.gis.geos.LineString) 对象如果自交就不是简单的。因此，[`LinearRing`](#django.contrib.gis.geos.LinearRing) 和 [`Polygon`](#django.contrib.gis.geos.Polygon) 对象总是简单的，因为按定义它们不可能自交。

**GEOSGeometry.valid**

返回一个布尔值，指示几何是否有效。

**GEOSGeometry.valid_reason**

返回描述几何为何无效的字符串。

**GEOSGeometry.srid**

可用于获取或设置与该几何关联的 SRID 的属性。例如：

```pycon
>>> pnt = Point(5, 23)
>>> print(pnt.srid)
None
>>> pnt.srid = 4326
>>> pnt.srid
4326
```

#### 输出属性

本节中的属性把 [`GEOSGeometry`](#django.contrib.gis.geos.GEOSGeometry) 对象导出为另一种形式。这种输出可以是字符串、缓冲区，甚至另一个对象。

**GEOSGeometry.ewkt**

返回几何的“扩展”熟知文本（Well-Known Text）。这种表示是 PostGIS 特有的，是 OGC WKT 标准的超集。[[1]](#fnogc) 本质上就是在 WKT 表示前面加上 SRID，例如 `SRID=4326;POINT(5 23)`。

> **备注**
>
> 该属性的输出不包含 PostGIS 在其 EWKT 表示中支持的 3dm、3dz 和 4d 信息。

**GEOSGeometry.hex**

以十六进制形式返回该几何的 WKB。请注意，SRID 值不包含在这种表示中，因为它不是 OGC 规范的一部分（请改用 [`GEOSGeometry.hexewkb`](#django.contrib.gis.geos.GEOSGeometry.hexewkb) 属性）。

**GEOSGeometry.hexewkb**

以十六进制形式返回该几何的 EWKB。这是 WKB 规范的扩展，包含属于该几何的 SRID 值。

**GEOSGeometry.json**

返回几何的 GeoJSON 表示。注意结果不是完整的 GeoJSON 结构，而只是 GeoJSON 结构中 `geometry` 键的内容。另见 [GeoJSON 序列化器](../serializers/index.md)。

**GEOSGeometry.geojson**

[`GEOSGeometry.json`](#django.contrib.gis.geos.GEOSGeometry.json) 的别名。

**GEOSGeometry.kml**

返回几何的 [KML](https://developers.google.com/kml/documentation/)（Keyhole Markup Language）表示。这只应用于 SRID 为 4326（WGS84）的几何，但这一限制并未强制实施。

**GEOSGeometry.ogr**

返回与 GEOS 几何对应的 [`OGRGeometry`](../gdal/index.md#django.contrib.gis.gdal.OGRGeometry) 对象。

**GEOSGeometry.wkb**

以 Python 缓冲区的形式返回该几何的 WKB（Well-Known Binary）表示。不包含 SRID 值，请改用 [`GEOSGeometry.ewkb`](#django.contrib.gis.geos.GEOSGeometry.ewkb) 属性。

**GEOSGeometry.ewkb**

以 Python 缓冲区的形式返回该几何的 EWKB 表示。这是 WKB 规范的扩展，包含属于该几何的任何 SRID 值。

**GEOSGeometry.wkt**

返回几何的熟知文本（OGC 标准）。

#### 空间谓词方法

以下所有空间谓词方法都接受另一个 [`GEOSGeometry`](#django.contrib.gis.geos.GEOSGeometry) 实例（`other`）作为参数，并返回一个布尔值。

**GEOSGeometry.contains(*other*)**

如果 [`other.within(this)`](#django.contrib.gis.geos.GEOSGeometry.within) 返回 `True`，则返回 `True`。

**GEOSGeometry.covers(*other*)**

如果该几何覆盖指定的几何，则返回 `True`。

`covers` 谓词有以下等价的定义：

- 另一个几何的每个点都是该几何的某个点。
- 两个几何的 [DE-9IM](https://en.wikipedia.org/wiki/DE-9IM) 相交矩阵为 `T*****FF*`、`*T****FF*`、`***T**FF*` 或 `****T*FF*`。

如果任一几何为空，则返回 `False`。

该谓词与 [`GEOSGeometry.contains()`](#django.contrib.gis.geos.GEOSGeometry.contains) 类似，但更具包容性（也就是说对更多情况返回 `True`）。特别是，与 [`contains()`](#django.contrib.gis.geos.GEOSGeometry.contains) 不同，它不区分几何边界上的点和内部的点。在大多数情况下，应优先使用 `covers()` 而不是 [`contains()`](#django.contrib.gis.geos.GEOSGeometry.contains)。额外的好处是，`covers()` 更适合优化，因此性能应当优于 [`contains()`](#django.contrib.gis.geos.GEOSGeometry.contains)。

**GEOSGeometry.crosses(*other*)**

如果两个几何的 DE-9IM 相交矩阵为 `T*T******`（针对一个点与一条曲线、一个点与一个区域，或一条线与一个区域）或 `0********`（针对两条曲线），则返回 `True`。

**GEOSGeometry.disjoint(*other*)**

如果两个几何的 DE-9IM 相交矩阵为 `FF*FF****`，则返回 `True`。

**GEOSGeometry.equals(*other*)**

如果两个几何的 DE-9IM 相交矩阵为 `T*F**FFF*`，则返回 `True`。

**GEOSGeometry.equals_exact(*other*, *tolerance=0*)**

如果两个几何在指定容差范围内完全相等，则返回真。`tolerance` 值应当是一个浮点数，表示比较时的误差容限，例如 `poly1.equals_exact(poly2, 0.001)` 会把相等性比较到千分之一个单位以内。

**GEOSGeometry.equals_identical(*other*)**

通过检查所有顶点的结构、顺序和值在所有维度上是否完全相同，如果两个几何逐点等价，则返回 `True`。`NaN` 值被视为与其他 `NaN` 值相等。需要 GEOS 3.12。

**GEOSGeometry.intersects(*other*)**

如果 [`GEOSGeometry.disjoint()`](#django.contrib.gis.geos.GEOSGeometry.disjoint) 为 `False`，则返回 `True`。

**GEOSGeometry.overlaps(*other*)**

如果两个几何的 DE-9IM 相交矩阵为 `T*T***T**`（针对两个点或两个面）或 `1*T***T**`（针对两条曲线），则返回真。

**GEOSGeometry.relate_pattern(*other*, *pattern*)**

如果该几何与另一个几何的 DE-9IM 相交矩阵中的元素与给定的 `pattern` 匹配，则返回 `True`——它是由以下字符表中九个字符组成的字符串：{`T`、`F`、`*`、`0`}。

**GEOSGeometry.touches(*other*)**

如果两个几何的 DE-9IM 相交矩阵为 `FT*******`、`F**T*****` 或 `F***T****`，则返回 `True`。

**GEOSGeometry.within(*other*)**

如果两个几何的 DE-9IM 相交矩阵为 `T*F**F***`，则返回 `True`。

#### 拓扑方法

**GEOSGeometry.buffer(*width*, *quadsegs=8*)**

返回一个 [`GEOSGeometry`](#django.contrib.gis.geos.GEOSGeometry)，表示与该几何距离小于或等于给定 `width` 的所有点。可选的 `quadsegs` 关键字设置用于近似四分之一圆的线段数量（默认为 8）。

**GEOSGeometry.buffer_with_style(*width*, *quadsegs=8*, *end_cap_style=1*, *join_style=1*, *mitre_limit=5.0*)**

与 [`buffer()`](#django.contrib.gis.geos.GEOSGeometry.buffer) 相同，但允许自定义缓冲区的样式。

- `end_cap_style` 可以是圆头（`1`）、平头（`2`）或方头（`3`）。
- `join_style` 可以是圆角（`1`）、斜接（`2`）或斜切（`3`）。
- 斜接比例限制（`mitre_limit`）只影响斜接的接头样式。

**GEOSGeometry.difference(*other*)**

返回一个 [`GEOSGeometry`](#django.contrib.gis.geos.GEOSGeometry)，表示构成该几何但不构成另一个几何的那些点。

**GEOSGeometry.interpolate(*distance*)**

**GEOSGeometry.interpolate_normalized(*distance*)**

给定一个距离（浮点数），返回该几何（[`LineString`](#django.contrib.gis.geos.LineString) 或 [`MultiLineString`](#django.contrib.gis.geos.MultiLineString)）中处于该距离处的点（或最接近的点）。归一化版本把距离取为介于 0（起点）和 1（终点）之间的浮点数。

与 [`GEOSGeometry.project()`](#django.contrib.gis.geos.GEOSGeometry.project) 互为逆操作。

**GEOSGeometry.intersection(*other*)**

返回一个 [`GEOSGeometry`](#django.contrib.gis.geos.GEOSGeometry)，表示该几何与另一个几何共享的点。

**GEOSGeometry.project(*point*)**

**GEOSGeometry.project_normalized(*point*)**

返回从该几何（[`LineString`](#django.contrib.gis.geos.LineString) 或 [`MultiLineString`](#django.contrib.gis.geos.MultiLineString)）起点到投影到该几何上的点（也就是该线上距离给定点最近的点）的距离（浮点数）。归一化版本返回介于 0（起点）和 1（终点）之间的浮点距离。

与 [`GEOSGeometry.interpolate()`](#django.contrib.gis.geos.GEOSGeometry.interpolate) 互为逆操作。

**GEOSGeometry.relate(*other*)**

返回 DE-9IM 相交矩阵（一个字符串），表示该几何与另一个几何之间的拓扑关系。

**GEOSGeometry.simplify(*tolerance=0.0*, *preserve_topology=False*)**

使用 Douglas-Peucker 算法返回一个简化到指定容差的新 [`GEOSGeometry`](#django.contrib.gis.geos.GEOSGeometry)。容差值越高，输出中的点越少。如果没有提供容差，默认为 0。

默认情况下，该函数不保持拓扑。例如，[`Polygon`](#django.contrib.gis.geos.Polygon) 对象可能被拆分、塌缩成线，或者消失。[`Polygon`](#django.contrib.gis.geos.Polygon) 的孔洞可能被创建或消失，线也可能交叉。通过指定 `preserve_topology=True`，结果将具有与输入相同的维度和组成部分数量；不过这会显著变慢。

**GEOSGeometry.sym_difference(*other*)**

返回一个 [`GEOSGeometry`](#django.contrib.gis.geos.GEOSGeometry)，其中合并了该几何中不在另一个几何中的点，以及另一个几何中不在该几何中的点。

**GEOSGeometry.union(*other*)**

返回一个 [`GEOSGeometry`](#django.contrib.gis.geos.GEOSGeometry)，表示该几何与另一个几何中的所有点。

#### 拓扑属性

**GEOSGeometry.boundary**

以新分配的 Geometry 对象形式返回边界。

**GEOSGeometry.centroid**

返回一个 [`Point`](#django.contrib.gis.geos.Point) 对象，表示该几何的几何中心。该点并不保证位于几何内部。

**GEOSGeometry.convex_hull**

返回包含该几何中所有点的最小 [`Polygon`](#django.contrib.gis.geos.Polygon)。

**GEOSGeometry.envelope**

返回一个 [`Polygon`](#django.contrib.gis.geos.Polygon)，表示该几何的包围包络。请注意，如果输入几何是一个点，它也可能返回一个 [`Point`](#django.contrib.gis.geos.Point)。

**GEOSGeometry.point_on_surface**

计算并返回一个保证位于该几何内部的 [`Point`](#django.contrib.gis.geos.Point)。

**GEOSGeometry.unary_union**

计算该几何所有元素的并集。

结果遵循以下约定：

- 对一组 [`LineString`](#django.contrib.gis.geos.LineString) 求并集，效果是完全对线段进行节点化并溶解。
- 对一组 [`Polygon`](#django.contrib.gis.geos.Polygon) 求并集，总是返回一个 [`Polygon`](#django.contrib.gis.geos.Polygon) 或 [`MultiPolygon`](#django.contrib.gis.geos.MultiPolygon) 几何（与 [`GEOSGeometry.union()`](#django.contrib.gis.geos.GEOSGeometry.union) 不同，后者在发生拓扑塌缩时可能返回维度更低的几何）。

#### 其他属性与方法

**GEOSGeometry.area**

该属性返回几何的面积。

**GEOSGeometry.extent**

该属性返回该几何的范围，形式为一个 4 元组，由 `(xmin, ymin, xmax, ymax)` 组成。

**GEOSGeometry.clone()**

该方法返回一个 [`GEOSGeometry`](#django.contrib.gis.geos.GEOSGeometry)，它是原对象的克隆。

**GEOSGeometry.distance(*geom*)**

返回该几何与给定 `geom`（另一个 [`GEOSGeometry`](#django.contrib.gis.geos.GEOSGeometry) 对象）上最近点之间的距离。

> **备注**
>
> GEOS 的距离计算是线性的——换言之，即使 SRID 指定了地理坐标系统，GEOS 也不会执行球面计算。

**GEOSGeometry.length**

返回该几何的长度（例如，对 [`Point`](#django.contrib.gis.geos.Point) 为 0，对 [`LineString`](#django.contrib.gis.geos.LineString) 为其长度，对 [`Polygon`](#django.contrib.gis.geos.Polygon) 为其周长）。

**GEOSGeometry.prepared**

返回该几何内容的 GEOS `PreparedGeometry`。`PreparedGeometry` 对象针对 contains、intersects、covers、crosses、disjoint、overlaps、touches 和 within 操作进行了优化。更多信息请参阅[预备几何](#prepared-geometries)文档。

**GEOSGeometry.srs**

返回与该几何的 SRID 对应的 [`SpatialReference`](../gdal/index.md#django.contrib.gis.gdal.SpatialReference) 对象，或 `None`。

**GEOSGeometry.transform(*ct*, *clone=False*)**

根据给定的坐标转换参数（`ct`）转换几何，该参数可以是一个整数 SRID、空间参考 WKT 字符串、PROJ 字符串、[`SpatialReference`](../gdal/index.md#django.contrib.gis.gdal.SpatialReference) 对象，或 [`CoordTransform`](../gdal/index.md#django.contrib.gis.gdal.CoordTransform) 对象。默认情况下，几何会被就地转换，不返回任何内容。不过如果设置了 `clone` 关键字，则不会修改该几何，而是返回转换后的克隆。

> **备注**
>
> 如果 GDAL 不可用，或者该几何的 SRID 为 `None` 或小于 0，则抛出 [`GEOSException`](#django.contrib.gis.geos.GEOSException)。如果使用 [`CoordTransform`](../gdal/index.md#django.contrib.gis.gdal.CoordTransform) 对象调用，则不会对该几何的 SRID 施加任何限制。

**GEOSGeometry.make_valid()**

返回一个等价的合法 [`GEOSGeometry`](#django.contrib.gis.geos.GEOSGeometry)，并尽量不丢失任何输入顶点。如果几何已经合法，则原样返回。这类似于 [`MakeValid`](../functions/index.md#django.contrib.gis.db.models.functions.MakeValid) 数据库函数。

**GEOSGeometry.normalize(*clone=False*)**

把该几何转换为规范形式。如果设置了 `clone` 关键字，则不会修改该几何，而是返回该几何归一化后的克隆：

```pycon
>>> g = MultiPoint(Point(0, 0), Point(2, 2), Point(1, 1))
>>> print(g)
MULTIPOINT (0 0, 2 2, 1 1)
>>> g.normalize()
>>> print(g)
MULTIPOINT (2 2, 1 1, 0 0)
```

### `Point`

**class Point(*x=None*, *y=None*, *z=None*, *srid=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/geos/point.py#L9)**

`Point` 对象使用表示点各分量坐标的参数来实例化，也可以使用单个坐标序列。例如，下面是等价的：

```pycon
>>> pnt = Point(5, 23)
>>> pnt = Point([5, 23])
```

空的 `Point` 对象可以通过不传参数或传入空序列来实例化。下面是等价的：

```pycon
>>> pnt = Point()
>>> pnt = Point([])
```

### `LineString`

**class LineString(**args*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/geos/linestring.py#L9)**

`LineString` 对象使用坐标序列或 [`Point`](#django.contrib.gis.geos.Point) 对象的序列作为参数来实例化。例如，下面是等价的：

```pycon
>>> ls = LineString((0, 0), (1, 1))
>>> ls = LineString(Point(0, 0), Point(1, 1))
```

此外，`LineString` 对象也可以通过传入单个坐标序列或 [`Point`](#django.contrib.gis.geos.Point) 对象序列来创建：

```pycon
>>> ls = LineString(((0, 0), (1, 1)))
>>> ls = LineString([Point(0, 0), Point(1, 1)])
```

空的 `LineString` 对象可以通过不传参数或传入空序列来实例化。下面是等价的：

```pycon
>>> ls = LineString()
>>> ls = LineString([])
```

**closed**

返回该 `LineString` 是否闭合。

### `LinearRing`

**class LinearRing(**args*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/geos/linestring.py#L185)**

`LinearRing` 对象的构造方式与 [`LineString`](#django.contrib.gis.geos.LineString) 对象完全相同，不过坐标必须是*闭合*的，也就是说第一个坐标必须与最后一个坐标相同。例如：

```pycon
>>> ls = LinearRing((0, 0), (0, 1), (1, 1), (0, 0))
```

注意 `(0, 0)` 是第一个也是最后一个坐标——如果它们不相等，就会抛出错误。

**is_counterclockwise[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/geos/linestring.py#L190)**

返回该 `LinearRing` 是否为逆时针方向。

### `Polygon`

**class Polygon(**args*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/geos/polygon.py#L7)**

`Polygon` 对象可以通过传入表示多边形各环的参数来实例化。参数必须要么是 [`LinearRing`](#django.contrib.gis.geos.LinearRing) 实例，要么是可用于构造 [`LinearRing`](#django.contrib.gis.geos.LinearRing) 的序列：

```pycon
>>> ext_coords = ((0, 0), (0, 1), (1, 1), (1, 0), (0, 0))
>>> int_coords = ((0.4, 0.4), (0.4, 0.6), (0.6, 0.6), (0.6, 0.4), (0.4, 0.4))
>>> poly = Polygon(ext_coords, int_coords)
>>> poly = Polygon(LinearRing(ext_coords), LinearRing(int_coords))
```

**classmethod from_bbox(*bbox*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/geos/polygon.py#L58)**

根据给定的包围盒（一个由 `(xmin, ymin, xmax, ymax)` 组成的 4 元组）返回一个多边形对象。

**num_interior_rings[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/geos/polygon.py#L155)**

返回该几何中内部环的数量。

> **比较多边形**
>
> 注意，可以直接用 `<` 或 `>` 比较 `Polygon` 对象，但由于比较是通过 Polygon 的 [`LineString`](#django.contrib.gis.geos.LineString) 进行的，所以意义不大（不过它是一致的且快速）。你随时可以用 [`area`](#django.contrib.gis.geos.GEOSGeometry.area) 属性强制进行比较：
>
> ```pycon
> >>> if poly_1.area > poly_2.area:
> ...     pass
> ...
> ```

## 几何集合

### `MultiPoint`

**class MultiPoint(**args*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/geos/collections.py#L101)**

`MultiPoint` 对象可以通过传入 [`Point`](#django.contrib.gis.geos.Point) 对象作为参数来实例化，也可以传入一个由 [`Point`](#django.contrib.gis.geos.Point) 对象组成的单一序列：

```pycon
>>> mp = MultiPoint(Point(0, 0), Point(1, 1))
>>> mp = MultiPoint((Point(0, 0), Point(1, 1)))
```

### `MultiLineString`

**class MultiLineString(**args*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/geos/collections.py#L106)**

`MultiLineString` 对象可以通过传入 [`LineString`](#django.contrib.gis.geos.LineString) 对象作为参数来实例化，也可以传入一个由 [`LineString`](#django.contrib.gis.geos.LineString) 对象组成的单一序列：

```pycon
>>> ls1 = LineString((0, 0), (1, 1))
>>> ls2 = LineString((2, 2), (3, 3))
>>> mls = MultiLineString(ls1, ls2)
>>> mls = MultiLineString([ls1, ls2])
```

**merged**

返回一个 [`LineString`](#django.contrib.gis.geos.LineString)，表示对此 `MultiLineString` 中所有组成部分进行线段合并的结果。

**closed**

当且仅当所有元素都是闭合的时返回 `True`。

### `MultiPolygon`

**class MultiPolygon(**args*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/geos/collections.py#L111)**

`MultiPolygon` 对象可以通过传入 [`Polygon`](#django.contrib.gis.geos.Polygon) 对象作为参数来实例化，也可以传入一个由 [`Polygon`](#django.contrib.gis.geos.Polygon) 对象组成的单一序列：

```pycon
>>> p1 = Polygon(((0, 0), (0, 1), (1, 1), (0, 0)))
>>> p2 = Polygon(((1, 1), (1, 2), (2, 2), (1, 1)))
>>> mp = MultiPolygon(p1, p2)
>>> mp = MultiPolygon([p1, p2])
```

### `GeometryCollection`

**class GeometryCollection(**args*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/geos/collections.py#L14)**

`GeometryCollection` 对象可以通过传入其他 [`GEOSGeometry`](#django.contrib.gis.geos.GEOSGeometry) 作为参数来实例化，也可以传入一个由 [`GEOSGeometry`](#django.contrib.gis.geos.GEOSGeometry) 对象组成的单一序列：

```pycon
>>> poly = Polygon(((0, 0), (0, 1), (1, 1), (0, 0)))
>>> gc = GeometryCollection(Point(0, 0), MultiPoint(Point(0, 0), Point(1, 1)), poly)
>>> gc = GeometryCollection((Point(0, 0), MultiPoint(Point(0, 0), Point(1, 1)), poly))
```

## 预备几何

要获得预备几何（prepared geometry），请访问 [`GEOSGeometry.prepared`](#django.contrib.gis.geos.GEOSGeometry.prepared) 属性。一旦你有了 `PreparedGeometry` 实例，就可以把它下面列出的空间谓词方法与其他 `GEOSGeometry` 对象一起使用。使用预备几何的操作可以快上几个数量级——预备的几何越复杂，操作的速度提升就越大。更多信息请参阅 [GEOS wiki 上关于预备几何的页面](https://trac.osgeo.org/geos/wiki/PreparedGeometry)。

例如：

```pycon
>>> from django.contrib.gis.geos import Point, Polygon
>>> poly = Polygon.from_bbox((0, 0, 5, 5))
>>> prep_poly = poly.prepared
>>> prep_poly.contains(Point(2.5, 2.5))
True
```

### `PreparedGeometry`

**class PreparedGeometry**

`PreparedGeometry` 上的所有方法都接受一个 `other` 参数，它必须是 [`GEOSGeometry`](#django.contrib.gis.geos.GEOSGeometry) 实例。

**contains(*other*)**

**contains_properly(*other*)**

**covers(*other*)**

**crosses(*other*)**

**disjoint(*other*)**

**intersects(*other*)**

**overlaps(*other*)**

**touches(*other*)**

**within(*other*)**

## 几何工厂

**fromfile(*file_h*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/geos/factory.py#L4)**

**参数：**

**file_h**（一个 Python `file` 对象或文件的字符串路径）– 包含空间数据的输入文件

**返回类型：**

与文件中空间数据对应的 [`GEOSGeometry`](#django.contrib.gis.geos.GEOSGeometry)

示例：

```pycon
>>> from django.contrib.gis.geos import fromfile
>>> g = fromfile("/home/bob/geom.wkt")
```

**fromstr(*string*, *srid=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/geos/factory.py#L31)**

**参数：**

- **string** ([*str*](https://docs.python.org/3/builtins/stdtypes.html#str)) – 包含空间数据的字符串
- **srid** ([*int*](https://docs.python.org/3/builtins/functions.html#int)) – 空间参考标识符

**返回类型：**

与字符串中空间数据对应的 [`GEOSGeometry`](#django.contrib.gis.geos.GEOSGeometry)

`fromstr(string, srid)` 等价于 [`GEOSGeometry(string, srid)`](#django.contrib.gis.geos.GEOSGeometry)。

示例：

```pycon
>>> from django.contrib.gis.geos import fromstr
>>> pnt = fromstr("POINT(-90.5 29.5)", srid=4326)
```

## I/O 对象

### 读取器对象

读取器 I/O 类会从传给其 `read(geom)` 方法的 WKB 和/或 WKT 输入返回一个 [`GEOSGeometry`](#django.contrib.gis.geos.GEOSGeometry) 实例。

**class WKBReader[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/geos/io.py#L19)**

示例：

```pycon
>>> from django.contrib.gis.geos import WKBReader
>>> wkb_r = WKBReader()
>>> wkb_r.read("0101000000000000000000F03F000000000000F03F")
<Point object at 0x103a88910>
```

**class WKTReader[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/geos/io.py#L25)**

示例：

```pycon
>>> from django.contrib.gis.geos import WKTReader
>>> wkt_r = WKTReader()
>>> wkt_r.read("POINT(1 1)")
<Point object at 0x103a88b50>
```

### 写入器对象

所有写入器对象都有一个 `write(geom)` 方法，返回给定几何的 WKB 或 WKT。此外，[`WKBWriter`](#django.contrib.gis.geos.WKBWriter) 对象还有一些属性，可用于改变字节序，和/或包含 SRID 值（也就是 EWKB）。

**class WKBWriter(*dim=2*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/geos/prototypes/io.py#L439)**

`WKBWriter` 对其输出提供最充分的控制。默认情况下，调用其 `write` 方法时返回符合 OGC 规范的 WKB。不过，它有一些属性允许生成 EWKB——它是 WKB 标准的超集，包含额外的信息。关于 `dim` 参数的更多细节，参见 [`WKBWriter.outdim`](#django.contrib.gis.geos.WKBWriter.outdim) 的文档。

**write(*geom*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/geos/prototypes/io.py#L462)**

以 Python `buffer` 对象的形式返回给定几何的 WKB。示例：

```pycon
>>> from django.contrib.gis.geos import Point, WKBWriter
>>> pnt = Point(1, 1)
>>> wkb_w = WKBWriter()
>>> wkb_w.write(pnt)
<read-only buffer for 0x103a898f0, size -1, offset 0 at 0x103a89930>
```

**write_hex(*geom*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/geos/prototypes/io.py#L468)**

以十六进制形式返回几何的 WKB。示例：

```pycon
>>> from django.contrib.gis.geos import Point, WKBWriter
>>> pnt = Point(1, 1)
>>> wkb_w = WKBWriter()
>>> wkb_w.write_hex(pnt)
'0101000000000000000000F03F000000000000F03F'
```

**byteorder**

可以设置该属性来改变几何表示的字节序。

| 字节序取值 | 描述 |
|---|---|
| 0 | 大端（例如，兼容 RISC 系统） |
| 1 | 小端（例如，兼容 x86 系统） |

示例：

```pycon
>>> from django.contrib.gis.geos import Point, WKBWriter
>>> wkb_w = WKBWriter()
>>> pnt = Point(1, 1)
>>> wkb_w.write_hex(pnt)
'0101000000000000000000F03F000000000000F03F'
>>> wkb_w.byteorder = 0
'00000000013FF00000000000003FF0000000000000'
```

**outdim[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/geos/prototypes/io.py#L495)**

可以设置该属性来改变几何表示的输出维度。换言之，如果你有一个 3D 几何，就把它设为 3，以便在 WKB 中包含 Z 值。

| Outdim 取值 | 描述 |
|---|---|
| 2 | 默认值，输出 2D WKB。 |
| 3 | 输出 3D WKB。 |

示例：

```pycon
>>> from django.contrib.gis.geos import Point, WKBWriter
>>> wkb_w = WKBWriter()
>>> wkb_w.outdim
2
>>> pnt = Point(1, 1, 1)
>>> wkb_w.write_hex(pnt)  # By default, no Z value included:
'0101000000000000000000F03F000000000000F03F'
>>> wkb_w.outdim = 3  # Tell writer to include Z values
>>> wkb_w.write_hex(pnt)
'0101000080000000000000F03F000000000000F03F000000000000F03F'
```

**srid[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/geos/prototypes/io.py#L506)**

用一个布尔值设置该属性，以指示几何的 SRID 是否应包含在 WKB 表示中。示例：

```pycon
>>> from django.contrib.gis.geos import Point, WKBWriter
>>> wkb_w = WKBWriter()
>>> pnt = Point(1, 1, srid=4326)
>>> wkb_w.write_hex(pnt)  # By default, no SRID included:
'0101000000000000000000F03F000000000000F03F'
>>> wkb_w.srid = True  # Tell writer to include SRID
>>> wkb_w.write_hex(pnt)
'0101000020E6100000000000000000F03F000000000000F03F'
```

**class WKTWriter(*dim=2*, *trim=False*, *precision=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/geos/prototypes/io.py#L386)**

该类允许输出几何的 WKT 表示。构造参数的细节参见 [`WKBWriter.outdim`](#django.contrib.gis.geos.WKBWriter.outdim)、[`trim`](#django.contrib.gis.geos.WKTWriter.trim) 和 [`precision`](#django.contrib.gis.geos.WKTWriter.precision) 属性。

**write(*geom*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/geos/prototypes/io.py#L400)**

返回给定几何的 WKT。示例：

```pycon
>>> from django.contrib.gis.geos import Point, WKTWriter
>>> pnt = Point(1, 1)
>>> wkt_w = WKTWriter()
>>> wkt_w.write(pnt)
'POINT (1.0000000000000000 1.0000000000000000)'
```

**outdim[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/geos/prototypes/io.py#L409)**

参见 [`WKBWriter.outdim`](#django.contrib.gis.geos.WKBWriter.outdim)。

**trim[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/geos/prototypes/io.py#L419)**

该属性用于启用或禁用对不必要小数的裁剪。

```pycon
>>> from django.contrib.gis.geos import Point, WKTWriter
>>> pnt = Point(1, 1)
>>> wkt_w = WKTWriter()
>>> wkt_w.trim
False
>>> wkt_w.write(pnt)
'POINT (1.0000000000000000 1.0000000000000000)'
>>> wkt_w.trim = True
>>> wkt_w.write(pnt)
'POINT (1 1)'
```

**precision[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/geos/prototypes/io.py#L429)**

该属性控制坐标的舍入精度；如果设为 `None` 则禁用舍入。

```python
>>> from django.contrib.gis.geos import Point, WKTWriter
>>> pnt = Point(1.44, 1.66)
>>> wkt_w = WKTWriter()
>>> print(wkt_w.precision)
None
>>> wkt_w.write(pnt)
'POINT (1.4399999999999999 1.6599999999999999)'
>>> wkt_w.precision = 0
>>> wkt_w.write(pnt)
'POINT (1 2)'
>>> wkt_w.precision = 1
>>> wkt_w.write(pnt)
'POINT (1.4 1.7)'
```

脚注

[[1](#id5)] *参见* [PostGIS EWKB、EWKT 和规范形式](https://postgis.net/docs/using_postgis_dbmanagement.html#EWKB_EWKT)，PostGIS 文档第 4.1.2 章。

## 配置

### `GEOS_LIBRARY_PATH`

一个字符串，指定 GEOS C 库的位置。通常，只有当 GEOS C 库位于非标准位置（例如 `/home/bob/lib/libgeos_c.so`）时才使用该配置。

> **备注**
>
> 该配置必须是 **C** 共享库的*完整*路径；换言之，你要用 `libgeos_c.so`，而不是 `libgeos.so`。

## 异常

**exception GEOSException[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/geos/error.py#L1)**

GEOS 异常的基类，表示与 GEOS 相关的错误。
