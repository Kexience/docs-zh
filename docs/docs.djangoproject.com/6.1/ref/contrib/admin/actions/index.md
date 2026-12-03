---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/admin/actions/
source_hash: sha256:8b1f656d2aa3d8d196b63fe6a7e5e2ae4b476b2467cbfc2d6dabfa8a341f528c
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 管理动作

简而言之，Django 管理后台的基本工作流程是“选择一个对象，然后修改它”。这对大多数使用场景都很适用。然而，如果你需要对许多对象做同样的修改，这个流程就会相当繁琐。

在这种情况下，Django 的管理后台让你可以编写并注册“动作”——它们是被调用时接收修改列表页面上所选对象列表的函数。

如果你查看管理后台中的任意修改列表，就会看到这个功能在实际运作；Django 自带一个“删除所选对象”动作，对所有模型都可用。例如，下面是 Django 内置 [`django.contrib.auth`](../../../../topics/auth/index.md#module-django.contrib.auth) 应用中的用户模块：

![../../../../_images/admin-actions.png](https://docs.djangoproject.com/en/6.1/_images/admin-actions.png)

> **警告**
>
> “删除所选对象”动作出于效率考虑使用了 [`QuerySet.delete()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.delete)，这有一个重要的注意事项：你的模型的 `delete()` 方法不会被调用。
>
> 如果你希望覆盖这种行为，可以覆盖 [`ModelAdmin.delete_queryset()`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin.delete_queryset)，或者编写一个按你偏好方式执行删除的自定义动作——例如对每个选中项调用 `Model.delete()`。
>
> 关于批量删除的更多背景，请参阅[对象删除](../../../../topics/db/queries/index.md#topics-db-queries-delete)文档。

继续阅读，了解如何把自己的动作添加到这个列表中。

## 编写动作

解释动作最简单的方式就是举例，那我们就直接开始吧。

管理动作的一个常见用例是批量更新模型。设想一个带有 `Article` 模型的新闻应用：

```python
from django.db import models

STATUS_CHOICES = {
    "d": "Draft",
    "p": "Published",
    "w": "Withdrawn",
}

class Article(models.Model):
    title = models.CharField(max_length=100)
    body = models.TextField()
    status = models.CharField(max_length=1, choices=STATUS_CHOICES)

    def __str__(self):
        return self.title
```

对于这样的模型，我们可能经常要做的一件事就是把文章状态从“草稿”改为“已发布”。在管理后台中一次改一篇很容易，但如果我们想批量发布一组文章，那就很繁琐了。所以，我们来写一个能把文章状态改为“已发布”的动作。

### 编写动作函数

首先，我们需要编写一个在管理后台触发动作时被调用的函数。动作函数是普通函数，接收三个参数：

- 当前的 [`ModelAdmin`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin)
- 表示当前请求的 [`HttpRequest`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest)，
- 包含用户所选对象集合的 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet)。

我们的“发布这些文章”函数不需要 [`ModelAdmin`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin) 或请求对象，但我们会用到查询集：

```python
def make_published(modeladmin, request, queryset):
    queryset.update(status="p")
```

> **注意**
>
> 为了获得最佳性能，我们使用了查询集的[更新方法](../../../../topics/db/queries/index.md#topics-db-queries-update)。其他类型的动作可能需要逐个处理对象；在这些情况下，我们会遍历查询集：
>
> ```python
> for obj in queryset:
>     do_something_with(obj)
> ```

编写动作其实就这么简单！不过，我们还要再做一步可选但有用的操作，给这个动作在管理后台中一个“好听”的标题。默认情况下，这个动作会在动作列表中显示为“Make published”——即函数名，下划线被替换成空格。这也可以，但我们可以通过在 `make_published` 函数上使用 [`action()`](#django.contrib.admin.action) 装饰器，提供一个更好、更友好的名称：

```python
from django.contrib import admin

...

@admin.action(description="Mark selected stories as published")
def make_published(modeladmin, request, queryset):
    queryset.update(status="p")
```

> **注意**
>
> 这看起来可能很熟悉；管理后台的 [`list_display`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin.list_display) 选项也用类似的技术，通过 [`display()`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.display) 装饰器为在那里注册的回调函数提供人类可读的描述。

### 把动作添加到 [`ModelAdmin`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin)

接下来，我们需要让 [`ModelAdmin`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin) 知道这个动作。这和其他任何配置选项的用法一样。因此，包含动作及其注册的完整 `admin.py` 会是这样的：

```python
from django.contrib import admin
from myapp.models import Article

@admin.action(description="Mark selected stories as published")
def make_published(modeladmin, request, queryset):
    queryset.update(status="p")

class ArticleAdmin(admin.ModelAdmin):
    list_display = ["title", "status"]
    ordering = ["title"]
    actions = [make_published]

admin.site.register(Article, ArticleAdmin)
```

这段代码会给我们一个类似这样的管理后台修改列表：

![../../../../_images/adding-actions-to-the-modeladmin.png](https://docs.djangoproject.com/en/6.1/_images/adding-actions-to-the-modeladmin.png)

真的就这么简单！如果你迫不及待想写自己的动作，现在你已经知道足够多的知识可以开始了。本文档的其余部分介绍更高级的技术。

### 处理动作中的错误

如果在运行动作时可能出现可预见的错误情况，你应该优雅地把问题告知用户。这意味着要处理异常，并使用 [`django.contrib.admin.ModelAdmin.message_user()`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin.message_user) 在响应中显示对问题的友好描述。

## 高级动作技巧

你还可以利用一些额外的选项和可能性来实现更高级的做法。

### 把动作作为 [`ModelAdmin`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin) 的方法

上面的示例把 `make_published` 动作定义为一个函数。这完全没问题，但从代码设计的角度看并不完美：由于该动作与 `Article` 对象紧密耦合，把它挂到 `ArticleAdmin` 对象本身上更合理。

你可以这样做：

```python
class ArticleAdmin(admin.ModelAdmin):
    ...

    actions = ["make_published"]

    @admin.action(description="Mark selected stories as published")
    def make_published(self, request, queryset):
        queryset.update(status="p")
```

首先注意，我们把 `make_published` 移到了方法中，并把 `modeladmin` 参数改名为 `self`；其次注意，我们现在在 `actions` 中放的是字符串 `'make_published'`，而不是直接的函数引用。这告诉 [`ModelAdmin`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin) 把该动作当作方法来查找。

把动作定义为方法，使动作能以更符合习惯的方式访问 [`ModelAdmin`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin) 本身，从而可以调用管理后台提供的任何方法。

例如，我们可以用 `self` 给用户闪现一条消息，告知动作已成功：

```python
from django.contrib import messages
from django.utils.translation import ngettext

class ArticleAdmin(admin.ModelAdmin):
    ...

    def make_published(self, request, queryset):
        updated = queryset.update(status="p")
        self.message_user(
            request,
            ngettext(
                "%d story was successfully marked as published.",
                "%d stories were successfully marked as published.",
                updated,
            )
            % updated,
            messages.SUCCESS,
        )
```

这使该动作与管理后台自己在成功执行动作后的行为保持一致：

![../../../../_images/actions-as-modeladmin-methods.png](https://docs.djangoproject.com/en/6.1/_images/actions-as-modeladmin-methods.png)

### 提供中间页面的动作

默认情况下，动作执行后用户会被重定向回原来的修改列表页面。然而，有些动作（尤其是更复杂的动作）需要返回中间页面。例如，内置的删除动作会在删除所选对象之前请求确认。

要提供中间页面，请从动作中返回一个 [`HttpResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse)（或其子类）。例如，你可以编写一个导出函数，使用 Django 的[序列化函数](../../../../topics/serialization/index.md)把一些选中的对象导出为 JSON：

```python
from django.core import serializers
from django.http import HttpResponse

def export_as_json(modeladmin, request, queryset):
    response = HttpResponse(content_type="application/json")
    serializers.serialize("json", queryset, stream=response)
    return response
```

一般来说，像上面这样的做法并不被认为是好主意。大多数情况下，最佳实践是返回一个 [`HttpResponseRedirect`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponseRedirect)，把用户重定向到你编写的视图，并在 GET 查询字符串中传入所选对象列表。这样你就可以在中间页面上提供复杂的交互逻辑。例如，如果你想提供一个更完整的导出功能，你会希望让用户选择格式，可能还要选择导出中包含哪些字段。最好的做法是编写一个小动作，重定向到你的自定义导出视图：

```python
from django.contrib.contenttypes.models import ContentType
from django.http import HttpResponseRedirect

def export_selected_objects(modeladmin, request, queryset):
    selected = queryset.values_list("pk", flat=True)
    ct = ContentType.objects.get_for_model(queryset.model)
    return HttpResponseRedirect(
        "/export/?ct=%s&ids=%s"
        % (
            ct.pk,
            ",".join(str(pk) for pk in selected),
        )
    )
```

如你所见，这个动作相当短；所有复杂的逻辑都属于你的导出视图。该视图需要处理任意类型的对象，因此才有了关于 `ContentType` 的那套处理。

编写这个视图就留给读者作为练习。

### 让动作在站点范围内可用

**AdminSite.add_action(*action*, *name=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/sites.py#L176)**

有些动作最好能让管理站点中的*任何*对象都能使用——上面定义的导出动作就是一个很好的候选。你可以使用 [`AdminSite.add_action()`](#django.contrib.admin.AdminSite.add_action) 让动作全局可用。例如：

```python
from django.contrib import admin

admin.site.add_action(export_selected_objects)
```

这使 `export_selected_objects` 动作作为名为“export_selected_objects”的动作全局可用。你可以显式给动作命名——如果你以后想以编程方式[移除该动作](#disabling-admin-actions)，这很有用——方法是给 [`AdminSite.add_action()`](#django.contrib.admin.AdminSite.add_action) 传第二个参数：

```python
admin.site.add_action(export_selected_objects, "export_selected")
```

### 禁用动作

有时你需要为特定对象禁用某些动作——尤其是那些[在站点范围内注册](#adminsite-actions)的动作。有几种方式可以禁用动作：

#### 禁用站点范围的动作

**AdminSite.disable_action(*name*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/sites.py#L184)**

如果你需要禁用某个[站点范围的动作](#adminsite-actions)，可以调用 [`AdminSite.disable_action()`](#django.contrib.admin.AdminSite.disable_action)。

例如，你可以用这个方法移除内置的“删除所选对象”动作：

```python
admin.site.disable_action("delete_selected")
```

完成上述操作后，该动作就不再在站点范围内可用。

不过，如果你需要为某个特定模型重新启用一个被全局禁用的动作，请在 `ModelAdmin.actions` 列表中显式列出它：

```python
# Globally disable delete selected
admin.site.disable_action("delete_selected")

# This ModelAdmin will not have delete_selected available
class SomeModelAdmin(admin.ModelAdmin):
    actions = ["some_other_action"]
    ...

# This one will
class AnotherModelAdmin(admin.ModelAdmin):
    actions = ["delete_selected", "a_third_action"]
    ...
```

#### 为特定 [`ModelAdmin`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin) 禁用所有动作

如果你希望某个 [`ModelAdmin`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin) *没有*任何可用的批量动作，请把 [`ModelAdmin.actions`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin.actions) 设为 `None`：

```python
class MyModelAdmin(admin.ModelAdmin):
    actions = None
```

这告诉 [`ModelAdmin`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin) 不显示也不允许任何动作，包括任何[站点范围的动作](#adminsite-actions)。

#### 有条件地启用或禁用动作

**ModelAdmin.get_actions(*request*, *action_location=ActionLocation.CHANGE_LIST*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/options.py#L1157)**

最后，你可以通过覆盖 [`ModelAdmin.get_actions()`](#django.contrib.admin.ModelAdmin.get_actions) 按请求（因而也按用户）有条件地启用或禁用动作。

它返回针对特定 `action_location` 允许的动作字典。键是动作名称，值是 [`Action`](#django.contrib.admin.Action) 对象。

例如，如果你只想让名字以“J”开头的用户能够批量删除对象：

```python
class MyModelAdmin(admin.ModelAdmin):
    ...

    def get_actions(self, request, action_location=ActionLocation.CHANGE_LIST):
        actions = super().get_actions(request, action_location=action_location)
        if request.user.username[0].upper() != "J":
            if "delete_selected" in actions:
                del actions["delete_selected"]
        return actions
```

Django 6.1 中的变更：

添加了关键字参数 `action_location`。返回类型改为字典，键是动作名称，值是 [`Action`](#django.contrib.admin.Action) 对象，此前值是 `(function, name, description)` 元组。

### 为动作设置权限

动作可以通过用 [`action()`](#django.contrib.admin.action) 装饰器包装动作函数并传入 `permissions` 参数，把可用性限制给拥有特定权限的用户：

```python
@admin.action(permissions=["change"])
def make_published(modeladmin, request, queryset):
    queryset.update(status="p")
```

`make_published()` 动作只对在以 `obj=None` 调用时通过 [`ModelAdmin.has_change_permission()`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin.has_change_permission) 检查的用户可用。

如果 `permissions` 包含不止一个权限，只要用户通过其中至少一项检查，该动作就可用。

`permissions` 的可用值及对应的方法检查为：

- `'add'`：[`ModelAdmin.has_add_permission()`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin.has_add_permission)
- `'change'`：[`ModelAdmin.has_change_permission()`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin.has_change_permission)
- `'delete'`：[`ModelAdmin.has_delete_permission()`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin.has_delete_permission)
- `'view'`：[`ModelAdmin.has_view_permission()`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin.has_view_permission)

你可以指定任何其他值，只要在 `ModelAdmin` 上实现对应的 `has_<value>_permission(self, request)` 方法。

例如：

```python
from django.contrib import admin
from django.contrib.auth import get_permission_codename

class ArticleAdmin(admin.ModelAdmin):
    actions = ["make_published"]

    @admin.action(permissions=["publish"])
    def make_published(self, request, queryset):
        queryset.update(status="p")

    def has_publish_permission(self, request):
        """Does the user have the publish permission?"""
        opts = self.opts
        codename = get_permission_codename("publish", opts)
        return request.user.has_perm("%s.%s" % (opts.app_label, codename))
```

管理后台在执行动作时不会自动检查每个选中对象的对象级权限。要根据对象级权限限制动作可以修改哪些对象，请在动作内部执行这些检查。例如：

```python
class ArticleAdmin(admin.ModelAdmin):
    actions = ["make_published"]

    @admin.action(permissions=["change"])
    def make_published(self, request, queryset):
        for obj in queryset:
            if self.has_change_permission(request, obj=obj):
                obj.status = "p"
                obj.save(update_fields=["status"])
```

### 控制动作可用的位置

Django 6.1 中的新功能。

默认情况下，管理动作只在修改列表页面上可用。你可以用 `@admin.action` 装饰器的 `location` 参数控制动作出现的位置。

例如，要让某个动作只在修改表单上可用，请把 `location` 设为 [`ActionLocation.CHANGE_FORM`](#django.contrib.admin.ActionLocation.CHANGE_FORM)：

```python
from django.contrib import admin
from django.contrib.admin import ActionLocation

@admin.action(location=ActionLocation.CHANGE_FORM)
def make_published(modeladmin, request, queryset): ...
```

要让某个动作在修改列表和修改表单上都可用：

```python
@admin.action(
    location=[ActionLocation.CHANGE_FORM, ActionLocation.CHANGE_LIST],
    description="Publish",
    description_plural="Mark selected stories as published",
)
def make_published(modeladmin, request, queryset): ...
```

注意这里提供了 `description` 和 `description_plural`。它们是可选的，但管理动作在管理后台修改表单中会用 `description` 作为标签，在管理后台修改列表中会用 `description_plural`。

你可以通过覆盖管理后台模板来自定义动作的渲染方式。修改列表页面使用 `admin/actions.html`，修改表单页面使用 `admin/change_form_actions.html`。注意修改表单模板继承自修改列表动作模板。

## `action` 装饰器

**action(***, *permissions=None*, *description=None*, *description_plural=None*, *location=ActionLocation.CHANGE_LIST*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/decorators.py#L4)**

这个装饰器可用于在自定义动作函数上设置特定属性，这些函数可与 [`actions`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin.actions) 一起使用：

```python
@admin.action(
    permissions=["publish"],
    description="Mark selected stories as published",
)
def make_published(self, request, queryset):
    queryset.update(status="p")
```

这等价于直接在函数上设置某些属性（使用原始的、更长的名称）：

```python
def make_published(self, request, queryset):
    queryset.update(status="p")

make_published.allowed_permissions = ["publish"]
make_published.short_description = "Mark selected stories as published"
```

要创建动作函数并不强制使用这个装饰器，但在源码中不带参数地使用它作为标记，可以方便地标明该函数的用途：

```python
@admin.action
def make_inactive(self, request, queryset):
    queryset.update(is_active=False)
```

在这种情况下，它不会给函数添加任何属性。

**参数：**

- **permissions** – 权限代码名列表，用于把动作限制给至少拥有其中一项已定义权限的用户。这会设置函数的 `allowed_permissions` 属性。详见[为动作设置权限](#admin-action-permissions)。
- **description** – 动作的人类可读描述，会在管理后台中渲染。如果未提供 `description`，Django 会渲染函数名，把下划线转换为空格并把第一个词的首字母大写。这会设置函数的 `short_description` 属性。
- **description_plural** – 动作的人类可读描述，用于需要复数措辞的场景，例如在管理后台修改列表中。如果未提供 `description_plural`，则回退到 `description`。这会设置函数的 `plural_description` 属性。
- **location** – 指定动作可用的位置。接受单个 [`ActionLocation`](#django.contrib.admin.ActionLocation) 值或值的可迭代对象。如果省略，动作只在管理后台修改列表中可用。详见[控制动作可用的位置](#admin-action-availability)。

> **动作描述的 `%` 格式化支持**
>
> 动作描述支持 `%` 格式化，可以包含 `'%(verbose_name)s'` 和 `'%(verbose_name_plural)s'` 占位符。它们会被替换为模型的 [`verbose_name`](https://docs.djangoproject.com/en/6.1/ref/models/options/#django.db.models.Options.verbose_name) 和 [`verbose_name_plural`](https://docs.djangoproject.com/en/6.1/ref/models/options/#django.db.models.Options.verbose_name_plural)。

Django 6.1 中的变更：

添加了关键字参数 `description_plural` 和 `location`。

## `ActionLocation`

Django 6.1 中的新功能。

**class ActionLocation[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/options.py#L100)**

[`action()`](#django.contrib.admin.action) 装饰器的 `location` 参数所允许的取值枚举。

**CHANGE_FORM**

该动作在管理后台的修改表单上可用。运行动作时，管理后台修改表单上任何未保存的更改都会丢失。

**CHANGE_LIST**

该动作在管理后台的修改列表上可用。

## `Action`

Django 6.1 中的新功能。

**class Action[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/admin/options.py#L106)**

表示一个动作。动作应使用 [`action()`](#django.contrib.admin.action) 装饰器来定义。

**func**

动作函数。详见[编写动作函数](#action-function)。

**name**

动作函数名。

**description**

动作的人类可读描述，会在管理后台中渲染。

**plural_description**

动作的人类可读描述，用于需要复数措辞的场景。

**locations**

该管理动作可以渲染的位置的 [`ActionLocation`](#django.contrib.admin.ActionLocation) 值列表。
