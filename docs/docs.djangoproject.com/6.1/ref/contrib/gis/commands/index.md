---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/gis/commands/
source_hash: sha256:6845297a7fcf84e94cd3d7923681bbc1fa3903f32146336f43dd86f89856291e
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# GeoDjango 管理命令

## `inspectdb`

**django-admin inspectdb**

当 [`django.contrib.gis`](../index.md#module-django.contrib.gis) 出现在你的 [`INSTALLED_APPS`](../../../settings/index.md#std-setting-INSTALLED_APPS) 中时，[`inspectdb`](../../../django-admin/index.md#django-admin-inspectdb) 管理命令会被 GeoDjango 提供的版本覆盖。被覆盖的命令具备空间感知能力，并在适当的情况下把几何字段放入自动生成的模型定义中。

## `ogrinspect`

**django-admin ogrinspect data_source model_name**

`ogrinspect` 管理命令会检查给定的与 OGR 兼容的 [`DataSource`](../gdal/index.md#django.contrib.gis.gdal.DataSource)（例如 shapefile），并输出一个具有给定模型名称的 GeoDjango 模型。教程中有一个使用 `ogrinspect` 的[详细示例](../tutorial/index.md#ogrinspect-intro)。

**--blank BLANK**

使用以逗号分隔的 OGR 字段名列表，为字段定义添加 `blank=True` 关键字选项。设置为 `true` 可应用于所有适用的字段。

**--decimal DECIMAL**

使用以逗号分隔的 OGR 浮点字段列表，生成 [`DecimalField`](../../../models/fields/index.md#django.db.models.DecimalField) 而非默认的 [`FloatField`](../../../models/fields/index.md#django.db.models.FloatField)。设置为 `true` 可应用于所有 OGR 浮点字段。

**--geom-name GEOM_NAME**

指定用于几何字段的模型属性名。默认为 `'geom'`。

**--layer LAYER_KEY**

用于指定使用 OGR [`DataSource`](../gdal/index.md#django.contrib.gis.gdal.DataSource) 源中哪个图层的键。默认为 0（第一个图层）。可以是整数，也可以是 [`Layer`](../gdal/index.md#django.contrib.gis.gdal.Layer) 的字符串标识符。在检查数据库时，`layer` 通常就是你想检查的表名。

**--mapping**

自动生成用于 [`LayerMapping`](../layermapping/index.md#django.contrib.gis.utils.LayerMapping) 的映射字典。

**--multi-geom**

在生成几何字段时，将其视为几何集合。例如，如果启用了此设置，生成的模型中会放置 [`MultiPolygonField`](../model-api/index.md#django.contrib.gis.db.models.MultiPolygonField) 而不是 [`PolygonField`](../model-api/index.md#django.contrib.gis.db.models.PolygonField)。

**--name-field NAME_FIELD**

在模型上生成一个返回给定字段名的 `__str__()` 方法。

**--no-imports**

抑制 `from django.contrib.gis.db import models` 导入语句。

**--null NULL**

使用以逗号分隔的 OGR 字段名列表，为字段定义添加 `null=True` 关键字选项。设置为 `true` 可应用于所有适用的字段。

**--srid SRID**

用于几何字段的 SRID。如果未设置，`ogrinspect` 会尝试自动确定数据源的 SRID。
