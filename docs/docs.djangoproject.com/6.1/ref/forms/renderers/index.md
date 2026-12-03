---
source_url: https://docs.djangoproject.com/en/6.1/ref/forms/renderers/
source_hash: sha256:69cdf3dfef885e191b143fd4c26ce0abd6c8df1f820c926c6972a867b139528e
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 表单渲染 API

Django 的表单组件使用 Django 的 [模板引擎系统](../../../topics/templates/index.md) 进行渲染。

表单渲染过程可以在多个层面进行自定义：

- 组件可以指定自定义的模板名。
- 表单和组件可以指定自定义的渲染器类。
- 项目的模板可以覆盖某个组件的模板。（可复用的应用通常不应覆盖内置模板，因为它们可能与项目的自定义模板冲突。）

## 底层渲染 API

表单模板的渲染由一个可自定义的渲染器类控制。可以通过更新 [`FORM_RENDERER`](../../settings/index.md#std-setting-FORM_RENDERER) 配置来指定自定义渲染器。它的默认值是 `'`[`django.forms.renderers.DjangoTemplates`](#django.forms.renderers.DjangoTemplates)`'`。

通过指定自定义表单渲染器并覆盖 [`form_template_name`](#django.forms.renderers.BaseRenderer.form_template_name)，你可以在一个地方调整整个项目的默认表单标记。注意这会影响到 [管理站点](../../contrib/admin/index.md) 中的表单，以及使用默认渲染器的第三方包。

你也可以为每个表单或每个组件提供自定义渲染器，方式是设置 [`Form.default_renderer`](../api/index.md#django.forms.Form.default_renderer) 属性，或使用 [`Form.render()`](../api/index.md#django.forms.Form.render) 或 [`Widget.render()`](../widgets/index.md#django.forms.Widget.render) 的 `renderer` 参数。

同样的控制点也适用于表单集渲染。相关讨论见 [在视图和模板中使用表单集](../../../topics/forms/formsets/index.md#formset-rendering)。

使用某个 [内置模板表单渲染器](#built-in-template-form-renderers)，或者实现你自己的渲染器。自定义渲染器必须实现 `render(template_name, context, request=None)` 方法。它应当返回渲染后的模板（字符串），或者抛出 [`TemplateDoesNotExist`](../../../topics/templates/index.md#django.template.TemplateDoesNotExist)。

**class BaseRenderer[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/renderers.py#L17)**

内置表单渲染器的基类。

**form_template_name**

用于渲染表单的默认模板名。

默认为 `"django/forms/div.html"` 模板。

**formset_template_name**

用于渲染表单集的默认模板名。

默认为 `"django/forms/formsets/div.html"` 模板。

**field_template_name**

用于渲染 `BoundField` 的默认模板名。

默认为 `"django/forms/field.html"`

**bound_field_class**

整个项目中用于表示表单字段的默认类。

默认为 [`BoundField`](../api/index.md#django.forms.BoundField) 类。

这可以进一步通过 [`Form.bound_field_class`](../api/index.md#django.forms.Form.bound_field_class) 按表单覆盖，或通过 [`Field.bound_field_class`](../fields/index.md#django.forms.Field.bound_field_class) 按字段覆盖。

**get_template(*template_name*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/renderers.py#L24)**

子类必须用适当的模板查找逻辑实现此方法。

**render(*template_name*, *context*, *request=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/renderers.py#L27)**

渲染给定的模板，或抛出 [`TemplateDoesNotExist`](../../../topics/templates/index.md#django.template.TemplateDoesNotExist)。

## 内置模板表单渲染器

### `DjangoTemplates`

**class DjangoTemplates[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/renderers.py#L48)**

此渲染器使用一个独立的 [`DjangoTemplates`](../../../topics/templates/index.md#django.template.backends.django.DjangoTemplates) 引擎（与你可能在 [`TEMPLATES`](../../settings/index.md#std-setting-TEMPLATES) 配置中设置的引擎无关）。它先使用 [`app_directories`](../../templates/api/index.md#django.template.loaders.app_directories.Loader) 加载器从 [django/forms/templates](https://github.com/django/django/blob/main/django/forms/templates) 的内置表单模板目录中加载模板，然后再从已安装应用的模板目录中加载。

如果你希望使用 [`TEMPLATES`](../../settings/index.md#std-setting-TEMPLATES) 配置中的自定义设置（例如上下文处理器）来渲染模板，请使用 [`TemplatesSetting`](#django.forms.renderers.TemplatesSetting) 渲染器。

### `Jinja2`

**class Jinja2[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/renderers.py#L57)**

此渲染器与 [`DjangoTemplates`](#django.forms.renderers.DjangoTemplates) 渲染器相同，区别在于它使用 [`Jinja2`](../../../topics/templates/index.md#django.template.backends.jinja2.Jinja2) 后端。内置组件的模板位于 [django/forms/jinja2](https://github.com/django/django/blob/main/django/forms/jinja2)，而已安装的应用可以在 `jinja2` 目录中提供模板。

要使用此后端，你的项目及其第三方应用中的所有表单和组件都必须有 Jinja2 模板。除非你为那些没有 Jinja2 模板的组件提供自己的模板，否则无法使用此渲染器。例如，[`django.contrib.admin`](../../contrib/admin/index.md#module-django.contrib.admin) 没有为其组件包含 Jinja2 模板，因为它们使用了 Django 模板标签。

### `TemplatesSetting`

**class TemplatesSetting[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/renderers.py#L70)**

此渲染器让你完全控制表单和组件模板的来源。它使用 [`get_template()`](../../../topics/templates/index.md#django.template.loader.get_template) 基于 [`TEMPLATES`](../../settings/index.md#std-setting-TEMPLATES) 配置中的内容来查找模板。

将此渲染器与内置模板一起使用需要以下条件之一：

- [`INSTALLED_APPS`](../../settings/index.md#std-setting-INSTALLED_APPS) 中包含 `'django.forms'`，并且至少有一个引擎设置了 [`APP_DIRS=True`](../../settings/index.md#std-setting-TEMPLATES-APP_DIRS)。
- 在某个模板引擎的 [`DIRS`](../../settings/index.md#std-setting-TEMPLATES-DIRS) 中添加内置模板目录。要生成该路径：

  ```python
  import django

  django.__path__[0] + "/forms/templates"  # or '/forms/jinja2'
  ```

使用此渲染器时，你需要确保项目所需的表单模板能够被找到。

## 表单集模板中可用的上下文

表单集模板从 [`BaseFormSet.get_context()`](../../../topics/forms/formsets/index.md#django.forms.formsets.BaseFormSet.get_context) 接收上下文。默认情况下，表单集接收一个包含下列值的字典：

- `formset`：表单集实例。

## 表单模板中可用的上下文

表单模板从 [`Form.get_context()`](../api/index.md#django.forms.Form.get_context) 接收上下文。默认情况下，表单接收一个包含下列值的字典：

- `form`：绑定的表单。
- `fields`：所有绑定的字段，但不包括隐藏字段。
- `hidden_fields`：所有绑定的隐藏字段。
- `errors`：所有与字段无关或与隐藏字段相关的表单错误。

## 字段模板中可用的上下文

字段模板从 [`BoundField.get_context()`](../api/index.md#django.forms.BoundField.get_context) 接收上下文。默认情况下，字段接收一个包含下列值的字典：

- `field`：[`BoundField`](../api/index.md#django.forms.BoundField)。

## 组件模板中可用的上下文

组件模板从 [`Widget.get_context()`](../widgets/index.md#django.forms.Widget.get_context) 接收上下文。默认情况下，组件在上下文中接收一个值，`widget`。这是一个包含如下值的字典：

- `name`
- `value`
- `attrs`
- `is_hidden`
- `template_name`

某些组件会向上下文添加更多信息。例如，所有继承 `Input` 的组件都定义了 `widget['type']`，而 [`MultiWidget`](../widgets/index.md#django.forms.MultiWidget) 定义了 `widget['subwidgets']` 以便循环使用。

## 覆盖内置的表单集模板

[`BaseFormSet.template_name`](../../../topics/forms/formsets/index.md#django.forms.formsets.BaseFormSet.template_name)

要覆盖表单集模板，你必须使用 [`TemplatesSetting`](#django.forms.renderers.TemplatesSetting) 渲染器。这样覆盖表单集模板的工作方式就与覆盖项目中任何其他模板 [相同](../../../howto/overriding-templates/index.md)。

## 覆盖内置的表单模板

[`Form.template_name`](../api/index.md#django.forms.Form.template_name)

要覆盖表单模板，你必须使用 [`TemplatesSetting`](#django.forms.renderers.TemplatesSetting) 渲染器。这样覆盖表单模板的工作方式就与覆盖项目中任何其他模板 [相同](../../../howto/overriding-templates/index.md)。

## 覆盖内置的字段模板

[`Field.template_name`](../fields/index.md#django.forms.Field.template_name)

要覆盖字段模板，你必须使用 [`TemplatesSetting`](#django.forms.renderers.TemplatesSetting) 渲染器。这样覆盖字段模板的工作方式就与覆盖项目中任何其他模板 [相同](../../../howto/overriding-templates/index.md)。

## 覆盖内置的组件模板

每个组件都有一个 `template_name` 属性，其值类似于 `input.html`。内置组件模板存放在 `django/forms/widgets` 路径下。例如，你可以通过定义 `django/forms/widgets/input.html` 为 `input.html` 提供自定义模板。各个组件模板的名称见 [内置组件](../widgets/index.md#built-in-widgets)。

要覆盖组件模板，你必须使用 [`TemplatesSetting`](#django.forms.renderers.TemplatesSetting) 渲染器。这样覆盖组件模板的工作方式就与覆盖项目中任何其他模板 [相同](../../../howto/overriding-templates/index.md)。
