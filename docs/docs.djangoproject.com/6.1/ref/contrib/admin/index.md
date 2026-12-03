---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/admin/
source_hash: sha256:a2c1bc76490eea28467e6467fd93d23dc66748e674933d7335c541fa7a471c5e
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# Django 管理站点

Django 最强大的部分之一是自动管理界面。它读取模型的元数据，提供一个快速的、以模型为中心的界面，让可信用户可以在其中管理站点的内容。管理后台的推荐用途仅限于组织的内部管理工具。它并不适合用来构建你的整个前端。

管理后台有许多用于定制的钩子，但要注意不要试图仅依靠这些钩子。如果你需要提供一个更以流程为中心、抽象掉数据库表和字段实现细节的界面，那么可能该是编写自己的视图的时候了。

本文讨论如何启用、使用和定制 Django 的管理界面。

## 概述

管理后台在使用 [`startproject`](../../django-admin/index.md#django-admin-startproject) 的默认项目模板中已启用。

如果你没有使用默认项目模板，以下是要求：

1. 把 `'django.contrib.admin'` 及其依赖 —— [`django.contrib.auth`](../../../topics/auth/index.md#module-django.contrib.auth)、[`django.contrib.contenttypes`](../contenttypes/index.md#module-django.contrib.contenttypes)、[`django.contrib.messages`](../messages/index.md#module-django.contrib.messages) 和 [`django.contrib.sessions`](../../../topics/http/sessions/index.md#module-django.contrib.sessions) —— 加到 [`INSTALLED_APPS`](../../settings/index.md#std-setting-INSTALLED_APPS) 配置中。
2. 在 [`TEMPLATES`](../../settings/index.md#std-setting-TEMPLATES) 配置中配置一个 [`DjangoTemplates`](../../../topics/templates/index.md#django.template.backends.django.DjangoTemplates) 后端，并在 [`OPTIONS`](../../settings/index.md#std-setting-TEMPLATES-OPTIONS) 的 `'context_processors'` 选项中包含 `django.template.context_processors.request`、`django.contrib.auth.context_processors.auth` 和 `django.contrib.messages.context_processors.messages`。
3. 如果你自定义了 [`MIDDLEWARE`](../../settings/index.md#std-setting-MIDDLEWARE) 配置，必须包含 [`django.contrib.sessions.middleware.SessionMiddleware`](../../middleware/index.md#django.contrib.sessions.middleware.SessionMiddleware)、[`django.contrib.auth.middleware.AuthenticationMiddleware`](../../middleware/index.md#django.contrib.auth.middleware.AuthenticationMiddleware) 和 [`django.contrib.messages.middleware.MessageMiddleware`](../../middleware/index.md#django.contrib.messages.middleware.MessageMiddleware)。
4. [把管理后台的 URL 接入你的 URLconf](#hooking-adminsite-to-urlconf)。

完成这些步骤后，你就可以通过访问你接入的 URL（默认是 `/admin/`）来使用管理站点。

如果你需要创建一个用于登录的用户，请使用 [`createsuperuser`](../../django-admin/index.md#django-admin-createsuperuser) 命令。默认情况下，登录管理后台要求用户的 [`is_staff`](../auth/index.md#django.contrib.auth.models.User.is_staff) 属性设为 `True`。

最后，确定你应用的哪些模型应该可以在管理界面中编辑。对于这些模型中的每一个，按 [`ModelAdmin`](#django.contrib.admin.ModelAdmin) 中所述在管理后台中注册它们。

### 其他主题

- 管理动作
- `ModelAdmin` 列表过滤器
- Django 管理后台文档生成器
- 管理后台中的 JavaScript 定制

> **参见**
>
> 关于在生产环境中提供与管理后台相关的静态文件（图片、JavaScript 和 CSS）的信息，请见[提供文件](../../../howto/deployment/wsgi/modwsgi/index.md#serving-files)。
>
> 遇到问题？试试[常见问题：管理后台](../../../faq/admin/index.md)。

> **有社区维护的解决方案！**
>
> Django 拥有一个充满活力的生态系统。在[社区生态系统](https://www.djangoproject.com/community/ecosystem/#admin)页面上重点介绍了用于定制和扩展管理后台的解决方案。Django Packages 的[管理界面列表](https://djangopackages.org/grids/g/admin-interface/)还为你提供了更多选择！

## `ModelAdmin` 对象

**class ModelAdmin[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/options.py#L694)**

`ModelAdmin` 类表示管理后台界面中的一个模型。通常，它们保存在应用的 `admin.py` 文件中。我们来看一个 `ModelAdmin` 的示例：

```python
from django.contrib import admin
from myapp.models import Author

class AuthorAdmin(admin.ModelAdmin):
    pass

admin.site.register(Author, AuthorAdmin)
```

> **你到底需不需要 `ModelAdmin` 对象？**
>
> 在上面的示例中，`ModelAdmin` 类没有（尚未）定义任何自定义值。因此，将提供默认的管理后台界面。如果你对默认的管理后台界面满意，就完全不需要定义 `ModelAdmin` 对象——你可以在不提供 `ModelAdmin` 描述的情况下注册模型类。上面的示例可以简化为：
>
> ```python
> from django.contrib import admin
> from myapp.models import Author
>
> admin.site.register(Author)
> ```

### `register` 装饰器

**register(**models*, *site=django.contrib.admin.sites.site*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/decorators.py#L97)**

还有一个用于注册 `ModelAdmin` 类的装饰器：

```python
from django.contrib import admin
from .models import Author

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    pass
```

它接收一个或多个要与该 `ModelAdmin` 一起注册的模型类。如果你使用的是自定义 [`AdminSite`](#django.contrib.admin.AdminSite)，请用 `site` 关键字参数传入它：

```python
from django.contrib import admin
from .models import Author, Editor, Reader
from myproject.admin_site import custom_admin_site

@admin.register(Author, Reader, Editor, site=custom_admin_site)
class PersonAdmin(admin.ModelAdmin):
    pass
```

如果你必须在模型管理类的 `__init__()` 方法中引用该类，例如 `super(PersonAdmin, self).__init__(*args, **kwargs)`，就不能使用这个装饰器。你可以使用 `super().__init__(*args, **kwargs)`。

### 管理模块的自动发现

当你在 [`INSTALLED_APPS`](../../settings/index.md#std-setting-INSTALLED_APPS) 设置中放入 `'django.contrib.admin'` 时，Django 会自动在每个应用中查找 `admin` 模块并导入它。

**class apps.AdminConfig**

这是管理后台的默认 [`AppConfig`](../../applications/index.md#django.apps.AppConfig) 类。它在 Django 启动时调用 [`autodiscover()`](#django.contrib.admin.autodiscover)。

**class apps.SimpleAdminConfig**

这个类的行为与 [`AdminConfig`](#django.contrib.admin.apps.AdminConfig) 相同，只是它不调用 [`autodiscover()`](#django.contrib.admin.autodiscover)。

**default_site**

默认管理站点类或返回站点实例的可调用对象的点分导入路径。默认为 `'django.contrib.admin.sites.AdminSite'`。用法请参阅[覆盖默认管理站点](#overriding-default-admin-site)。

**autodiscover()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/__init__.py#L55)**

该函数尝试导入每个已安装应用中的 `admin` 模块。这些模块应当把模型注册到管理后台。

通常你不需要直接调用该函数，因为 [`AdminConfig`](#django.contrib.admin.apps.AdminConfig) 会在 Django 启动时调用它。

如果你使用自定义的 `AdminSite`，常见的做法是把所有 `ModelAdmin` 子类导入到代码中并注册到自定义的 `AdminSite`。在这种情况下，为了禁用自动发现，你应该在 [`INSTALLED_APPS`](../../settings/index.md#std-setting-INSTALLED_APPS) 设置中放入 `'django.contrib.admin.apps.SimpleAdminConfig'` 而不是 `'django.contrib.admin'`。

### `ModelAdmin` 选项

`ModelAdmin` 非常灵活。它有许多用于自定义界面的选项。所有选项都定义在 `ModelAdmin` 子类上：

```python
from django.contrib import admin

class AuthorAdmin(admin.ModelAdmin):
    date_hierarchy = "pub_date"
```

**ModelAdmin.actions**

在修改列表页面上可用的动作列表。详见[管理动作](actions/index.md)。

**ModelAdmin.actions_on_top**

**ModelAdmin.actions_on_bottom**

控制动作栏出现在管理后台修改列表页面的什么位置。默认情况下，管理后台修改列表把动作显示在页面顶部（`actions_on_top = True; actions_on_bottom = False`）。

**ModelAdmin.actions_selection_counter**

控制动作下拉菜单旁是否显示选中计数器。默认情况下，管理后台修改列表会显示它（`actions_selection_counter = True`）。

**ModelAdmin.date_hierarchy**

把 `date_hierarchy` 设为模型中某个 `DateField` 或 `DateTimeField` 的名称，修改列表页面就会包含一个按该字段进行的基于日期的逐层下钻导航。

示例：

```python
date_hierarchy = "pub_date"
```

你也可以用 `__` 查找指定关联模型上的字段，例如：

```python
date_hierarchy = "author__pub_date"
```

它会根据可用数据智能地填充自身，例如如果所有日期都在同一个月，它就只显示到日级别的下钻。

> **注意**
>
> `date_hierarchy` 内部使用 [`QuerySet.datetimes()`](../../models/querysets/index.md#django.db.models.query.QuerySet.datetimes)。启用时区支持（[`USE_TZ = True`](../../settings/index.md#std-setting-USE_TZ)）时的一些注意事项，请参阅它的文档。

**ModelAdmin.empty_value_display**

该属性覆盖记录字段为空（`None`、空字符串等）时的默认显示值。默认值是 `-`（一个破折号）。例如：

```python
from django.contrib import admin

class AuthorAdmin(admin.ModelAdmin):
    empty_value_display = "-empty-"
```

你也可以用 [`AdminSite.empty_value_display`](#django.contrib.admin.AdminSite.empty_value_display) 为所有管理页面覆盖 `empty_value_display`，或者像这样为特定字段覆盖：

```python
from django.contrib import admin

class AuthorAdmin(admin.ModelAdmin):
    list_display = ["name", "title", "view_birth_date"]

    @admin.display(empty_value="???")
    def view_birth_date(self, obj):
        return obj.birth_date
```

**ModelAdmin.exclude**

如果给出，该属性应是一个要从表单中排除的字段名列表。

例如，我们考虑下面这个模型：

```python
from django.db import models

class Author(models.Model):
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=3)
    birth_date = models.DateField(blank=True, null=True)
```

如果你想要一个只包含 `name` 和 `title` 字段的 `Author` 模型表单，可以像这样指定 `fields` 或 `exclude`：

```python
from django.contrib import admin

class AuthorAdmin(admin.ModelAdmin):
    fields = ["name", "title"]

class AuthorAdmin(admin.ModelAdmin):
    exclude = ["birth_date"]
```

由于 Author 模型只有三个字段：`name`、`title` 和 `birth_date`，上述声明产生的表单将包含完全相同的字段。

**ModelAdmin.fields**

使用 `fields` 选项可以在“添加”和“修改”页面上的表单中做简单的布局调整，例如只显示可用字段的子集、修改它们的顺序，或把它们分组到不同行中。例如，你可以为 [`django.contrib.flatpages.models.FlatPage`](../flatpages/index.md#django.contrib.flatpages.models.FlatPage) 模型定义一个更简单的管理表单版本，如下所示：

```python
class FlatPageAdmin(admin.ModelAdmin):
    fields = ["url", "title", "content"]
```

在上面的示例中，表单只会依次显示 `url`、`title` 和 `content` 字段。`fields` 可以包含 [`ModelAdmin.readonly_fields`](#django.contrib.admin.ModelAdmin.readonly_fields) 中定义的值，以只读方式显示。

更复杂的布局需求请参阅 [`fieldsets`](#django.contrib.admin.ModelAdmin.fieldsets) 选项。

`fields` 选项接受与 [`list_display`](#django.contrib.admin.ModelAdmin.list_display) 相同类型的值，但不接受可调用对象和针对关联字段的 `__` 查找。模型和模型管理方法的名称只有在列于 [`readonly_fields`](#django.contrib.admin.ModelAdmin.readonly_fields) 中时才会被使用。

要在同一行显示多个字段，请把这些字段包在各自的元组中。在这个示例中，`url` 和 `title` 字段会显示在同一行，而 `content` 字段会在它们下方单独一行显示：

```python
class FlatPageAdmin(admin.ModelAdmin):
    fields = [("url", "title"), "content"]
```

> **可能与 `ModelAdmin.fieldsets` 选项混淆**
>
> 不要把这个 `fields` 选项与 [`fieldsets`](#django.contrib.admin.ModelAdmin.fieldsets) 选项中的 `fields` 字典键混淆，后者将在下一节描述。

如果 `fields` 和 [`fieldsets`](#django.contrib.admin.ModelAdmin.fieldsets) 选项都不存在，Django 默认会在单个字段集中显示每个不是 `AutoField` 且 `editable=True` 的字段，顺序与模型中字段定义的顺序相同，后面跟着 [`readonly_fields`](#django.contrib.admin.ModelAdmin.readonly_fields) 中定义的任何字段。

**ModelAdmin.fieldsets**

设置 `fieldsets` 以控制管理后台“添加”和“修改”页面的布局。

`fieldsets` 是一个 2 元组列表，其中每个 2 元组表示管理表单页面上的一个 `<fieldset>`。（一个 `<fieldset>` 是表单的一个“区块”。）

这些 2 元组的格式为 `(name, field_options)`，其中 `name` 是表示字段集标题的字符串，`field_options` 是包含字段集相关信息的字典，其中包括要在其中显示的字段列表。

一个完整示例，取自 [`django.contrib.flatpages.models.FlatPage`](../flatpages/index.md#django.contrib.flatpages.models.FlatPage) 模型：

```python
from django.contrib import admin

class FlatPageAdmin(admin.ModelAdmin):
    fieldsets = [
        (
            None,
            {
                "fields": ["url", "title", "content", "sites"],
            },
        ),
        (
            "Advanced options",
            {
                "classes": ["collapse"],
                "fields": ["registration_required", "template_name"],
            },
        ),
    ]
```

这会产生一个像这样的管理页面：

![../../../_images/fieldsets.png](https://docs.djangoproject.com/en/6.1/_images/fieldsets.png)

如果 `fieldsets` 和 [`fields`](#django.contrib.admin.ModelAdmin.fields) 选项都不存在，Django 默认会在单个字段集中显示每个不是 `AutoField` 且 `editable=True` 的字段，顺序与模型中字段定义的顺序相同。

`field_options` 字典可以有以下键：

- **`fields`**

  要在该字段集中显示的字段名列表或元组。该键是必填的。

  示例：

  ```python
  {
      "fields": ["first_name", "last_name", "address", "city", "state"],
  }
  ```

  与 [`fields`](#django.contrib.admin.ModelAdmin.fields) 选项一样，要在同一行显示多个字段，请把这些字段包在各自的元组中。在这个示例中，`first_name` 和 `last_name` 字段会显示在同一行：

  ```python
  {
      "fields": [("first_name", "last_name"), "address", "city", "state"],
  }
  ```

  `fields` 可以包含 [`readonly_fields`](#django.contrib.admin.ModelAdmin.readonly_fields) 中定义的值，以只读方式显示。

  如果你把可调用对象的名称加入 `fields`，适用的规则与 [`fields`](#django.contrib.admin.ModelAdmin.fields) 选项相同：该可调用对象必须列在 [`readonly_fields`](#django.contrib.admin.ModelAdmin.readonly_fields) 中。
- **`classes`**

  一个列表或元组，包含要应用到该字段集的额外 CSS 类。这可以包括项目中定义的任何自定义 CSS 类，以及 Django 提供的 CSS 类：`collapse`。

  示例：

  ```python
  {
      "classes": ["collapse"],
  }
  ```

  带有名称和 `collapse` 样式的字段集初始会被折叠，使用带切换开关的可展开控件来切换它们的可见性。

  Django 6.1 中的变更：

  移除了 `wide` 类，因为它已被新的管理后台布局淘汰。
- **`description`**

  一个字符串，包含可选的额外文本，显示在每个字段集的顶部、字段集标题下方。

  注意，该值在管理后台界面中显示时*不*进行 HTML 转义。这让你可以在需要时包含 HTML。或者你也可以使用纯文本并配合 [`django.utils.html.escape()`](../../utils/index.md#django.utils.html.escape) 来转义任何 HTML 特殊字符。

> **[`TabularInline`](#django.contrib.admin.TabularInline) 对 `fieldsets` 的支持有限**
>
> 把 `fieldsets` 与 [`TabularInline`](#django.contrib.admin.TabularInline) 一起使用时功能有限。你可以在 `field_options` 字典中定义 `fields`，以指定在 `TabularInline` 布局中显示哪些字段及其顺序。
>
> 所有其他功能都不受支持。这包括使用 `name` 为一组字段定义标题。

**ModelAdmin.filter_horizontal**

默认情况下，[`ManyToManyField`](../../models/fields/index.md#django.db.models.ManyToManyField) 在管理站点中以 `<select multiple>` 显示。然而，在选择很多条目时，多选下拉框可能很难用。把 [`ManyToManyField`](../../models/fields/index.md#django.db.models.ManyToManyField) 加入这个列表后，将改用精巧而不打扰的 JavaScript“过滤器”界面，允许在选项中搜索。未选中和已选中的选项显示在两个并排的下拉框中。要使用垂直界面，请参阅 [`filter_vertical`](#django.contrib.admin.ModelAdmin.filter_vertical)。

**ModelAdmin.filter_vertical**

与 [`filter_horizontal`](#django.contrib.admin.ModelAdmin.filter_horizontal) 相同，但过滤器界面采用垂直显示，未选中选项的框位于已选中选项的框上方。

**ModelAdmin.form**

默认情况下，会为你的模型动态创建一个 `ModelForm`。它用于创建添加/修改页面上呈现的表单。你可以轻松提供自己的 `ModelForm` 来覆盖添加/修改页面上的任何默认表单行为。或者，你可以使用 [`ModelAdmin.get_form()`](#django.contrib.admin.ModelAdmin.get_form) 方法自定义默认表单，而不是指定一个全新的表单。

示例请参阅[向管理后台添加自定义校验](#admin-custom-validation)一节。

> **省略 `Meta.model` 属性**
>
> 如果你在 [`ModelForm`](../../../topics/forms/modelforms/index.md#django.forms.ModelForm) 上定义了 `Meta.model` 属性，就必须同时定义 `Meta.fields` 属性（或 `Meta.exclude` 属性）。然而，由于管理后台有自己的字段定义方式，`Meta.fields` 属性会被忽略。
>
> 如果该 `ModelForm` 只用于管理后台，最简单的解决办法是省略 `Meta.model` 属性，因为 `ModelAdmin` 会提供要使用的正确模型。或者，你可以在 `Meta` 类中设置 `fields = []` 以满足 `ModelForm` 的校验。

> **`ModelAdmin.exclude` 优先**
>
> 如果你的 `ModelForm` 和 `ModelAdmin` 都定义了 `exclude` 选项，那么 `ModelAdmin` 优先：
>
> ```python
> from django import forms
> from django.contrib import admin
> from myapp.models import Person
>
>
> class PersonForm(forms.ModelForm):
>     class Meta:
>         model = Person
>         exclude = ["name"]
>
>
> class PersonAdmin(admin.ModelAdmin):
>     exclude = ["age"]
>     form = PersonForm
> ```
>
> 在上面的示例中，“age”字段会被排除，但“name”字段会包含在生成的表单中。

**ModelAdmin.formfield_overrides**

这提供了一种快速而粗糙的方式，用于覆盖管理后台中使用的某些 [`Field`](../../forms/fields/index.md#django.forms.Field) 选项。`formfield_overrides` 是一个字典，把字段类映射到在构造字段时传给它的参数字典。

由于这有点抽象，我们来看一个具体的例子。`formfield_overrides` 最常见的用途是为某类字段添加自定义控件。所以，设想我们写了一个 `RichTextEditorWidget`，希望把它用于大文本字段，而不是默认的 `<textarea>`。我们可以这样做：

```python
from django.contrib import admin
from django.db import models

# Import our custom widget and our model from where they're defined
from myapp.models import MyModel
from myapp.widgets import RichTextEditorWidget

class MyModelAdmin(admin.ModelAdmin):
    formfield_overrides = {
        models.TextField: {"widget": RichTextEditorWidget},
    }
```

注意字典中的键是实际的字段类，*不是*字符串。值是另一个字典；这些参数会传给表单字段的 `__init__()` 方法。详见[表单 API](../../forms/api/index.md)。

> **警告**
>
> 如果你想在关系字段（即 [`ForeignKey`](../../models/fields/index.md#django.db.models.ForeignKey) 或 [`ManyToManyField`](../../models/fields/index.md#django.db.models.ManyToManyField)）上使用自定义控件，请确保没有把该字段名包含在 `raw_id_fields`、`radio_fields` 或 `autocomplete_fields` 中。
>
> 对于设置了 `raw_id_fields`、`radio_fields` 或 `autocomplete_fields` 的关系字段，`formfield_overrides` 不会让你更改控件。这是因为 `raw_id_fields`、`radio_fields` 和 `autocomplete_fields` 各自隐含了自定义控件。

**ModelAdmin.inlines**

另请参阅下面的 [`InlineModelAdmin`](#django.contrib.admin.InlineModelAdmin) 对象以及 [`ModelAdmin.get_formsets_with_inlines()`](#django.contrib.admin.ModelAdmin.get_formsets_with_inlines)。

**ModelAdmin.list_display**

设置 `list_display` 以控制管理后台修改列表页面上显示哪些字段。

示例：

```python
list_display = ["first_name", "last_name"]
```

如果你不设置 `list_display`，管理站点将显示单独一列，展示每个对象的 `__str__()` 表示。

`list_display` 中可以使用五种类型的值。除了最简单的以外，都可以使用 [`display()`](#django.contrib.admin.display) 装饰器，它用于自定义字段的呈现方式：

- 模型字段的名称。例如：

  ```python
  class PersonAdmin(admin.ModelAdmin):
      list_display = ["first_name", "last_name"]
  ```
- 关联字段的名称，使用 `__` 表示法。例如：

  ```python
  class PersonAdmin(admin.ModelAdmin):
      list_display = ["city__name"]
  ```
- 一个可调用对象，接收一个参数，即模型实例。例如：

  ```python
  @admin.display(description="Name")
  def upper_case_name(obj):
      return f"{obj.first_name} {obj.last_name}".upper()

  class PersonAdmin(admin.ModelAdmin):
      list_display = [upper_case_name]
  ```
- 一个字符串，表示接收一个参数（模型实例）的 `ModelAdmin` 方法。例如：

  ```python
  class PersonAdmin(admin.ModelAdmin):
      list_display = ["upper_case_name"]

      @admin.display(description="Name")
      def upper_case_name(self, obj):
          return f"{obj.first_name} {obj.last_name}".upper()
  ```
- 一个字符串，表示模型属性或方法（不需要任何参数）。例如：

  ```python
  from django.contrib import admin
  from django.db import models

  class Person(models.Model):
      name = models.CharField(max_length=50)
      birthday = models.DateField()

      @admin.display(description="Birth decade")
      def decade_born_in(self):
          decade = self.birthday.year // 10 * 10
          return f"{decade}’s"

  class PersonAdmin(admin.ModelAdmin):
      list_display = ["name", "decade_born_in"]
  ```

关于 `list_display`，有几个需要特别注意的特殊情况：

- 如果字段是 `ForeignKey`，Django 会显示关联对象的 `__str__()`。
- 不支持 `ManyToManyField` 字段，因为那将意味着为表中的每一行执行一条单独的 SQL 语句。如果你仍然想这么做，请给模型一个自定义方法，并把该方法名加入 `list_display`。（关于 `list_display` 中自定义方法的更多内容见下文。）
- 如果字段是 `BooleanField`，Django 会显示漂亮的“是”、“否”或“未知”图标，而不是 `True`、`False` 或 `None`。
- 如果给定的字符串是模型的方法、`ModelAdmin` 的方法或可调用对象，Django 默认会对输出进行 HTML 转义。要转义用户输入并允许你自己的未转义标签，请使用 [`format_html()`](../../utils/index.md#django.utils.html.format_html)。

  下面是一个完整的示例模型：

  ```python
  from django.contrib import admin
  from django.db import models
  from django.utils.html import format_html

  class Person(models.Model):
      first_name = models.CharField(max_length=50)
      last_name = models.CharField(max_length=50)
      color_code = models.CharField(max_length=6)

      @admin.display
      def colored_name(self):
          return format_html(
              '<span style="color: #{};">{} {}</span>',
              self.color_code,
              self.first_name,
              self.last_name,
          )

  class PersonAdmin(admin.ModelAdmin):
      list_display = ["first_name", "last_name", "colored_name"]
  ```
- 正如一些示例已经展示的，使用可调用对象、模型方法或 `ModelAdmin` 方法时，你可以用 [`display()`](#django.contrib.admin.display) 装饰器包装该可调用对象并传入 `description` 参数来自定义列标题。
- 如果字段的值为 `None`、空字符串或不含元素的迭代对象，Django 会显示 `-`（一个破折号）。你可以用 [`AdminSite.empty_value_display`](#django.contrib.admin.AdminSite.empty_value_display) 覆盖它：

  ```python
  from django.contrib import admin

  admin.site.empty_value_display = "(None)"
  ```

  你也可以使用 [`ModelAdmin.empty_value_display`](#django.contrib.admin.ModelAdmin.empty_value_display)：

  ```python
  class PersonAdmin(admin.ModelAdmin):
      empty_value_display = "unknown"
  ```

  或者在字段级别：

  ```python
  class PersonAdmin(admin.ModelAdmin):
      list_display = ["name", "birth_date_view"]

      @admin.display(empty_value="unknown")
      def birth_date_view(self, obj):
          return obj.birth_date
  ```
- 如果给定的字符串是模型的方法、`ModelAdmin` 的方法，或返回 `True`、`False` 或 `None` 的可调用对象，那么你用 [`display()`](#django.contrib.admin.display) 装饰器包装该方法并把 `boolean` 参数设为 `True` 后，Django 会显示漂亮的“是”、“否”或“未知”图标：

  ```python
  from django.contrib import admin
  from django.db import models

  class Person(models.Model):
      first_name = models.CharField(max_length=50)
      birthday = models.DateField()

      @admin.display(boolean=True)
      def born_in_fifties(self):
          return 1950 <= self.birthday.year < 1960

  class PersonAdmin(admin.ModelAdmin):
      list_display = ["name", "born_in_fifties"]
  ```
- `__str__()` 方法在 `list_display` 中与其他任何模型方法一样有效，所以这样做完全没问题：

  ```python
  list_display = ["__str__", "some_other_field"]
  ```
- 通常，`list_display` 中不是实际数据库字段的元素不能用于排序（因为 Django 在数据库层面完成所有排序）。

  然而，如果 `list_display` 的某个元素代表某个数据库字段，你可以通过在该方法上使用 [`display()`](#django.contrib.admin.display) 装饰器并传入 `ordering` 参数来表明这一点：

  ```python
  from django.contrib import admin
  from django.db import models
  from django.utils.html import format_html

  class Person(models.Model):
      first_name = models.CharField(max_length=50)
      color_code = models.CharField(max_length=6)

      @admin.display(ordering="first_name")
      def colored_first_name(self):
          return format_html(
              '<span style="color: #{};">{}</span>',
              self.color_code,
              self.first_name,
          )

  class PersonAdmin(admin.ModelAdmin):
      list_display = ["first_name", "colored_first_name"]
  ```

  上面的写法会告诉 Django，在管理后台中尝试按 `colored_first_name` 排序时，按 `first_name` 字段排序。

  要用 `ordering` 参数表示降序，你可以在字段名前加连字符前缀。沿用上面的示例，写法会像这样：

  ```python
  @admin.display(ordering="-first_name")
  def colored_first_name(self): ...
  ```

  `ordering` 参数支持查询查找，以便按关联模型上的值排序。这个示例在列表显示中加入了一个“作者名字”列，并允许按名字对它排序：

  ```python
  class Blog(models.Model):
      title = models.CharField(max_length=255)
      author = models.ForeignKey(Person, on_delete=models.CASCADE)

  class BlogAdmin(admin.ModelAdmin):
      list_display = ["title", "author", "author_first_name"]

      @admin.display(ordering="author__first_name")
      def author_first_name(self, obj):
          return obj.author.first_name
  ```

  [`ordering` 参数可以与[查询表达式](../../models/expressions/index.md)一起使用：

  ```python
  from django.db.models import Value
  from django.db.models.functions import Concat

  class Person(models.Model):
      first_name = models.CharField(max_length=50)
      last_name = models.CharField(max_length=50)

      @admin.display(ordering=Concat("first_name", Value(" "), "last_name"))
      def full_name(self):
          return self.first_name + " " + self.last_name
  ```
- `list_display` 的元素也可以是属性

  ```python
  class Person(models.Model):
      first_name = models.CharField(max_length=50)
      last_name = models.CharField(max_length=50)

      @property
      @admin.display(
          ordering="last_name",
          description="Full name of the person",
          boolean=False,
      )
      def full_name(self):
          return self.first_name + " " + self.last_name

  class PersonAdmin(admin.ModelAdmin):
      list_display = ["full_name"]
  ```

  注意 `@property` 必须在 `@display` 之上。如果你使用旧方式——直接设置与显示相关的属性而不是使用 [`display()`](#django.contrib.admin.display) 装饰器——请注意必须使用 `property()` 函数而**不是** `@property` 装饰器：

  ```python
  def my_property(self):
      return self.first_name + " " + self.last_name

  my_property.short_description = "Full name of the person"
  my_property.admin_order_field = "last_name"
  my_property.boolean = False

  full_name = property(my_property)
  ```
- `list_display` 中的字段名也会以 `column-<field_name>` 的形式出现在 HTML 输出中作为 CSS 类，附加在每个 `<th>` 元素上。例如，这可以用于在 CSS 文件中设置列宽。
- Django 会按以下顺序尝试解释 `list_display` 的每个元素：

  - 模型的字段或关联字段中的字段。
  - 可调用对象。
  - 表示 `ModelAdmin` 属性的字符串。
  - 表示模型属性的字符串。

  例如，如果你有一个 `first_name` 既是模型字段又是 `ModelAdmin` 属性，将使用模型字段。

**ModelAdmin.list_display_links**

使用 `list_display_links` 控制 [`list_display`](#django.contrib.admin.ModelAdmin.list_display) 中的字段是否以及哪些应链接到对象的“修改”页面。

默认情况下，修改列表页面会把第一列——`list_display` 中指定的第一个字段——链接到每个条目的修改页面。但 `list_display_links` 让你可以更改这一点：

- 把它设为 `None` 则完全没有链接。
- 把它设为一个字段列表或元组（格式与 `list_display` 相同），你希望把它们的列转换为链接。

  你可以指定一个或多个字段。只要这些字段出现在 `list_display` 中，Django 并不在意链接了多少（或多少）个字段。唯一的要求是，如果你想以这种方式使用 `list_display_links`，就必须定义 `list_display`。

在这个示例中，`first_name` 和 `last_name` 字段会在修改列表页面上被链接：

```python
class PersonAdmin(admin.ModelAdmin):
    list_display = ["first_name", "last_name", "birthday"]
    list_display_links = ["first_name", "last_name"]
```

在这个示例中，修改列表页面的表格将没有链接：

```python
class AuditEntryAdmin(admin.ModelAdmin):
    list_display = ["timestamp", "message"]
    list_display_links = None
```

**ModelAdmin.list_editable**

把 `list_editable` 设为模型上的一个字段名列表，这些字段将允许在修改列表页面上编辑。也就是说，列在 `list_editable` 中的字段会在修改列表页面上显示为表单控件，让用户可以一次编辑并保存多行。

> **注意**
>
> `list_editable` 会以特定方式与另外几个选项交互；你应该注意以下规则：
>
> - `list_editable` 中的任何字段也必须出现在 `list_display` 中。你不能编辑未显示的字段！
> - 同一个字段不能同时列在 `list_editable` 和 `list_display_links` 中——一个字段不能既是表单又是链接。
>
> 如果违反其中任一规则，你会得到一个校验错误。

**ModelAdmin.list_filter**

设置 `list_filter` 以启用管理后台修改列表页面右侧栏中的过滤器。

最简单的形式下，`list_filter` 接收一个要据此启用过滤的字段名列表或元组，但还有几种更高级的选项可用。详见 [ModelAdmin 列表过滤器](filters/index.md#modeladmin-list-filters)。

**ModelAdmin.list_max_show_all**

设置 `list_max_show_all` 以控制“全部显示”管理修改列表页面上可以出现多少个条目。只有当结果总数小于或等于该设置时，管理后台才会在修改列表上显示“全部显示”链接。默认设置为 `200`。

**ModelAdmin.list_per_page**

设置 `list_per_page` 以控制每个分页的管理修改列表页面上出现多少个条目。默认设置为 `100`。

**ModelAdmin.list_select_related**

设置 `list_select_related` 以告诉 Django 在获取管理修改列表页面上的对象列表时使用 [`select_related()`](../../models/querysets/index.md#django.db.models.query.QuerySet.select_related)。这可以帮你节省大量数据库查询。

该值应为布尔值、列表或元组。默认为 `False`。

当值为 `True` 时，将总是调用 `select_related()`。当值设为 `False` 时，Django 会检查 `list_display`，如果存在任何 `ForeignKey`，就调用 `select_related()`。

如果你需要更细粒度的控制，请把元组（或列表）作为 `list_select_related` 的值。空元组会完全阻止 Django 调用 `select_related`。任何其他元组会作为参数直接传给 `select_related`。例如：

```python
class ArticleAdmin(admin.ModelAdmin):
    list_select_related = ["author", "category"]
```

将调用 `select_related('author', 'category')`。

如果你需要基于请求指定动态值，可以实现 [`get_list_select_related()`](#django.contrib.admin.ModelAdmin.get_list_select_related) 方法。

自 6.1 版起弃用：为 `list_select_related` 使用 `True` 已弃用。请改用字段名列表或元组。

> **注意**
>
> 当修改列表的 `QuerySet` 上已经调用过 [`select_related()`](../../models/querysets/index.md#django.db.models.query.QuerySet.select_related) 时，`ModelAdmin` 会忽略该属性。

**ModelAdmin.ordering**

设置 `ordering` 以指定对象列表在 Django 管理后台视图中应如何排序。这应是一个列表或元组，格式与模型的 [`ordering`](../../models/options/index.md#django.db.models.Options.ordering) 参数相同。

如果未提供，Django 管理后台将使用模型的默认排序。

如果你需要指定动态顺序（例如取决于用户或语言），可以实现 [`get_ordering()`](#django.contrib.admin.ModelAdmin.get_ordering) 方法。

> **排序与分类的性能考量**
>
> 为确保结果的确定性排序，如果修改列表找不到能提供全序的单个字段或唯一组合字段，就会把 `pk` 加入排序。
>
> 例如，如果默认排序基于非唯一的 `name` 字段，那么修改列表按 `name` 和 `pk` 排序。如果你有很多行并且 `name` 和 `pk` 上没有索引，这可能会导致性能不佳。

**ModelAdmin.paginator**

用于分页的分页器类。默认使用 [`django.core.paginator.Paginator`](../../paginator/index.md#django.core.paginator.Paginator)。如果自定义分页器类没有与 [`django.core.paginator.Paginator`](../../paginator/index.md#django.core.paginator.Paginator) 相同的构造函数接口，你还需要为 [`ModelAdmin.get_paginator()`](#django.contrib.admin.ModelAdmin.get_paginator) 提供实现。

**ModelAdmin.prepopulated_fields**

把 `prepopulated_fields` 设为一个字典，把字段名映射到它应从中预填充的字段：

```python
class ArticleAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ["title"]}
```

设置后，给定的字段会用一点 JavaScript 从所赋的字段填充。该功能的主要用途是从一个或多个其他字段自动生成 `SlugField` 字段的值。生成的值通过拼接源字段的值，然后把结果转换为有效的 slug 而产生（例如用连字符替换空格，并把 ASCII 字母转为小写）。

预填充字段在值保存之后不会被 JavaScript 修改。通常不希望 slug 发生变化（如果 slug 被用在对象的 URL 中，那会导致对象的 URL 变化）。

`prepopulated_fields` 不接受 `DateTimeField`、`ForeignKey`、`OneToOneField` 和 `ManyToManyField` 字段。

**ModelAdmin.preserve_filters**

默认情况下，在创建、编辑或删除对象之后，列表视图上会保留已应用的过滤器。你可以通过把该属性设为 `False` 来清除过滤器。

**ModelAdmin.show_facets**

控制是否为管理后台修改列表中的过滤器显示分面计数。默认为 [`ShowFacets.ALLOW`](#django.contrib.admin.ModelAdmin.ShowFacets.ALLOW)。

显示时，分面计数会根据当前应用的过滤器同步更新。

**class ShowFacets**

[`ModelAdmin.show_facets`](#django.contrib.admin.ModelAdmin.show_facets) 允许值的枚举。

**ALWAYS**

始终显示分面计数。

**ALLOW**

在提供 `_facets` 查询字符串参数时显示分面计数。

**NEVER**

从不显示分面计数。

把 `show_facets` 设为所需的 [`ShowFacets`](#django.contrib.admin.ModelAdmin.ShowFacets) 值。例如，要始终显示分面计数而无需提供查询参数：

```python
from django.contrib import admin

class MyModelAdmin(admin.ModelAdmin):
    ...
    # Have facets always shown for this model admin.
    show_facets = admin.ShowFacets.ALWAYS
```

> **分面的性能考量**
>
> 启用分面过滤器会按过滤器数量增加管理修改列表页面上的查询数。这些查询可能导致性能问题，尤其是在大型数据集上。在这些情况下，可能适合把 `show_facets` 设为 [`ShowFacets.NEVER`](#django.contrib.admin.ModelAdmin.ShowFacets.NEVER) 以完全禁用分面。

**ModelAdmin.radio_fields**

默认情况下，Django 的管理后台对 `ForeignKey` 或设置了 `choices` 的字段使用下拉框界面（<select>）。如果某个字段出现在 `radio_fields` 中，Django 将改用单选按钮界面。假设 `group` 是 `Person` 模型上的 `ForeignKey`：

```python
class PersonAdmin(admin.ModelAdmin):
    radio_fields = {"group": admin.VERTICAL}
```

你可以选择使用 `django.contrib.admin` 模块中的 `HORIZONTAL` 或 `VERTICAL`。

除非字段是 `ForeignKey` 或设置了 `choices`，否则不要把字段放入 `radio_fields`。

**ModelAdmin.autocomplete_fields**

`autocomplete_fields` 是一个 `ForeignKey` 和/或 `ManyToManyField` 字段列表，你希望把它们改为 [Select2](https://select2.org/) 自动补全输入框。

默认情况下，管理后台对这些字段使用下拉框界面（`<select>`）。有时你不希望承担为下拉框显示而选择所有关联实例的开销。

Select2 输入框看起来与默认输入框相似，但带有异步加载选项的搜索功能。如果关联模型有很多实例，这更快也更友好。

你必须为关联对象的 `ModelAdmin` 定义 [`search_fields`](#django.contrib.admin.ModelAdmin.search_fields)，因为自动补全搜索会使用它。

为避免未经授权的数据泄露，用户必须对关联对象拥有 `view` 或 `change` 权限才能使用自动补全。

结果的排序和分页由关联 `ModelAdmin` 的 [`get_ordering()`](#django.contrib.admin.ModelAdmin.get_ordering) 和 [`get_paginator()`](#django.contrib.admin.ModelAdmin.get_paginator) 方法控制。

在下面的示例中，`ChoiceAdmin` 有一个指向 `Question` 的 `ForeignKey` 自动补全字段。结果按 `question_text` 字段过滤，并按 `date_created` 字段排序：

```python
class QuestionAdmin(admin.ModelAdmin):
    ordering = ["date_created"]
    search_fields = ["question_text"]

class ChoiceAdmin(admin.ModelAdmin):
    autocomplete_fields = ["question"]
```

> **大型数据集的性能考量**
>
> 使用 [`ModelAdmin.ordering`](#django.contrib.admin.ModelAdmin.ordering) 排序可能导致性能问题，因为在大型查询集上排序会很慢。
>
> 另外，如果你的搜索字段包含数据库未建立索引的字段，在极大的表上可能遇到性能不佳的情况。
>
> 对于这些情况，最好使用全文索引搜索编写你自己的 [`ModelAdmin.get_search_results()`](#django.contrib.admin.ModelAdmin.get_search_results) 实现。
>
> 在非常大的表上，你可能还想更换 `Paginator`，因为默认分页器总是执行 `count()` 查询。例如，你可以重写 `Paginator.count` 属性的默认实现。

**ModelAdmin.raw_id_fields**

默认情况下，Django 的管理后台对 `ForeignKey` 字段使用下拉框界面（<select>）。有时你不希望承担为下拉框显示而选择所有关联实例的开销。

`raw_id_fields` 是一个字段列表，你希望把这些 `ForeignKey` 或 `ManyToManyField` 字段改为 `Input` 控件：

```python
class ArticleAdmin(admin.ModelAdmin):
    raw_id_fields = ["newspaper"]
```

如果字段是 `ForeignKey`，`raw_id_fields` 的 `Input` 控件应包含一个主键；如果字段是 `ManyToManyField`，则应包含以逗号分隔的值列表。`raw_id_fields` 控件会在字段旁显示一个放大镜按钮，让用户搜索并选择一个值：

![../../../_images/raw_id_fields.png](https://docs.djangoproject.com/en/6.1/_images/raw_id_fields.png)

**ModelAdmin.readonly_fields**

默认情况下，管理后台把所有字段显示为可编辑。该选项中的任何字段（应为 `list` 或 `tuple`）都会按原样显示其数据且不可编辑；它们也会被排除在用于创建和编辑的 [`ModelForm`](../../../topics/forms/modelforms/index.md#django.forms.ModelForm) 之外。注意，在指定 [`ModelAdmin.fields`](#django.contrib.admin.ModelAdmin.fields) 或 [`ModelAdmin.fieldsets`](#django.contrib.admin.ModelAdmin.fieldsets) 时，只读字段必须出现才会被显示（否则它们会被忽略）。

如果使用 `readonly_fields` 而没有通过 [`ModelAdmin.fields`](#django.contrib.admin.ModelAdmin.fields) 或 [`ModelAdmin.fieldsets`](#django.contrib.admin.ModelAdmin.fieldsets) 定义显式顺序，它们会被添加在所有可编辑字段之后。

只读字段不仅可以显示模型字段的数据，还可以显示模型方法或 `ModelAdmin` 类本身方法的输出。这与 [`ModelAdmin.list_display`](#django.contrib.admin.ModelAdmin.list_display) 的行为方式非常相似。这提供了一种利用管理后台界面对正在编辑的对象状态给出反馈的方式，例如：

```python
from django.contrib import admin
from django.utils.html import format_html_join
from django.utils.safestring import mark_safe

class PersonAdmin(admin.ModelAdmin):
    readonly_fields = ["address_report"]

    # description functions like a model field's verbose_name
    @admin.display(description="Address")
    def address_report(self, instance):
        # assuming get_full_address() returns a list of strings
        # for each line of the address and you want to separate each
        # line by a linebreak
        return format_html_join(
            mark_safe("<br>"),
            "{}",
            ((line,) for line in instance.get_full_address()),
        ) or mark_safe("<span class='errors'>I can't determine this address.</span>")
```

**ModelAdmin.save_as**

设置 `save_as` 以在管理修改表单上启用“另存为新对象”功能。

通常，对象有三个保存选项：“保存”、“保存并继续编辑”和“保存并添加另一个”。如果 `save_as` 为 `True`，“保存并添加另一个”会被替换为一个“另存为新对象”按钮，它创建一个新对象（带新 ID），而不是更新现有对象。

默认情况下，`save_as` 设为 `False`。

**ModelAdmin.save_as_continue**

当 [`save_as=True`](#django.contrib.admin.ModelAdmin.save_as) 时，保存新对象后的默认重定向是转到该对象的修改视图。如果你设置 `save_as_continue=False`，重定向将转到修改列表视图。

默认情况下，`save_as_continue` 设为 `True`。

**ModelAdmin.save_on_top**

设置 `save_on_top` 以在管理修改表单顶部添加保存按钮。

通常，保存按钮只出现在表单底部。如果你设置 `save_on_top`，按钮会同时出现在顶部和底部。

默认情况下，`save_on_top` 设为 `False`。

**ModelAdmin.search_fields**

设置 `search_fields` 以在管理修改列表页面上启用搜索框。这应设为一个字段名列表，当有人在那个文本框中提交搜索查询时，将搜索这些字段。

这些字段通常是文本字段，例如 `CharField` 或 `TextField`，但也可以搜索像 `IntegerField` 这样的非文本字段。添加显式查找（例如 `age__exact`）可以让搜索直接使用该查找，而不是把值转换为文本。你也可以用查找 API 的“跟随”表示法对 `ForeignKey` 或 `ManyToManyField` 执行关联查找：

```python
search_fields = ["foreign_key__related_fieldname"]
```

例如，如果你有一个带作者的博客条目，下面的定义将允许按作者的电子邮件地址搜索博客条目：

```python
search_fields = ["user__email"]
```

当有人在管理后台搜索框中执行搜索时，Django 会把搜索查询拆分为搜索词，并返回在 `search_fields` 中至少一个字段里包含每个搜索词的所有对象。默认情况下，文本字段使用 [`icontains`](../../models/querysets/index.md#std-fieldlookup-icontains) 查找。对于带显式查找的非文本字段（例如 `age__exact`），会使用指定的查找，并且对该字段类型无效的搜索词会被跳过。

例如，如果 `search_fields` 设为 `['first_name', 'last_name', 'age__exact']`，而用户搜索 `john 25`，Django 会执行等价于以下 SQL `WHERE` 子句的操作：

```sql
WHERE (first_name ILIKE '%john%' OR last_name ILIKE '%john%')
AND (first_name ILIKE '%25%' OR last_name ILIKE '%25%' OR age = 25)
```

注意 `john` 不会在 `age` 上搜索，因为它不是有效的整数，而 `25` 会在所有三个字段上搜索。

搜索查询可以包含带空格的引号短语。例如，如果用户搜索 `"john winston"` 或 `'john winston'`，Django 会执行等价于以下 SQL `WHERE` 子句的操作：

```sql
WHERE (first_name ILIKE '%john winston%' OR last_name ILIKE '%john winston%')
```

如果你不想使用 `icontains` 作为查找，可以给字段附加任何查找来使用它。例如，你可以通过把 `search_fields` 设为 `['first_name__exact']` 来使用 [`exact`](../../models/querysets/index.md#std-fieldlookup-exact)。

还有一些（较旧的）指定字段查找的快捷方式可用。你可以在 `search_fields` 中给字段加上以下前缀字符，它等价于给该字段添加 `__<lookup>`：

| 前缀 | 查找 |
|---|---|
| ^ | [`istartswith`](../../models/querysets/index.md#std-fieldlookup-istartswith) |
| = | [`iexact`](../../models/querysets/index.md#std-fieldlookup-iexact) |
| @ | [`search`](../postgres/search/index.md#std-fieldlookup-search) |
| 无 | [`icontains`](../../models/querysets/index.md#std-fieldlookup-icontains) |

如果你需要自定义搜索，可以使用 [`ModelAdmin.get_search_results()`](#django.contrib.admin.ModelAdmin.get_search_results) 提供额外或替代的搜索行为。

Django 6.1 中的变更：

在更早的版本中，对给定字段类型无效的搜索词不会被跳过。

**ModelAdmin.search_help_text**

设置 `search_help_text` 以指定搜索框的描述性文本，它会显示在搜索框下方。

**ModelAdmin.show_full_result_count**

设置 `show_full_result_count` 以控制是否在过滤后的管理页面上显示对象的总数（例如 `99 results (103 total)`）。如果该选项设为 `False`，则改为显示类似 `99 results (Show all)` 的文本。

`show_full_result_count=True` 的默认值会生成一个查询来对表执行完整计数，如果表中包含大量行，这可能会很昂贵。

**ModelAdmin.sortable_by**

默认情况下，修改列表页面允许按 [`list_display`](#django.contrib.admin.ModelAdmin.list_display) 中指定的所有模型字段（以及使用 [`display()`](#django.contrib.admin.display) 装饰器的 `ordering` 参数或具有 `admin_order_field` 属性的可调用对象）排序。

如果你想禁用某些列的排序，请把 `sortable_by` 设为你希望可排序的 [`list_display`](#django.contrib.admin.ModelAdmin.list_display) 子集的集合（例如 `list`、`tuple` 或 `set`）。空集合会禁用所有列的排序。

如果你需要动态指定该列表，请改为实现 [`get_sortable_by()`](#django.contrib.admin.ModelAdmin.get_sortable_by) 方法。

**ModelAdmin.view_on_site**

设置 `view_on_site` 以控制是否显示“在站点上查看”链接。该链接应把你带到可以显示已保存对象的 URL。

该值可以是布尔标志或可调用对象。如果为 `True`（默认值），将使用对象的 [`get_absolute_url()`](../../models/instances/index.md#django.db.models.Model.get_absolute_url) 方法生成 URL。

如果你的模型有 [`get_absolute_url()`](../../models/instances/index.md#django.db.models.Model.get_absolute_url) 方法，但你不希望出现“在站点上查看”按钮，只需把 `view_on_site` 设为 `False`：

```python
from django.contrib import admin

class PersonAdmin(admin.ModelAdmin):
    view_on_site = False
```

如果它是可调用对象，则接收模型实例作为参数。例如：

```python
from django.contrib import admin
from django.urls import reverse

class PersonAdmin(admin.ModelAdmin):
    def view_on_site(self, obj):
        url = reverse("person-detail", kwargs={"slug": obj.slug})
        return "https://example.com" + url
```

#### 自定义模板选项

[覆盖管理后台模板](#admin-overriding-templates)一节介绍了如何覆盖或扩展默认的管理后台模板。使用以下选项覆盖 [`ModelAdmin`](#django.contrib.admin.ModelAdmin) 视图使用的默认模板：

**ModelAdmin.add_form_template**

自定义模板路径，由 [`add_view()`](#django.contrib.admin.ModelAdmin.add_view) 使用。

**ModelAdmin.change_form_template**

自定义模板路径，由 [`change_view()`](#django.contrib.admin.ModelAdmin.change_view) 使用。

**ModelAdmin.change_list_template**

自定义模板路径，由 [`changelist_view()`](#django.contrib.admin.ModelAdmin.changelist_view) 使用。

**ModelAdmin.delete_confirmation_template**

自定义模板路径，由 [`delete_view()`](#django.contrib.admin.ModelAdmin.delete_view) 使用，在删除一个或多个对象时显示确认页面。

**ModelAdmin.delete_selected_confirmation_template**

自定义模板路径，由 `delete_selected` 动作方法使用，在删除一个或多个对象时显示确认页面。参见[动作文档](actions/index.md)。

**ModelAdmin.delete_confirmation_max_display**

Django 6.1 中的新功能。

设置 `delete_confirmation_max_display` 以控制删除确认页面上显示多少个对象，之后剩余部分用省略号截断。

该限制适用于整个关系层级中显示的对象总数。这纯粹是显示设置，不影响从数据库中检索的对象总数。

它适用于 [`delete_view()`](#django.contrib.admin.ModelAdmin.delete_view) 以及为 `ModelAdmin` 指定的 `delete_selected` 动作；如果为 `InlineModelAdmin` 指定，也适用于受保护删除的校验消息。默认为 `None`（不截断）。

**ModelAdmin.object_history_template**

自定义模板路径，由 [`history_view()`](#django.contrib.admin.ModelAdmin.history_view) 使用。

**ModelAdmin.popup_response_template**

自定义模板路径，由 [`response_add()`](#django.contrib.admin.ModelAdmin.response_add)、[`response_change()`](#django.contrib.admin.ModelAdmin.response_change) 和 [`response_delete()`](#django.contrib.admin.ModelAdmin.response_delete) 使用。

### `ModelAdmin` 方法

> **警告**
>
> 在覆盖 [`ModelAdmin.save_model()`](#django.contrib.admin.ModelAdmin.save_model) 和 [`ModelAdmin.delete_model()`](#django.contrib.admin.ModelAdmin.delete_model) 时，你的代码必须保存/删除对象。它们不是用于否决的，而是让你执行额外操作。

**ModelAdmin.save_model(*request*, *obj*, *form*, *change*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/options.py#L1476)**

`save_model` 方法接收 `HttpRequest`、一个模型实例、一个 `ModelForm` 实例，以及一个表示是添加还是修改对象的布尔值。重写该方法可以执行保存前或保存后的操作。调用 `super().save_model()` 以使用 [`Model.save()`](../../models/instances/index.md#django.db.models.Model.save) 保存对象。

例如，要在保存前把 `request.user` 附加到对象上：

```python
from django.contrib import admin

class ArticleAdmin(admin.ModelAdmin):
    def save_model(self, request, obj, form, change):
        obj.user = request.user
        super().save_model(request, obj, form, change)
```

**ModelAdmin.delete_model(*request*, *obj*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/options.py#L1482)**

`delete_model` 方法接收 `HttpRequest` 和一个模型实例。重写该方法可以执行删除前或删除后的操作。调用 `super().delete_model()` 以使用 [`Model.delete()`](../../models/instances/index.md#django.db.models.Model.delete) 删除对象。

**ModelAdmin.delete_queryset(*request*, *queryset*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/options.py#L1488)**

`delete_queryset()` 方法接收 `HttpRequest` 和要删除对象的 `QuerySet`。重写该方法以自定义“删除所选对象”[动作](actions/index.md)的删除过程。

**ModelAdmin.save_formset(*request*, *form*, *formset*, *change*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/options.py#L1492)**

`save_formset` 方法接收 `HttpRequest`、父 `ModelForm` 实例，以及一个表示是添加还是修改父对象的布尔值。

例如，要把 `request.user` 附加到每个被修改的表单集模型实例上：

```python
class ArticleAdmin(admin.ModelAdmin):
    def save_formset(self, request, form, formset, change):
        instances = formset.save(commit=False)
        for obj in formset.deleted_objects:
            obj.delete()
        for instance in instances:
            instance.user = request.user
            instance.save()
        formset.save_m2m()
```

另请参阅[在表单集中保存对象](../../../topics/forms/modelforms/index.md#saving-objects-in-the-formset)。

> **警告**
>
> 所有返回 `ModelAdmin` 属性的钩子返回的都是该属性本身，而不是其值的副本。动态修改该值可能导致令人意外的结果。
>
> 我们以 [`ModelAdmin.get_readonly_fields()`](#django.contrib.admin.ModelAdmin.get_readonly_fields) 为例：
>
> ```python
> class PersonAdmin(admin.ModelAdmin):
>     readonly_fields = ["name"]
>
>     def get_readonly_fields(self, request, obj=None):
>         readonly = super().get_readonly_fields(request, obj)
>         if not request.user.is_superuser:
>             readonly.append("age")  # Edits the class attribute.
>         return readonly
> ```
>
> 这会导致 `readonly_fields` 变成 `["name", "age", "age", ...]`，即使对超级用户也是如此，因为每次非超级用户访问该页面时都会添加 `"age"`。

**ModelAdmin.get_ordering(*request*)**

`get_ordering` 方法接收 `request` 作为参数，应返回一个用于排序的 `list` 或 `tuple`，类似于 [`ordering`](#django.contrib.admin.ModelAdmin.ordering) 属性。例如：

```python
class PersonAdmin(admin.ModelAdmin):
    def get_ordering(self, request):
        if request.user.is_superuser:
            return ["name", "rank"]
        else:
            return ["name"]
```

**ModelAdmin.get_search_results(*request*, *queryset*, *search_term*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/options.py#L1309)**

`get_search_results` 方法把显示的对象列表修改为与所提供搜索词匹配的对象。它接收请求、应用了当前过滤器的查询集，以及用户提供的搜索词。它返回一个元组，包含实现了搜索的修改后查询集，以及一个表示结果是否可能包含重复项的布尔值。

默认实现搜索 [`ModelAdmin.search_fields`](#django.contrib.admin.ModelAdmin.search_fields) 中指定的字段。

该方法可以用你自己的自定义搜索方法重写。例如，你可能希望按整数字段搜索，或者使用 [Solr](https://solr.apache.org) 或 [Haystack](https://haystacksearch.org) 之类的外部工具。你必须确定你的搜索方法对查询集所做的修改是否可能给结果引入重复项，并在返回值的第二个元素中返回 `True`。

例如，要按 `name` 和 `age` 搜索，你可以使用：

```python
class PersonAdmin(admin.ModelAdmin):
    list_display = ["name", "age"]
    search_fields = ["name"]

    def get_search_results(self, request, queryset, search_term):
        queryset, may_have_duplicates = super().get_search_results(
            request,
            queryset,
            search_term,
        )
        try:
            search_term_as_int = int(search_term)
        except ValueError:
            pass
        else:
            queryset |= self.model.objects.filter(age=search_term_as_int)
        return queryset, may_have_duplicates
```

这个实现比 `search_fields = ('name', '=age')` 更高效，后者会导致对数字字段进行字符串比较，例如在 PostgreSQL 上会产生 `... OR UPPER("polls_choice"."votes"::text) = UPPER('4')`。

**ModelAdmin.save_related(*request*, *form*, *formsets*, *change*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/options.py#L1498)**

`save_related` 方法接收 `HttpRequest`、父 `ModelForm` 实例、内联表单集列表，以及一个表示父对象是添加还是修改的布尔值。在这里你可以对与父对象关联的对象执行任何保存前或保存后的操作。注意此时父对象及其表单已经保存。

**ModelAdmin.get_autocomplete_fields(*request*)**

`get_autocomplete_fields()` 方法接收 `HttpRequest`，应返回一个字段名 `list` 或 `tuple`，这些字段将按上文 [`ModelAdmin.autocomplete_fields`](#django.contrib.admin.ModelAdmin.autocomplete_fields) 一节所述使用自动补全控件显示。

**ModelAdmin.get_readonly_fields(*request*, *obj=None*)**

`get_readonly_fields` 方法接收 `HttpRequest` 和正在编辑的 `obj`（添加表单上为 `None`），应返回一个字段名 `list` 或 `tuple`，这些字段将按上文 [`ModelAdmin.readonly_fields`](#django.contrib.admin.ModelAdmin.readonly_fields) 一节所述以只读方式显示。

**ModelAdmin.get_prepopulated_fields(*request*, *obj=None*)**

`get_prepopulated_fields` 方法接收 `HttpRequest` 和正在编辑的 `obj`（添加表单上为 `None`），应返回一个 `dictionary`，如上文 [`ModelAdmin.prepopulated_fields`](#django.contrib.admin.ModelAdmin.prepopulated_fields) 一节所述。

**ModelAdmin.get_list_display(*request*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/options.py#L1265)**

`get_list_display` 方法接收 `HttpRequest`，应返回一个字段名 `list` 或 `tuple`，这些字段将按上文 [`ModelAdmin.list_display`](#django.contrib.admin.ModelAdmin.list_display) 一节所述在修改列表视图上显示。

**ModelAdmin.get_list_display_links(*request*, *list_display*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/options.py#L1272)**

`get_list_display_links` 方法接收 `HttpRequest` 和 [`ModelAdmin.get_list_display()`](#django.contrib.admin.ModelAdmin.get_list_display) 返回的 `list` 或 `tuple`。它应返回 `None`，或返回修改列表中将被链接到修改视图的字段名 `list` 或 `tuple`，如 [`ModelAdmin.list_display_links`](#django.contrib.admin.ModelAdmin.list_display_links) 一节所述。

**ModelAdmin.get_exclude(*request*, *obj=None*)**

`get_exclude` 方法接收 `HttpRequest` 和正在编辑的 `obj`（添加表单上为 `None`），应返回一个字段列表，如 [`ModelAdmin.exclude`](#django.contrib.admin.ModelAdmin.exclude) 所述。

**ModelAdmin.get_fields(*request*, *obj=None*)**

`get_fields` 方法接收 `HttpRequest` 和正在编辑的 `obj`（添加表单上为 `None`），应返回一个字段列表，如上文 [`ModelAdmin.fields`](#django.contrib.admin.ModelAdmin.fields) 一节所述。

**ModelAdmin.get_fieldsets(*request*, *obj=None*)**

`get_fieldsets` 方法接收 `HttpRequest` 和正在编辑的 `obj`（添加表单上为 `None`），应返回一个 2 元组列表，其中每个 2 元组表示管理表单页面上的一个 `<fieldset>`，如上文 [`ModelAdmin.fieldsets`](#django.contrib.admin.ModelAdmin.fieldsets) 一节所述。

**ModelAdmin.get_list_filter(*request*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/options.py#L1288)**

`get_list_filter` 方法接收 `HttpRequest`，应返回与 [`list_filter`](#django.contrib.admin.ModelAdmin.list_filter) 属性相同类型的序列。

**ModelAdmin.get_list_select_related(*request*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/options.py#L1295)**

`get_list_select_related` 方法接收 `HttpRequest`，应像 [`ModelAdmin.list_select_related`](#django.contrib.admin.ModelAdmin.list_select_related) 那样返回一个布尔值或列表。

自 6.1 版起弃用：返回 `True` 已弃用。请改为返回字段名列表或元组。

**ModelAdmin.get_search_fields(*request*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/options.py#L1302)**

`get_search_fields` 方法接收 `HttpRequest`，应返回与 [`search_fields`](#django.contrib.admin.ModelAdmin.search_fields) 属性相同类型的序列。

**ModelAdmin.get_sortable_by(*request*)**

`get_sortable_by()` 方法接收 `HttpRequest`，应返回一个字段名集合（例如 `list`、`tuple` 或 `set`），这些字段在修改列表页面中将可排序。

它的默认实现会在设置了 [`sortable_by`](#django.contrib.admin.ModelAdmin.sortable_by) 时返回它，否则退回到 [`get_list_display()`](#django.contrib.admin.ModelAdmin.get_list_display)。

例如，要阻止一列或多列被排序：

```python
class PersonAdmin(admin.ModelAdmin):
    def get_sortable_by(self, request):
        return {*self.get_list_display(request)} - {"rank"}
```

**ModelAdmin.get_inline_instances(*request*, *obj=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/options.py#L759)**

`get_inline_instances` 方法接收 `HttpRequest` 和正在编辑的 `obj`（添加表单上为 `None`），应返回一个 [`InlineModelAdmin`](#django.contrib.admin.InlineModelAdmin) 对象的 `list` 或 `tuple`，如下文 [`InlineModelAdmin`](#django.contrib.admin.InlineModelAdmin) 一节所述。例如，下面的写法会返回不基于添加、修改、删除和查看权限进行默认过滤的内联：

```python
class MyModelAdmin(admin.ModelAdmin):
    inlines = [MyInline]

    def get_inline_instances(self, request, obj=None):
        return [inline(self.model, self.admin_site) for inline in self.inlines]
```

如果你重写该方法，请确保返回的内联是 [`inlines`](#django.contrib.admin.ModelAdmin.inlines) 中定义的类的实例，否则在添加关联对象时可能遇到“Bad Request”错误。

**ModelAdmin.get_inlines(*request*, *obj*)**

`get_inlines` 方法接收 `HttpRequest` 和正在编辑的 `obj`（添加表单上为 `None`），应返回一个内联的可迭代对象。你可以重写该方法，根据请求或模型实例动态添加内联，而不是在 [`ModelAdmin.inlines`](#django.contrib.admin.ModelAdmin.inlines) 中指定它们。

**ModelAdmin.get_urls()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/options.py#L776)**

`ModelAdmin` 上的 `get_urls` 方法以与 URLconf 相同的方式返回该 ModelAdmin 要使用的 URL。因此你可以按 [URL 分发器](../../../topics/http/urls/index.md)中的文档扩展它们，在视图上使用 `AdminSite.admin_view()` 包装器：

```python
from django.contrib import admin
from django.template.response import TemplateResponse
from django.urls import path

class MyModelAdmin(admin.ModelAdmin):
    def get_urls(self):
        urls = super().get_urls()
        my_urls = [path("my_view/", self.admin_site.admin_view(self.my_view))]
        return my_urls + urls

    def my_view(self, request):
        # ...
        context = dict(
            # Include common variables for rendering the admin template.
            self.admin_site.each_context(request),
            # Anything else you want in the context...
            key=value,
        )
        return TemplateResponse(request, "sometemplate.html", context)
```

如果你想使用管理后台布局，请从 `admin/base_site.html` 扩展：

```html+django
{% extends "admin/base_site.html" %}
{% block content %}
...
{% endblock %}
```

> **注意**
>
> 注意 `self.my_view` 函数是如何被包装在 `self.admin_site.admin_view` 中的。这很重要，因为它确保了两件事：
>
> 1. 执行权限检查，确保只有活动的工作人员用户可以访问该视图。
> 2. 应用 [`django.views.decorators.cache.never_cache()`](../../../topics/http/decorators/index.md#django.views.decorators.cache.never_cache) 装饰器以防止缓存，确保返回的信息是最新的。

> **注意**
>
> 注意自定义模式被包含在常规管理 URL *之前*：管理 URL 模式非常宽松，几乎能匹配任何内容，所以通常你会希望把自定义 URL 前置到内置 URL 之前。
>
> 在这个示例中，`my_view` 将在 `/admin/myapp/mymodel/my_view/` 访问（假设管理 URL 包含在 `/admin/` 下）。

如果页面可缓存，但你仍希望执行权限检查，可以给 `AdminSite.admin_view()` 传 `cacheable=True` 参数：

```python
path("my_view/", self.admin_site.admin_view(self.my_view, cacheable=True))
```

`ModelAdmin` 视图具有 `model_admin` 属性。其他 `AdminSite` 视图具有 `admin_site` 属性。

**ModelAdmin.get_form(*request*, *obj=None*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/options.py#L852)**

返回一个供管理后台添加和修改视图使用的 [`ModelForm`](../../../topics/forms/modelforms/index.md#django.forms.ModelForm) 类，参见 [`add_view()`](#django.contrib.admin.ModelAdmin.add_view) 和 [`change_view()`](#django.contrib.admin.ModelAdmin.change_view)。

基础实现使用 [`modelform_factory()`](../../forms/models/index.md#django.forms.models.modelform_factory) 来子类化 [`form`](#django.contrib.admin.ModelAdmin.form)，并由 [`fields`](#django.contrib.admin.ModelAdmin.fields) 和 [`exclude`](#django.contrib.admin.ModelAdmin.exclude) 等属性进行修改。因此，例如，如果你想为超级用户提供额外字段，可以像这样换用不同的基础表单：

```python
class MyModelAdmin(admin.ModelAdmin):
    def get_form(self, request, obj=None, **kwargs):
        if request.user.is_superuser:
            kwargs["form"] = MySuperuserForm
        return super().get_form(request, obj, **kwargs)
```

你也可以直接返回自定义的 [`ModelForm`](../../../topics/forms/modelforms/index.md#django.forms.ModelForm) 类。

**ModelAdmin.get_formsets_with_inlines(*request*, *obj=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/options.py#L1012)**

为管理后台的添加和修改视图生成 (`FormSet`, [`InlineModelAdmin`](#django.contrib.admin.InlineModelAdmin)) 对。

例如，如果你希望只在修改视图中显示某个特定内联，可以像下面这样重写 `get_formsets_with_inlines`：

```python
class MyModelAdmin(admin.ModelAdmin):
    inlines = [MyInline, SomeOtherInline]

    def get_formsets_with_inlines(self, request, obj=None):
        for inline in self.get_inline_instances(request, obj):
            # hide MyInline in the add view
            if not isinstance(inline, MyInline) or obj is not None:
                yield inline.get_formset(request, obj), inline
```

**ModelAdmin.formfield_for_foreignkey(*db_field*, *request*, ***kwargs*)**

`ModelAdmin` 上的 `formfield_for_foreignkey` 方法允许你覆盖外键字段的默认表单字段。例如，要基于用户为该外键字段返回对象子集：

```python
class MyModelAdmin(admin.ModelAdmin):
    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == "car":
            kwargs["queryset"] = Car.objects.filter(owner=request.user)
        return super().formfield_for_foreignkey(db_field, request, **kwargs)
```

这使用 `HttpRequest` 实例来过滤 `Car` 外键字段，只显示 `User` 实例拥有的车。

对于更复杂的过滤，你可以使用 `ModelForm.__init__()` 方法基于模型的 `instance` 进行过滤（参见[处理关系的字段](../../forms/fields/index.md#fields-which-handle-relationships)）。例如：

```python
class CountryAdminForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["capital"].queryset = self.instance.cities.all()

class CountryAdmin(admin.ModelAdmin):
    form = CountryAdminForm
```

**ModelAdmin.formfield_for_manytomany(*db_field*, *request*, ***kwargs*)**

与 `formfield_for_foreignkey` 方法类似，`formfield_for_manytomany` 方法可以被重写以更改多对多字段的默认表单字段。例如，如果一个车主可以拥有多辆车，而一辆车可以属于多个车主——多对多关系——你可以过滤 `Car` 外键字段，只显示 `User` 拥有的车：

```python
class MyModelAdmin(admin.ModelAdmin):
    def formfield_for_manytomany(self, db_field, request, **kwargs):
        if db_field.name == "cars":
            kwargs["queryset"] = Car.objects.filter(owner=request.user)
        return super().formfield_for_manytomany(db_field, request, **kwargs)
```

**ModelAdmin.formfield_for_choice_field(*db_field*, *request*, ***kwargs*)**

与 `formfield_for_foreignkey` 和 `formfield_for_manytomany` 方法类似，`formfield_for_choice_field` 方法可以被重写以更改已声明选项的字段的默认表单字段。例如，如果超级用户可用的选项应不同于普通工作人员可用的选项，你可以这样做：

```python
class MyModelAdmin(admin.ModelAdmin):
    def formfield_for_choice_field(self, db_field, request, **kwargs):
        if db_field.name == "status":
            kwargs["choices"] = [
                ("accepted", "Accepted"),
                ("denied", "Denied"),
            ]
            if request.user.is_superuser:
                kwargs["choices"].append(("ready", "Ready for deployment"))
        return super().formfield_for_choice_field(db_field, request, **kwargs)
```

> **`choices` 的限制**
>
> 在表单字段上设置的任何 `choices` 属性将仅限于该表单字段。如果模型上对应的字段设置了 choices，那么提供给表单的 choices 必须是那些 choices 的有效子集，否则当模型在保存前进行校验时，表单提交会因 [`ValidationError`](../../exceptions/index.md#django.core.exceptions.ValidationError) 而失败。

**ModelAdmin.get_changelist(*request*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/options.py#L908)**

返回用于列表显示的 `Changelist` 类。默认使用 `django.contrib.admin.views.main.ChangeList`。通过继承这个类，你可以改变列表显示的行为。

**ModelAdmin.get_changelist_form(*request*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/options.py#L980)**

返回一个 [`ModelForm`](../../../topics/forms/modelforms/index.md#django.forms.ModelForm) 类，用于修改列表页面上的 `Formset`。要使用自定义表单，例如：

```python
from django import forms

class MyForm(forms.ModelForm):
    pass

class MyModelAdmin(admin.ModelAdmin):
    def get_changelist_form(self, request, **kwargs):
        return MyForm
```

> **省略 `Meta.model` 属性**
>
> 如果你在 [`ModelForm`](../../../topics/forms/modelforms/index.md#django.forms.ModelForm) 上定义了 `Meta.model` 属性，就必须同时定义 `Meta.fields` 属性（或 `Meta.exclude` 属性）。然而，`ModelAdmin` 会忽略该值，并用 [`ModelAdmin.list_editable`](#django.contrib.admin.ModelAdmin.list_editable) 属性覆盖它。最简单的解决办法是省略 `Meta.model` 属性，因为 `ModelAdmin` 会提供要使用的正确模型。

**ModelAdmin.get_changelist_formset(*request*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/options.py#L995)**

如果使用了 [`list_editable`](#django.contrib.admin.ModelAdmin.list_editable)，则返回一个供修改列表页面使用的 [ModelFormSet](../../../topics/forms/modelforms/index.md#model-formsets) 类。要使用自定义表单集，例如：

```python
from django.forms import BaseModelFormSet

class MyAdminFormSet(BaseModelFormSet):
    pass

class MyModelAdmin(admin.ModelAdmin):
    def get_changelist_formset(self, request, **kwargs):
        kwargs["formset"] = MyAdminFormSet
        return super().get_changelist_formset(request, **kwargs)
```

**ModelAdmin.lookup_allowed(*lookup*, *value*, *request*)**

修改列表页面中的对象可以用 URL 查询字符串中的查找来过滤。例如，[`list_filter`](#django.contrib.admin.ModelAdmin.list_filter) 就是这样工作的。这些查找类似于 [`QuerySet.filter()`](../../models/querysets/index.md#django.db.models.query.QuerySet.filter) 中使用的查找（例如 `user__email=user@example.com`）。由于查询字符串中的查找可以被用户操纵，它们必须经过净化以防止未经授权的数据泄露。

`lookup_allowed()` 方法接收来自查询字符串的查找路径（例如 `'user__email'`）、对应的值（例如 `'user@example.com'`）以及请求，并返回一个布尔值，表示是否允许使用这些参数过滤修改列表的 `QuerySet`。如果 `lookup_allowed()` 返回 `False`，则抛出 `DisallowedModelAdminLookup`（[`SuspiciousOperation`](../../exceptions/index.md#django.core.exceptions.SuspiciousOperation) 的子类）。

默认情况下，`lookup_allowed()` 允许访问模型的本地字段、[`list_filter`](#django.contrib.admin.ModelAdmin.list_filter) 中使用的字段路径（但不包括 [`get_list_filter()`](#django.contrib.admin.ModelAdmin.get_list_filter) 返回的路径），以及为了让 [`limit_choices_to`](../../models/fields/index.md#django.db.models.ForeignKey.limit_choices_to) 在 [`raw_id_fields`](#django.contrib.admin.ModelAdmin.raw_id_fields) 中正常工作所需的查找。

重写该方法以自定义你的 [`ModelAdmin`](#django.contrib.admin.ModelAdmin) 子类允许的查找。

**ModelAdmin.has_view_permission(*request*, *obj=None*)**

如果允许用户访问 `obj` 的修改视图或历史视图，应返回 `True`，否则返回 `False`。如果 obj 为 `None`，应返回 `True` 或 `False` 以表示是否普遍允许查看此类型的对象（例如，`False` 将被解释为当前用户不被允许查看此类型的任何对象）。

如果用户拥有“change”或“view”权限，默认实现返回 `True`。

> **对象级查看权限不是可见性过滤器**
>
> 对象级查看权限并不能阻止对象的信息出现在管理后台的其他地方，包括管理后台修改列表、关联字段选项、自动补全结果和最近动作中。要限制这些信息，请自定义相关视图和表单字段所使用的查询集。

**ModelAdmin.has_add_permission(*request*)**

如果允许添加对象，应返回 `True`，否则返回 `False`。

**ModelAdmin.has_change_permission(*request*, *obj=None*)**

如果允许编辑 `obj`，应返回 `True`，否则返回 `False`。如果 `obj` 为 `None`，应返回 `True` 或 `False` 以表示是否普遍允许编辑此类型的对象（例如，`False` 将被解释为当前用户不被允许编辑此类型的任何对象）。

**ModelAdmin.has_delete_permission(*request*, *obj=None*)**

如果允许删除 `obj`，应返回 `True`，否则返回 `False`。如果 `obj` 为 `None`，应返回 `True` 或 `False` 以表示是否普遍允许删除此类型的对象（例如，`False` 将被解释为当前用户不被允许删除此类型的任何对象）。

**ModelAdmin.has_module_permission(*request*)**

如果允许在管理后台首页显示该模块并访问该模块的首页，应返回 `True`，否则返回 `False`。默认使用 [`User.has_module_perms()`](../auth/index.md#django.contrib.auth.models.User.has_module_perms)。重写它并不会限制对查看、添加、修改或删除视图的访问，若要限制这些访问，应使用 [`has_view_permission()`](#django.contrib.admin.ModelAdmin.has_view_permission)、[`has_add_permission()`](#django.contrib.admin.ModelAdmin.has_add_permission)、[`has_change_permission()`](#django.contrib.admin.ModelAdmin.has_change_permission) 和 [`has_delete_permission()`](#django.contrib.admin.ModelAdmin.has_delete_permission)。

**ModelAdmin.get_queryset(*request*)**

`ModelAdmin` 上的 `get_queryset` 方法返回管理站点可以编辑的所有模型实例的 [`QuerySet`](../../models/querysets/index.md#django.db.models.query.QuerySet)。重写该方法的一个用例是只显示已登录用户拥有的对象：

```python
class MyModelAdmin(admin.ModelAdmin):
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            return qs
        return qs.filter(author=request.user)
```

**ModelAdmin.message_user(*request*, *message*, *level=messages.INFO*, *extra_tags=''*, *fail_silently=False*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/options.py#L1441)**

使用 [`django.contrib.messages`](../messages/index.md#module-django.contrib.messages) 后端向用户发送一条消息。参见[自定义 ModelAdmin 示例](actions/index.md#custom-admin-action)。

关键字参数让你可以更改消息级别、添加额外的 CSS 标签，或者在未安装 `contrib.messages` 框架时静默失败。这些关键字参数与 [`django.contrib.messages.add_message()`](../messages/index.md#django.contrib.messages.add_message) 的参数相同，更多细节请参阅该函数的文档。一个区别是级别除了整数/常量外，还可以作为字符串标签传入。

**ModelAdmin.get_paginator(*request*, *queryset*, *per_page*, *orphans=0*, *allow_empty_first_page=True*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/options.py#L1019)**

返回供该视图使用的分页器实例。默认实例化一个 [`paginator`](#django.contrib.admin.ModelAdmin.paginator) 实例。

**ModelAdmin.response_add(*request*, *obj*, *post_url_continue=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/options.py#L1579)**

为 [`add_view()`](#django.contrib.admin.ModelAdmin.add_view) 阶段确定 [`HttpResponse`](../../request-response/index.md#django.http.HttpResponse)。

`response_add` 在管理表单提交之后、对象及所有关联实例被创建并保存之后立即调用。你可以重写它以更改对象创建后的默认行为。

**ModelAdmin.response_change(*request*, *obj*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/options.py#L1711)**

为 [`change_view()`](#django.contrib.admin.ModelAdmin.change_view) 阶段确定 [`HttpResponse`](../../request-response/index.md#django.http.HttpResponse)。

`response_change` 在管理表单提交之后、对象及所有关联实例被保存之后立即调用。你可以重写它以更改对象修改后的默认行为。

**ModelAdmin.response_delete(*request*, *obj_display*, *obj_id*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/options.py#L1928)**

为 [`delete_view()`](#django.contrib.admin.ModelAdmin.delete_view) 阶段确定 [`HttpResponse`](../../request-response/index.md#django.http.HttpResponse)。

`response_delete` 在对象被删除之后调用。你可以重写它以更改对象删除后的默认行为。

`obj_display` 是一个字符串，包含被删除对象的名称。

`obj_id` 是用于检索待删除对象的序列化标识符。

**ModelAdmin.get_formset_kwargs(*request*, *obj*, *inline*, *prefix*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/options.py#L2644)**

一个用于自定义传给表单集构造函数的关键字参数的钩子。例如，要把 `request` 传给表单集的表单：

```python
class MyModelAdmin(admin.ModelAdmin):
    def get_formset_kwargs(self, request, obj, inline, prefix):
        return {
            **super().get_formset_kwargs(request, obj, inline, prefix),
            "form_kwargs": {"request": request},
        }
```

你也可以用它为表单集的表单设置 `initial`。

**ModelAdmin.get_changeform_initial_data(*request*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/options.py#L2037)**

一个用于管理修改表单初始数据的钩子。默认情况下，字段的初始值来自 `GET` 参数。例如，`?name=initial_value` 会把 `name` 字段的初始值设为 `initial_value`。

该方法应返回一个 `{'fieldname': 'fieldval'}` 形式的字典：

```python
def get_changeform_initial_data(self, request):
    return {"name": "custom_initial_value"}
```

**ModelAdmin.get_deleted_objects(*objs*, *request*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/options.py#L2501)**

一个用于自定义 [`delete_view()`](#django.contrib.admin.ModelAdmin.delete_view) 和“删除所选”[动作](actions/index.md)删除过程的钩子。

`objs` 参数是一个同质的待删除对象可迭代对象（一个 `QuerySet` 或模型实例列表），`request` 是 [`HttpRequest`](../../request-response/index.md#django.http.HttpRequest)。

该方法必须返回一个 4 元组 `(deleted_objects, model_count, perms_needed, protected)`。

`deleted_objects` 是一个字符串列表，表示所有将被删除的对象。如果有任何关联对象要被删除，该列表会嵌套并包含这些关联对象。该列表在模板中使用 [`unordered_list`](../../templates/builtins/index.md#std-templatefilter-unordered_list) 过滤器进行格式化。

`model_count` 是一个字典，把每个模型的 [`verbose_name_plural`](../../models/options/index.md#django.db.models.Options.verbose_name_plural) 映射到将被删除的对象数量。

`perms_needed` 是一组模型的 [`verbose_name`](../../models/options/index.md#django.db.models.Options.verbose_name)，用户没有删除这些模型的权限。

`protected` 是一个字符串列表，表示所有不能删除的受保护关联对象。该列表会显示在模板中。

#### 其他方法

**ModelAdmin.add_view(*request*, *form_url=''*, *extra_context=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/options.py#L2253)**

模型实例添加页面的 Django 视图。参见下面的说明。

**ModelAdmin.change_view(*request*, *object_id*, *form_url=''*, *extra_context=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/options.py#L2256)**

模型实例编辑页面的 Django 视图。参见下面的说明。

**ModelAdmin.changelist_view(*request*, *extra_context=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/options.py#L2327)**

模型实例修改列表/动作页面的 Django 视图。参见下面的说明。

**ModelAdmin.delete_view(*request*, *object_id*, *extra_context=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/options.py#L2509)**

模型实例删除确认页面的 Django 视图。参见下面的说明。

**ModelAdmin.history_view(*request*, *object_id*, *extra_context=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/options.py#L2583)**

显示给定模型实例修改历史的页面的 Django 视图。

与上一节详述的钩子型 `ModelAdmin` 方法不同，这五个方法实际上是设计为由管理后台应用的 URL 分发处理器作为 Django 视图调用来渲染处理模型实例 CRUD 操作的页面。因此，完全重写这些方法将显著改变管理后台应用的行为。

重写这些方法的一个常见原因是扩充提供给渲染该视图的模板的上下文数据。在下面的示例中，修改视图被重写，以便向渲染的模板提供一些原本不可用的额外映射数据：

```python
class MyModelAdmin(admin.ModelAdmin):
    # A template for a very customized change view:
    change_form_template = "admin/myapp/extras/openstreetmap_change_form.html"

    def get_osm_info(self):
        # ...
        pass

    def change_view(self, request, object_id, form_url="", extra_context=None):
        extra_context = extra_context or {}
        extra_context["osm_data"] = self.get_osm_info()
        return super().change_view(
            request,
            object_id,
            form_url,
            extra_context=extra_context,
        )
```

这些视图返回 [`TemplateResponse`](../../template-response/index.md#django.template.response.TemplateResponse) 实例，让你可以轻松在渲染前自定义响应数据。更多细节请参阅 [TemplateResponse 文档](../../template-response/index.md)。

### `ModelAdmin` 静态资源定义

有时你希望给添加/修改视图添加一点 CSS 和/或 JavaScript。这可以通过在 `ModelAdmin` 上使用 `Media` 内部类来完成：

```python
class ArticleAdmin(admin.ModelAdmin):
    class Media:
        css = {
            "all": ["my_styles.css"],
        }
        js = ["my_code.js"]
```

[staticfiles 应用](../staticfiles/index.md)会在任何资源路径前加上 [`STATIC_URL`](../../settings/index.md#std-setting-STATIC_URL)（如果 [`STATIC_URL`](../../settings/index.md#std-setting-STATIC_URL) 为 `None`，则为 [`MEDIA_URL`](../../settings/index.md#std-setting-MEDIA_URL)）。适用与[表单上的常规资源定义](../../../topics/forms/media/index.md#form-asset-paths)相同的规则。

#### jQuery

Django 管理后台的 JavaScript 使用了 [jQuery](https://jquery.com) 库。

为避免与用户提供的脚本或库冲突，Django 的 jQuery（3.7.1 版）被命名空间化为 `django.jQuery`。如果你想在自己的管理后台 JavaScript 中使用 jQuery 而不引入第二份副本，可以在修改列表和添加/编辑视图上使用 `django.jQuery` 对象。另外，你自己依赖 `django.jQuery` 的管理表单或控件必须在[声明表单媒体资源](../../../topics/forms/media/index.md#assets-as-a-static-definition)时指定 `js=['admin/js/jquery.init.js', …]`。

[`ModelAdmin`](#django.contrib.admin.ModelAdmin) 类默认需要 jQuery，所以除非你有特定需求，否则无需把 jQuery 加入 `ModelAdmin` 的媒体资源列表。例如，如果你需要 jQuery 库位于全局命名空间中（例如使用第三方 jQuery 插件时），或者你需要更新版本的 jQuery，就必须包含你自己的副本。

Django 提供了 jQuery 的未压缩版和“压缩”版，分别是 `jquery.js` 和 `jquery.min.js`。

[`ModelAdmin`](#django.contrib.admin.ModelAdmin) 和 [`InlineModelAdmin`](#django.contrib.admin.InlineModelAdmin) 有一个 `media` 属性，返回一个 `Media` 对象列表，其中保存了表单和/或表单集的 JavaScript 文件路径。如果 [`DEBUG`](../../settings/index.md#std-setting-DEBUG) 为 `True`，它会返回各种 JavaScript 文件的未压缩版本，包括 `jquery.js`；否则返回“压缩”版本。

## `InlineModelAdmin` 对象

**class InlineModelAdmin**

**class TabularInline[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/options.py#L2938)**

**class StackedInline[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/options.py#L2934)**

管理后台界面可以在与父模型相同的页面上编辑模型。这称为内联。假设你有下面两个模型：

```python
from django.db import models

class Author(models.Model):
    name = models.CharField(max_length=100)

class Book(models.Model):
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
```

你可以在作者页面上编辑某位作者写的书。要往模型添加内联，请在 `ModelAdmin.inlines` 中指定它们：

```python
from django.contrib import admin
from myapp.models import Author, Book

class BookInline(admin.TabularInline):
    model = Book

class AuthorAdmin(admin.ModelAdmin):
    inlines = [
        BookInline,
    ]

admin.site.register(Author, AuthorAdmin)
```

Django 提供 `InlineModelAdmin` 的两个子类，它们是：

- [`TabularInline`](#django.contrib.admin.TabularInline)
- [`StackedInline`](#django.contrib.admin.StackedInline)

这两者的区别仅在于渲染它们所用的模板。

### `InlineModelAdmin` 选项

`InlineModelAdmin` 与 `ModelAdmin` 共享许多相同的功能，并添加了一些自己的功能（共享的功能实际上定义在 `BaseModelAdmin` 超类中）。共享的功能有：

- [`form`](#django.contrib.admin.InlineModelAdmin.form)
- [`fieldsets`](#django.contrib.admin.ModelAdmin.fieldsets)
- [`fields`](#django.contrib.admin.ModelAdmin.fields)
- [`formfield_overrides`](#django.contrib.admin.ModelAdmin.formfield_overrides)
- [`delete_confirmation_max_display`](#django.contrib.admin.ModelAdmin.delete_confirmation_max_display)
- [`exclude`](#django.contrib.admin.ModelAdmin.exclude)
- [`filter_horizontal`](#django.contrib.admin.ModelAdmin.filter_horizontal)
- [`filter_vertical`](#django.contrib.admin.ModelAdmin.filter_vertical)
- [`ordering`](#django.contrib.admin.ModelAdmin.ordering)
- [`prepopulated_fields`](#django.contrib.admin.ModelAdmin.prepopulated_fields)
- [`get_exclude()`](#django.contrib.admin.ModelAdmin.get_exclude)
- [`get_fieldsets()`](#django.contrib.admin.ModelAdmin.get_fieldsets)
- [`get_queryset()`](#django.contrib.admin.ModelAdmin.get_queryset)
- [`radio_fields`](#django.contrib.admin.ModelAdmin.radio_fields)
- [`readonly_fields`](#django.contrib.admin.ModelAdmin.readonly_fields)
- [`view_on_site`](#django.contrib.admin.ModelAdmin.view_on_site)
- [`empty_value_display`](#django.contrib.admin.ModelAdmin.empty_value_display)
- [`autocomplete_fields`](#django.contrib.admin.ModelAdmin.autocomplete_fields)
- [`raw_id_fields`](#django.contrib.admin.InlineModelAdmin.raw_id_fields)
- [`formfield_for_choice_field()`](#django.contrib.admin.ModelAdmin.formfield_for_choice_field)
- [`formfield_for_foreignkey()`](#django.contrib.admin.ModelAdmin.formfield_for_foreignkey)
- [`formfield_for_manytomany()`](#django.contrib.admin.ModelAdmin.formfield_for_manytomany)
- [`has_module_permission()`](#django.contrib.admin.ModelAdmin.has_module_permission)

`InlineModelAdmin` 类添加或自定义的内容有：

**InlineModelAdmin.model**

内联所使用的模型。这是必填项。

**InlineModelAdmin.fk_name**

模型上外键的名称。大多数情况下这会自动处理，但如果指向同一父模型的外键不止一个，就必须显式指定 `fk_name`。

**InlineModelAdmin.formset**

默认是 [`BaseInlineFormSet`](../../../topics/forms/modelforms/index.md#django.forms.models.BaseInlineFormSet)。使用你自己的表单集可以带来许多自定义的可能性。内联是围绕[模型表单集](../../../topics/forms/modelforms/index.md#model-formsets)构建的。

**InlineModelAdmin.form**

`form` 的值默认为 `ModelForm`。在为该内联创建表单集时，它会被传给 [`inlineformset_factory()`](../../forms/models/index.md#django.forms.models.inlineformset_factory)。

示例请参阅[向管理后台添加自定义校验](#admin-custom-validation)一节。

> **警告**
>
> 为 `InlineModelAdmin` 表单编写自定义校验时，要小心编写依赖父模型特性的校验。如果父模型校验失败，它可能处于不一致的状态，如[在 ModelForm 上校验](../../../topics/forms/modelforms/index.md#validation-on-modelform)中的警告所述。

**InlineModelAdmin.classes**

一个列表或元组，包含要应用到为内联渲染的 fieldset 上的额外 CSS 类。默认为 `None`。与 [`fieldsets`](#django.contrib.admin.ModelAdmin.fieldsets) 中配置的类一样，带 `collapse` 类的内联初始会被折叠，使用可展开的控件。

**InlineModelAdmin.extra**

这控制表单集除初始表单之外还会显示多少个额外表单。默认为 3。更多信息请参阅[表单集文档](../../../topics/forms/formsets/index.md)。

对于浏览器启用了 JavaScript 的用户，会提供一个“Add another”链接，以便在 `extra` 参数所产生的结果之外再添加任意数量的内联。

如果当前显示的表单数量超过 `max_num`，或者用户没有启用 JavaScript，则不会显示该动态链接。

[`InlineModelAdmin.get_extra()`](#django.contrib.admin.InlineModelAdmin.get_extra) 也允许你自定义额外表单的数量。

**InlineModelAdmin.max_num**

这控制内联中最多显示多少个表单。它并不直接与对象数量对应，但如果值足够小，是可以对应的。更多信息请参阅[限制可编辑对象的数量](../../../topics/forms/modelforms/index.md#model-formsets-max-num)。

[`InlineModelAdmin.get_max_num()`](#django.contrib.admin.InlineModelAdmin.get_max_num) 也允许你自定义额外表单的最大数量。

**InlineModelAdmin.min_num**

这控制内联中最少显示多少个表单。更多信息请参阅 [`modelformset_factory()`](../../forms/models/index.md#django.forms.models.modelformset_factory)。

[`InlineModelAdmin.get_min_num()`](#django.contrib.admin.InlineModelAdmin.get_min_num) 也允许你自定义显示表单的最小数量。

**InlineModelAdmin.raw_id_fields**

默认情况下，Django 的管理后台对 `ForeignKey` 字段使用下拉框界面（<select>）。有时你不希望承担在下列列表中显示所有关联实例的开销。

`raw_id_fields` 是一个字段列表，你希望把这些 `ForeignKey` 或 `ManyToManyField` 字段改为 `Input` 控件：

```python
class BookInline(admin.TabularInline):
    model = Book
    raw_id_fields = ["pages"]
```

**InlineModelAdmin.template**

用于在页面上渲染该内联的模板。

**InlineModelAdmin.verbose_name**

覆盖模型内部 `Meta` 类中的 [`verbose_name`](../../models/options/index.md#django.db.models.Options.verbose_name)。

**InlineModelAdmin.verbose_name_plural**

覆盖模型内部 `Meta` 类中的 [`verbose_name_plural`](../../models/options/index.md#django.db.models.Options.verbose_name_plural)。如果未提供该项而定义了 [`InlineModelAdmin.verbose_name`](#django.contrib.admin.InlineModelAdmin.verbose_name)，Django 会使用 [`InlineModelAdmin.verbose_name`](#django.contrib.admin.InlineModelAdmin.verbose_name) + `'s'`。

**InlineModelAdmin.can_delete**

指定内联中的对象是否可以在内联中被删除。默认为 `True`。

**InlineModelAdmin.show_change_link**

指定可在管理后台修改的内联对象是否带有指向修改表单的链接。默认为 `False`。

**InlineModelAdmin.get_formset(*request*, *obj=None*, ***kwargs*)**

返回一个 [`BaseInlineFormSet`](../../../topics/forms/modelforms/index.md#django.forms.models.BaseInlineFormSet) 类，供管理后台的添加/修改视图使用。`obj` 是正在编辑的父对象，添加新父对象时为 `None`。参见 [`ModelAdmin.get_formsets_with_inlines`](#django.contrib.admin.ModelAdmin.get_formsets_with_inlines) 的示例。

**InlineModelAdmin.get_extra(*request*, *obj=None*, ***kwargs*)**

返回要使用的额外内联表单数量。默认返回 [`InlineModelAdmin.extra`](#django.contrib.admin.InlineModelAdmin.extra) 属性。

重写该方法可以用程序方式确定额外内联表单的数量。例如，这可以基于模型实例（作为关键字参数 `obj` 传入）：

```python
class BinaryTreeAdmin(admin.TabularInline):
    model = BinaryTree

    def get_extra(self, request, obj=None, **kwargs):
        extra = 2
        if obj:
            return extra - obj.binarytree_set.count()
        return extra
```

**InlineModelAdmin.get_max_num(*request*, *obj=None*, ***kwargs*)**

返回要使用的额外内联表单最大数量。默认返回 [`InlineModelAdmin.max_num`](#django.contrib.admin.InlineModelAdmin.max_num) 属性。

重写该方法可以用程序方式确定内联表单的最大数量。例如，这可以基于模型实例（作为关键字参数 `obj` 传入）：

```python
class BinaryTreeAdmin(admin.TabularInline):
    model = BinaryTree

    def get_max_num(self, request, obj=None, **kwargs):
        max_num = 10
        if obj and obj.parent:
            return max_num - 5
        return max_num
```

**InlineModelAdmin.get_min_num(*request*, *obj=None*, ***kwargs*)**

返回要使用的内联表单最小数量。默认返回 [`InlineModelAdmin.min_num`](#django.contrib.admin.InlineModelAdmin.min_num) 属性。

重写该方法可以用程序方式确定内联表单的最小数量。例如，这可以基于模型实例（作为关键字参数 `obj` 传入）。

**InlineModelAdmin.has_add_permission(*request*, *obj*)**

如果允许添加内联对象，应返回 `True`，否则返回 `False`。`obj` 是正在编辑的父对象，添加新父对象时为 `None`。

**InlineModelAdmin.has_change_permission(*request*, *obj=None*)**

如果允许编辑内联对象，应返回 `True`，否则返回 `False`。`obj` 是正在编辑的父对象。

**InlineModelAdmin.has_delete_permission(*request*, *obj=None*)**

如果允许删除内联对象，应返回 `True`，否则返回 `False`。`obj` 是正在编辑的父对象。

> **注意**
>
> 传给 `InlineModelAdmin` 方法的 `obj` 参数是正在编辑的父对象，添加新父对象时为 `None`。

### 处理对同一父模型有多个外键的模型

有时一个模型可以有不止一个外键指向同一个模型。以下面这个模型为例：

```python
from django.db import models

class Person(models.Model):
    name = models.CharField(max_length=128)

class Friendship(models.Model):
    to_person = models.ForeignKey(
        Person, on_delete=models.CASCADE, related_name="friends"
    )
    from_person = models.ForeignKey(
        Person, on_delete=models.CASCADE, related_name="from_friends"
    )
```

如果你希望在 `Person` 管理后台的添加/修改页面上显示内联，就需要显式定义外键，因为它无法自动判断：

```python
from django.contrib import admin
from myapp.models import Friendship, Person

class FriendshipInline(admin.TabularInline):
    model = Friendship
    fk_name = "to_person"

class PersonAdmin(admin.ModelAdmin):
    inlines = [
        FriendshipInline,
    ]

admin.site.register(Person, PersonAdmin)
```

### 处理多对多模型

默认情况下，多对多关系的管理后台控件会显示在真正包含 [`ManyToManyField`](../../models/fields/index.md#django.db.models.ManyToManyField) 引用的那个模型上。取决于你的 `ModelAdmin` 定义，模型中的每个多对多字段会由一个标准 HTML `<select multiple>`、一个水平或垂直过滤器，或一个 `raw_id_fields` 控件来表示。不过，也可以把这些控件替换为内联。

假设我们有下面这些模型：

```python
from django.db import models

class Person(models.Model):
    name = models.CharField(max_length=128)

class Group(models.Model):
    name = models.CharField(max_length=128)
    members = models.ManyToManyField(Person, related_name="groups")
```

如果你想用内联来显示多对多关系，可以为该关系定义一个 `InlineModelAdmin` 对象：

```python
from django.contrib import admin
from myapp.models import Group

class MembershipInline(admin.TabularInline):
    model = Group.members.through

class GroupAdmin(admin.ModelAdmin):
    inlines = [
        MembershipInline,
    ]
    exclude = ["members"]

admin.site.register(Group, GroupAdmin)
```

这个示例中有两个值得注意的特性。

首先——`MembershipInline` 类引用了 `Group.members.through`。`through` 属性是对管理该多对多关系的模型的引用。当你定义多对多字段时，Django 会自动创建这个模型。

其次，`GroupAdmin` 必须手动排除 `members` 字段。Django 会在定义该关系的模型（本例中是 `Group`）上为多对多字段显示一个管理后台控件。如果你想用内联模型来表示这个多对多关系，就必须告诉 Django 的管理后台*不要*显示这个控件——否则你的管理页面上会有两个用于管理该关系的控件。

注意，使用这种技巧时不会触发 [`m2m_changed`](../../signals/index.md#django.db.models.signals.m2m_changed) 信号。这是因为对管理后台来说，`through` 只是一个带两个外键字段的模型，而不是多对多关系。

在其他所有方面，`InlineModelAdmin` 与任何其他内联完全相同。你可以使用任何常规的 `ModelAdmin` 属性来自定义其外观。

### 处理多对多中间模型

当你用 [`ManyToManyField`](../../models/fields/index.md#django.db.models.ManyToManyField) 的 `through` 参数指定一个中间模型时，管理后台默认不会显示控件。这是因为该中间模型的每个实例所需的信息都超过单个控件所能显示的内容，而且多个控件所需的布局会因中间模型而异。

不过，我们仍然希望能在内联中编辑这些信息。幸运的是，我们可以用内联管理模型来做到这一点。假设我们有下面这些模型：

```python
from django.db import models

class Person(models.Model):
    name = models.CharField(max_length=128)

class Group(models.Model):
    name = models.CharField(max_length=128)
    members = models.ManyToManyField(Person, through="Membership")

class Membership(models.Model):
    person = models.ForeignKey(Person, on_delete=models.CASCADE)
    group = models.ForeignKey(Group, on_delete=models.CASCADE)
    date_joined = models.DateField()
    invite_reason = models.CharField(max_length=64)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["person", "group"], name="unique_person_group"
            )
        ]
```

在管理后台中显示这个中间模型的第一步，是为 `Membership` 模型定义一个内联类：

```python
class MembershipInline(admin.TabularInline):
    model = Membership
    extra = 1
```

这个示例为 `Membership` 模型使用了默认的 `InlineModelAdmin` 值，并把额外添加表单限制为一个。这可以用 `InlineModelAdmin` 类可用的任何选项来自定义。

现在为 `Person` 和 `Group` 模型创建管理视图：

```python
class PersonAdmin(admin.ModelAdmin):
    inlines = [MembershipInline]

class GroupAdmin(admin.ModelAdmin):
    inlines = [MembershipInline]
```

最后，把 `Person` 和 `Group` 模型注册到管理站点：

```python
admin.site.register(Person, PersonAdmin)
admin.site.register(Group, GroupAdmin)
```

现在你的管理站点已设置好，可以从 `Person` 或 `Group` 详情页面内联编辑 `Membership` 对象了。

### 把通用关系用作内联

内联可以与通用关联的对象一起使用。假设你有下面这些模型：

```python
from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.contenttypes.models import ContentType
from django.db import models

class Image(models.Model):
    image = models.ImageField(upload_to="images")
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.PositiveIntegerField()
    content_object = GenericForeignKey("content_type", "object_id")

class Product(models.Model):
    name = models.CharField(max_length=100)
```

如果你希望允许在 `Product` 的添加/修改视图上编辑和创建 `Image` 实例，可以使用 [`admin`](../contenttypes/index.md#module-django.contrib.contenttypes.admin) 提供的 [`GenericTabularInline`](../contenttypes/index.md#django.contrib.contenttypes.admin.GenericTabularInline) 或 [`GenericStackedInline`](../contenttypes/index.md#django.contrib.contenttypes.admin.GenericStackedInline)（两者都是 [`GenericInlineModelAdmin`](../contenttypes/index.md#django.contrib.contenttypes.admin.GenericInlineModelAdmin) 的子类）。它们分别为表示内联对象的表单实现表格和堆叠的视觉布局，就像它们非通用版本对应物一样。它们的行为与任何其他内联完全一样。在这个示例应用的 `admin.py` 中：

```python
from django.contrib import admin
from django.contrib.contenttypes.admin import GenericTabularInline

from myapp.models import Image, Product

class ImageInline(GenericTabularInline):
    model = Image

class ProductAdmin(admin.ModelAdmin):
    inlines = [
        ImageInline,
    ]

admin.site.register(Product, ProductAdmin)
```

更具体的信息请参阅 [contenttypes 文档](../contenttypes/index.md)。

## 向管理后台添加自定义校验

管理后台使用 [`ModelForm`](../../../topics/forms/modelforms/index.md#django.forms.ModelForm)。要添加自定义校验，请提供你自己的 `ModelForm`：

```python
class ArticleForm(forms.ModelForm):
    def clean_name(self):
        # do something that validates your data
        return self.cleaned_data["name"]
```

然后配置 [`ModelAdmin`](#django.contrib.admin.ModelAdmin) 使用该表单：

```python
class ArticleAdmin(admin.ModelAdmin):
    form = ArticleForm
```

或者配置 [`InlineModelAdmin`](#django.contrib.admin.InlineModelAdmin) 使用该表单：

```python
class ArticleInline(admin.TabularInline):
    model = Article
    form = ArticleForm
```

使用 `ModelForm` 很重要；否则可能出问题。更多信息请参阅[表单](../../forms/index.md)文档中关于[自定义校验](../../forms/validation/index.md)的部分，更具体地说，是[模型表单校验注意事项](../../../topics/forms/modelforms/index.md#overriding-modelform-clean-method)。

## 覆盖管理后台模板

你可以覆盖 admin 模块用来生成管理站点各个页面的许多模板。你甚至可以为特定应用或特定模型覆盖其中的一些模板。

### 设置项目的管理后台模板目录

管理后台模板文件位于 [django/contrib/admin/templates/admin](https://github.com/django/django/blob/main/django/contrib/admin/templates/admin) 目录中。

要覆盖其中一个或多个模板，首先在项目的 `templates` 目录中创建一个 `admin` 目录。这可以是你在 [`TEMPLATES`](../../settings/index.md#std-setting-TEMPLATES) 设置中 `DjangoTemplates` 后端的 [`DIRS`](../../settings/index.md#std-setting-TEMPLATES-DIRS) 选项里指定的任何目录。如果你自定义了 `'loaders'` 选项，请确保 `'django.template.loaders.filesystem.Loader'` 出现在 `'django.template.loaders.app_directories.Loader'` 之前，这样模板加载系统就会先找到你的自定义模板，而不是 [`django.contrib.admin`](#module-django.contrib.admin) 自带的模板。

在这个 `admin` 目录中，创建以你的应用命名的子目录。在这些应用子目录中，再创建以你的模型命名的子目录。注意，admin 应用在查找目录时会把模型名转为小写，所以如果你要在区分大小写的文件系统上运行应用，请确保目录名全部小写。

要为特定应用覆盖管理后台模板，请从 [django/contrib/admin/templates/admin](https://github.com/django/django/blob/main/django/contrib/admin/templates/admin) 目录复制并编辑该模板，然后保存到你刚创建的某个目录中。

例如，如果我们想为名为 `my_app` 的应用中所有模型的修改列表视图添加一个工具，我们会把 `contrib/admin/templates/admin/change_list.html` 复制到项目的 `templates/admin/my_app/` 目录，并做必要的修改。

如果我们只想为名为“Page”的特定模型的修改列表视图添加一个工具，我们会把同一个文件复制到项目的 `templates/admin/my_app/page` 目录。

### 覆盖与替换管理后台模板

由于管理后台模板采用模块化设计，通常既没必要也不建议替换整个模板。几乎总是只覆盖需要修改的那部分模板更好。

继续上面的例子，我们想为 `Page` 模型的 `History` 工具旁边添加一个新链接。查看 `change_form.html` 后，我们确定只需要覆盖 `object-tools-items` 块。因此，这是我们新的 `change_form.html`：

```html+django
{% extends "admin/change_form.html" %}
{% load i18n admin_urls %}
{% block object-tools-items %}
    <li>
        <a href="{% url opts|admin_urlname:'history' original.pk|admin_urlquote %}" class="historylink">{% translate "History" %}</a>
    </li>
    <li>
        <a href="mylink/" class="historylink">My Link</a>
    </li>
    {% if has_absolute_url %}
        <li>
            <a href="{% url 'admin:view_on_site' content_type_id original.pk %}" class="viewsitelink">{% translate "View on site" %}</a>
        </li>
    {% endif %}
{% endblock %}
```

就这样！如果我们把这个文件放在 `templates/admin/my_app` 目录中，我们的链接就会出现在 my_app 中所有模型的修改表单上。

### 可按应用或模型覆盖的模板

并非 `contrib/admin/templates/admin` 中的每个模板都能按应用或按模型覆盖。下列模板可以：

- `actions.html`
- `app_index.html`
- `change_form.html`
- `change_form_actions.html`
- `change_form_object_tools.html`
- `change_list.html`
- `change_list_object_tools.html`
- `change_list_results.html`
- `date_hierarchy.html`
- `delete_confirmation.html`
- `object_history.html`
- `pagination.html`
- `popup_response.html`
- `prepopulated_fields_js.html`
- `search_form.html`
- `submit_line.html`

对于那些不能以这种方式覆盖的模板，你仍然可以通过把新版本放到项目的 `templates/admin` 目录中，为整个项目覆盖它们。这对创建自定义 404 和 500 页面特别有用。

> **注意**
>
> 某些管理后台模板（例如 `change_list_results.html`）用于渲染自定义包含标签。这些模板可以被覆盖，但在这种情况下，你大概最好自己创建该标签的新版本并给它起一个不同的名字。这样你就可以有选择地使用它。

### 根模板与登录模板

如果你想修改首页、登录或登出模板，最好创建你自己的 `AdminSite` 实例（见下文），并修改 [`AdminSite.index_template`](#django.contrib.admin.AdminSite.index_template)、[`AdminSite.login_template`](#django.contrib.admin.AdminSite.login_template) 或 [`AdminSite.logout_template`](#django.contrib.admin.AdminSite.logout_template) 属性。

## 主题支持

管理后台使用 CSS 变量来定义颜色和字体。这样无需覆盖许多单独的 CSS 规则就能更改主题。例如，如果你更喜欢紫色而不是蓝色，可以给项目添加一个 `admin/base.html` 模板覆盖：

```html+django
{% extends 'admin/base.html' %}

{% block extrastyle %}{{ block.super }}
<style>
html[data-theme="light"], :root {
  --primary: #9774d5;
  --secondary: #785cab;
  --link-fg: #7c449b;
  --link-selected-fg: #8f5bb2;
}
</style>
{% endblock %}
```

CSS 变量列表定义在 [django/contrib/admin/static/admin/css/base.css](https://github.com/django/django/blob/main/django/contrib/admin/static/admin/css/base.css)。

深色模式变量遵循 [prefers-color-scheme](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-color-scheme) 媒体查询，定义在 [django/contrib/admin/static/admin/css/dark_mode.css](https://github.com/django/django/blob/main/django/contrib/admin/static/admin/css/dark_mode.css)。它通过 `{% block dark-mode-vars %}` 链接到文档中。

## `extrabody` 块

你可以通过扩展 `extrabody` 块，向继承 `admin/base.html` 的模板的结束 `</body>` 标签之前添加自定义 HTML、JavaScript 或其他内容。例如，如果你希望在页面加载时显示一个提示，可以给项目添加一个 `admin/base.html` 模板覆盖：

```html+django
{% extends 'admin/base.html' %}

{% block extrabody %}
    {{ block.super }}
    <script>
        document.addEventListener('DOMContentLoaded', function() {
            window.alert('Welcome!');
        });
    </script>
{% endblock extrabody %}
```

## `AdminSite` 对象

**class AdminSite(*name='admin'*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/sites.py#L31)**

Django 管理站点由 `django.contrib.admin.sites.AdminSite` 的一个实例表示；默认情况下，这个类的实例被创建为 `django.contrib.admin.site`，你可以把模型和 `ModelAdmin` 实例注册到它上面。

如果你想自定义默认的管理站点，可以[覆盖它](#overriding-default-admin-site)。

构造 `AdminSite` 实例时，你可以用构造函数的 `name` 参数提供一个唯一的实例名。这个实例名用于标识该实例，尤其是在[反向解析管理后台 URL](#admin-reverse-urls)时。如果未提供实例名，将使用默认实例名 `admin`。自定义 [`AdminSite`](#django.contrib.admin.AdminSite) 类的示例请参阅[自定义 AdminSite 类](#customizing-adminsite)。

**django.contrib.admin.sites.all_sites**

一个包含所有管理站点实例的 [`WeakSet`](https://docs.python.org/3/library/weakref.html#weakref.WeakSet)。

### `AdminSite` 属性

模板可以按[覆盖管理后台模板](#admin-overriding-templates)中所述覆盖或扩展基础管理后台模板。

**AdminSite.site_header**

要放在每个管理页面顶部的文本，作为 `<div>`（一个字符串）。默认是“Django administration”。

**AdminSite.site_title**

要放在每个管理页面 `<title>` 末尾的文本（一个字符串）。默认是“Django site admin”。

**AdminSite.site_url**

每个管理页面顶部“View site”链接的 URL。默认 `site_url` 是 `/`。把它设为 `None` 可移除该链接。

对于运行在子路径上的站点，[`each_context()`](#django.contrib.admin.AdminSite.each_context) 方法会检查当前请求是否设置了 `request.META['SCRIPT_NAME']`，如果 `site_url` 未被设为 `/` 之外的其他值，就使用该值。

**AdminSite.index_title**

要放在管理后台首页顶部的文本（一个字符串）。默认是“Site administration”。

**AdminSite.index_template**

管理站点主首页视图所使用的自定义模板路径。

**AdminSite.app_index_template**

管理站点应用首页视图所使用的自定义模板路径。

**AdminSite.empty_value_display**

管理站点修改列表中用于显示空值的字符串。默认为一个破折号。也可以通过在每个 `ModelAdmin` 上设置 `empty_value_display` 属性，或在 `ModelAdmin` 内的自定义字段上设置该属性来覆盖该值。示例请参阅 [`ModelAdmin.empty_value_display`](#django.contrib.admin.ModelAdmin.empty_value_display)。

**AdminSite.enable_nav_sidebar**

一个布尔值，决定是否在较大的屏幕上显示导航侧栏。默认设为 `True`。

**AdminSite.final_catch_all_view**

一个布尔值，决定是否在管理后台中添加一个最终的全捕获视图，把未认证用户重定向到登录页面。默认设为 `True`。

> **警告**
>
> 不建议把它设为 `False`，因为该视图可以防止潜在的模型枚举隐私问题。

**AdminSite.login_template**

管理站点登录视图所使用的自定义模板路径。

**AdminSite.login_form**

管理站点登录视图所使用的 [`AuthenticationForm`](../../../topics/auth/default/index.md#django.contrib.auth.forms.AuthenticationForm) 子类。

**AdminSite.logout_template**

管理站点登出视图所使用的自定义模板路径。

**AdminSite.password_change_form**

Django 6.0 中的新功能。

管理站点 password 修改视图所使用的 [`PasswordChangeForm`](../../../topics/auth/default/index.md#django.contrib.auth.forms.PasswordChangeForm) 子类。

**AdminSite.password_change_template**

管理站点 password 修改视图所使用的自定义模板路径。

**AdminSite.password_change_done_template**

管理站点 password 修改完成视图所使用的自定义模板路径。

### `AdminSite` 方法

**AdminSite.each_context(*request*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/sites.py#L328)**

返回一个变量字典，用于放入管理站点每个页面的模板上下文中。

默认包含以下变量和值：

- `site_header`：[`AdminSite.site_header`](#django.contrib.admin.AdminSite.site_header)
- `site_title`：[`AdminSite.site_title`](#django.contrib.admin.AdminSite.site_title)
- `site_url`：[`AdminSite.site_url`](#django.contrib.admin.AdminSite.site_url)
- `has_permission`：[`AdminSite.has_permission()`](#django.contrib.admin.AdminSite.has_permission)
- `available_apps`：来自[应用注册表](../../applications/index.md)、当前用户可用的应用列表。列表中的每一项都是一个表示应用的字典，包含以下键：

  - `app_label`：应用标签
  - `app_url`：该应用在管理后台中首页的 URL
  - `has_module_perms`：一个布尔值，表示当前用户是否被允许显示和访问该模块的首页
  - `models`：该应用中可用的模型列表

  每个模型是一个具有以下键的字典：

  - `model`：模型类
  - `object_name`：模型的类名
  - `name`：模型的复数名称
  - `perms`：一个跟踪 `add`、`change`、`delete` 和 `view` 权限的 `dict`
  - `admin_url`：该模型的管理后台修改列表 URL
  - `add_url`：添加新模型实例的管理后台 URL
- `is_popup`：当前页面是否显示在弹出窗口中
- `is_nav_sidebar_enabled`：[`AdminSite.enable_nav_sidebar`](#django.contrib.admin.AdminSite.enable_nav_sidebar)
- `log_entries`：[`AdminSite.get_log_entries()`](#django.contrib.admin.AdminSite.get_log_entries)

**AdminSite.get_app_list(*request*, *app_label=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/sites.py#L541)**

返回来自[应用注册表](../../applications/index.md)、当前用户可用的应用列表。你可以选择传入 `app_label` 参数来获取单个应用的详细信息。列表中的每一项都是一个表示应用的字典，包含以下键：

- `app_label`：应用标签
- `app_url`：该应用在管理后台中首页的 URL
- `has_module_perms`：一个布尔值，表示当前用户是否被允许显示和访问该模块的首页
- `models`：该应用中可用的模型列表
- `name`：应用名称

每个模型是一个具有以下键的字典：

- `model`：模型类
- `object_name`：模型的类名
- `name`：模型的复数名称
- `perms`：一个跟踪 `add`、`change`、`delete` 和 `view` 权限的 `dict`
- `admin_url`：该模型的管理后台修改列表 URL
- `add_url`：添加新模型实例的管理后台 URL

应用和模型列表按名称字母顺序排序。你可以重写该方法来更改管理后台首页的默认顺序。

**AdminSite.has_permission(*request*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/sites.py#L204)**

如果给定 `HttpRequest` 的用户有权查看管理站点中至少一个页面，则返回 `True`。默认要求 [`User.is_active`](../auth/index.md#django.contrib.auth.models.User.is_active) 和 [`User.is_staff`](../auth/index.md#django.contrib.auth.models.User.is_staff) 都为 `True`。

**AdminSite.register(*model_or_iterable*, *admin_class=None*, ***options*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/sites.py#L95)**

把给定的模型类（或类的可迭代对象）注册到给定的 `admin_class`。`admin_class` 默认为 [`ModelAdmin`](#django.contrib.admin.ModelAdmin)（默认的管理后台选项）。如果给出了关键字参数——例如 `list_display`——它们会作为选项应用到该管理类上。

如果模型是抽象的，则抛出 [`ImproperlyConfigured`](../../exceptions/index.md#django.core.exceptions.ImproperlyConfigured)；如果模型已经注册，则抛出 `django.contrib.admin.exceptions.AlreadyRegistered`。

**AdminSite.unregister(*model_or_iterable*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/sites.py#L151)**

注销给定的模型类（或类的可迭代对象）。

如果模型尚未注册，则抛出 `django.contrib.admin.exceptions.NotRegistered`。

**AdminSite.get_model_admin(*model*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/sites.py#L170)**

返回给定模型类的管理类。如果模型未注册，则抛出 `django.contrib.admin.exceptions.NotRegistered`。

**AdminSite.get_log_entries(*request*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/sites.py#L602)**

返回站点首页上显示的、相关 [`LogEntry`](#django.contrib.admin.models.LogEntry) 实例的查询集。可以重写该方法以按其他条件过滤日志条目。

### 把 `AdminSite` 实例接入 URLconf

设置 Django 管理后台的最后一步，是把你的 `AdminSite` 实例接入 URLconf。做法是让某个 URL 指向 `AdminSite.urls` 方法。不需要使用 [`include()`](../../urls/index.md#django.urls.include)。

在这个示例中，我们把默认的 `AdminSite` 实例 `django.contrib.admin.site` 注册在 URL `/admin/` 上

```python
# urls.py
from django.contrib import admin
from django.urls import path

urlpatterns = [
    path("admin/", admin.site.urls),
]
```

### 自定义 [`AdminSite`](#django.contrib.admin.AdminSite) 类

如果你想建立具有自定义行为的自己的管理站点，可以随意子类化 `AdminSite`，并覆盖或添加你喜欢的任何内容。然后创建你的 `AdminSite` 子类的实例（与你实例化任何其他 Python 类的方式相同），并把模型和 `ModelAdmin` 子类注册到它上面，而不是默认站点。最后，更新 `myproject/urls.py` 以引用你的 [`AdminSite`](#django.contrib.admin.AdminSite) 子类。

**myapp/admin.py**

```python
from django.contrib import admin

from .models import MyModel

class MyAdminSite(admin.AdminSite):
    site_header = "Monty Python administration"

admin_site = MyAdminSite(name="myadmin")
admin_site.register(MyModel)
```

**myproject/urls.py**

```python
from django.urls import path

from myapp.admin import admin_site

urlpatterns = [
    path("myadmin/", admin_site.urls),
]
```

注意，使用你自己的 `AdminSite` 实例时，你可能不希望自动发现 `admin` 模块，因为你很可能在 `myproject.admin` 模块中导入所有按应用划分的 `admin` 模块。这意味着你需要在 [`INSTALLED_APPS`](../../settings/index.md#std-setting-INSTALLED_APPS) 设置中放入 `'django.contrib.admin.apps.SimpleAdminConfig'` 而不是 `'django.contrib.admin'`。

### 覆盖默认管理站点

你可以通过把自定义 `AppConfig` 的 [`default_site`](#django.contrib.admin.apps.SimpleAdminConfig.default_site) 属性设为 `AdminSite` 子类或返回站点实例的可调用对象的点分导入路径，来覆盖默认的 `django.contrib.admin.site`。

**myproject/admin.py**

```python
from django.contrib import admin

class MyAdminSite(admin.AdminSite): ...
```

**myproject/apps.py**

```python
from django.contrib.admin.apps import AdminConfig

class MyAdminConfig(AdminConfig):
    default_site = "myproject.admin.MyAdminSite"
```

**myproject/settings.py**

```python
INSTALLED_APPS = [
    # ...
    "myproject.apps.MyAdminConfig",  # replaces 'django.contrib.admin'
    # ...
]
```

### 同一 URLconf 中的多个管理站点

你可以在同一个由 Django 驱动的网站上创建多个管理站点实例。创建多个 `AdminSite` 实例，并把每个实例放在不同的 URL 上。

在这个示例中，URL `/basic-admin/` 和 `/advanced-admin/` 分别是管理站点的不同版本——它们分别使用 `AdminSite` 实例 `myproject.admin.basic_site` 和 `myproject.admin.advanced_site`：

```python
# urls.py
from django.urls import path
from myproject.admin import advanced_site, basic_site

urlpatterns = [
    path("basic-admin/", basic_site.urls),
    path("advanced-admin/", advanced_site.urls),
]
```

`AdminSite` 实例的构造函数只接收一个参数，即它们的名称，可以是你喜欢的任何内容。为了[反向解析](#admin-reverse-urls) URL 名称，该参数会成为 URL 名称的前缀。只有在你使用不止一个 `AdminSite` 时才需要它。

### 向管理站点添加视图

与 [`ModelAdmin`](#django.contrib.admin.ModelAdmin) 一样，[`AdminSite`](#django.contrib.admin.AdminSite) 提供了一个 [`get_urls()`](#django.contrib.admin.ModelAdmin.get_urls) 方法，可以重写它来为站点定义额外的视图。要向管理站点添加新视图，请扩展基础的 [`get_urls()`](#django.contrib.admin.ModelAdmin.get_urls) 方法，加入你新视图的模式。

> **注意**
>
> 你渲染的任何使用管理后台模板或扩展基础管理后台模板的视图，都应在渲染模板之前设置 `request.current_app`。如果你的视图在 `AdminSite` 上，应把它设为 `self.name`；如果视图在 `ModelAdmin` 上，应设为 `self.admin_site.name`。

### 添加 password 重置功能

你可以通过在 URLconf 中添加几行代码，为管理站点添加 password 重置功能。具体来说，添加以下四个模式：

```python
from django.contrib import admin
from django.contrib.auth import views as auth_views

path(
    "admin/password_reset/",
    auth_views.PasswordResetView.as_view(
        extra_context={"site_header": admin.site.site_header}
    ),
    name="admin_password_reset",
),
path(
    "admin/password_reset/done/",
    auth_views.PasswordResetDoneView.as_view(
        extra_context={"site_header": admin.site.site_header}
    ),
    name="password_reset_done",
),
path(
    "reset/<uidb64>/<token>/",
    auth_views.PasswordResetConfirmView.as_view(
        extra_context={"site_header": admin.site.site_header}
    ),
    name="password_reset_confirm",
),
path(
    "reset/done/",
    auth_views.PasswordResetCompleteView.as_view(
        extra_context={"site_header": admin.site.site_header}
    ),
    name="password_reset_complete",
),
```

（这假设你已经把管理后台添加在 `admin/` 上，并要求你把以 `^admin/` 开头的 URL 放在包含管理后台应用本身的那一行之前）。

名为 `admin_password_reset` 的 URL 存在后，默认的管理后台登录页面 password 输入框下方会出现一个“forgotten your password?”链接。

## `LogEntry` 对象

**class models.LogEntry**

`LogEntry` 类跟踪通过管理后台界面执行的对象添加、修改和删除。

### `LogEntry` 属性

**LogEntry.action_time**

动作的日期和时间。

**LogEntry.user**

执行该操作的用户（一个 [`AUTH_USER_MODEL`](../../settings/index.md#std-setting-AUTH_USER_MODEL) 实例）。

**LogEntry.content_type**

被修改对象的 [`ContentType`](../contenttypes/index.md#django.contrib.contenttypes.models.ContentType)。

**LogEntry.object_id**

被修改对象主键的文本表示。

**LogEntry.object_repr**

修改后对象的 `repr()`。

**LogEntry.action_flag**

记录的动作类型：`ADDITION`、`CHANGE`、`DELETION`。

例如，要获取通过管理后台完成的所有添加操作列表：

```python
from django.contrib.admin.models import ADDITION, LogEntry

LogEntry.objects.filter(action_flag=ADDITION)
```

**LogEntry.change_message**

对修改的详细描述。例如在编辑的情况下，消息包含被编辑字段的列表。Django 管理站点会把该内容格式化为 JSON 结构，以便 [`get_change_message()`](#django.contrib.admin.models.LogEntry.get_change_message) 能够重组出以当前用户语言翻译的消息。不过自定义代码可能会把它设为普通字符串。建议你使用 [`get_change_message()`](#django.contrib.admin.models.LogEntry.get_change_message) 方法获取该值，而不是直接访问它。

### `LogEntry` 方法

**LogEntry.get_edited_object()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/models.py#L182)**

返回所引用对象的快捷方式。

**LogEntry.get_change_message()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/models.py#L118)**

把 [`change_message`](#django.contrib.admin.models.LogEntry.change_message) 格式化并翻译成当前用户的语言。在 Django 1.10 之前创建的消息将始终以记录它们时所用的语言显示。

## 反向解析管理后台 URL

部署 [`AdminSite`](#django.contrib.admin.AdminSite) 后，该站点提供的视图可以通过 Django 的 [URL 反向解析系统](../../../topics/http/urls/index.md#naming-url-patterns)访问。

[`AdminSite`](#django.contrib.admin.AdminSite) 提供以下命名 URL 模式：

| 页面 | URL 名称 | 参数 |
|---|---|---|
| 首页 | `index` |  |
| 登录 | `login` |  |
| 登出 | `logout` |  |
| 修改密码 | `password_change` |  |
| 修改密码完成 | `password_change_done` |  |
| i18n JavaScript | `jsi18n` |  |
| 应用首页 | `app_list` | `app_label` |
| 重定向到对象页面 | `view_on_site` | `content_type_id`、`object_id` |

每个 [`ModelAdmin`](#django.contrib.admin.ModelAdmin) 实例还提供一组额外的命名 URL：

| 页面 | URL 名称 | 参数 |
|---|---|---|
| 修改列表 | `{{ app_label }}_{{ model_name }}_changelist` |  |
| 添加 | `{{ app_label }}_{{ model_name }}_add` |  |
| 历史 | `{{ app_label }}_{{ model_name }}_history` | `object_id` |
| 删除 | `{{ app_label }}_{{ model_name }}_delete` | `object_id` |
| 修改 | `{{ app_label }}_{{ model_name }}_change` | `object_id` |

`UserAdmin` 提供一个命名 URL：

| 页面 | URL 名称 | 参数 |
|---|---|---|
| 修改密码 | `auth_user_password_change` | `user_id` |

这些命名 URL 以应用命名空间 `admin` 注册，并以与 Site 实例名称对应的实例命名空间注册。

因此——如果你想在默认管理后台中获取某个特定 `Choice` 对象（来自投票应用）的修改视图的引用，可以这样调用：

```pycon
>>> from django.urls import reverse
>>> c = Choice.objects.get(...)
>>> change_url = reverse("admin:polls_choice_change", args=(c.id,))
```

这会找到管理后台应用第一个注册的实例（无论实例名是什么），并解析到该实例中修改 `poll.Choice` 实例的视图。

如果你想在某个特定的管理后台实例中查找 URL，请把该实例的名称作为 `current_app` 提示传给 reverse 调用。例如，如果你明确想要名为 `custom` 的管理后台实例中的管理视图，就需要这样调用：

```pycon
>>> change_url = reverse("admin:polls_choice_change", args=(c.id,), current_app="custom")
```

更多细节请参阅[反向解析带命名空间的 URL](../../../topics/http/urls/index.md#topics-http-reversing-url-namespaces) 文档。

为了更轻松地在模板中反向解析管理后台 URL，Django 提供了一个 `admin_urlname` 过滤器，它接收一个动作作为参数：

```html+django
{% load admin_urls %}
<a href="{% url opts|admin_urlname:'add' %}">Add user</a>
<a href="{% url opts|admin_urlname:'delete' user.pk %}">Delete this user</a>
```

上面示例中的动作与前述 [`ModelAdmin`](#django.contrib.admin.ModelAdmin) 实例 URL 名称的最后一部分相匹配。`opts` 变量可以是任何具有 `app_label` 和 `model_name` 属性的对象，通常由当前模型的管理后台视图提供。

## `display` 装饰器

**display(***, *boolean=None*, *ordering=None*, *description=None*, *empty_value=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/decorators.py#L51)**

这个装饰器可用于在自定义显示函数上设置特定属性，这些函数可与 [`list_display`](#django.contrib.admin.ModelAdmin.list_display) 或 [`readonly_fields`](#django.contrib.admin.ModelAdmin.readonly_fields) 一起使用：

```python
@admin.display(
    boolean=True,
    ordering="-publish_date",
    description="Is Published?",
)
def is_published(self, obj):
    return obj.publish_date is not None
```

这等价于直接在函数上设置某些属性（使用原始的、更长的名称）：

```python
def is_published(self, obj):
    return obj.publish_date is not None

is_published.boolean = True
is_published.admin_order_field = "-publish_date"
is_published.short_description = "Is Published?"
```

另请注意，装饰器的 `empty_value` 参数对应直接赋给函数的 `empty_value_display` 属性。它不能与 `boolean` 一起使用——两者互斥。

要创建显示函数并不强制使用这个装饰器，但在源码中不带参数地使用它作为标记，可以方便地标明该函数的用途：

```python
@admin.display
def published_year(self, obj):
    return obj.publish_date.year
```

在这种情况下，它不会给函数添加任何属性。

## `staff_member_required` 装饰器

**staff_member_required(*redirect_field_name='next'*, *login_url='admin:login'*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/views/decorators.py#L5)**

这个装饰器用于需要授权的管理后台视图。用这个函数装饰的视图具有以下行为：

- 如果用户已登录、是工作人员（`User.is_staff=True`）且处于活动状态（`User.is_active=True`），则正常执行该视图。
- 否则，请求会被重定向到 `login_url` 参数指定的 URL，最初请求的路径放在由 `redirect_field_name` 指定的查询字符串变量中。例如：`/admin/login/?next=/admin/polls/question/3/`。

用法示例：

```python
from django.contrib.admin.views.decorators import staff_member_required

@staff_member_required
def my_view(request): ...
```
