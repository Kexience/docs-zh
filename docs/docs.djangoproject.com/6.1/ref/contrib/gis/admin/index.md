---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/gis/admin/
source_hash: sha256:782860be5ccff746538683207db638d27004faa8e1dfcb28dd827824c375d789
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# GeoDjango 的管理站点

## `GISModelAdmin`

**class GISModelAdmin[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/admin/options.py#L20)**

**gis_widget**

用于 [`GeometryField`](https://docs.djangoproject.com/en/6.1/ref/contrib/gis/model-api/#django.contrib.gis.db.models.GeometryField) 的组件类。默认为 [`OSMWidget`](https://docs.djangoproject.com/en/6.1/ref/contrib/gis/forms-api/#django.contrib.gis.forms.widgets.OSMWidget)。

**gis_widget_kwargs**

将传给 [`gis_widget`](#django.contrib.gis.admin.GISModelAdmin.gis_widget) 的关键字参数。默认为空字典。
