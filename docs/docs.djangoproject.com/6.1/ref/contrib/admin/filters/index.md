---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/admin/filters/
source_hash: sha256:3258b02dcc8cac77cab035255a0f87dedd52df10b696618b8341acbceae0c730
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# `ModelAdmin` 列表过滤器

`ModelAdmin` 类可以定义列表过滤器，它们会显示在管理后台修改列表页面的右侧栏中，如下图所示：

![../../../../_images/list_filter.png](https://docs.djangoproject.com/en/6.1/_images/list_filter.png)

要启用按字段过滤，请把 [`ModelAdmin.list_filter`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin.list_filter) 设置为一个列表或元组，其中每个元素都是下列类型之一：

- 一个字段名。
- `django.contrib.admin.SimpleListFilter` 的一个子类。
- 一个 2 元组，包含一个字段名和 `django.contrib.admin.FieldListFilter` 的一个子类。

关于定义 `list_filter` 的每种方式，请参阅下面的示例。

## 使用字段名

最简单的做法是指定模型中需要的字段名。

每个指定的字段应当是 `BooleanField`、`CharField`、`DateField`、`DateTimeField`、`IntegerField`、`ForeignKey` 或 `ManyToManyField` 之一，例如：

```python
class PersonAdmin(admin.ModelAdmin):
    list_filter = ["is_staff", "company"]
```

`list_filter` 中的字段名也可以用 `__` 查找跨关系指定，例如：

```python
class PersonAdmin(admin.UserAdmin):
    list_filter = ["company__name"]
```

## 使用 `SimpleListFilter`

如需自定义过滤，你可以通过子类化 `django.contrib.admin.SimpleListFilter` 来定义自己的列表过滤器。你需要提供 `title` 和 `parameter_name` 属性，并重写 `lookups` 和 `queryset` 方法，例如：

```python
from datetime import date

from django.contrib import admin
from django.utils.translation import gettext_lazy as _

class DecadeBornListFilter(admin.SimpleListFilter):
    # Human-readable title which will be displayed in the
    # right admin sidebar just above the filter options.
    title = _("decade born")

    # Parameter for the filter that will be used in the URL query.
    parameter_name = "decade"

    def lookups(self, request, model_admin):
        """
        Returns a list of tuples. The first element in each
        tuple is the coded value for the option that will
        appear in the URL query. The second element is the
        human-readable name for the option that will appear
        in the right sidebar.
        """
        return [
            ("80s", _("in the eighties")),
            ("90s", _("in the nineties")),
        ]

    def queryset(self, request, queryset):
        """
        Returns the filtered queryset based on the value
        provided in the query string and retrievable via
        `self.value()`.
        """
        # Compare the requested value (either '80s' or '90s')
        # to decide how to filter the queryset.
        if self.value() == "80s":
            return queryset.filter(
                birthday__gte=date(1980, 1, 1),
                birthday__lte=date(1989, 12, 31),
            )
        if self.value() == "90s":
            return queryset.filter(
                birthday__gte=date(1990, 1, 1),
                birthday__lte=date(1999, 12, 31),
            )

class PersonAdmin(admin.ModelAdmin):
    list_filter = [DecadeBornListFilter]
```

> **注意**
>
> 为了方便，`HttpRequest` 对象会传给 `lookups` 和 `queryset` 方法，例如：
>
> ```python
> class AuthDecadeBornListFilter(DecadeBornListFilter):
>     def lookups(self, request, model_admin):
>         if request.user.is_superuser:
>             return super().lookups(request, model_admin)
>
>     def queryset(self, request, queryset):
>         if request.user.is_superuser:
>             return super().queryset(request, queryset)
> ```
>
> 同样为了方便，`ModelAdmin` 对象会传给 `lookups` 方法，例如当你希望基于可用数据来生成查找项时：
>
> ```python
> class AdvancedDecadeBornListFilter(DecadeBornListFilter):
>     def lookups(self, request, model_admin):
>         """
>         Only show the lookups if there actually is
>         anyone born in the corresponding decades.
>         """
>         qs = model_admin.get_queryset(request)
>         if qs.filter(
>             birthday__gte=date(1980, 1, 1),
>             birthday__lte=date(1989, 12, 31),
>         ).exists():
>             yield ("80s", _("in the eighties"))
>         if qs.filter(
>             birthday__gte=date(1990, 1, 1),
>             birthday__lte=date(1999, 12, 31),
>         ).exists():
>             yield ("90s", _("in the nineties"))
> ```

## 使用字段名和显式的 `FieldListFilter`

最后，如果你想为某个字段指定显式的过滤器类型，可以把 `list_filter` 的条目写成 2 元组，第一个元素是字段名，第二个元素是继承自 `django.contrib.admin.FieldListFilter` 的类，例如：

```python
class PersonAdmin(admin.ModelAdmin):
    list_filter = [
        ("is_staff", admin.BooleanFieldListFilter),
    ]
```

这里 `is_staff` 字段将使用 `BooleanFieldListFilter`。只指定字段名时，大多数字段会自动使用合适的过滤器，但这种写法让你可以控制所用的过滤器。

下面的示例展示了需要你主动选择使用的可用过滤器类。

你可以使用 `RelatedOnlyFieldListFilter` 把关联模型的可选项限制在参与该关系的对象上：

```python
class BookAdmin(admin.ModelAdmin):
    list_filter = [
        ("author", admin.RelatedOnlyFieldListFilter),
    ]
```

假设 `author` 是指向 `User` 模型的 `ForeignKey`，那么这会把 `list_filter` 的可选项限制为写过书的用户，而不是列出所有用户。

你可以使用 `EmptyFieldListFilter` 过滤空值，它既能过滤空字符串也能过滤 null，具体取决于字段允许存储什么：

```python
class BookAdmin(admin.ModelAdmin):
    list_filter = [
        ("title", admin.EmptyFieldListFilter),
    ]
```

通过用 `__in` 查找定义过滤器，可以为某一组值中的任意一个过滤。你需要重写 `expected_parameters` 方法，然后用相应的字段名指定 `lookup_kwargs` 属性。默认情况下，查询字符串中的多个值会用逗号分隔，但这可以通过 `list_separator` 属性自定义。下面的示例展示了这样一个过滤器，它使用竖线字符作为分隔符：

```python
class FilterWithCustomSeparator(admin.FieldListFilter):
    # custom list separator that should be used to separate values.
    list_separator = "|"

    def __init__(self, field, request, params, model, model_admin, field_path):
        self.lookup_kwarg = "%s__in" % field_path
        super().__init__(field, request, params, model, model_admin, field_path)

    def expected_parameters(self):
        return [self.lookup_kwarg]
```

> **注意**
>
> 不支持 [`GenericForeignKey`](../../contenttypes/index.md#django.contrib.contenttypes.fields.GenericForeignKey) 字段。

列表过滤器通常只在有多个可选项时才显示。过滤器的 `has_output()` 方法控制它是否显示。

可以为渲染列表过滤器指定自定义模板：

```python
class FilterWithCustomTemplate(admin.SimpleListFilter):
    template = "custom_template.html"
```

具体示例请参阅 Django 提供的默认模板（`admin/filter.html`）。

## 分面

默认情况下，每个过滤器的计数（称为分面）可以通过管理后台界面开关来显示。这些计数会根据当前应用的过滤器更新。详见 [`ModelAdmin.show_facets`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin.show_facets)。
