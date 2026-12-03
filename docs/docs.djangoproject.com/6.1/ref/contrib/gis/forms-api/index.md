---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/gis/forms-api/
source_hash: sha256:4dd7fc4898402c13ced58c78886381b39a43c7ca11f0d112184f6b25345465f9
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# GeoDjango 表单 API

GeoDjango 提供了一些专门的表单字段和组件，用于在地图上可视化显示和编辑地理定位数据。默认情况下，它们使用由 [OpenLayers](https://openlayers.org/) 驱动的地图，基础 WMS 图层由 [NASA](https://www.earthdata.nasa.gov/) 提供。

## 字段参数

除了常规的[表单字段参数](../../../forms/fields/index.md#core-field-arguments)之外，GeoDjango 表单字段还接受以下可选参数。

### `srid`

**Field.srid**

这是字段值应被转换成的 SRID 编码。例如，如果地图组件的 SRID 与你的应用或数据库通常使用的 SRID 不同，该字段会自动把输入值转换为该 SRID。

### `geom_type`

**Field.geom_type**

通常你不应该设置或更改该属性，它应根据字段类进行设置。它与 OpenGIS 标准的几何体名称一致。

### `max_geom_collections`

**Field.max_geom_collections**

该字段在拒绝解析输入并抛出 [`ValidationError`](../../../exceptions/index.md#django.core.exceptions.ValidationError) 之前所接受的几何集合最大数量。这可以防止在解析深层嵌套的 `GEOMETRYCOLLECTION` 输入时底层 GEOS 库崩溃。默认为 `198`。

该限制限定了知名文本（WKT）、知名二进制（WKB）和十六进制编码 WKB 的嵌套深度。对于 GeoJSON，该限制完全不适用，因为该输入类型改由 GDAL 解析。

只有在你必须接受合法但很深的几何体时才提高此值（或设为 `None`），因为这样做会削弱对致命错误的防护。

## 表单字段类

### `GeometryField`

**class GeometryField[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/forms/fields.py#L10)**

### `PointField`

**class PointField[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/forms/fields.py#L134)**

### `LineStringField`

**class LineStringField[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/forms/fields.py#L142)**

### `PolygonField`

**class PolygonField[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/forms/fields.py#L150)**

### `MultiPointField`

**class MultiPointField[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/forms/fields.py#L138)**

### `MultiLineStringField`

**class MultiLineStringField[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/forms/fields.py#L146)**

### `MultiPolygonField`

**class MultiPolygonField[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/forms/fields.py#L154)**

### `GeometryCollectionField`

**class GeometryCollectionField[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/forms/fields.py#L130)**

## 表单组件

GeoDjango 表单组件让你可以在可视化地图上显示和编辑地理数据。注意，目前可用的组件都不支持 3D 几何体，因此对于这类数据，几何字段会回退为使用 `Textarea` 组件。

### 组件属性

GeoDjango 组件基于模板，因此其属性与 Django 其他组件的属性大多不同。

**BaseGeometryWidget.base_layer**

Django 6.0 中的新功能。

一个字符串，指定相应 JavaScript 地图组件要使用的默认底图图层的标识符。渲染时它作为组件选项的一部分传入，使 `MapWidget` 能够确定要初始化哪个地图瓦片提供方或底图层（默认为 `None`）。

**BaseGeometryWidget.geom_type**

OpenGIS 几何类型，通常由表单字段设置。

**BaseGeometryWidget.map_srid**

地图使用的 SRID 编码（默认为 4326）。

**BaseGeometryWidget.display_raw**

布尔值，指定是否显示一个展示当前几何体序列化表示的文本域输入，主要用于调试（默认为 `False`）。

**BaseGeometryWidget.supports_3d**

指示该组件是否支持编辑 3D 数据（默认为 `False`）。

**BaseGeometryWidget.template_name**

用于渲染地图组件的模板。

你可以像传递任何其他 Django 组件的属性那样传递组件属性。例如：

```python
from django.contrib.gis import forms

class MyGeoForm(forms.Form):
    point = forms.PointField(widget=forms.OSMWidget(attrs={"display_raw": True}))
```

### 组件类

`BaseGeometryWidget`

**class BaseGeometryWidget[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/forms/widgets.py#L15)**

这是一个抽象基础组件，包含子类所需的逻辑。你不能直接把此组件用于几何字段。注意，GeoDjango 组件的渲染基于底图图层名称，该名称由 [`base_layer`](#django.contrib.gis.forms.widgets.BaseGeometryWidget.base_layer) 类属性标识。

`OpenLayersWidget`

**class OpenLayersWidget[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/forms/widgets.py#L85)**

这是所有 GeoDjango 表单字段使用的默认组件。属性有：

**base_layer**

Django 6.0 中的新功能。

`nasaWorldview`

**template_name**

`gis/openlayers.html`。

**map_srid**

`3857`

`OpenLayersWidget` 和 [`OSMWidget`](#django.contrib.gis.forms.widgets.OSMWidget) 会引入托管在 `cdn.jsdelivr.net` 内容分发网络上的 `ol.js` 和 `ol.css` 文件。可以通过继承该组件并设置内部 `Media` 类的 `js` 和 `css` 属性来覆盖这些文件（参见[以静态定义方式提供资源](../../../../topics/forms/media/index.md#assets-as-a-static-definition)）。

> **CSP 与外部资源**
>
> 启用 [`ContentSecurityPolicyMiddleware`](../../../middleware/index.md#django.middleware.csp.ContentSecurityPolicyMiddleware) 后，默认的 OpenLayers CDN 资源（`ol.js` 和 `ol.css`）将被阻止，除非明确允许。可以通过以下两种方式之一解决：**在本地提供资源**，即继承该组件并提供 JavaScript 和 CSS 文件的本地副本；或者**在 CSP 策略中允许该 CDN**。
>
> 例如，要允许默认的 NASA Worldview 底图层（把 `x.y.z` 替换为实际版本）：
>
> ```python
> from django.utils.csp import CSP
>
> SECURE_CSP = {
>     "default-src": [CSP.SELF],
>     "script-src": [CSP.SELF, "https://cdn.jsdelivr.net/npm/ol@x.y.z/dist/ol.js"],
>     "style-src": [CSP.SELF, "https://cdn.jsdelivr.net/npm/ol@x.y.z/ol.css"],
>     "img-src": [CSP.SELF, "https://*.earthdata.nasa.gov"],
> }
> ```

`OSMWidget`

**class OSMWidget[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/forms/widgets.py#L113)**

此组件是 [`OpenLayersWidget`](#django.contrib.gis.forms.widgets.OpenLayersWidget) 的专门化版本，使用 OpenStreetMap 底图层来显示地理对象。属性有：

**base_layer**

Django 6.0 中的新功能。

`osm`

**default_lat**

**default_lon**

默认的中心纬度和经度分别是 `47` 和 `5`，这是法国东部的一个位置。

**default_zoom**

默认地图缩放级别为 `12`。

[`OpenLayersWidget`](#django.contrib.gis.forms.widgets.OpenLayersWidget) 关于使用外部资源的说明在这里同样适用。另请参阅这个关于通过 `https` 访问地图瓦片的 [FAQ 回答](https://help.openstreetmap.org/questions/10920/how-to-embed-a-map-in-my-https-site)。

> **CSP 与 OpenStreetMap 瓦片**
>
> 此组件使用 OpenStreetMap 瓦片而不是 NASA Worldview。如果启用了[内容安全策略](../../../../topics/security/index.md#security-csp)，则必须同时允许 OpenLayers 的 CDN 资源（按 [`OpenLayersWidget`](#django.contrib.gis.forms.widgets.OpenLayersWidget) 的要求）和 OpenStreetMap 的瓦片服务器：
>
> ```python
> from django.utils.csp import CSP
>
> SECURE_CSP = {
>     # other directives
>     "img-src": [CSP.SELF, "https://tile.openstreetmap.org"],
> }
> ```

Django 6.0 中的变更：

`OSMWidget` 不再使用自定义模板。因此，`gis/openlayers-osm.html` 模板已被移除。

### 自定义基于 OpenLayers 的组件中使用的底图层

Django 6.0 中的新功能。

要自定义基于 OpenLayers 的几何组件中显示的底图层，请在自定义 JavaScript 文件中定义一个新的图层构建器。例如：

**path-to-file.js**

```javascript
 MapWidget.layerBuilder.custom_layer_name = function () {
     // Return an OpenLayers layer instance.
     return new ol.layer.Tile({source: new ol.source.<ChosenSource>()});
 };
```

然后，继承一个标准几何组件并设置 `base_layer`：

```python
from django.contrib.gis.forms.widgets import OpenLayersWidget

class YourCustomWidget(OpenLayersWidget):
    base_layer = "custom_layer_name"

    class Media:
        js = ["path-to-file.js"]
```
