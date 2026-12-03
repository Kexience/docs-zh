---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/gis/gdal/
source_hash: sha256:9386f5beb3e6a33b22b796bbf12a3ad5b6d8b18cc336a2744a950af2b2b84ac8
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# GDAL API

## 概述

[GDAL](https://gdal.org/) 代表 **Geospatial Data Abstraction Library**（地理空间数据抽象库），是 GIS 数据功能领域名副其实的“瑞士军刀”。GDAL 的一个子集是 [OGR](https://gdal.org/user/vector_data_model.html) 简单要素库，它专门用于读写各种标准格式的矢量地理数据。

GeoDjango 为 OGR 的部分能力提供了高层的 Python 接口，包括矢量空间数据的读取和坐标转换，以及对 GDAL 栅格（图像）数据特性的最低限度支持。

> **注意**
>
> 尽管模块名为 `gdal`，但 GeoDjango 目前只支持 OGR 的部分能力以及 GDAL 的栅格特性。

### 示例数据

这里介绍的 GDAL/OGR 工具旨在帮助你读取地理空间数据，为了让其中大部分工具有用，你必须要有一些可用的数据。如果你是新手，还没有自己的数据可用，GeoDjango 测试中包含若干可用于测试的数据集。你可以在这里下载它们：

```bash
$ wget https://raw.githubusercontent.com/django/django/main/tests/gis_tests/data/cities/cities.{shp,prj,shx,dbf}
$ wget https://raw.githubusercontent.com/django/django/main/tests/gis_tests/data/rasters/raster.tif
```

## 矢量数据源对象

### `DataSource`

[`DataSource`](#django.contrib.gis.gdal.DataSource) 是 OGR 数据源对象的包装器，支持通过一致的接口从各种 OGR 支持的地理空间文件格式和数据源中读取数据。每个数据源由一个 [`DataSource`](#django.contrib.gis.gdal.DataSource) 对象表示，其中包含一个或多个数据图层。每个图层由一个 [`Layer`](#django.contrib.gis.gdal.Layer) 对象表示，包含若干地理要素（[`Feature`](#django.contrib.gis.gdal.Feature)）、有关该图层所含要素类型（例如点、多边形等）的信息，以及可能与该图层中每个要素关联的任何附加字段（[`Field`](#django.contrib.gis.gdal.Field)）的名称和类型。

**class DataSource(*ds_input*, *encoding='utf-8'*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/datasource.py#L50)**

`DataSource` 构造函数只需要一个参数：你想读取的文件的路径。不过，OGR 还支持各种更复杂的数据源，包括数据库，这些数据源可以通过传入特殊的名称字符串而不是路径来访问。更多信息请参见 [OGR 矢量格式](https://gdal.org/drivers/vector/)文档。`DataSource` 实例的 [`name`](#django.contrib.gis.gdal.DataSource.name) 属性给出它所使用的底层数据源的 OGR 名称。

可选的 `encoding` 参数允许你指定源中字符串的非标准编码。当你在读取字段值时遇到 `DjangoUnicodeDecodeError` 异常时，这通常很有用。

创建 `DataSource` 之后，你可以通过访问 [`layer_count`](#django.contrib.gis.gdal.DataSource.layer_count) 属性，或者（等价地）使用 `len()` 函数，来了解它包含多少个数据图层。有关访问数据图层本身的信息，请参见下一节：

```pycon
>>> from django.contrib.gis.gdal import DataSource
>>> ds = DataSource("/path/to/your/cities.shp")
>>> ds.name
'/path/to/your/cities.shp'
>>> ds.layer_count  # This file only contains one layer
1
```

> **警告**
>
> **仅用于可信数据**
>
> `DataSource` 工具仅用于加载可信数据。例如，与 [`GEOSGeometry`](../geos/index.md#django.contrib.gis.geos.GEOSGeometry) 不同，对于使用旧式 `crs` 成员指定基于 URL 的坐标参考系统的任何 GeoJSON 几何体，它不会在转发给 GDAL 之前抛出 `SuspiciousOperation`。不要把它用于不可信的输入。

**layer_count[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/datasource.py#L120)**

返回数据源中的图层数量。

**name[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/datasource.py#L125)**

返回数据源的名称。

### `Layer`

**class Layer**

`Layer` 是 `DataSource` 对象中某个数据图层的包装器。你永远不会直接创建 `Layer` 对象。相反，你从 [`DataSource`](#django.contrib.gis.gdal.DataSource) 对象中获取它们，该对象本质上是一个标准的 Python `Layer` 对象容器。例如，你可以通过索引访问特定图层（例如 `ds[0]` 访问第一个图层），也可以在 `for` 循环中遍历容器中的所有图层。`Layer` 本身充当几何要素的容器。

通常，给定图层中的所有要素都具有相同的几何类型。图层的 [`geom_type`](#django.contrib.gis.gdal.Layer.geom_type) 属性是一个 [`OGRGeomType`](#django.contrib.gis.gdal.OGRGeomType)，用于标识要素类型。我们可以用它打印出 [`DataSource`](#django.contrib.gis.gdal.DataSource) 中每个图层的一些基本信息：

```pycon
>>> for layer in ds:
...     print('Layer "%s": %i %ss' % (layer.name, len(layer), layer.geom_type.name))
...
Layer "cities": 3 Points
```

示例输出来自上面加载的城市数据源，它显然包含一个名为 `"cities"` 的图层，其中包含三个点要素。为简单起见，下面的示例假定你已把该图层存储在变量 `layer` 中：

```pycon
>>> layer = ds[0]
```

**name**

返回此图层在数据源中的名称。

```pycon
>>> layer.name
'cities'
```

**num_feat**

返回图层中的要素数量。与 `len(layer)` 相同：

```pycon
>>> layer.num_feat
3
```

**geom_type**

以 [`OGRGeomType`](#django.contrib.gis.gdal.OGRGeomType) 对象返回图层的几何类型：

```pycon
>>> layer.geom_type.name
'Point'
```

**num_fields**

返回图层中的字段数量，即与该图层中每个要素关联的数据字段数量：

```pycon
>>> layer.num_fields
4
```

**fields**

返回此图层中每个字段名称的列表：

```pycon
>>> layer.fields
['Name', 'Population', 'Density', 'Created']
```

返回此图层中每个字段数据类型的列表。它们是 `Field` 的子类，下文将讨论：

```pycon
>>> [ft.__name__ for ft in layer.field_types]
['OFTString', 'OFTReal', 'OFTReal', 'OFTDate']
```

**field_widths**

返回此图层中每个字段的最大字段宽度列表：

```pycon
>>> layer.field_widths
[80, 11, 24, 10]
```

**field_precisions**

返回此图层中每个字段数值精度的列表。对于非数值字段，这没有意义（并被设置为零）：

```pycon
>>> layer.field_precisions
[0, 0, 15, 0]
```

**extent**

以 [`Envelope`](#django.contrib.gis.gdal.Envelope) 对象返回此图层的空间范围：

```pycon
>>> layer.extent.tuple
(-104.609252, 29.763374, -95.23506, 38.971823)
```

**srs**

返回与此图层关联的 [`SpatialReference`](#django.contrib.gis.gdal.SpatialReference) 的属性：

```pycon
>>> print(layer.srs)
GEOGCS["GCS_WGS_1984",
    DATUM["WGS_1984",
        SPHEROID["WGS_1984",6378137,298.257223563]],
    PRIMEM["Greenwich",0],
    UNIT["Degree",0.017453292519943295]]
```

如果 [`Layer`](#django.contrib.gis.gdal.Layer) 没有关联的空间参考信息，则返回 `None`。

**spatial_filter**

可用于获取或设置此图层空间过滤器的属性。空间过滤器只能使用 [`OGRGeometry`](#django.contrib.gis.gdal.OGRGeometry) 实例、4 元组范围或 `None` 来设置。当设置为 `None` 以外的值时，遍历图层时将只返回与该过滤器相交的要素：

```pycon
>>> print(layer.spatial_filter)
None
>>> print(len(layer))
3
>>> [feat.get("Name") for feat in layer]
['Pueblo', 'Lawrence', 'Houston']
>>> ks_extent = (-102.051, 36.99, -94.59, 40.00)  # Extent for state of Kansas
>>> layer.spatial_filter = ks_extent
>>> len(layer)
1
>>> [feat.get("Name") for feat in layer]
['Lawrence']
>>> layer.spatial_filter = None
>>> len(layer)
3
```

**get_fields()**

一个方法，为图层中的每个要素返回给定字段的值列表：

```pycon
>>> layer.get_fields("Name")
['Pueblo', 'Lawrence', 'Houston']
```

**get_geoms(*geos=False*)**

一个方法，返回包含图层中每个要素几何体的列表。如果可选参数 `geos` 设置为 `True`，则几何体会被转换为 [`GEOSGeometry`](../geos/index.md#django.contrib.gis.geos.GEOSGeometry) 对象。否则，它们会作为 [`OGRGeometry`](#django.contrib.gis.gdal.OGRGeometry) 对象返回：

```pycon
>>> [pt.tuple for pt in layer.get_geoms()]
[(-104.609252, 38.255001), (-95.23506, 38.971823), (-95.363151, 29.763374)]
```

**test_capability(*capability*)**

返回一个布尔值，指示此图层是否支持给定的能力（一个字符串）。有效能力字符串的示例包括：`'RandomRead'`、`'SequentialWrite'`、`'RandomWrite'`、`'FastSpatialFilter'`、`'FastFeatureCount'`、`'FastGetExtent'`、`'CreateField'`、`'Transactions'`、`'DeleteFeature'` 和 `'FastSetNextByIndex'`。

### `Feature`

**class Feature**

`Feature` 包装一个 OGR 要素。你永远不会直接创建 `Feature` 对象。相反，你从 [`Layer`](#django.contrib.gis.gdal.Layer) 对象中获取它们。每个要素由几何体和一组包含附加属性的字段组成。要素的几何体可通过其 `geom` 属性访问，该属性返回一个 [`OGRGeometry`](#django.contrib.gis.gdal.OGRGeometry) 对象。`Feature` 对其字段而言表现得像一个标准的 Python 容器，它以 [`Field`](#django.contrib.gis.gdal.Field) 对象返回这些字段：你可以通过索引或名称直接访问字段，也可以遍历要素的字段，例如在 `for` 循环中。

**geom**

以 `OGRGeometry` 对象返回此要素的几何体：

```pycon
>>> city.geom.tuple
(-104.609252, 38.255001)
```

**get**

一个方法，返回此要素给定字段（由名称指定）的值，**而不是** `Field` 包装对象：

```pycon
>>> city.get("Population")
102121
```

**geom_type**

以 [`OGRGeomType`](#django.contrib.gis.gdal.OGRGeomType) 对象返回此要素的几何类型。对于给定图层中的所有要素，这将相同，并且等价于该要素所属 [`Layer`](#django.contrib.gis.gdal.Layer) 对象的 [`Layer.geom_type`](#django.contrib.gis.gdal.Layer.geom_type) 属性。

**num_fields**

返回与此要素关联的数据字段数量。对于给定图层中的所有要素，这将相同，并且等价于该要素所属 [`Layer`](#django.contrib.gis.gdal.Layer) 对象的 [`Layer.num_fields`](#django.contrib.gis.gdal.Layer.num_fields) 属性。

**fields**

返回与此要素关联的数据字段名称列表。对于给定图层中的所有要素，这将相同，并且等价于该要素所属 [`Layer`](#django.contrib.gis.gdal.Layer) 对象的 [`Layer.fields`](#django.contrib.gis.gdal.Layer.fields) 属性。

**fid**

返回要素在图层中的标识符：

```pycon
>>> city.fid
0
```

**layer_name**

返回该要素所属 [`Layer`](#django.contrib.gis.gdal.Layer) 的名称。对于给定图层中的所有要素，这将相同：

```pycon
>>> city.layer_name
'cities'
```

**index**

一个方法，返回给定字段名称的索引。对于给定图层中的所有要素，这将相同：

```pycon
>>> city.index("Population")
1
```

### `Field`

**class Field**

**name**

返回此字段的名称：

```pycon
>>> city["Name"].name
'Name'
```

**type**

以整数返回此字段的 OGR 类型。`FIELD_CLASSES` 字典把这些值映射到 `Field` 的子类：

```pycon
>>> city["Density"].type
2
```

**type_name**

返回一个字符串，其中是此字段数据类型的名称：

```pycon
>>> city["Name"].type_name
'String'
```

**value**

返回此字段的值。`Field` 类本身以字符串返回该值，但每个子类都会以最合适的形式返回该值：

```pycon
>>> city["Population"].value
102121
```

**width**

返回此字段的宽度：

```pycon
>>> city["Name"].width
80
```

**precision**

返回此字段的数值精度。对于非数值字段，这没有意义（并被设置为零）：

```pycon
>>> city["Density"].precision
15
```

**as_double()**

以双精度浮点数返回该字段的值：

```pycon
>>> city["Density"].as_double()
874.7
```

**as_int()**

以整数返回该字段的值：

```pycon
>>> city["Population"].as_int()
102121
```

**as_string()**

以字符串返回该字段的值：

```pycon
>>> city["Name"].as_string()
'Pueblo'
```

**as_datetime()**

以日期和时间分量组成的元组返回该字段的值：

```pycon
>>> city["Created"].as_datetime()
(c_long(1999), c_long(5), c_long(23), c_long(0), c_long(0), c_long(0), c_long(0))
```

### `Driver`

**class Driver(*dr_input*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/driver.py#L10)**

`Driver` 类在内部用于包装 OGR [`DataSource`](#django.contrib.gis.gdal.DataSource) 驱动。

**driver_count[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/driver.py#L90)**

返回当前注册的 OGR 矢量驱动数量。

## OGR 几何

### `OGRGeometry`

[`OGRGeometry`](#django.contrib.gis.gdal.OGRGeometry) 对象与 [`GEOSGeometry`](../geos/index.md#django.contrib.gis.geos.GEOSGeometry) 对象具有类似的功能，它们是对 OGR 内部几何表示的轻量封装。因此，在使用 [`DataSource`](#django.contrib.gis.gdal.DataSource) 时，它们可以更高效地访问数据。与 GEOS 中的对应物不同，[`OGRGeometry`](#django.contrib.gis.gdal.OGRGeometry) 支持空间参考系统和坐标转换：

```pycon
>>> from django.contrib.gis.gdal import OGRGeometry
>>> polygon = OGRGeometry("POLYGON((0 0, 5 0, 5 5, 0 5))")
```

**class OGRGeometry(*geom_input*, *srs=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L66)**

此对象是 [OGR 几何](https://gdal.org/api/ogrgeometry_cpp.html#ogrgeometry-class)类的包装器。这些对象直接从给定的 `geom_input` 参数实例化，该参数可以是包含 WKT、HEX、GeoJSON 的字符串，包含 WKB 数据的 `buffer`，或者一个 [`OGRGeomType`](#django.contrib.gis.gdal.OGRGeomType) 对象。当从 [`Layer`](#django.contrib.gis.gdal.Layer)（它又是 [`DataSource`](#django.contrib.gis.gdal.DataSource) 的一部分）读取矢量数据时，这些对象也会从 [`Feature.geom`](#django.contrib.gis.gdal.Feature.geom) 属性返回。

**classmethod from_gml(*gml_string*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L180)**

根据给定的 GML 字符串构造一个 [`OGRGeometry`](#django.contrib.gis.gdal.OGRGeometry)。

**classmethod from_bbox(*bbox*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L166)**

根据给定的边界框（一个 4 元组）构造一个 [`Polygon`](#django.contrib.gis.gdal.Polygon)。

**__len__()**

返回 [`LineString`](#django.contrib.gis.gdal.LineString) 中的点数、[`Polygon`](#django.contrib.gis.gdal.Polygon) 中的环数，或 [`GeometryCollection`](#django.contrib.gis.gdal.GeometryCollection) 中的几何体数量。不适用于其他几何类型。

**__iter__()**

遍历 [`LineString`](#django.contrib.gis.gdal.LineString) 中的点、[`Polygon`](#django.contrib.gis.gdal.Polygon) 中的环，或 [`GeometryCollection`](#django.contrib.gis.gdal.GeometryCollection) 中的几何体。不适用于其他几何类型。

**__getitem__()**

返回 [`LineString`](#django.contrib.gis.gdal.LineString) 中指定索引处的点、[`Polygon`](#django.contrib.gis.gdal.Polygon) 中指定索引处的内环，或 [`GeometryCollection`](#django.contrib.gis.gdal.GeometryCollection) 中指定索引处的几何体。不适用于其他几何类型。

**dimension[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L214)**

返回该几何体的坐标维度数量，即点为 0、线为 1，依此类推：

```pycon
>>> polygon.dimension
2
```

**is_3d[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L277)**

一个布尔值，指示该几何体是否具有 Z 坐标。

**set_3d(*value*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L281)**

一个方法，用于添加或移除 Z 坐标维度。

```pycon
>>> p = OGRGeometry("POINT (1 2 3)")
>>> p.is_3d
True
>>> p.set_3d(False)
>>> p.wkt
"POINT (1 2)"
```

**is_measured[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L291)**

一个布尔值，指示该几何体是否具有 M 坐标。

**set_measured(*value*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L295)**

一个方法，用于添加或移除 M 坐标维度。

```pycon
>>> p = OGRGeometry("POINT (1 2)")
>>> p.is_measured
False
>>> p.set_measured(True)
>>> p.wkt
"POINT M (1 2 0)"
```

**geom_count[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L224)**

返回此几何体中的元素数量：

```pycon
>>> polygon.geom_count
1
```

**has_curve[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L307)**

一个布尔值，指示该几何体是否是或包含曲线几何体。

**get_linear_geometry()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L311)**

返回该几何体的线性版本。如果无法进行任何转换，则返回原几何体。

**get_curve_geometry()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L315)**

返回该几何体的曲线版本。如果无法进行任何转换，则返回原几何体。

**point_count[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L229)**

返回用于描述此几何体的点数：

```pycon
>>> polygon.point_count
4
```

**num_points[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L234)**

[`point_count`](#django.contrib.gis.gdal.OGRGeometry.point_count) 的别名。

**num_coords[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L239)**

[`point_count`](#django.contrib.gis.gdal.OGRGeometry.point_count) 的别名。

**geom_type[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L244)**

以 [`OGRGeomType`](#django.contrib.gis.gdal.OGRGeomType) 对象返回此几何体的类型。

**geom_name[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L249)**

返回此几何体类型的名称：

```pycon
>>> polygon.geom_name
'POLYGON'
```

**area[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L254)**

返回此几何体的面积，对于不包含面积的几何体则返回 0：

```pycon
>>> polygon.area
25.0
```

**envelope[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L262)**

以 [`Envelope`](#django.contrib.gis.gdal.Envelope) 对象返回此几何体的包络。

**extent[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L272)**

以 4 元组而不是 [`Envelope`](#django.contrib.gis.gdal.Envelope) 对象返回此几何体的包络：

```pycon
>>> point.extent
(0.0, 0.0, 5.0, 5.0)
```

**srs**

此属性控制此几何体的空间参考，如果没有为其指定空间参考系统则为 `None`。如果已指定，访问此属性会返回一个 [`SpatialReference`](#django.contrib.gis.gdal.SpatialReference) 对象。可以用另一个 [`SpatialReference`](#django.contrib.gis.gdal.SpatialReference) 对象或 [`SpatialReference`](#django.contrib.gis.gdal.SpatialReference) 接受的任何输入来设置它。示例：

```pycon
>>> city.geom.srs.name
'GCS_WGS_1984'
```

**srid**

返回或设置与此几何体的 [`SpatialReference`](#django.contrib.gis.gdal.SpatialReference) 对应的空间参考标识符。如果此几何体没有关联空间参考信息，或者无法确定 SRID，则返回 `None`。

**geos[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L373)**

返回与此几何体对应的 [`GEOSGeometry`](../geos/index.md#django.contrib.gis.geos.GEOSGeometry) 对象。

**gml[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L385)**

以 GML 格式返回此几何体的字符串表示：

```pycon
>>> OGRGeometry("POINT(1 2)").gml
'<gml:Point><gml:coordinates>1,2</gml:coordinates></gml:Point>'
```

**hex[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L390)**

以 HEX WKB 格式返回此几何体的字符串表示：

```pycon
>>> OGRGeometry("POINT(1 2)").hex
'0101000000000000000000F03F0000000000000040'
```

**json[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L395)**

以 JSON 格式返回此几何体的字符串表示：

```pycon
>>> OGRGeometry("POINT(1 2)").json
'{ "type": "Point", "coordinates": [ 1.000000, 2.000000 ] }'
```

**kml[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L404)**

以 KML 格式返回此几何体的字符串表示。

**wkb_size[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L409)**

返回容纳此几何体的 WKB 表示所需的 WKB 缓冲区大小：

```pycon
>>> OGRGeometry("POINT(1 2)").wkb_size
21
```

**wkb[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L414)**

返回一个包含此几何体 WKB 表示的 `buffer`。

**wkt[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L433)**

以 WKT 格式返回此几何体的字符串表示。

**ewkt[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L442)**

返回此几何体的 EWKT 表示。

**clone()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L451)**

返回此几何体对象的一个新的 [`OGRGeometry`](#django.contrib.gis.gdal.OGRGeometry) 克隆。

**close_rings()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L455)**

如果此几何体中存在任何尚未闭合的环，此例程会通过把起点添加到末尾来闭合它们：

```pycon
>>> triangle = OGRGeometry("LINEARRING (0 0,0 1,1 0)")
>>> triangle.close_rings()
>>> triangle.wkt
'LINEARRING (0 0,0 1,1 0,0 0)'
```

**transform(*coord_trans*, *clone=False*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L464)**

把此几何体转换到另一个空间参考系统。可以接受 [`CoordTransform`](#django.contrib.gis.gdal.CoordTransform) 对象、[`SpatialReference`](#django.contrib.gis.gdal.SpatialReference) 对象，或 [`SpatialReference`](#django.contrib.gis.gdal.SpatialReference) 接受的任何其他输入（包括空间参考 WKT 和 PROJ 字符串，或整数 SRID）。

默认情况下不返回任何内容，几何体会就地转换。不过，如果把 `clone` 关键字设置为 `True`，则改为返回此几何体转换后的克隆。

**intersects(*other*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L505)**

如果此几何体与另一个几何体相交则返回 `True`，否则返回 `False`。

**equals(*other*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L509)**

如果此几何体与另一个几何体等价则返回 `True`，否则返回 `False`。

**disjoint(*other*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L513)**

如果此几何体在空间上与另一个几何体不相交（即不相交）则返回 `True`，否则返回 `False`。

**touches(*other*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L517)**

如果此几何体接触另一个几何体则返回 `True`，否则返回 `False`。

**crosses(*other*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L521)**

如果此几何体穿过另一个几何体则返回 `True`，否则返回 `False`。

**within(*other*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L525)**

如果此几何体被包含在另一个几何体之内则返回 `True`，否则返回 `False`。

**contains(*other*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L529)**

如果此几何体包含另一个几何体则返回 `True`，否则返回 `False`。

**overlaps(*other*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L533)**

如果此几何体与另一个几何体重叠则返回 `True`，否则返回 `False`。

**boundary()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L546)**

此几何体的边界，作为一个新的 [`OGRGeometry`](#django.contrib.gis.gdal.OGRGeometry) 对象。

**convex_hull[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L551)**

包含此几何体的最小凸多边形，作为一个新的 [`OGRGeometry`](#django.contrib.gis.gdal.OGRGeometry) 对象。

**difference()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L558)**

返回由此几何体与另一个几何体的差集构成的区域，作为一个新的 [`OGRGeometry`](#django.contrib.gis.gdal.OGRGeometry) 对象。

**intersection()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L565)**

返回由此几何体与另一个几何体的交集构成的区域，作为一个新的 [`OGRGeometry`](#django.contrib.gis.gdal.OGRGeometry) 对象。

**sym_difference()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L572)**

返回由此几何体与另一个几何体的对称差集构成的区域，作为一个新的 [`OGRGeometry`](#django.contrib.gis.gdal.OGRGeometry) 对象。

**union()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L579)**

返回由此几何体与另一个几何体的并集构成的区域，作为一个新的 [`OGRGeometry`](#django.contrib.gis.gdal.OGRGeometry) 对象。

**centroid[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geometries.py#L587)**

返回表示此几何体质心的 [`Point`](#django.contrib.gis.gdal.Point)。

**tuple**

以元组返回点几何体的坐标、以元组的元组返回线几何体的坐标，依此类推：

```pycon
>>> OGRGeometry("POINT (1 2)").tuple
(1.0, 2.0)
>>> OGRGeometry("LINESTRING (1 2,3 4)").tuple
((1.0, 2.0), (3.0, 4.0))
```

**coords**

[`tuple`](#django.contrib.gis.gdal.OGRGeometry.tuple) 的别名。

**class Point**

**x**

返回此点的 X 坐标：

```pycon
>>> OGRGeometry("POINT (1 2)").x
1.0
```

**y**

返回此点的 Y 坐标：

```pycon
>>> OGRGeometry("POINT (1 2)").y
2.0
```

**z**

返回此点的 Z 坐标，如果该点没有 Z 坐标则返回 `None`：

```pycon
>>> OGRGeometry("POINT (1 2 3)").z
3.0
```

**m**

返回此点的 M 坐标，如果该 Point 没有 M 坐标则返回 `None`：

```pycon
>>> OGRGeometry("POINT ZM (1 2 3 4)").m
4.0
```

**class LineString**

**x**

返回此线中 X 坐标的列表：

```pycon
>>> OGRGeometry("LINESTRING (1 2,3 4)").x
[1.0, 3.0]
```

**y**

返回此线中 Y 坐标的列表：

```pycon
>>> OGRGeometry("LINESTRING (1 2,3 4)").y
[2.0, 4.0]
```

**z**

返回此线中 Z 坐标的列表，如果该线没有 Z 坐标则返回 `None`：

```pycon
>>> OGRGeometry("LINESTRING (1 2 3,4 5 6)").z
[3.0, 6.0]
```

**m**

返回此线中 M 坐标的列表，如果该线没有 M 坐标则返回 `None`：

```pycon
>>> OGRGeometry("LINESTRING(0 1 2 10, 1 2 3 11, 2 3 4 12)").m
[10.0, 11.0, 12.0]
```

**class Polygon**

**shell**

以 `LinearRing` 几何体返回此多边形的外壳（外环）。

**exterior_ring**

[`shell`](#django.contrib.gis.gdal.Polygon.shell) 的别名。

**class GeometryCollection**

**add(*geom*)**

向此几何集合添加一个几何体。不适用于其他几何类型。

### `OGRGeomType`

**class OGRGeomType(*type_input*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geomtype.py#L4)**

此类允许以几种方式之一表示 OGR 几何类型：

```pycon
>>> from django.contrib.gis.gdal import OGRGeomType
>>> gt1 = OGRGeomType(3)  # Using an integer for the type
>>> gt2 = OGRGeomType("Polygon")  # Using a string
>>> gt3 = OGRGeomType("POLYGON")  # It's case-insensitive
>>> print(gt1 == 3, gt1 == "Polygon")  # Equivalence works w/non-OGRGeomType objects
True True
```

**name[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geomtype.py#L124)**

返回 OGR 几何类型的简写字符串形式：

```pycon
>>> gt1.name
'Polygon'
```

**num**

返回与 OGR 几何类型相对应的数字：

```pycon
>>> gt1.num
3
```

**django[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/geomtype.py#L129)**

返回用于存储此 OGR 类型的 Django 字段类型（GeometryField 的子类），如果没有合适的 Django 类型则返回 `None`：

```pycon
>>> gt1.django
'PolygonField'
```

### `Envelope`

**class Envelope(**args*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/envelope.py#L33)**

表示 OGR Envelope 结构，其中包含用于矩形边界框的最小和最大 X、Y 坐标。变量的命名与 OGR Envelope 的 C 结构兼容。

**min_x[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/envelope.py#L156)**

最小 X 坐标的值。

**min_y[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/envelope.py#L161)**

最大 X 坐标的值。

**max_x[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/envelope.py#L166)**

最小 Y 坐标的值。

**max_y[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/envelope.py#L171)**

最大 Y 坐标的值。

**ur[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/envelope.py#L176)**

右上角坐标，以元组表示。

**ll[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/envelope.py#L181)**

左下角坐标，以元组表示。

**tuple[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/envelope.py#L186)**

表示该包络的元组。

**wkt[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/envelope.py#L191)**

以 WKT 格式把此包络表示为一个多边形的字符串。

**expand_to_include(**args*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/envelope.py#L107)**

## 坐标系统对象

### `SpatialReference`

**class SpatialReference(*srs_input*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/srs.py#L55)**

空间参考对象根据给定的 `srs_input` 初始化，它可以是以下之一：

- OGC 知名文本（WKT）（一个字符串）
- EPSG 编码（整数或字符串）
- PROJ 字符串
- 知名标准的简写字符串（`'WGS84'`、`'WGS72'`、`'NAD27'`、`'NAD83'`）

示例：

```pycon
>>> wgs84 = SpatialReference("WGS84")  # shorthand string
>>> wgs84 = SpatialReference(4326)  # EPSG code
>>> wgs84 = SpatialReference("EPSG:4326")  # EPSG string
>>> proj = "+proj=longlat +ellps=WGS84 +datum=WGS84 +no_defs "
>>> wgs84 = SpatialReference(proj)  # PROJ string
>>> wgs84 = SpatialReference("""GEOGCS["WGS 84",
... DATUM["WGS_1984",
...      SPHEROID["WGS 84",6378137,298.257223563,
...          AUTHORITY["EPSG","7030"]],
...      AUTHORITY["EPSG","6326"]],
... PRIMEM["Greenwich",0,
...      AUTHORITY["EPSG","8901"]],
... UNIT["degree",0.01745329251994328,
...      AUTHORITY["EPSG","9122"]],
... AUTHORITY["EPSG","4326"]]""")  # OGC WKT
```

> **警告**
>
> **GDAL 3.9 以下会解析 URL 和文件路径**
>
> 如果向 `SpatialReference` 提供 URL 或文件路径，低于 3.9 的 GDAL 版本会去解析它。请先把用户提供的字符串与允许列表比对，或者改用整数。

Django 5.2.19 中的变更：

新增了在把输入转发给 GDAL 3.9+ 时阻止文件和网络访问的功能。

**__getitem__(*target*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/srs.py#L123)**

返回给定字符串属性节点的值，如果该节点不存在则返回 `None`。也可以接受一个元组作为参数，(target, child)，其中 child 是属性在 WKT 中的索引。例如：

```pycon
>>> wkt = 'GEOGCS["WGS 84", DATUM["WGS_1984, ... AUTHORITY["EPSG","4326"]]'
>>> srs = SpatialReference(wkt)  # could also use 'WGS84', or 4326
>>> print(srs["GEOGCS"])
WGS 84
>>> print(srs["DATUM"])
WGS_1984
>>> print(srs["AUTHORITY"])
EPSG
>>> print(srs["AUTHORITY", 1])  # The authority value
4326
>>> print(srs["TOWGS84", 4])  # the fourth value in this wkt
0
>>> print(srs["UNIT|AUTHORITY"])  # For the units authority, have to use the pipe symbol.
EPSG
>>> print(srs["UNIT|AUTHORITY", 1])  # The authority value for the units
9122
```

**attr_value(*target*, *index=0*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/srs.py#L161)**

给定目标节点（例如 `'PROJCS'`）的属性值。index 关键字指定要返回的子节点索引。

**auth_name(*target*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/srs.py#L170)**

返回给定字符串目标节点的权威机构名称。

**auth_code(*target*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/srs.py#L176)**

返回给定字符串目标节点的权威机构编码。

**clone()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/srs.py#L182)**

返回此空间参考对象的克隆。

**identify_epsg()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/srs.py#L190)**

此方法检查此 `SpatialReference` 的 WKT，并在适用 EPSG 标识符的位置添加 EPSG 权威机构节点。

**from_esri()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/srs.py#L186)**

把此 SpatialReference 从 ESRI 格式转换为 EPSG 格式

**to_esri()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/srs.py#L197)**

把此 SpatialReference 转换为 ESRI 格式。

**validate()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/srs.py#L201)**

检查给定的空间参考是否有效，如果无效则抛出异常。

**import_epsg(*epsg*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/srs.py#L315)**

从 EPSG 编码导入空间参考。

**import_proj(*proj*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/srs.py#L319)**

从 PROJ 字符串导入空间参考。

**import_user_input(*user_input*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/srs.py#L323)**

**import_wkt(*wkt*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/srs.py#L335)**

从 WKT 导入空间参考。

**import_xml(*xml*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/srs.py#L339)**

从 XML 导入空间参考。

**name[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/srs.py#L207)**

返回此空间参考的名称。

**srid[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/srs.py#L219)**

返回顶层权威机构的 SRID，如果未定义则返回 `None`。

**linear_name[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/srs.py#L228)**

返回线性单位的名称。

**linear_units[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/srs.py#L234)**

返回线性单位的值。

**angular_name[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/srs.py#L240)**

返回角度单位的名称。

**angular_units[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/srs.py#L246)**

返回角度单位的值。

**units[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/srs.py#L252)**

返回由单位值和单位名称组成的 2 元组，并会自动判断应返回线性单位还是角度单位。

**ellipsoid[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/srs.py#L268)**

返回此空间参考的椭球参数元组：(半长轴、半短轴和反转扁平率)。

**semi_major[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/srs.py#L276)**

返回此空间参考椭球的半长轴。

**semi_minor[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/srs.py#L281)**

返回此空间参考椭球的半短轴。

**inverse_flattening[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/srs.py#L286)**

返回此空间参考椭球的反转扁平率。

**geographic[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/srs.py#L292)**

如果此空间参考是地理坐标系统（根节点为 `GEOGCS`），则返回 `True`。

**local[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/srs.py#L300)**

如果此空间参考是局部的（根节点为 `LOCAL_CS`），则返回 `True`。

**projected[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/srs.py#L307)**

如果此空间参考是投影坐标系统（根节点为 `PROJCS`），则返回 `True`。

**wkt[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/srs.py#L345)**

返回此空间参考的 WKT 表示。

**pretty_wkt[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/srs.py#L350)**

返回 WKT 的“美化”表示。

**proj[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/srs.py#L355)**

返回此空间参考的 PROJ 表示。

**proj4[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/srs.py#L360)**

[`SpatialReference.proj`](#django.contrib.gis.gdal.SpatialReference.proj) 的别名。

**xml[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/srs.py#L365)**

返回此空间参考的 XML 表示。

### `CoordTransform`

**class CoordTransform(*source*, *target*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/srs.py#L370)**

表示一个坐标系统转换。它使用两个 [`SpatialReference`](#django.contrib.gis.gdal.SpatialReference) 初始化，分别表示源坐标系统和目标坐标系统。当需要对不同几何体反复执行相同的坐标转换时，应使用这些对象：

```pycon
>>> ct = CoordTransform(SpatialReference("WGS84"), SpatialReference("NAD83"))
>>> for feat in layer:
...     geom = feat.geom  # getting clone of feature geometry
...     geom.transform(ct)  # transforming
...
```

## 栅格数据对象

### `GDALRaster`

[`GDALRaster`](#django.contrib.gis.gdal.GDALRaster) 是 GDAL 栅格源对象的封装，支持通过一致的接口从各种 GDAL 支持的地理空间文件格式和数据源读取数据。每个数据源由一个 [`GDALRaster`](#django.contrib.gis.gdal.GDALRaster) 对象表示，该对象包含一个或多个名为波段（band）的数据图层。每个波段由 [`GDALBand`](#django.contrib.gis.gdal.GDALBand) 对象表示，包含带地理参考的图像数据。例如，一张 RGB 图像表示为三个波段：一个红色、一个绿色、一个蓝色。

> **备注**
>
> 对于栅格数据，栅格实例与其数据源之间没有区别。与几何对象不同，[`GDALRaster`](#django.contrib.gis.gdal.GDALRaster) 对象始终就是一个数据源。临时栅格可以使用相应的驱动在内存中实例化，但它们与基于文件的栅格源属于同一个类。

**class GDALRaster(*ds_input*, *write=False*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/raster/source.py#L78)**

`GDALRaster` 的构造函数接受两个参数。第一个参数定义栅格源，第二个参数定义是否应以写入模式打开栅格。对于新创建的栅格，第二个参数会被忽略，新栅格总是以写入模式创建。

第一个参数可以有三种形式：表示文件路径（文件系统或 GDAL 虚拟文件系统）的字符串或 [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path)，包含定义新栅格值的字典，或表示栅格文件的 bytes 对象。

如果输入是文件路径，则从那里打开栅格。如果输入是字典中的原始数据，则 `width`、`height` 和 `srid` 参数是必需的。如果输入是 bytes 对象，则会使用 GDAL 虚拟文件系统打开它。

关于如何使用字典输入创建栅格的详细说明，参见[从数据创建栅格](#gdal-raster-ds-input)。关于如何在虚拟文件系统中创建栅格的详细说明，参见[使用 GDAL 的虚拟文件系统](#gdal-raster-vsimem)。

下面的示例展示了如何从不同的输入源创建栅格（使用 GeoDjango 测试中的示例数据；另见[示例数据](#gdal-sample-data)一节）。

```pycon
>>> from django.contrib.gis.gdal import GDALRaster
>>> rst = GDALRaster("/path/to/your/raster.tif", write=False)
>>> rst.name
'/path/to/your/raster.tif'
>>> rst.width, rst.height  # This file has 163 x 174 pixels
(163, 174)
>>> rst = GDALRaster(
...     {  # Creates an in-memory raster
...         "srid": 4326,
...         "width": 4,
...         "height": 4,
...         "datatype": 1,
...         "bands": [
...             {
...                 "data": (2, 3),
...                 "offset": (1, 1),
...                 "size": (2, 2),
...                 "shape": (2, 1),
...                 "nodata_value": 5,
...             }
...         ],
...     }
... )
>>> rst.srs.srid
4326
>>> rst.width, rst.height
(4, 4)
>>> rst.bands[0].data()
array([[5, 5, 5, 5],
       [5, 2, 3, 5],
       [5, 2, 3, 5],
       [5, 5, 5, 5]], dtype=uint8)
>>> rst_file = open("/path/to/your/raster.tif", "rb")
>>> rst_bytes = rst_file.read()
>>> rst = GDALRaster(rst_bytes)
>>> rst.is_vsi_based
True
>>> rst.name  # Stored in a random path in the vsimem filesystem.
'/vsimem/da300bdb-129d-49a8-b336-e410a9428dad'
```

**name[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/raster/source.py#L308)**

源的名称，等同于输入文件路径或实例化时提供的名称。

```pycon
>>> GDALRaster({"width": 10, "height": 10, "name": "myraster", "srid": 4326}).name
'myraster'
```

**driver[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/raster/source.py#L316)**

用于处理输入文件的 GDAL 驱动名称。对于从文件创建的 `GDALRaster`，驱动类型会被自动检测。从头创建栅格时默认是内存栅格（`'MEM'`），但可以按需修改。例如，对 `GeoTiff` 文件使用 `GTiff`。关于文件类型列表，另见 [GDAL 栅格格式](https://gdal.org/drivers/raster/)列表。

内存栅格通过下面的示例创建：

```pycon
>>> GDALRaster({"width": 10, "height": 10, "srid": 4326}).driver.name
'MEM'
```

基于文件的 GeoTiff 栅格通过下面的示例创建：

```pycon
>>> import tempfile
>>> rstfile = tempfile.NamedTemporaryFile(suffix=".tif")
>>> rst = GDALRaster(
...     {
...         "driver": "GTiff",
...         "name": rstfile.name,
...         "srid": 4326,
...         "width": 255,
...         "height": 255,
...         "nr_of_bands": 1,
...     }
... )
>>> rst.name
'/tmp/tmp7x9H4J.tif'           # The exact filename will be different on your computer
>>> rst.driver.name
'GTiff'
```

**width[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/raster/source.py#L324)**

源的宽度，以像素为单位（X 轴）。

```pycon
>>> GDALRaster({"width": 10, "height": 20, "srid": 4326}).width
10
```

**height[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/raster/source.py#L331)**

源的高度，以像素为单位（Y 轴）。

```pycon
>>> GDALRaster({"width": 10, "height": 20, "srid": 4326}).height
20
```

**srs[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/raster/source.py#L351)**

栅格的空间参考系统，形式为 [`SpatialReference`](#django.contrib.gis.gdal.SpatialReference) 实例。可以通过把它设为另一个 [`SpatialReference`](#django.contrib.gis.gdal.SpatialReference)，或提供 [`SpatialReference`](#django.contrib.gis.gdal.SpatialReference) 构造函数接受的任何输入来更改 SRS。

```pycon
>>> rst = GDALRaster({"width": 10, "height": 20, "srid": 4326})
>>> rst.srs.srid
4326
>>> rst.srs = 3086
>>> rst.srs.srid
3086
```

**srid[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/raster/source.py#L374)**

栅格的空间参考系统标识符（SRID）。该属性是通过 [`srs`](#django.contrib.gis.gdal.GDALRaster.srs) 属性获取或设置 SRID 的快捷方式。

```pycon
>>> rst = GDALRaster({"width": 10, "height": 20, "srid": 4326})
>>> rst.srid
4326
>>> rst.srid = 3086
>>> rst.srid
3086
>>> rst.srs.srid  # This is equivalent
3086
```

**geotransform[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/raster/source.py#L393)**

用于为源建立地理参考的仿射变换矩阵，形式为六个系数的元组，它们按以下关系把像素/行坐标映射到地理参考空间：

```python
Xgeo = GT(0) + Xpixel * GT(1) + Yline * GT(2)
Ygeo = GT(3) + Xpixel * GT(4) + Yline * GT(5)
```

这些相同的值也可以通过访问 [`origin`](#django.contrib.gis.gdal.GDALRaster.origin)（索引 0 和 3）、[`scale`](#django.contrib.gis.gdal.GDALRaster.scale)（索引 1 和 5）以及 [`skew`](#django.contrib.gis.gdal.GDALRaster.skew)（索引 2 和 4）属性获取。

默认为 `[0.0, 1.0, 0.0, 0.0, 0.0, -1.0]`。

```pycon
>>> rst = GDALRaster({"width": 10, "height": 20, "srid": 4326})
>>> rst.geotransform
[0.0, 1.0, 0.0, 0.0, 0.0, -1.0]
```

**origin[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/raster/source.py#L403)**

栅格左上角原点在源的空间参考系统中的坐标，形式为带有 `x` 和 `y` 成员的点对象。

```pycon
>>> rst = GDALRaster({"width": 10, "height": 20, "srid": 4326})
>>> rst.origin
[0.0, 0.0]
>>> rst.origin.x = 1
>>> rst.origin
[1.0, 0.0]
```

**scale[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/raster/source.py#L410)**

用于为栅格建立地理参考的像素宽度和高度，形式为带有 `x` 和 `y` 成员的点对象。更多信息参见 [`geotransform`](#django.contrib.gis.gdal.GDALRaster.geotransform)。

```pycon
>>> rst = GDALRaster({"width": 10, "height": 20, "srid": 4326})
>>> rst.scale
[1.0, -1.0]
>>> rst.scale.x = 2
>>> rst.scale
[2.0, -1.0]
```

**skew[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/raster/source.py#L417)**

用于为栅格建立地理参考的倾斜系数，形式为带有 `x` 和 `y` 成员的点对象。对于北向上的图像，这两个系数均为 `0`。

```pycon
>>> rst = GDALRaster({"width": 10, "height": 20, "srid": 4326})
>>> rst.skew
[0.0, 0.0]
>>> rst.skew.x = 3
>>> rst.skew
[3.0, 0.0]
```

**extent[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/raster/source.py#L424)**

栅格源的范围（边界值），形式为源的空间参考系统中的 4 元组 `(xmin, ymin, xmax, ymax)`。

```pycon
>>> rst = GDALRaster({"width": 10, "height": 20, "srid": 4326})
>>> rst.extent
(0.0, -20.0, 10.0, 0.0)
>>> rst.origin.x = 100
>>> rst.extent
(100.0, -20.0, 110.0, 0.0)
```

**bands[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/raster/source.py#L440)**

源的所有波段的列表，形式为 [`GDALBand`](#django.contrib.gis.gdal.GDALBand) 实例。

```pycon
>>> rst = GDALRaster(
...     {
...         "width": 1,
...         "height": 2,
...         "srid": 4326,
...         "bands": [{"data": [0, 1]}, {"data": [2, 3]}],
...     }
... )
>>> len(rst.bands)
2
>>> rst.bands[1].data()
array([[ 2.,  3.]], dtype=float32)
```

**warp(*ds_input*, *resampling='NearestNeighbour'*, *max_error=0.0*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/raster/source.py#L443)**

返回该栅格的变形（warp）版本。

变形参数可以通过 `ds_input` 参数指定。`ds_input` 的用法与类构造函数的对应参数类似。它是一个包含目标栅格特征的字典。允许的字典键值为 width、height、SRID、origin、scale、skew、datatype、driver 和 name（文件名）。

默认情况下，warp 函数会让大多数参数与原始源栅格的值相同，因此只需要指定应当更改的参数。请注意这包括驱动，所以对于基于文件的栅格，warp 函数会在磁盘上创建新的栅格。

与源栅格设置不同的唯一参数是名称。栅格名称的默认值是源栅格的名称后接 `'_copy' + source_driver_name`。对于基于文件的栅格，建议提供目标栅格的文件路径。

用于变形的重采样算法可以用 `resampling` 参数指定。默认为 `NearestNeighbor`，其他允许的值有 `Bilinear`、`Cubic`、`CubicSpline`、`Lanczos`、`Average` 和 `Mode`。

`max_error` 参数可用于指定在近似变换时允许的最大误差，以输入像素为单位。默认为 0.0，表示精确计算。

对于熟悉 `GDAL` 的用户，该函数的功能类似于 `gdalwarp` 命令行工具。

例如，warp 函数可用于把栅格聚合为其原始像素尺度两倍的栅格：

```pycon
>>> rst = GDALRaster(
...     {
...         "width": 6,
...         "height": 6,
...         "srid": 3086,
...         "origin": [500000, 400000],
...         "scale": [100, -100],
...         "bands": [{"data": range(36), "nodata_value": 99}],
...     }
... )
>>> target = rst.warp({"scale": [200, -200], "width": 3, "height": 3})
>>> target.bands[0].data()
array([[  7.,   9.,  11.],
       [ 19.,  21.,  23.],
       [ 31.,  33.,  35.]], dtype=float32)
```

**transform(*srs*, *driver=None*, *name=None*, *resampling='NearestNeighbour'*, *max_error=0.0*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/raster/source.py#L526)**

把该栅格转换到不同的空间参考系统（`srs`），它可以是一个 [`SpatialReference`](#django.contrib.gis.gdal.SpatialReference) 对象，或 [`SpatialReference`](#django.contrib.gis.gdal.SpatialReference) 接受的任何其他输入（包括空间参考 WKT 和 PROJ 字符串，或整数 SRID）。

它会计算当前栅格在新空间参考系统中的边界和尺度，并使用 [`warp`](#django.contrib.gis.gdal.GDALRaster.warp) 函数对栅格进行变形。

默认情况下，使用源栅格的驱动，并且栅格名称是原名称后接 `'_copy' + source_driver_name`。可以用 `driver` 和 `name` 参数指定不同的驱动或名称。

默认的重采样算法是 `NearestNeighbour`，但可以用 `resampling` 参数更改。重采样允许的最大误差默认为 0.0，可以用 `max_error` 参数更改。关于这些参数的细节，请查阅 [`warp`](#django.contrib.gis.gdal.GDALRaster.warp) 文档。

```pycon
>>> rst = GDALRaster(
...     {
...         "width": 6,
...         "height": 6,
...         "srid": 3086,
...         "origin": [500000, 400000],
...         "scale": [100, -100],
...         "bands": [{"data": range(36), "nodata_value": 99}],
...     }
... )
>>> target_srs = SpatialReference(4326)
>>> target = rst.transform(target_srs)
>>> target.origin
[-82.98492744885776, 27.601924753080144]
```

**info[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/raster/source.py#L580)**

返回包含栅格摘要的字符串。这等价于 [gdalinfo](https://gdal.org/programs/gdalinfo.html) 命令行工具。

**metadata**

该栅格的元数据，表示为嵌套字典。第一层键是元数据域。第二层包含来自每个域的元数据项名称和值。

要设置或更新某个元数据项，请使用上述嵌套结构把对应的元数据项传给该方法。只有指定字典中的键会被更新；其余元数据保持不变。

要移除某个元数据项，请使用 `None` 作为元数据值。

```pycon
>>> rst = GDALRaster({"width": 10, "height": 20, "srid": 4326})
>>> rst.metadata
{}
>>> rst.metadata = {"DEFAULT": {"OWNER": "Django", "VERSION": "1.0"}}
>>> rst.metadata
{'DEFAULT': {'OWNER': 'Django', 'VERSION': '1.0'}}
>>> rst.metadata = {"DEFAULT": {"OWNER": None, "VERSION": "2.0"}}
>>> rst.metadata
{'DEFAULT': {'VERSION': '2.0'}}
```

**vsi_buffer[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/raster/source.py#L285)**

该栅格的 `bytes` 表示。对于未存储在 GDAL 内存虚拟文件系统中的栅格，返回 `None`。

**is_vsi_based[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/raster/source.py#L300)**

一个布尔值，指示该栅格是否存储在 GDAL 的虚拟文件系统中。

### `GDALBand`

**class GDALBand**

`GDALBand` 实例不会显式创建，而是通过 [`GDALRaster`](#django.contrib.gis.gdal.GDALRaster) 对象的 [`bands`](#django.contrib.gis.gdal.GDALRaster.bands) 属性获取。GDALBand 包含栅格的实际像素值。

**description**

波段的名称或描述（如果有的话）。

**width**

波段的宽度，以像素为单位（X 轴）。

**height**

波段的高度，以像素为单位（Y 轴）。

**pixel_count**

该波段中像素的总数。等于 `width *
height`。

**statistics(*refresh=False*, *approximate=False*)**

计算该波段像素值的统计信息。返回值的元组结构如下：`(minimum, maximum, mean, standard deviation)`。

如果 `approximate` 参数设为 `True`，统计信息可能基于概览（overview）或图像瓦片的子集计算。

如果 `refresh` 参数设为 `True`，统计信息将直接从数据计算，并用结果更新缓存。

如果找到持久化的缓存值，则返回该值。对于使用持久辅助元数据（PAM）服务的栅格格式，统计信息可能缓存在辅助文件中。在某些情况下，该元数据可能与像素值不同步，或导致返回上一次调用得到的值，而这些值并不反映 `approximate` 参数的取值。在这种情况下，请使用 `refresh` 参数获取更新后的值并存入缓存。

对于空波段（所有像素值都是“无数据”），所有统计信息都返回 `None`。

统计信息也可以通过访问 [`min`](#django.contrib.gis.gdal.GDALBand.min)、[`max`](#django.contrib.gis.gdal.GDALBand.max)、[`mean`](#django.contrib.gis.gdal.GDALBand.mean) 和 [`std`](#django.contrib.gis.gdal.GDALBand.std) 属性直接获取。

**min**

波段的最小像素值（不包括“无数据”值）。

**max**

波段的最大像素值（不包括“无数据”值）。

**mean**

波段所有像素值的平均值（不包括“无数据”值）。

**std**

波段所有像素值的标准差（不包括“无数据”值）。

**nodata_value**

波段的“无数据”值通常是一个特殊标记值，用于标记无效数据的像素。这类像素通常不应显示，也不应参与分析运算。

要删除已有的“无数据”值，请把该属性设为 `None`。

**datatype(*as_string=False*)**

波段中包含的数据类型，形式为介于 0（Unknown）和 14 之间的整数常量。如果 `as_string` 为 `True`，数据类型以字符串形式返回。可能的值请查看[数据类型取值表](#gdal-raster-datatype)中的“GDAL Pixel Type”列。

**color_interp(*as_string=False*)**

波段的颜色解释，形式为 0 到 16 之间的整数。如果 `as_string` 为 `True`，则数据类型以字符串形式返回，可能的值有：`GCI_Undefined`、`GCI_GrayIndex`、`GCI_PaletteIndex`、`GCI_RedBand`、`GCI_GreenBand`、`GCI_BlueBand`、`GCI_AlphaBand`、`GCI_HueBand`、`GCI_SaturationBand`、`GCI_LightnessBand`、`GCI_CyanBand`、`GCI_MagentaBand`、`GCI_YellowBand`、`GCI_BlackBand`、`GCI_YCbCr_YBand`、`GCI_YCbCr_CbBand` 和 `GCI_YCbCr_CrBand`。`GCI_YCbCr_CrBand` 也代表 `GCI_Max`，因为两者都对应整数 16，但只有 `GCI_YCbCr_CrBand` 会以字符串形式返回。

**data(*data=None*, *offset=None*, *size=None*, *shape=None*)**

`GDALBand` 像素值的访问器。如果未提供任何参数，则返回完整的数据数组。可以通过以元组形式指定偏移量和块大小来请求像素数组的子集。

如果有 NumPy 可用，数据会以 NumPy 数组返回。出于性能考虑，强烈建议使用 NumPy。

如果提供了 `data` 参数，数据会被写入 `GDALBand`。输入可以是以下类型之一——打包字符串、缓冲区、列表、数组和 NumPy 数组。输入中的项数通常应当对应波段中像素的总数，或者如果提供了 `offset` 和 `size` 参数，则对应某个特定像素块的像素数。

如果输入中的项数与目标像素块不同，则必须指定 `shape` 参数。shape 是一个元组，指定输入数据以像素为单位的宽度和高度。随后数据会被复制以更新所选块的像素值。例如，这对于用单个值填充整个波段很有用。

例如：

```pycon
>>> rst = GDALRaster(
...     {"width": 4, "height": 4, "srid": 4326, "datatype": 1, "nr_of_bands": 1}
... )
>>> bnd = rst.bands[0]
>>> bnd.data(range(16))
>>> bnd.data()
array([[ 0,  1,  2,  3],
       [ 4,  5,  6,  7],
       [ 8,  9, 10, 11],
       [12, 13, 14, 15]], dtype=int8)
>>> bnd.data(offset=(1, 1), size=(2, 2))
array([[ 5,  6],
       [ 9, 10]], dtype=int8)
>>> bnd.data(data=[-1, -2, -3, -4], offset=(1, 1), size=(2, 2))
>>> bnd.data()
array([[ 0,  1,  2,  3],
       [ 4, -1, -2,  7],
       [ 8, -3, -4, 11],
       [12, 13, 14, 15]], dtype=int8)
>>> bnd.data(data="\x9d\xa8\xb3\xbe", offset=(1, 1), size=(2, 2))
>>> bnd.data()
array([[  0,   1,   2,   3],
       [  4, -99, -88,   7],
       [  8, -77, -66,  11],
       [ 12,  13,  14,  15]], dtype=int8)
>>> bnd.data([1], shape=(1, 1))
>>> bnd.data()
array([[1, 1, 1, 1],
       [1, 1, 1, 1],
       [1, 1, 1, 1],
       [1, 1, 1, 1]], dtype=uint8)
>>> bnd.data(range(4), shape=(1, 4))
array([[0, 0, 0, 0],
       [1, 1, 1, 1],
       [2, 2, 2, 2],
       [3, 3, 3, 3]], dtype=uint8)
```

**metadata**

该波段的元数据。功能与 [`GDALRaster.metadata`](#django.contrib.gis.gdal.GDALRaster.metadata) 完全相同。

### 从数据创建栅格

本节介绍如何使用 `ds_input` 参数从头创建栅格。

当把 `dict` 传给 [`GDALRaster`](#django.contrib.gis.gdal.GDALRaster) 构造函数时，会创建一个新栅格。字典包含新栅格的定义参数，例如原点、大小或空间参考系统。字典还可以包含像素数据以及关于新栅格格式的信息。因此，根据所指定的驱动，生成的栅格可以是基于文件的，也可以是基于内存的。

目前没有用字典或 JSON 形式描述栅格数据的标准。因此，[`GDALRaster`](#django.contrib.gis.gdal.GDALRaster) 类的字典输入定义是 Django 特有的。它的灵感来自 [geojson](https://geojson.org/) 格式，但 `geojson` 标准目前仅限于矢量格式。

创建栅格时使用不同键的示例可以在 [`GDALRaster`](#django.contrib.gis.gdal.GDALRaster) 和 [`GDALBand`](#django.contrib.gis.gdal.GDALBand) 类相应属性和方法的文档中找到。

#### `ds_input` 字典

创建栅格时，`ds_input` 字典中只需要少数几个键：`width`、`height` 和 `srid`。其他所有参数都有默认值（见下表）。可以在 `ds_input` 字典中传入的键列表与 [`GDALRaster`](#django.contrib.gis.gdal.GDALRaster) 的属性密切相关但并不完全相同。许多参数直接映射到那些属性；其余的在下文描述。

下表描述了可以在 `ds_input` 字典中设置的所有键。

| 键 | 默认值 | 用途 |
|---|---|---|
| `srid` | 必需 | 映射到 [`srid`](#django.contrib.gis.gdal.GDALRaster.srid) 属性 |
| `width` | 必需 | 映射到 [`width`](#django.contrib.gis.gdal.GDALRaster.width) 属性 |
| `height` | 必需 | 映射到 [`height`](#django.contrib.gis.gdal.GDALRaster.height) 属性 |
| `driver` | `MEM` | 映射到 [`driver`](#django.contrib.gis.gdal.GDALRaster.driver) 属性 |
| `name` | `''` | 见下文 |
| `origin` | `0` | 映射到 [`origin`](#django.contrib.gis.gdal.GDALRaster.origin) 属性 |
| `scale` | `0` | 映射到 [`scale`](#django.contrib.gis.gdal.GDALRaster.scale) 属性 |
| `skew` | `0` | 映射到 [`width`](#django.contrib.gis.gdal.GDALRaster.width) 属性 |
| `bands` | `[]` | 见下文 |
| `nr_of_bands` | `0` | 见下文 |
| `datatype` | `6` | 见下文 |
| `papsz_options` | `{}` | 见下文 |

**driver**

表示驱动的字符串（默认：`"MEM"`）。

> **非默认驱动与 `RasterField`**
>
> [`RasterField`](../model-api/index.md#django.contrib.gis.db.models.RasterField) 不接受指定 `"MEM"` 之外驱动的 `ds_input` 字典。要使用其他驱动，请显式地把值包装进 [`GDALRaster`](#django.contrib.gis.gdal.GDALRaster)，以表明可以接受写文件的可能。

Django 5.2.20 中的变更：

新增了在把 `ds_input` 字典赋值给 `RasterField` 时拒绝非默认驱动的行为。

**name**

表示栅格名称的字符串。创建基于文件的栅格时，该参数必须是新栅格的文件路径。如果名称以 `/vsimem/` 开头，则栅格会在 GDAL 的虚拟文件系统中创建。

**datatype**

表示所有波段数据类型的整数。默认为 `6`（Float32）。新栅格的所有波段必须具有相同的数据类型。取值映射为：

| 取值 | GDAL 像素类型 | 描述 |
|---|---|---|
| 1 | GDT_Byte | 8 位无符号整数 |
| 2 | GDT_UInt16 | 16 位无符号整数 |
| 3 | GDT_Int16 | 16 位有符号整数 |
| 4 | GDT_UInt32 | 32 位无符号整数 |
| 5 | GDT_Int32 | 32 位有符号整数 |
| 6 | GDT_Float32 | 32 位浮点数 |
| 7 | GDT_Float64 | 64 位浮点数 |
| 12 | GDT_UInt64 | 64 位无符号整数（GDAL 3.5+） |
| 13 | GDT_Int64 | 64 位有符号整数（GDAL 3.5+） |
| 14 | GDT_Int8 | 8 位有符号整数（GDAL 3.7+） |

**nr_of_bands**

表示栅格波段数量的整数。创建栅格时可以不传入波段数据。如果没有指定波段数量，它会根据 `bands` 输入的长度自动计算。创建之后波段数量不能更改。

**bands**

一个由 `band_input` 字典组成的列表，其中包含波段输入数据。生成的波段索引与所提供列表中的索引相同。波段输入字典的定义见下文。如果没有提供波段数据，栅格波段值会被实例化为全零数组，并把“无数据”值设为 `None`。

**papsz_options**

包含栅格创建选项的字典。输入字典的键值对会在创建栅格时传给驱动。

可用的选项是驱动特有的，在每种驱动的文档中有描述。

字典中的值不区分大小写，并且在创建时会自动转换为正确的字符串格式。

下面的示例使用了 [GTiff 驱动](https://gdal.org/drivers/raster/gtiff.html)可用的一些选项。结果是一个使用内部分块方案的压缩栅格。内部瓦片的块大小为 23 乘 23：

```pycon
>>> GDALRaster(
...     {
...         "driver": "GTiff",
...         "name": "/path/to/new/file.tif",
...         "srid": 4326,
...         "width": 255,
...         "height": 255,
...         "nr_of_bands": 1,
...         "papsz_options": {
...             "compress": "packbits",
...             "tiled": "yes",
...             "blockxsize": 23,
...             "blockysize": 23,
...         },
...     }
... )
```

#### `band_input` 字典

`ds_input` 字典中的 `bands` 键是一个由 `band_input` 字典组成的列表。每个 `band_input` 字典可以包含要设置到新栅格各波段上的像素值和“无数据”值。数据数组可以具有新栅格的完整大小，也可以更小。对于小于完整栅格的数组，`size`、`shape` 和 `offset` 键控制像素值。相应的键会被传给 [`data()`](#django.contrib.gis.gdal.GDALBand.data) 方法。它们的功能与用该方法设置波段数据相同。下表描述了可以使用的键。

| 键 | 默认值 | 用途 |
|---|---|---|
| `nodata_value` | `None` | 映射到 [`nodata_value`](#django.contrib.gis.gdal.GDALBand.nodata_value) 属性 |
| `data` | 与 `nodata_value` 或 `0` 相同 | 传给 [`data()`](#django.contrib.gis.gdal.GDALBand.data) 方法 |
| `size` | 栅格的 `(with, height)` | 传给 [`data()`](#django.contrib.gis.gdal.GDALBand.data) 方法 |
| `shape` | 与 size 相同 | 传给 [`data()`](#django.contrib.gis.gdal.GDALBand.data) 方法 |
| `offset` | `(0, 0)` | 传给 [`data()`](#django.contrib.gis.gdal.GDALBand.data) 方法 |

### 使用 GDAL 的虚拟文件系统

GDAL 可以访问存储在文件系统中的文件，但也支持虚拟文件系统，以便抽象访问其他类型的文件，例如压缩、加密或远程文件。

#### 使用基于内存的虚拟文件系统

GDAL 有一个内部的基于内存的文件系统，它允许把内存块当作文件来处理。可以用它把 [`GDALRaster`](#django.contrib.gis.gdal.GDALRaster) 对象读出到二进制文件缓冲区、或从中写入。

这在 Web 场景中很有用：栅格可能从远程存储作为缓冲区获取，或从视图中返回而不写入磁盘。

当提供 `bytes` 对象作为输入，或者文件路径以 `/vsimem/` 开头时，[`GDALRaster`](#django.contrib.gis.gdal.GDALRaster) 对象会在虚拟文件系统中创建。

作为 `bytes` 提供的输入必须是文件的完整二进制表示。例如：

```pycon
# Read a raster as a file object from a remote source.
>>> from urllib.request import urlopen
>>> dat = urlopen("https://example.com/raster.tif").read()
# Instantiate a raster from the bytes object.
>>> rst = GDALRaster(dat)
# The name starts with /vsimem/, indicating that the raster lives in the
# virtual filesystem.
>>> rst.name
'/vsimem/da300bdb-129d-49a8-b336-e410a9428dad'
```

要从头创建一个新的基于虚拟文件的栅格，请使用 `ds_input` 字典表示并提供一个以 `/vsimem/` 开头的 `name` 参数（关于字典表示的细节，参见[从数据创建栅格](#gdal-raster-ds-input)）。对于基于虚拟文件的栅格，[`vsi_buffer`](#django.contrib.gis.gdal.GDALRaster.vsi_buffer) 属性返回该栅格的 `bytes` 表示。

下面演示如何创建栅格并在 [`HttpResponse`](../../../request-response/index.md#django.http.HttpResponse) 中把它作为文件返回：

```pycon
>>> from django.http import HttpResponse
>>> rst = GDALRaster(
...     {
...         "name": "/vsimem/temporarymemfile",
...         "driver": "tif",
...         "width": 6,
...         "height": 6,
...         "srid": 3086,
...         "origin": [500000, 400000],
...         "scale": [100, -100],
...         "bands": [{"data": range(36), "nodata_value": 99}],
...     }
... )
>>> HttpResponse(rast.vsi_buffer, "image/tiff")
```

> **警告**
>
> 基于内存的虚拟文件系统并不能让不可信的栅格数据变得安全。栅格数据可能引用本地或远程资源，例如通过 VRT 源，从而导致 GDAL 访问文件或发出网络请求。只能从可信输入实例化 [`GDALRaster`](#django.contrib.gis.gdal.GDALRaster)。

#### 使用其他虚拟文件系统

取决于本地 GDAL 的构建，可能还支持其他虚拟文件系统。你可以通过在提供的路径前加上适当的 `/vsi*/` 前缀来使用它们。更多细节参见 [GDAL 虚拟文件系统文档](https://gdal.org/user/virtual_file_systems.html)。

> **警告**
>
> 名称以 `/vsi*/` 开头的栅格会被当作来自 GDAL 虚拟文件系统的栅格处理。Django 不会执行任何额外的校验。

##### 压缩栅格

GDAL 可以直接访问压缩文件，而不必先解压文件再实例化得到的栅格，它使用 `/vsizip/`、`/vsigzip/` 或 `/vsitar/` 虚拟文件系统：

```pycon
>>> from django.contrib.gis.gdal import GDALRaster
>>> rst = GDALRaster("/vsizip/path/to/your/file.zip/path/to/raster.tif")
>>> rst = GDALRaster("/vsigzip/path/to/your/file.gz")
>>> rst = GDALRaster("/vsitar/path/to/your/file.tar/path/to/raster.tif")
```

##### 网络栅格

GDAL 可以透明地支持在线资源和存储提供商。前提是它是用这类能力构建的。

要访问无需认证的公共栅格文件，你可以使用 `/vsicurl/`：

```pycon
>>> from django.contrib.gis.gdal import GDALRaster
>>> rst = GDALRaster("/vsicurl/https://example.com/raster.tif")
>>> rst.name
'/vsicurl/https://example.com/raster.tif'
```

对于商业存储提供商（例如 `/vsis3/`），系统应当事先配置好认证以及可能的其他设置（可用选项参见 [GDAL 虚拟文件系统文档](https://gdal.org/user/virtual_file_systems.html)）。

### 安全性考虑

从不可信输入实例化 [`GDALRaster`](#django.contrib.gis.gdal.GDALRaster) 会让攻击者能够写入文件或发出网络请求。

为缓解这一点，[空间查找](../db-api/index.md#spatial-lookups-intro)会阻止 `bytes`、`str`、[`pathlib.Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path) 和 `dict` 值到达 [`GDALRaster`](#django.contrib.gis.gdal.GDALRaster)。要在查找中使用这些类型，请显式地用 [`GDALRaster`](#django.contrib.gis.gdal.GDALRaster) 包装它们，以表明该值是可信的。

[`RasterField`](../model-api/index.md#django.contrib.gis.db.models.RasterField) 接受这些输入类型，并隐式地把它们转换为 [`GDALRaster`](#django.contrib.gis.gdal.GDALRaster) 对象。不过，`dict` 对象和 JSON 字符串必须使用默认的 `"MEM"` 驱动。这一限制可以防止写入文件，但不能防止发出网络请求。在未经自定义校验的情况下，不要把不可信输入赋值给 [`RasterField`](../model-api/index.md#django.contrib.gis.db.models.RasterField)。要对可信输入使用其他驱动，请显式地把值包装进 [`GDALRaster`](#django.contrib.gis.gdal.GDALRaster)。

在校验几何输入时，[`GeometryField`](../forms-api/index.md#django.contrib.gis.forms.GeometryField) 表单字段会拒绝栅格值。

关于限制可用栅格驱动的纵深防御策略，参见 [GDAL 安全性考虑](https://gdal.org/user/security.html)。

Django 5.2.20 中的变更：

新增了在把 `ds_input` 字典（或其等价的 JSON 字符串）赋值给 `RasterField` 时拒绝非默认驱动的行为。

## 配置

### `GDAL_LIBRARY_PATH`

一个字符串，指定 GDAL 库的位置。通常，只有当 GDAL 库位于非标准位置（例如 `/home/john/lib/libgdal.so`）时才使用该配置。

## 异常

**exception GDALException[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/error.py#L9)**

GDAL 异常的基类，表示与 GDAL 相关的错误。

**exception SRSException[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/gdal/error.py#L13)**

在构造或使用空间参考系统对象时发生错误所抛出的异常。
