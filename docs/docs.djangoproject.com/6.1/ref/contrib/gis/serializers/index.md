---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/gis/serializers/
source_hash: sha256:06468d9208144b7184a635f4e6ec1b41b90ecaaf7aa33019819cac5ff2356d0b
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# `GeoJSON` 序列化器

GeoDjango 为 [GeoJSON](https://geojson.org/) 格式提供了专用的序列化器。关于序列化的更多信息，参见[序列化 Django 对象](../../../../topics/serialization/index.md)。

`geojson` 序列化器并不用于数据的往返转换，因为它没有对应的反序列化器。例如，你无法使用 [`loaddata`](../../../django-admin/index.md#django-admin-loaddata) 重新载入该序列化器产生的输出。如果你打算重新载入输出的数据，请改用普通的 [json 序列化器](../../../../topics/serialization/index.md#serialization-formats-json)。

除了 `json` 序列化器的选项外，当 `geojson` 序列化器由 `serializers.serialize()` 调用时，还接受以下额外选项：

- `geometry_field`：一个字符串，包含用于 GeoJSON 要素 `geometry` 键的几何字段名。仅当你的模型有多个几何字段，且你不想使用第一个定义的几何字段时（默认会挑选第一个几何字段）才需要此项。
- `id_field`：一个字符串，包含用于 GeoJSON 要素 `id` 键的字段名。默认使用对象的主键。
- `srid`：用于 `geometry` 内容的 SRID。默认为 4326（WGS 84）。

[fields](../../../../topics/serialization/index.md#subset-of-fields) 选项可用于限制出现在 `properties` 键中的字段，因为它对所有其他序列化器同样有效。

示例：

```python
from django.core.serializers import serialize
from my_app.models import City

serialize("geojson", City.objects.all(), geometry_field="point", fields=["name"])
```

输出为：

```python
{
    "type": "FeatureCollection",
    "features": [
        {
            "type": "Feature",
            "id": 1,
            "geometry": {"type": "Point", "coordinates": [-87.650175, 41.850385]},
            "properties": {"name": "Chicago"},
        }
    ],
}
```

当没有指定 `fields` 参数时，`geojson` 序列化器会向 `properties` 字典添加一个 `pk` 键，其值为该对象的主键。
