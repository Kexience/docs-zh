---
source_url: https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-simple/
source_hash: sha256:e2305272748c1c87b1826f953b2cde6060783e910aeee3eb319e579da1b43d8e
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 简单 mixin

## `ContextMixin`

**class django.views.generic.base.ContextMixin**

**属性**

**extra_context**

一个要包含在上下文中的字典。这是在 [`as_view()`](../base/index.md#django.views.generic.base.View.as_view) 中指定部分上下文的一种便捷方式。用法示例：

```python
from django.views.generic import TemplateView

TemplateView.as_view(extra_context={"title": "Custom Title"})
```

**方法**

**get_context_data(***kwargs*)**

返回一个表示模板上下文的字典。提供的关键字参数将组成返回的上下文。用法示例：

```python
def get_context_data(self, **kwargs):
    context = super().get_context_data(**kwargs)
    context["number"] = random.randrange(1, 100)
    return context
```

所有基于类的通用视图的模板上下文中都包含一个 `view` 变量，它指向 `View` 实例。

> **在合适的地方使用 `alters_data`**
>
> 请注意，把视图实例放进模板上下文可能会向模板作者暴露潜在危险的方法。要防止这类方法在模板中被调用，请在这些方法上设置 `alters_data=True`。更多信息请阅读[渲染模板上下文](https://docs.djangoproject.com/en/6.1/ref/templates/api/#alters-data-description)的文档。

## `TemplateResponseMixin`

**class django.views.generic.base.TemplateResponseMixin**

提供一种机制：在给定合适的上下文后构造一个 [`TemplateResponse`](https://docs.djangoproject.com/en/6.1/ref/template-response/#django.template.response.TemplateResponse)。使用的模板是可配置的，子类还可以进一步定制它。

**属性**

**template_name**

要使用的模板的完整名称，以字符串定义。不定义 `template_name` 会引发 [`django.core.exceptions.ImproperlyConfigured`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.core.exceptions.ImproperlyConfigured) 异常。

**template_engine**

用于加载模板的模板引擎的 [`NAME`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES-NAME)。`template_engine` 会作为 `using` 关键字参数传给 `response_class`。默认是 `None`，这表示让 Django 在所有已配置的引擎中搜索模板。

**response_class**

由 `render_to_response` 方法返回的响应类。默认是 [`TemplateResponse`](https://docs.djangoproject.com/en/6.1/ref/template-response/#django.template.response.TemplateResponse)。`TemplateResponse` 实例的模板和上下文之后可以修改（例如在[模板响应中间件](../../../topics/http/middleware/index.md#template-response-middleware)中）。

如果你需要自定义模板加载或自定义上下文对象实例化，请创建 `TemplateResponse` 的子类并把它赋给 `response_class`。

**content_type**

响应要使用的内容类型。`content_type` 会作为关键字参数传给 `response_class`。默认是 `None` —— 表示 Django 使用 `'text/html'`。

**方法**

**render_to_response(*context*, ***response_kwargs*)**

返回一个 `self.response_class` 实例。

如果提供了任何关键字参数，它们会被传给响应类的构造函数。

调用 [`get_template_names()`](#django.views.generic.base.TemplateResponseMixin.get_template_names) 获取模板名称列表，这些名称将被用来搜索已存在的模板。

**get_template_names()**

返回渲染模板时要搜索的模板名称列表。将使用找到的第一个模板。

默认实现会返回一个包含 [`template_name`](#django.views.generic.base.TemplateResponseMixin.template_name)（如果已指定）的列表。
