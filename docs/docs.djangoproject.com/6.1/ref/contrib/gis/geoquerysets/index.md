---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/gis/geoquerysets/
source_hash: sha256:d035d9c0213d542c15a41e8a77303a088c3f7f30b52785313703375cb4585e2a
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# GIS 查询集 API 参考

## 空间查找

本节中的空间查找可用于 [`GeometryField`](../model-api/index.md#django.contrib.gis.db.models.GeometryField) 和 [`RasterField`](../model-api/index.md#django.contrib.gis.db.models.RasterField)。

关于简介，请参见[空间查找简介](../db-api/index.md#spatial-lookups-intro)。关于哪些查找与特定空间后端兼容的概览，请参阅[空间查找兼容性表](../db-api/index.md#spatial-lookup-compatibility)。

### 使用栅格的查找

下面的参考中所有示例都是针对几何字段和输入给出的，但这些查找同样可以用于两侧都是栅格的情况。只要某个查找不支持栅格输入，必要时就会使用 [ST_Polygon](https://postgis.net/docs/RT_ST_Polygon.html) 函数把输入自动转换为几何。另见[栅格查找简介](../db-api/index.md#spatial-lookup-raster)。

这些查找所使用的数据库运算符可以分为三类：

- 原生栅格支持 `N`：运算符在查找的两侧都原生接受栅格，并且栅格输入可以与几何输入混合使用。
- 双向栅格支持 `B`：只有当查找的两侧都接收栅格输入时，运算符才支持栅格。对于混合查找，栅格数据会被自动转换为几何。
- 几何转换支持 `C`：该查找没有原生栅格支持，所有栅格数据都会被自动转换为几何。

下面的示例展示了在不同类型的栅格支持下的查找所对应的 SQL。同样的模式适用于所有空间查找。

| 情况 | 查找 | 等价的 SQL |
|---|---|---|
| N, B | `rast__contains=rst` | `ST_Contains(rast, rst)` |
| N, B | `rast__1__contains=(rst, 2)` | `ST_Contains(rast, 1, rst, 2)` |
| B, C | `rast__contains=geom` | `ST_Contains(ST_Polygon(rast), geom)` |
| B, C | `rast__1__contains=geom` | `ST_Contains(ST_Polygon(rast, 1), geom)` |
| B, C | `poly__contains=rst` | `ST_Contains(poly, ST_Polygon(rst))` |
| B, C | `poly__contains=(rst, 1)` | `ST_Contains(poly, ST_Polygon(rst, 1))` |
| C | `rast__crosses=rst` | `ST_Crosses(ST_Polygon(rast), ST_Polygon(rst))` |
| C | `rast__1__crosses=(rst, 2)` | `ST_Crosses(ST_Polygon(rast, 1), ST_Polygon(rst, 2))` |
| C | `rast__crosses=geom` | `ST_Crosses(ST_Polygon(rast), geom)` |
| C | `poly__crosses=rst` | `ST_Crosses(poly, ST_Polygon(rst))` |

使用栅格的空间查找仅在 PostGIS 后端（在本节中称为 PGRaster）上受支持。

### `bbcontains`

*可用性*：[PostGIS](https://postgis.net/docs/ST_Geometry_Contain.html)、MariaDB、MySQL、SpatiaLite、PGRaster（原生）

测试几何或栅格字段的包围盒是否完全包含查找几何的包围盒。

示例：

```python
Zipcode.objects.filter(poly__bbcontains=geom)
```

| 后端 | 等价的 SQL |
|---|---|
| PostGIS | `poly ~ geom` |
| MariaDB | `MBRContains(poly, geom)` |
| MySQL | `MBRContains(poly, geom)` |
| SpatiaLite | `MbrContains(poly, geom)` |

### `bboverlaps`

*可用性*：[PostGIS](https://postgis.net/docs/geometry_overlaps.html)、MariaDB、MySQL、SpatiaLite、PGRaster（原生）

测试几何字段的包围盒是否与查找几何的包围盒重叠。

示例：

```python
Zipcode.objects.filter(poly__bboverlaps=geom)
```

| 后端 | 等价的 SQL |
|---|---|
| PostGIS | `poly && geom` |
| MariaDB | `MBROverlaps(poly, geom)` |
| MySQL | `MBROverlaps(poly, geom)` |
| SpatiaLite | `MbrOverlaps(poly, geom)` |

### `contained`

*可用性*：[PostGIS](https://postgis.net/docs/ST_Geometry_Contained.html)、MariaDB、MySQL、SpatiaLite、PGRaster（原生）

测试几何字段的包围盒是否完全被查找几何的包围盒包含。

示例：

```python
Zipcode.objects.filter(poly__contained=geom)
```

| 后端 | 等价的 SQL |
|---|---|
| PostGIS | `poly @ geom` |
| MariaDB | `MBRWithin(poly, geom)` |
| MySQL | `MBRWithin(poly, geom)` |
| SpatiaLite | `MbrWithin(poly, geom)` |

### `contains`

*可用性*：[PostGIS](https://postgis.net/docs/ST_Contains.html)、Oracle、MariaDB、MySQL、SpatiaLite、PGRaster（双向）

测试几何字段是否在空间上包含查找几何。

示例：

```python
Zipcode.objects.filter(poly__contains=geom)
```

| 后端 | 等价的 SQL |
|---|---|
| PostGIS | `ST_Contains(poly, geom)` |
| Oracle | `SDO_CONTAINS(poly, geom)` |
| MariaDB | `ST_Contains(poly, geom)` |
| MySQL | `ST_Contains(poly, geom)` |
| SpatiaLite | `Contains(poly, geom)` |

### `contains_properly`

*可用性*：[PostGIS](https://postgis.net/docs/ST_ContainsProperly.html)、PGRaster（双向）

如果查找几何与几何字段的内部相交，但不与边界（或外部）相交，则返回真。

示例：

```python
Zipcode.objects.filter(poly__contains_properly=geom)
```

| 后端 | 等价的 SQL |
|---|---|
| PostGIS | `ST_ContainsProperly(poly, geom)` |

### `coveredby`

*可用性*：[PostGIS](https://postgis.net/docs/ST_CoveredBy.html)、Oracle、MariaDB、MySQL、PGRaster（双向）、SpatiaLite

测试几何字段中是否没有任何点位于查找几何之外。[[3]](#fncovers)

示例：

```python
Zipcode.objects.filter(poly__coveredby=geom)
```

| 后端 | 等价的 SQL |
|---|---|
| PostGIS | `ST_CoveredBy(poly, geom)` |
| Oracle | `SDO_COVEREDBY(poly, geom)` |
| MariaDB | `MBRCoveredBy(poly, geom)` |
| MySQL | `MBRCoveredBy(poly, geom)` |
| SpatiaLite | `CoveredBy(poly, geom)` |

Django 6.0 中的变更：

新增了对 MariaDB 12.0.1+ 的支持。

### `covers`

*可用性*：[PostGIS](https://postgis.net/docs/ST_Covers.html)、Oracle、MySQL、PGRaster（双向）、SpatiaLite

测试查找几何中是否没有任何点位于几何字段之外。[[3]](#fncovers)

示例：

```python
Zipcode.objects.filter(poly__covers=geom)
```

| 后端 | 等价的 SQL |
|---|---|
| PostGIS | `ST_Covers(poly, geom)` |
| Oracle | `SDO_COVERS(poly, geom)` |
| MySQL | `MBRCovers(poly, geom)` |
| SpatiaLite | `Covers(poly, geom)` |

### `crosses`

*可用性*：[PostGIS](https://postgis.net/docs/ST_Crosses.html)、MariaDB、MySQL、SpatiaLite、PGRaster（转换）

测试几何字段是否在空间上与查找几何交叉。

示例：

```python
Zipcode.objects.filter(poly__crosses=geom)
```

| 后端 | 等价的 SQL |
|---|---|
| PostGIS | `ST_Crosses(poly, geom)` |
| MariaDB | `ST_Crosses(poly, geom)` |
| MySQL | `ST_Crosses(poly, geom)` |
| SpatiaLite | `Crosses(poly, geom)` |

### `disjoint`

*可用性*：[PostGIS](https://postgis.net/docs/ST_Disjoint.html)、Oracle、MariaDB、MySQL、SpatiaLite、PGRaster（双向）

测试几何字段是否在空间上与查找几何分离（不相交）。

示例：

```python
Zipcode.objects.filter(poly__disjoint=geom)
```

| 后端 | 等价的 SQL |
|---|---|
| PostGIS | `ST_Disjoint(poly, geom)` |
| Oracle | `SDO_GEOM.RELATE(poly, 'DISJOINT', geom, 0.05)` |
| MariaDB | `ST_Disjoint(poly, geom)` |
| MySQL | `ST_Disjoint(poly, geom)` |
| SpatiaLite | `Disjoint(poly, geom)` |

### `equals`

*可用性*：[PostGIS](https://postgis.net/docs/ST_Equals.html)、Oracle、MariaDB、MySQL、SpatiaLite、PGRaster（转换）

测试几何字段是否在空间上与查找几何相等。

示例：

```python
Zipcode.objects.filter(poly__equals=geom)
```

| 后端 | 等价的 SQL |
|---|---|
| PostGIS | `ST_Equals(poly, geom)` |
| Oracle | `SDO_EQUAL(poly, geom)` |
| MariaDB | `ST_Equals(poly, geom)` |
| MySQL | `ST_Equals(poly, geom)` |
| SpatiaLite | `Equals(poly, geom)` |

### `exact`、`same_as`

*可用性*：[PostGIS](https://postgis.net/docs/ST_Geometry_Same.html)、Oracle、MariaDB、MySQL、SpatiaLite、PGRaster（双向）

测试几何字段是否与查找几何“相等”。在 Oracle、MySQL 和 SpatiaLite 上，它测试空间相等性，而在 PostGIS 上它测试包围盒的相等性。

示例：

```python
Zipcode.objects.filter(poly=geom)
```

| 后端 | 等价的 SQL |
|---|---|
| PostGIS | `poly ~= geom` |
| Oracle | `SDO_EQUAL(poly, geom)` |
| MariaDB | `ST_Equals(poly, geom)` |
| MySQL | `ST_Equals(poly, geom)` |
| SpatiaLite | `Equals(poly, geom)` |

### `intersects`

*可用性*：[PostGIS](https://postgis.net/docs/ST_Intersects.html)、Oracle、MariaDB、MySQL、SpatiaLite、PGRaster（双向）

测试几何字段是否在空间上与查找几何相交。

示例：

```python
Zipcode.objects.filter(poly__intersects=geom)
```

| 后端 | 等价的 SQL |
|---|---|
| PostGIS | `ST_Intersects(poly, geom)` |
| Oracle | `SDO_OVERLAPBDYINTERSECT(poly, geom)` |
| MariaDB | `ST_Intersects(poly, geom)` |
| MySQL | `ST_Intersects(poly, geom)` |
| SpatiaLite | `Intersects(poly, geom)` |

### `isempty`

*可用性*：[PostGIS](https://postgis.net/docs/ST_IsEmpty.html)、SpatiaLite

测试几何是否为空。

示例：

```python
Zipcode.objects.filter(poly__isempty=True)
```

Django 6.1 中的变更：

新增了对 SpatiaLite 的支持。

### `isvalid`

*可用性*：MariaDB、MySQL、[PostGIS](https://postgis.net/docs/ST_IsValid.html)、Oracle、SpatiaLite

测试几何是否有效。

示例：

```python
Zipcode.objects.filter(poly__isvalid=True)
```

| 后端 | 等价的 SQL |
|---|---|
| MariaDB, MySQL, PostGIS, SpatiaLite | `ST_IsValid(poly)` |
| Oracle | `SDO_GEOM.VALIDATE_GEOMETRY_WITH_CONTEXT(poly, 0.05) = 'TRUE'` |

Django 6.0 中的变更：

新增了对 MariaDB 12.0.1+ 的支持。

### `geom_type`

Django 6.0 中的新增功能。

*可用性*：[PostGIS](https://postgis.net/docs/GeometryType.html)、Oracle 23c+、MariaDB、MySQL、SpatiaLite

返回几何字段的几何类型。

示例：

```python
Zipcode.objects.filter(poly__geom_type="POLYGON")
```

| 后端 | 等价的 SQL |
|---|---|
| PostGIS | `GeometryType(geom)` |
| MariaDB | `ST_GeometryType(geom)` |
| MySQL | `ST_GeometryType(geom)` |
| Oracle | `SDO_GEOMETRY.GET_GTYPE(geom)` |
| SpatiaLite | `GeometryType(geom)` |

### `num_dimensions`

Django 6.1 中的新增功能。

*可用性*：[PostGIS](https://postgis.net/docs/ST_NDims.html)、SpatiaLite

返回几何所使用的维度数量。

示例：

```python
Zipcode.objects.filter(geom__num_dimensions=3)
```

| 后端 | 等价的 SQL |
|---|---|
| PostGIS, SpatiaLite | `ST_NDims(geom)` |

### `overlaps`

*可用性*：[PostGIS](https://postgis.net/docs/ST_Overlaps.html)、Oracle、MariaDB、MySQL、SpatiaLite、PGRaster（双向）

测试几何字段是否在空间上与查找几何重叠。

| 后端 | 等价的 SQL |
|---|---|
| PostGIS | `ST_Overlaps(poly, geom)` |
| Oracle | `SDO_OVERLAPS(poly, geom)` |
| MariaDB | `ST_Overlaps(poly, geom)` |
| MySQL | `ST_Overlaps(poly, geom)` |
| SpatiaLite | `Overlaps(poly, geom)` |

### `relate`

*可用性*：[PostGIS](https://postgis.net/docs/ST_Relate.html)、MariaDB、Oracle、SpatiaLite、PGRaster（转换）

测试几何字段是否按给定模式中的值与查找几何存在空间关系。该查找需要一个元组参数 `(geom, pattern)`；`pattern` 的形式取决于空间后端：

#### MariaDB、PostGIS 和 SpatiaLite

在这些空间后端上，相交模式是一个由九个字符组成的字符串，它们定义了几何字段与查找几何的内部、边界和外部之间的相交情况。相交模式矩阵只能使用以下字符：`1`、`2`、`T`、`F` 或 `*`。这种查找类型允许用户按照 DE-9IM 模型对特定的几何关系进行“微调”。[[1]](#fnde9im)

几何示例：

```python
# A tuple lookup parameter is used to specify the geometry and
# the intersection pattern (the pattern here is for 'contains').
Zipcode.objects.filter(poly__relate=(geom, "T*T***FF*"))
```

PostGIS 和 MariaDB 等价的 SQL：

```sql
SELECT ... WHERE ST_Relate(poly, geom, 'T*T***FF*')
```

SpatiaLite 等价的 SQL：

```sql
SELECT ... WHERE Relate(poly, geom, 'T*T***FF*')
```

栅格示例：

```python
Zipcode.objects.filter(poly__relate=(rast, 1, "T*T***FF*"))
Zipcode.objects.filter(rast__2__relate=(rast, 1, "T*T***FF*"))
```

PostGIS 等价的 SQL：

```sql
SELECT ... WHERE ST_Relate(poly, ST_Polygon(rast, 1), 'T*T***FF*')
SELECT ... WHERE ST_Relate(ST_Polygon(rast, 2), ST_Polygon(rast, 1), 'T*T***FF*')
```

#### Oracle

这里的关联系模式由九个关系字符串中的至少一个组成：`TOUCH`、`OVERLAPBDYDISJOINT`、`OVERLAPBDYINTERSECT`、`EQUAL`、`INSIDE`、`COVEREDBY`、`CONTAINS`、`COVERS`、`ON` 和 `ANYINTERACT`。可以用逻辑布尔运算符 OR 组合多个字符串，例如 `'inside+touch'`。[[2]](#fnsdorelate) 这些关系字符串不区分大小写。

示例：

```python
Zipcode.objects.filter(poly__relate=(geom, "anyinteract"))
```

Oracle 等价的 SQL：

```sql
SELECT ... WHERE SDO_RELATE(poly, geom, 'anyinteract')
```

### `touches`

*可用性*：[PostGIS](https://postgis.net/docs/ST_Touches.html)、Oracle、MariaDB、MySQL、SpatiaLite

测试几何字段是否在空间上与查找几何接触。

示例：

```python
Zipcode.objects.filter(poly__touches=geom)
```

| 后端 | 等价的 SQL |
|---|---|
| PostGIS | `ST_Touches(poly, geom)` |
| MariaDB | `ST_Touches(poly, geom)` |
| MySQL | `ST_Touches(poly, geom)` |
| Oracle | `SDO_TOUCH(poly, geom)` |
| SpatiaLite | `Touches(poly, geom)` |

### `within`

*可用性*：[PostGIS](https://postgis.net/docs/ST_Within.html)、Oracle、MariaDB、MySQL、SpatiaLite、PGRaster（双向）

测试几何字段是否在空间上位于查找几何之内。

示例：

```python
Zipcode.objects.filter(poly__within=geom)
```

| 后端 | 等价的 SQL |
|---|---|
| PostGIS | `ST_Within(poly, geom)` |
| MariaDB | `ST_Within(poly, geom)` |
| MySQL | `ST_Within(poly, geom)` |
| Oracle | `SDO_INSIDE(poly, geom)` |
| SpatiaLite | `Within(poly, geom)` |

### `left`

*可用性*：[PostGIS](https://postgis.net/docs/ST_Geometry_Left.html)、PGRaster（转换）

测试几何字段的包围盒是否严格位于查找几何包围盒的左侧。

示例：

```python
Zipcode.objects.filter(poly__left=geom)
```

PostGIS 等价写法：

```sql
SELECT ... WHERE poly << geom
```

### `right`

*可用性*：[PostGIS](https://postgis.net/docs/ST_Geometry_Right.html)、PGRaster（转换）

测试几何字段的包围盒是否严格位于查找几何包围盒的右侧。

示例：

```python
Zipcode.objects.filter(poly__right=geom)
```

PostGIS 等价写法：

```sql
SELECT ... WHERE poly >> geom
```

### `overlaps_left`

*可用性*：[PostGIS](https://postgis.net/docs/ST_Geometry_Overleft.html)、PGRaster（双向）

测试几何字段的包围盒是否与查找几何的包围盒重叠或位于其左侧。

示例：

```python
Zipcode.objects.filter(poly__overlaps_left=geom)
```

PostGIS 等价写法：

```sql
SELECT ... WHERE poly &< geom
```

### `overlaps_right`

*可用性*：[PostGIS](https://postgis.net/docs/ST_Geometry_Overright.html)、PGRaster（双向）

测试几何字段的包围盒是否与查找几何的包围盒重叠或位于其右侧。

示例：

```python
Zipcode.objects.filter(poly__overlaps_right=geom)
```

PostGIS 等价写法：

```sql
SELECT ... WHERE poly &> geom
```

### `overlaps_above`

*可用性*：[PostGIS](https://postgis.net/docs/ST_Geometry_Overabove.html)、PGRaster（转换）

测试几何字段的包围盒是否与查找几何的包围盒重叠或位于其上方。

示例：

```python
Zipcode.objects.filter(poly__overlaps_above=geom)
```

PostGIS 等价写法：

```sql
SELECT ... WHERE poly |&> geom
```

### `overlaps_below`

*可用性*：[PostGIS](https://postgis.net/docs/ST_Geometry_Overbelow.html)、PGRaster（转换）

测试几何字段的包围盒是否与查找几何的包围盒重叠或位于其下方。

示例：

```python
Zipcode.objects.filter(poly__overlaps_below=geom)
```

PostGIS 等价写法：

```sql
SELECT ... WHERE poly &<| geom
```

### `strictly_above`

*可用性*：[PostGIS](https://postgis.net/docs/ST_Geometry_Above.html)、PGRaster（转换）

测试几何字段的包围盒是否严格位于查找几何包围盒的上方。

示例：

```python
Zipcode.objects.filter(poly__strictly_above=geom)
```

PostGIS 等价写法：

```sql
SELECT ... WHERE poly |>> geom
```

### `strictly_below`

*可用性*：[PostGIS](https://postgis.net/docs/ST_Geometry_Below.html)、PGRaster（转换）

测试几何字段的包围盒是否严格位于查找几何包围盒的下方。

示例：

```python
Zipcode.objects.filter(poly__strictly_below=geom)
```

PostGIS 等价写法：

```sql
SELECT ... WHERE poly <<| geom
```

## 距离查找

*可用性*：PostGIS、Oracle、MariaDB、MySQL、SpatiaLite、PGRaster（原生）

关于执行距离查询的概述，请参阅[距离查询简介](../db-api/index.md#distance-queries)。

距离查找采用以下形式：

```text
<field>__<distance lookup>=(<geometry/raster>, <distance value>[, "spheroid"])
<field>__<distance lookup>=(<raster>, <band_index>, <distance value>[, "spheroid"])
<field>__<band_index>__<distance lookup>=(<raster>, <band_index>, <distance value>[, "spheroid"])
```

传入距离查找的值是一个元组；前两个值是必需的，分别是用于计算距离的几何，以及一个距离值（可以是字段单位下的数字、[`Distance`](../measure/index.md#django.contrib.gis.measure.Distance) 对象，或[查询表达式](../../../models/expressions/index.md)）。要把波段索引传给查找，请使用 3 元组，其中第二项是波段索引。

除 [`dwithin`](#std-fieldlookup-dwithin) 之外的每个距离查找都可以包含一个可选元素 `'spheroid'`，以便在具有大地坐标系统的字段上使用更精确的椭球距离计算函数。

在 PostgreSQL 上，`'spheroid'` 选项使用 [ST_DistanceSpheroid](https://postgis.net/docs/ST_Distance_Spheroid.html) 而不是 [ST_DistanceSphere](https://postgis.net/docs/ST_DistanceSphere.html)。对于投影坐标系统，则使用更简单的 [ST_Distance](https://postgis.net/docs/ST_Distance.html) 函数。进行基于椭球的查找时，栅格会被转换为几何。

### `distance_gt`

返回这样的模型：从查找几何到几何字段的距离大于给定的距离值。

示例：

```python
Zipcode.objects.filter(poly__distance_gt=(geom, D(m=5)))
```

| 后端 | 等价的 SQL |
|---|---|
| PostGIS | `ST_Distance/ST_Distance_Sphere(poly, geom) > 5` |
| MariaDB | `ST_Distance(poly, geom) > 5` |
| MySQL | `ST_Distance(poly, geom) > 5` |
| Oracle | `SDO_GEOM.SDO_DISTANCE(poly, geom, 0.05) > 5` |
| SpatiaLite | `Distance(poly, geom) > 5` |

### `distance_gte`

返回这样的模型：从查找几何到几何字段的距离大于或等于给定的距离值。

示例：

```python
Zipcode.objects.filter(poly__distance_gte=(geom, D(m=5)))
```

| 后端 | 等价的 SQL |
|---|---|
| PostGIS | `ST_Distance/ST_Distance_Sphere(poly, geom) >= 5` |
| MariaDB | `ST_Distance(poly, geom) >= 5` |
| MySQL | `ST_Distance(poly, geom) >= 5` |
| Oracle | `SDO_GEOM.SDO_DISTANCE(poly, geom, 0.05) >= 5` |
| SpatiaLite | `Distance(poly, geom) >= 5` |

### `distance_lt`

返回这样的模型：从查找几何到几何字段的距离小于给定的距离值。

示例：

```python
Zipcode.objects.filter(poly__distance_lt=(geom, D(m=5)))
```

| 后端 | 等价的 SQL |
|---|---|
| PostGIS | `ST_Distance/ST_Distance_Sphere(poly, geom) < 5` |
| MariaDB | `ST_Distance(poly, geom) < 5` |
| MySQL | `ST_Distance(poly, geom) < 5` |
| Oracle | `SDO_GEOM.SDO_DISTANCE(poly, geom, 0.05) < 5` |
| SpatiaLite | `Distance(poly, geom) < 5` |

### `distance_lte`

返回这样的模型：从查找几何到几何字段的距离小于或等于给定的距离值。

示例：

```python
Zipcode.objects.filter(poly__distance_lte=(geom, D(m=5)))
```

| 后端 | 等价的 SQL |
|---|---|
| PostGIS | `ST_Distance/ST_Distance_Sphere(poly, geom) <= 5` |
| MariaDB | `ST_Distance(poly, geom) <= 5` |
| MySQL | `ST_Distance(poly, geom) <= 5` |
| Oracle | `SDO_GEOM.SDO_DISTANCE(poly, geom, 0.05) <= 5` |
| SpatiaLite | `Distance(poly, geom) <= 5` |

### `dwithin`

返回这样的模型：从查找几何到几何字段的距离在彼此给定的距离范围内。注意，只有当目标几何位于投影系统中时，你才能提供 [`Distance`](../measure/index.md#django.contrib.gis.measure.Distance) 对象。对于地理几何，你应当使用几何字段的单位（例如 `WGS84` 的度数）。

示例：

```python
Zipcode.objects.filter(poly__dwithin=(geom, D(m=5)))
```

| 后端 | 等价的 SQL |
|---|---|
| PostGIS | `ST_DWithin(poly, geom, 5)` |
| Oracle | `SDO_WITHIN_DISTANCE(poly, geom, 5)` |
| SpatiaLite | `PtDistWithin(poly, geom, 5)` |

### 聚合函数

Django 提供了一些 GIS 专用的聚合函数。关于如何使用这些聚合函数的细节，参见[聚合专题指南](../../../../topics/db/aggregation/index.md)。

| 关键字参数 | 描述 |
|---|---|
| `tolerance` | 该关键字仅适用于 Oracle。它用于 `SDOAGGRTYPE` 过程所使用的容差值；[Oracle 文档](https://docs.oracle.com/en/database/oracle/oracle-database/21/spatl/spatial-concepts.html#GUID-CE10AB14-D5EA-43BA-A647-DAC9EEF41EE6)有更多细节。 |

示例：

```pycon
>>> from django.contrib.gis.db.models import Extent, Union
>>> WorldBorder.objects.aggregate(Extent("mpoly"), Union("mpoly"))
```

#### `Collect`

**class Collect(*geo_field*, *filter=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/aggregates.py#L60)**

*可用性*：[PostGIS](https://postgis.net/docs/ST_Collect.html)、MariaDB、MySQL、SpatiaLite

从几何列返回一个 `GEOMETRYCOLLECTION` 或 `MULTI` 几何对象。这类似于 [`Union`](#django.contrib.gis.db.models.Union) 聚合的简化版本，不过它可能比执行并集快上好几个数量级，因为它把几何汇总成一个集合或多对象，而不关心溶解边界。

Django 6.0 中的变更：

新增了对 MariaDB 12.0.1+ 的支持。

#### `Extent`

**class Extent(*geo_field*, *filter=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/aggregates.py#L65)**

*可用性*：[PostGIS](https://postgis.net/docs/ST_Extent.html)、Oracle、SpatiaLite

以 4 元组的形式返回 `QuerySet` 中所有 `geo_field` 的范围，其中包含左下角坐标和右上角坐标。

示例：

```pycon
>>> qs = City.objects.filter(name__in=("Houston", "Dallas")).aggregate(Extent("poly"))
>>> print(qs["poly__extent"])
(-96.8016128540039, 29.7633724212646, -95.3631439208984, 32.782058715820)
```

#### `Extent3D`

**class Extent3D(*geo_field*, *filter=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/aggregates.py#L76)**

*可用性*：[PostGIS](https://postgis.net/docs/ST_3DExtent.html)

以 6 元组的形式返回 `QuerySet` 中所有 `geo_field` 的 3D 范围，其中包含左下角坐标和右上角坐标（各自带有 x、y 和 z 坐标）。

示例：

```pycon
>>> qs = City.objects.filter(name__in=("Houston", "Dallas")).aggregate(Extent3D("poly"))
>>> print(qs["poly__extent3d"])
(-96.8016128540039, 29.7633724212646, 0, -95.3631439208984, 32.782058715820, 0)
```

#### `MakeLine`

**class MakeLine(*geo_field*, *filter=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/aggregates.py#L87)**

*可用性*：[PostGIS](https://postgis.net/docs/ST_MakeLine.html)、SpatiaLite

根据 `QuerySet` 中的点字段几何返回一个构造出的 `LineString`。目前，对查询集排序不会产生任何影响。

示例：

```pycon
>>> qs = City.objects.filter(name__in=("Houston", "Dallas")).aggregate(MakeLine("poly"))
>>> print(qs["poly__makeline"])
LINESTRING (-95.3631510000000020 29.7633739999999989, -96.8016109999999941 32.7820570000000018)
```

#### `Union`

**class Union(*geo_field*, *filter=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/db/models/aggregates.py#L92)**

*可用性*：[PostGIS](https://postgis.net/docs/ST_Union.html)、Oracle、SpatiaLite

该方法返回一个 [`GEOSGeometry`](../geos/index.md#django.contrib.gis.geos.GEOSGeometry) 对象，其中包含查询集中每个几何的并集。请注意，使用 `Union` 会大量占用处理器，在较大的查询集上可能耗费相当长的时间。

> **备注**
>
> 如果使用该方法的计算开销过大，请考虑改用 [`Collect`](#django.contrib.gis.db.models.Collect)。

示例：

```pycon
>>> u = Zipcode.objects.aggregate(Union(poly))  # This may take a long time.
>>> u = Zipcode.objects.filter(poly__within=bbox).aggregate(
...     Union(poly)
... )  # A more sensible approach.
```

脚注

[[1](#id4)] *参见* [OpenGIS Simple Feature Specification For SQL](https://portal.ogc.org/files/?artifact_id=829)，第 2.1.13.2 章，第 2-13 页（The Dimensionally Extended Nine-Intersection Model）。[[2](#id5)] *参见* [SDO_RELATE 文档](https://docs.oracle.com/en/database/oracle/oracle-database/18/spatl/spatial-operators-reference.html#GUID-97C17C18-F05E-49B4-BE11-E89B972E2A02)，出自 Oracle Spatial and Graph Developer’s Guide。[3] ([1](#id2),[2](#id3)) 关于该例程的解释，请阅读 Martin Davis（一位 PostGIS 开发者）写的 [“Contains”空间谓词的怪癖](https://lin-ear-th-inking.blogspot.com/2007/06/subtleties-of-ogc-covers-spatial.html)。
