---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/gis/layermapping/
source_hash: sha256:260a351336c7ecf46e41331c8a3700e7c06859241440eac630d4f0c216fbbd5c
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# `LayerMapping` 数据导入工具

[`LayerMapping`](#django.contrib.gis.utils.LayerMapping) 类提供了一种方法，把矢量空间数据文件（例如 shapefile）的内容映射到 GeoDjango 模型中。

这个工具源于作者个人的需求：消除从矢量图层中提取几何和字段、转换到另一个坐标系统（例如 WGS84）、然后插入 GeoDjango 模型过程中反复出现的代码。

> **备注**
>
> 使用 [`LayerMapping`](#django.contrib.gis.utils.LayerMapping) 需要 GDAL。

> **警告**
>
> GIS 数据源（如 shapefile）可能非常大。如果你发现 [`LayerMapping`](#django.contrib.gis.utils.LayerMapping) 占用了过多内存，请在配置中把 [`DEBUG`](../../../settings/index.md#std-setting-DEBUG) 设置为 `False`。当 [`DEBUG`](../../../settings/index.md#std-setting-DEBUG) 被设置为 `True` 时，Django 会[自动记录](../../../../faq/models/index.md#faq-see-raw-sql-queries)*每一条* SQL 查询——而当 SQL 语句中包含几何数据时，这可能会比通常情况消耗更多内存。

## 示例

1. 你需要一个 GDAL 支持的数据源，例如 shapefile（这里我们使用一个简单的多边形 shapefile `test_poly.shp`，其中包含三个要素）：

```pycon
>>> from django.contrib.gis.gdal import DataSource
>>> ds = DataSource("test_poly.shp")
>>> layer = ds[0]
>>> print(layer.fields)  # Exploring the fields in the layer, we only want the 'str' field.
['float', 'int', 'str']
>>> print(len(layer))  # getting the number of features in the layer (should be 3)
3
>>> print(layer.geom_type)  # Should be 'Polygon'
Polygon
>>> print(layer.srs)  # WGS84 in WKT
GEOGCS["GCS_WGS_1984",
    DATUM["WGS_1984",
        SPHEROID["WGS_1984",6378137,298.257223563]],
    PRIMEM["Greenwich",0],
    UNIT["Degree",0.017453292519943295]]
```

1. 现在定义对应的 Django 模型（确保使用 [`migrate`](../../../django-admin/index.md#django-admin-migrate)）：

   ```python
   from django.contrib.gis.db import models

   class TestGeo(models.Model):
       name = models.CharField(max_length=25)  # corresponds to the 'str' field
       poly = models.PolygonField(srid=4269)  # we want our model in a different SRID

       def __str__(self):
           return "Name: %s" % self.name
   ```
2. 使用 [`LayerMapping`](#django.contrib.gis.utils.LayerMapping) 提取所有要素并把它们放入数据库：

```pycon
>>> from django.contrib.gis.utils import LayerMapping
>>> from geoapp.models import TestGeo
>>> mapping = {
...     "name": "str",  # The 'name' model field maps to the 'str' layer field.
...     "poly": "POLYGON",  # For geometry fields use OGC name.
... }  # The mapping is a dictionary
>>> lm = LayerMapping(TestGeo, "test_poly.shp", mapping)
>>> lm.save(verbose=True)  # Save the layermap, imports the data.
Saved: Name: 1
Saved: Name: 2
Saved: Name: 3
```

在这里，[`LayerMapping`](#django.contrib.gis.utils.LayerMapping) 把 shapefile 中的三个几何从它们原有的空间参考系统（WGS84）转换到了 GeoDjango 模型的空间参考系统（NAD83）。如果没有为图层定义空间参考系统，请使用 `source_srs` 关键字搭配一个 [`SpatialReference`](../gdal/index.md#django.contrib.gis.gdal.SpatialReference) 对象来指定它。

## `LayerMapping` API

**class LayerMapping(*model*, *data_source*, *mapping*, *layer=0*, *source_srs=None*, *encoding=None*, *transaction_mode='commit_on_success'*, *transform=True*, *unique=True*, *using='default'*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/utils/layermapping.py#L59)**

以下是实例化 `LayerMapping` 对象时可能使用的参数和关键字。

| 参数 | 描述 |
|---|---|
| `model` | 地理模型，*不是*实例。 |
| `data_source` | OGR 支持的数据源文件（例如 shapefile）的路径。也接受 [`django.contrib.gis.gdal.DataSource`](../gdal/index.md#django.contrib.gis.gdal.DataSource) 实例。 |
| `mapping` | 一个字典：键是与模型字段对应的字符串，值对应 OGR 要素的字符串字段名，或者如果模型字段是地理字段，则应设为 OGR 几何类型，例如 `'POINT'`、`'LINESTRING'`、`'POLYGON'`。 |

| 关键字参数 |  |
|---|---|
| `layer` | 要从数据源中使用的图层的索引（默认为 0） |
| `source_srs` | 使用它来手动指定源 SRS（例如，某些 shapefile 不附带 `'.prj'` 文件）。接受整数 SRID、WKT 或 PROJ 字符串，以及 [`django.contrib.gis.gdal.SpatialReference`](../gdal/index.md#django.contrib.gis.gdal.SpatialReference) 对象。 |
| `encoding` | 指定 OGR 数据源中字符串的字符集编码。例如，`'latin-1'`、`'utf-8'` 和 `'cp437'` 都是合法的编码参数。 |
| `transaction_mode` | 可以是 `'commit_on_success'`（默认）或 `'autocommit'`。 |
| `transform` | 把它设置为 False 将禁用坐标转换。换言之，几何会按其数据源中的原始状态不做修改地插入数据库。 |
| `unique` | 把它设置为给定模型中的某个名称，或名称元组，将只针对给定名称创建唯一模型。每个要素的几何都会被添加到与该唯一模型关联的集合中。会强制把事务模式设为 `'autocommit'`。 |
| `using` | 设置导入空间数据时使用的数据库。默认为 `'default'`。 |

### `save()` 关键字参数

**LayerMapping.save(*verbose=False*, *fid_range=False*, *step=False*, *progress=False*, *silent=False*, *stream=sys.stdout*, *strict=False*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/utils/layermapping.py#L560)**

`save()` 方法也接受关键字。这些关键字用于控制输出日志、错误处理，以及导入特定的要素范围。

| Save 关键字参数 | 描述 |
|---|---|
| `fid_range` | 可以设置为一个切片或 (begin, end) 形式的要素 ID 元组，用以指定要从数据源中映射的范围。换言之，该关键字使用户能够有选择地导入地理数据源中的某个要素子范围。 |
| `progress` | 当设置该关键字时，会打印状态信息，给出已处理和成功保存的要素数量。默认情况下，每处理 1000 个要素会打印一次进度信息，不过可以通过把该关键字设为所需间隔的整数来覆盖此默认值。 |
| `silent` | 默认情况下，非致命错误通知会打印到 `sys.stdout`，但可以设置该关键字来禁用这些通知。 |
| `step` | 如果设置为一个整数，则每隔 step 个事务提交一次。例如，如果 `step=1000`，那么在第 1,000 个要素、第 2,000 个要素之后等等会执行一次提交。 |
| `stream` | 状态信息会被写入该文件句柄。默认使用 `sys.stdout`，但也支持任何具有 `write` 方法的对象。 |
| `strict` | 遇到第一个错误时即停止执行模型映射。默认值（`False`）的行为是尝试继续。 |
| `verbose` | 如果设置，则在每次对数据库执行模型保存之后打印信息。 |

## 疑难解答

### 内存耗尽

正如本节开头的警告所述，当 `DEBUG=True` 时 Django 会存储所有 SQL 查询。在配置中设置 `DEBUG=False`，这应该能停止运行 `LayerMapping` 脚本时过度的内存使用。

### MySQL：`max_allowed_packet` 错误

如果你在把 `LayerMapping` 与 MySQL 一起使用时遇到以下错误：

```pytb
OperationalError: (1153, "Got a packet bigger than 'max_allowed_packet' bytes")
```

那么解决办法是增大 MySQL 配置中 `max_allowed_packet` 设置的值。例如，默认值可能小到只有一兆字节——可以在 MySQL 的配置文件（`my.cnf`）的 `[mysqld]` 段中修改该设置：

```ini
max_allowed_packet = 10M
```
