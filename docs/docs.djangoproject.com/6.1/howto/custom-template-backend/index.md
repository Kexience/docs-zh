---
source_url: https://docs.djangoproject.com/en/6.1/howto/custom-template-backend/
source_hash: sha256:24cd2569994956b98352e4fd04004b100ecd0339ef5c4a05a9be5e732d150610
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 如何实现自定义模板后端

## 自定义后端

这里介绍如何实现自定义模板后端，以便使用另一个模板系统。模板后端是一个继承 `django.template.backends.base.BaseEngine` 的类。它必须实现 `get_template()`，并可选择实现 `from_string()`。下面是一个虚构的 `foobar` 模板库的示例：

```python
from django.template import TemplateDoesNotExist, TemplateSyntaxError
from django.template.backends.base import BaseEngine
from django.template.backends.utils import csrf_input_lazy, csrf_token_lazy

import foobar

class FooBar(BaseEngine):
    # Name of the subdirectory containing the templates for this engine
    # inside an installed application.
    app_dirname = "foobar"

    def __init__(self, params):
        params = params.copy()
        options = params.pop("OPTIONS").copy()
        super().__init__(params)

        self.engine = foobar.Engine(**options)

    def from_string(self, template_code):
        try:
            return Template(self.engine.from_string(template_code))
        except foobar.TemplateCompilationFailed as exc:
            raise TemplateSyntaxError(exc.args)

    def get_template(self, template_name):
        try:
            return Template(self.engine.get_template(template_name))
        except foobar.TemplateNotFound as exc:
            raise TemplateDoesNotExist(exc.args, backend=self)
        except foobar.TemplateCompilationFailed as exc:
            raise TemplateSyntaxError(exc.args)

class Template:
    def __init__(self, template):
        self.template = template

    def render(self, context=None, request=None):
        if context is None:
            context = {}
        if request is not None:
            context["request"] = request
            context["csrf_input"] = csrf_input_lazy(request)
            context["csrf_token"] = csrf_token_lazy(request)
        return self.template.render(context)
```

更多信息请参阅 [DEP 182](https://github.com/django/deps/blob/main/final/0182-multiple-template-engines.rst)。

## 自定义引擎的调试集成

Django 调试页面有一些钩子，可在出现模板错误时提供详细信息。自定义模板引擎可以使用这些钩子来增强向用户显示的 traceback 信息。可用的钩子如下：

### 模板事后分析

事后分析会在抛出 [`TemplateDoesNotExist`](../../topics/templates/index.md#django.template.TemplateDoesNotExist) 时出现。它列出在尝试查找给定模板时使用的模板引擎和加载器。例如，如果配置了两个 Django 引擎，事后分析会像这样出现：

![../../_images/postmortem.png](https://docs.djangoproject.com/en/6.1/_images/postmortem.png)

自定义引擎可以在抛出 [`TemplateDoesNotExist`](../../topics/templates/index.md#django.template.TemplateDoesNotExist) 时传入 `backend` 和 `tried` 参数，从而填充事后分析。使用事后分析的后端[应指定 origin](#template-origin-api) 到模板对象上。

### 上下文行信息

如果在模板解析或渲染期间发生错误，Django 可以显示错误发生所在的行。例如：

![../../_images/template-lines.png](https://docs.djangoproject.com/en/6.1/_images/template-lines.png)

自定义引擎可以通过在解析和渲染期间抛出的异常上设置 `template_debug` 属性来填充这些信息。该属性是一个 [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)，包含以下值：

- `'name'`：发生异常的模板名称。
- `'message'`：异常消息。
- `'source_lines'`：异常发生行之前、之后以及包含该行的各行。这是用于提供上下文的，所以不应包含超过 20 行左右。
- `'line'`：发生异常的行号。
- `'before'`：错误行中引发错误的 token 之前的内容。
- `'during'`：引发错误的 token。
- `'after'`：错误行中引发错误的 token 之后的内容。
- `'total'`：`source_lines` 中的行数。
- `'top'`：`source_lines` 起始的行号。
- `'bottom'`：`source_lines` 结束的行号。

给定上述模板错误，`template_debug` 会像这样：

```python
{
    "name": "/path/to/template.html",
    "message": "Invalid block tag: 'syntax'",
    "source_lines": [
        (1, "some\n"),
        (2, "lines\n"),
        (3, "before\n"),
        (4, "Hello {% syntax error %} {{ world }}\n"),
        (5, "some\n"),
        (6, "lines\n"),
        (7, "after\n"),
        (8, ""),
    ],
    "line": 4,
    "before": "Hello ",
    "during": "{% syntax error %}",
    "after": " {{ world }}\n",
    "total": 9,
    "bottom": 9,
    "top": 1,
}
```

### Origin API 与第三方集成

Django 模板有一个 [`Origin`](https://docs.djangoproject.com/en/6.1/ref/templates/api/#django.template.base.Origin) 对象，可通过 `template.origin` 属性获取。这使调试信息能够显示在[模板事后分析](#template-postmortem)中，也能显示在第三方库中，例如 [Django Debug Toolbar](https://pypi.org/project/django-debug-toolbar/)。

自定义引擎可以通过创建一个指定以下属性的对象，来提供自己的 `template.origin` 信息：

- `'name'`：模板的完整路径。
- `'template_name'`：传入模板加载方法的模板相对路径。
- `'loader_name'`：一个可选字符串，标识用于加载模板的函数或类，例如 `django.template.loaders.filesystem.Loader`。
