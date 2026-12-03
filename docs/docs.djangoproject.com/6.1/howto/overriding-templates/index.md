---
source_url: https://docs.djangoproject.com/en/6.1/howto/overriding-templates/
source_hash: sha256:f5359242941796f673e531368f9dde5782e37dd87f09d87b9edeab58062481b0
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 如何覆盖模板

在你的项目中，你可能想覆盖另一个 Django 应用中的模板，不管这是第三方应用，还是 `django.contrib.admin` 这样的 contrib 应用。你既可以把模板覆盖文件放在项目的 templates 目录中，也可以放在某个应用的 templates 目录中。

如果你既有应用级的 templates 目录、又有项目级的 templates 目录，而且两者都包含覆盖文件，Django 默认的模板加载器会先尝试从项目级目录加载模板。换句话说，[`DIRS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES-DIRS) 会先于 [`APP_DIRS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES-APP_DIRS) 被搜索。

> **另见**
>
> 如果你想覆盖的是内置的部件模板，请阅读[覆盖内置部件模板](https://docs.djangoproject.com/en/6.1/ref/forms/renderers/#overriding-built-in-widget-templates)。

## 从项目的 templates 目录中覆盖

首先，我们来看看如何在项目的 templates 目录中创建替换模板来覆盖模板。

假设你想覆盖一个名为 `blog` 的第三方应用的模板，该应用提供了 `blog/post.html` 和 `blog/list.html` 两个模板。你的项目相关配置大致如下：

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INSTALLED_APPS = [
    ...,
    "blog",
    ...,
]

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        # ...
    },
]
```

如果你是用默认的项目模板创建项目的，[`TEMPLATES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES) 配置和 `BASE_DIR` 已经存在。需要修改的是 [`DIRS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES-DIRS) 这一项。

这些配置假定你的项目根目录下有一个 `templates` 目录。要覆盖 `blog` 应用的模板，请在 `templates` 目录中建一个文件夹，并把模板文件放进该文件夹：

```text
templates/
    blog/
        list.html
        post.html
```

模板加载器会先在 `DIRS` 目录中查找模板。当 `blog` 应用中的视图请求 `blog/post.html` 和 `blog/list.html` 模板时，加载器会返回你刚刚创建的文件。

## 从应用的模板目录中覆盖

由于你要覆盖的模板位于项目某个应用之外，更常见的做法是使用第一种方法，把模板覆盖文件放在项目的 templates 文件夹里。不过，如果你愿意，也可以把覆盖文件放在某个应用的模板目录中。

首先，确保你的模板配置会检查应用目录内部：

```python
TEMPLATES = [
    {
        # ...
        "APP_DIRS": True,
        # ...
    },
]
```

如果你想把模板覆盖文件放在一个名为 `myapp` 的应用中，而要覆盖的模板名为 `blog/list.html` 和 `blog/post.html`，那么目录结构将如下所示：

```text
myapp/
    templates/
        blog/
            list.html
            post.html
```

在 [`APP_DIRS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES-APP_DIRS) 设为 `True` 的情况下，模板加载器会到该应用的 templates 目录中查找并找到这些模板。

## 扩展被覆盖的模板

配置好模板加载器之后，你可以用 [`{% extends %}`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatetag-extends) 模板标签扩展某个模板，同时又在覆盖它。这样你就可以做小幅定制，而不必重新实现整个模板。

例如，你可以用这种技巧给 `admin/base_site.html` 模板添加一个自定义 logo：

**templates/admin/base_site.html**

```html+django
 {% extends "admin/base_site.html" %}

 {% block branding %}
   <img src="link/to/logo.png" alt="logo">
   {{ block.super }}
 {% endblock %}
```

需要注意的要点：

- 这个例子在 `templates/admin/base_site.html` 创建了一个文件，利用已配置的项目级 `templates` 目录来覆盖 `admin/base_site.html`。
- 新模板扩展了 `admin/base_site.html`，也就是正在被覆盖的同一个模板。
- 该模板只替换了 `branding` 块，添加了一个自定义 logo，并用 `block.super` 保留原有内容。
- 模板的其他部分原样继承自 `admin/base_site.html`。

这种技巧之所以可行，是因为模板加载器在解析 `extends` 标签时不会考虑已加载的覆盖模板（即 `templates/admin/base_site.html`）。结合 `block.super` 使用，它是一种做小幅定制的强大技巧。
