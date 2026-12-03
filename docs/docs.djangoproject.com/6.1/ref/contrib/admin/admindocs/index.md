---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/admin/admindocs/
source_hash: sha256:f6fc80bbc4968339286036307af8d8746098d49afb196cf39c229bb34461a876
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# Django 管理后台文档生成器

Django 的 [`admindocs`](#module-django.contrib.admindocs) 应用会从 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 中任意应用的模型、视图、模板标签和模板过滤器的文档字符串里提取文档，并让这些文档可以从 [`Django 管理后台`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#module-django.contrib.admin) 中访问。

## 概览

要启用 [`admindocs`](#module-django.contrib.admindocs)，你需要做以下几件事：

- 把 [`django.contrib.admindocs`](#module-django.contrib.admindocs) 添加到 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 中。
- 把 `path('admin/doc/', include('django.contrib.admindocs.urls'))` 添加到你的 `urlpatterns` 中。请确保它被包含在 `'admin/'` 条目*之前*，这样对 `/admin/doc/` 的请求就不会由后者处理。
- 安装 [docutils](https://pypi.org/project/docutils/) 0.22+ 包。
- **可选：** 使用 admindocs 书签小工具需要安装 `django.contrib.admindocs.middleware.XViewMiddleware`。

完成这些步骤后，你就可以打开管理后台界面，点击页面右上角的“Documentation”链接开始浏览文档了。

## 文档辅助工具

你可以在文档字符串中使用以下特殊标记，轻松创建指向其他组件的超链接：

| Django 组件 | reStructuredText 角色 |
|---|---|
| 模型 | `:model:`app_label.ModelName`` |
| 视图 | `:view:`app_label.view_name`` |
| 模板标签 | `:tag:`tagname`` |
| 模板过滤器 | `:filter:`filtername`` |
| 模板 | `:template:`path/to/template.html`` |

它们都支持用 `:role:`link text <link>`` 格式自定义链接文字。例如 `:tag:`block <built_in-block>``。

## 模型参考

`admindocs` 页面的**模型**部分描述用户有权访问的每个模型，以及该模型上可用的所有字段、属性和方法。指向其他模型的关系会显示为超链接。描述取自字段的 `help_text` 属性或模型方法的文档字符串。

一个带有实用文档的模型可能长这样：

```python
class BlogEntry(models.Model):
    """
    Stores a single blog entry, related to :model:`blog.Blog` and
    :model:`auth.User`.
    """

    slug = models.SlugField(help_text="A short label, generally used in URLs.")
    author = models.ForeignKey(
        User,
        models.SET_NULL,
        blank=True,
        null=True,
    )
    blog = models.ForeignKey(Blog, models.CASCADE)
    ...

    def publish(self):
        """Makes the blog entry live on the site."""
        ...
```

## 视图参考

你站点中的每个 URL 在 `admindocs` 页面中都有一个单独的条目，点击某个 URL 就会显示对应的视图。你可以在视图函数的文档字符串中记录以下有用的信息：

- 视图功能的简短描述。
- **上下文**，即该视图模板中可用变量的列表。
- 该视图使用的模板名称（可能是一个或多个）。

例如：

```python
from django.shortcuts import render

from myapp.models import MyModel

def my_view(request, slug):
    """
    Display an individual :model:`myapp.MyModel`.

    **Context**

    ``mymodel``
        An instance of :model:`myapp.MyModel`.

    **Template:**

    :template:`myapp/my_template.html`
    """
    context = {"mymodel": MyModel.objects.get(slug=slug)}
    return render(request, "myapp/my_template.html", context)
```

## 模板标签与过滤器参考

`admindocs` 的**标签**和**过滤器**部分描述 Django 自带的所有标签和过滤器（事实上，[内置标签参考](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#ref-templates-builtins-tags) 和 [内置过滤器参考](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#ref-templates-builtins-filters) 文档正是直接来自这些页面）。你创建的或由第三方应用添加的任何标签或过滤器也会出现在这些部分中。

## 模板参考

虽然 `admindocs` 并不包含单独记录模板的地方，但如果你在文档字符串中使用 `:template:`path/to/template.html`` 语法，生成的页面会通过 Django 的[模板加载器](https://docs.djangoproject.com/en/6.1/ref/templates/api/#template-loaders)验证该模板的路径。这是一种方便的办法，可以检查指定的模板是否存在，并显示该模板存储在文件系统中的位置。

## 内置书签小工具

`admindocs` 页面提供了一个书签小工具：

**此页面的文档**

把你从任意页面跳转到生成该页面的视图的文档。

使用该书签小工具需要安装 `XViewMiddleware`，并且你已以 [`User`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User) 身份登录 [`Django 管理后台`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#module-django.contrib.admin)，且该用户的 [`is_staff`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.is_staff) 设为 `True`。
