---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/gis/feeds/
source_hash: sha256:356dc698af02874a17b68210ef360e347d5031d6efd97c20a0751d95dfb85e03
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 地理 Feed

GeoDjango 有自己的 [`Feed`](#django.contrib.gis.feeds.Feed) 子类，可以在 RSS/Atom feed 中嵌入位置信息，其格式遵循 [Simple GeoRSS](https://www.ogc.org/standard/georss/) 或 [W3C Geo](https://www.w3.org/2003/01/geo/) 标准。由于 GeoDjango 的聚合订阅 API 是 Django 该 API 的超集，一般用法请参阅 [Django 的聚合订阅文档](../../syndication/index.md)。

## 示例

## API 参考

### `Feed` 子类

**class Feed[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/feeds.py#L137)**

除了 [`django.contrib.syndication.views.Feed`](../../syndication/index.md#django.contrib.syndication.views.Feed) 基类提供的方法之外，GeoDjango 的 `Feed` 类还提供以下重写。注意，这些重写可以用多种方式完成：

```python
from django.contrib.gis.feeds import Feed

class MyFeed(Feed):
    # First, as a class attribute.
    geometry = ...
    item_geometry = ...

    # Also a function with no arguments
    def geometry(self): ...

    def item_geometry(self): ...

    # And as a function with a single argument
    def geometry(self, obj): ...

    def item_geometry(self, item): ...
```

**geometry(*obj*)**

接收 `get_object()` 返回的对象，返回*该 feed 的*几何体。通常这是一个 `GEOSGeometry` 实例，也可以是一个表示点或矩形框的元组。例如：

```python
class ZipcodeFeed(Feed):
    def geometry(self, obj):
        # Can also return: `obj.poly`, and `obj.poly.centroid`.
        return obj.poly.extent  # tuple like: (X0, Y0, X1, Y1).
```

**item_geometry(*item*)**

将其设置为返回 feed 中每个 *item* 的几何体。它可以是一个 `GEOSGeometry` 实例，也可以是一个表示点坐标或边界框的元组。例如：

```python
class ZipcodeFeed(Feed):
    def item_geometry(self, obj):
        # Returns the polygon.
        return obj.poly
```

### `SyndicationFeed` 子类

以下 [`django.utils.feedgenerator.SyndicationFeed`](../../../utils/index.md#django.utils.feedgenerator.SyndicationFeed) 子类可用：

**class GeoRSSFeed[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/feeds.py#L91)**

**class GeoAtom1Feed[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/feeds.py#L106)**

**class W3CGeoFeed[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/feeds.py#L121)**

> **注意**
>
> [W3C Geo](https://www.w3.org/2003/01/geo/) 格式的 feed 只支持 [`PointField`](../model-api/index.md#django.contrib.gis.db.models.PointField) 几何体。
