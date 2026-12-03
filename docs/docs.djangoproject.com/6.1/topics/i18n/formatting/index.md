---
source_url: https://docs.djangoproject.com/en/6.1/topics/i18n/formatting/
source_hash: sha256:e48716ae193eb02dcb8120b83e2fbc59a0a3f956cac380dffa555b3153ec65e1
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# 格式本地化

## 概览

Django 的格式化系统能够按照当前 [locale](../index.md#term-locale-name) 指定的格式在模板中显示日期、时间和数字。它还能处理表单中的本地化输入。

访问相同内容的两个用户可能会看到以不同方式格式化的日期、时间和数字，这取决于他们当前 locale 的格式。

> **注意**
>
> 要启用带千位分隔符的数字格式化，必须在配置文件中设置 [`USE_THOUSAND_SEPARATOR = True`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-USE_THOUSAND_SEPARATOR)。或者，你也可以在模板中使用 [`intcomma`](https://docs.djangoproject.com/en/6.1/ref/contrib/humanize/#std-templatefilter-intcomma) 来格式化数字。

> **注意**
>
> 有一个相关的 [`USE_I18N`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-USE_I18N) 配置项，用于控制 Django 是否应启用翻译。更多细节请参见[翻译](../translation/index.md)。

## 表单中感知 locale 的输入

启用格式化后，Django 在解析表单中的日期、时间和数字时可以使用本地化的格式。这意味着在猜测用户在表单中输入数据时所使用的格式时，它会针对不同的 locale 尝试不同的格式。

> **注意**
>
> Django 用于显示数据的格式与用于解析数据的格式不同。最值得注意的是，用于解析日期的格式不能使用 `%a`（缩写的星期名）、`%A`（完整的星期名）、`%b`（缩写的月份名）、`%B`（完整的月份名）或 `%p`（上午/下午）。

要让表单字段对输入和输出数据进行本地化，请使用它的 `localize` 参数：

```python
class CashRegisterForm(forms.Form):
    product = forms.CharField()
    revenue = forms.DecimalField(max_digits=4, decimal_places=2, localize=True)
```

### 特定于 locale 的辅助工具

对于 Django 本身未包含的国家/地区特定的表单字段、校验和数据格式，可以考虑使用 [django-localflavor](https://pypi.org/project/django-localflavor/) 包，它为许多国家和地区提供了本地化的表单字段和实用工具（[文档](https://django-localflavor.readthedocs.io/)）。

## 在模板中控制本地化

每当在模板中输出某个值时，Django 都会尝试使用特定于 locale 的格式。

然而，使用本地化的值并不总是合适的——例如，如果你输出的是设计为机器可读的 JavaScript 或 XML，你总会希望使用未本地化的值。你也可能希望只在选定的模板中使用本地化，而不是到处都使用本地化。

为了能够细粒度地控制本地化的使用，Django 提供了 `l10n` 模板库，其中包含以下标签和过滤器。

### 模板标签

#### `localize`

在所属的块内启用或禁用模板变量的本地化。

要为一个模板块启用或禁用本地化，请使用：

```html+django
{% load l10n %}

{% localize on %}
    {{ value }}
{% endlocalize %}

{% localize off %}
    {{ value }}
{% endlocalize %}
```

当本地化被禁用时，会应用[本地化配置](https://docs.djangoproject.com/en/6.1/ref/settings/#settings-l10n)中的格式。

关于可以针对单个变量完成同样工作的模板过滤器，请参见 [`localize`](#std-templatefilter-localize) 和 [`unlocalize`](#std-templatefilter-unlocalize)。

### 模板过滤器

#### `localize`

强制对单个值进行本地化。

例如：

```html+django
{% load l10n %}

{{ value|localize }}
```

要禁用对单个值的本地化，请使用 [`unlocalize`](#std-templatefilter-unlocalize)。要控制模板中大段内容的本地化，请使用 [`localize`](#std-templatetag-localize) 模板标签。

#### `unlocalize`

强制在不做本地化的情况下输出单个值。

例如：

```html+django
{% load l10n %}

{{ value|unlocalize }}
```

要强制对单个值进行本地化，请使用 [`localize`](#std-templatefilter-localize)。要控制模板中大段内容的本地化，请使用 [`localize`](#std-templatetag-localize) 模板标签。

对数字（`int`、`float` 或 `Decimal`）返回应用了[本地化配置](https://docs.djangoproject.com/en/6.1/ref/settings/#settings-l10n)格式的字符串表示。

## 创建自定义格式文件

Django 为许多 locale 提供了格式定义，但有时你可能想创建自己的格式，因为你的 locale 没有对应的格式文件，或者因为你想覆盖其中的某些值。

要使用自定义格式，请先指定你放置格式文件的路径。为此，请把 [`FORMAT_MODULE_PATH`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-FORMAT_MODULE_PATH) 配置项设置为格式文件将存在的包，例如：

```python
FORMAT_MODULE_PATH = [
    "mysite.formats",
    "some_app.formats",
]
```

文件并不直接放在这个目录里，而是放在以 locale 命名的目录中，并且必须命名为 `formats.py`。注意不要在这些文件中放入敏感信息，因为如果你把该字符串传给 `django.utils.formats.get_format()`（[`date`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatefilter-date) 模板过滤器会使用它），其中的值可能会被暴露。

要定制英文格式，需要类似这样的结构：

```text
mysite/
    formats/
        __init__.py
        en/
            __init__.py
            formats.py
```

其中 `formats.py` 包含自定义格式定义。例如：

```python
THOUSAND_SEPARATOR = "\xa0"
```

这会使用不间断空格（Unicode `00A0`）作为千位分隔符，而不是英文默认的逗号。

## 所提供 locale 格式的局限

某些 locale 对数字使用随上下文而变的格式，Django 的本地化系统无法自动处理这种情况。

### 瑞士（德语、法语）

瑞士的数字格式传统上随上下文而变化。例如，货币值可能使用点作为小数分隔符（`Fr. 23.50`），而度量值通常使用逗号（`22,5 m`）。Django 的本地化系统不支持这种随上下文而变的差异。

Django 提供的 locale 格式使用通用的分隔符，即用逗号作为小数分隔符、用空格作为千位分隔符。
