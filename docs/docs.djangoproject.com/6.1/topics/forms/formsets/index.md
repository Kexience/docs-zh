---
source_url: https://docs.djangoproject.com/en/6.1/topics/forms/formsets/
source_hash: sha256:52f8e53a5da812195ae0e166b674b05e29ab98bab1d5540830e307d4016122bb
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 表单集

**class BaseFormSet[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/formsets.py#L52)**

表单集（formset）是一层抽象，用于在同一页面上处理多个表单。最好把它比作数据网格。假设你有以下表单：

```pycon
>>> from django import forms
>>> class ArticleForm(forms.Form):
...     title = forms.CharField()
...     pub_date = forms.DateField()
...
```

你可能想允许用户一次创建多篇文章。要从 `ArticleForm` 创建表单集，你可以这样做：

```pycon
>>> from django.forms import formset_factory
>>> ArticleFormSet = formset_factory(ArticleForm)
```

现在你已经创建了一个名为 `ArticleFormSet` 的表单集类。实例化该表单集后，你就能遍历表单集中的表单，并像处理普通表单那样显示它们：

```pycon
>>> formset = ArticleFormSet()
>>> for form in formset:
...     print(form)
...
<div><label for="id_form-0-title">Title:</label><input type="text" name="form-0-title" id="id_form-0-title"></div>
<div><label for="id_form-0-pub_date">Pub date:</label><input type="text" name="form-0-pub_date" id="id_form-0-pub_date"></div>
```

如你所见，它只显示了一个空表单。所显示的空表单数量由 `extra` 参数控制。默认情况下，[`formset_factory()`](https://docs.djangoproject.com/en/6.1/ref/forms/formsets/#django.forms.formsets.formset_factory) 定义一个额外表单；以下示例将创建一个显示两个空白表单的表单集类：

```pycon
>>> ArticleFormSet = formset_factory(ArticleForm, extra=2)
```

表单集可以迭代和索引，按创建顺序访问表单。如果需要，你可以通过重写默认的 [`__iter__()`](https://docs.python.org/3/reference/datamodel.html#object.__iter__) 和 [`__getitem__()`](https://docs.python.org/3/reference/datamodel.html#object.__getitem__) 方法来重新排序表单。（关于实现这些方法的更多信息，参见 [Python 关于序列的文档](https://docs.python.org/3/glossary.html#term-sequence)。）

## 在表单集中使用初始数据

初始数据是表单集主要易用性的驱动因素。如上所示，你可以定义额外表单的数量。这意味着你在告诉表单集，除了它根据初始数据生成的表单数量之外，还要显示多少个额外的表单。让我们看一个示例：

```pycon
>>> import datetime
>>> from django.forms import formset_factory
>>> from myapp.forms import ArticleForm
>>> ArticleFormSet = formset_factory(ArticleForm, extra=2)
>>> formset = ArticleFormSet(
...     initial=[
...         {
...             "title": "Django is now open source",
...             "pub_date": datetime.date.today(),
...         }
...     ]
... )

>>> for form in formset:
...     print(form)
...
<div><label for="id_form-0-title">Title:</label><input type="text" name="form-0-title" value="Django is now open source" id="id_form-0-title"></div>
<div><label for="id_form-0-pub_date">Pub date:</label><input type="text" name="form-0-pub_date" value="2023-02-11" id="id_form-0-pub_date"></div>
<div><label for="id_form-1-title">Title:</label><input type="text" name="form-1-title" id="id_form-1-title"></div>
<div><label for="id_form-1-pub_date">Pub date:</label><input type="text" name="form-1-pub_date" id="id_form-1-pub_date"></div>
<div><label for="id_form-2-title">Title:</label><input type="text" name="form-2-title" id="id_form-2-title"></div>
<div><label for="id_form-2-pub_date">Pub date:</label><input type="text" name="form-2-pub_date" id="id_form-2-pub_date"></div>
```

现在上面总共显示了三个表单。一个用于传入的初始数据，另外两个是额外表单。还要注意，我们传入的是一个字典列表作为初始数据。

如果你使用 `initial` 来显示表单集，那么在处理该表单集的提交时，应当传入相同的 `initial`，这样表单集才能检测出用户更改了哪些表单。例如，你可能有类似这样的代码：`ArticleFormSet(request.POST, initial=[...])`。

> **另请参见**
>
> [使用模型表单集从模型创建表单集](../modelforms/index.md#model-formsets)。

## 限制表单的最大数量

[`formset_factory()`](https://docs.djangoproject.com/en/6.1/ref/forms/formsets/#django.forms.formsets.formset_factory) 的 `max_num` 参数让你能够限制表单集将显示的表单数量：

```pycon
>>> from django.forms import formset_factory
>>> from myapp.forms import ArticleForm
>>> ArticleFormSet = formset_factory(ArticleForm, extra=2, max_num=1)
>>> formset = ArticleFormSet()
>>> for form in formset:
...     print(form)
...
<div><label for="id_form-0-title">Title:</label><input type="text" name="form-0-title" id="id_form-0-title"></div>
<div><label for="id_form-0-pub_date">Pub date:</label><input type="text" name="form-0-pub_date" id="id_form-0-pub_date"></div>
```

如果 `max_num` 的值大于初始数据中现有条目的数量，那么最多会向表单集添加 `extra` 个额外的空白表单，只要表单总数不超过 `max_num`。例如，如果 `extra=2` 且 `max_num=2`，并且表单集用一个 `initial` 条目初始化，那么将显示一个用于初始条目的表单和一个空白表单。

如果初始数据中的条目数量超过 `max_num`，则无论 `max_num` 的值如何，都会显示所有初始数据表单，且不会显示额外表单。例如，如果 `extra=3` 且 `max_num=1`，并且表单集用两个初始条目初始化，那么将显示两个带有初始数据的表单。

`max_num` 值为 `None`（默认值）时，会对显示的表单数量设置一个较高的上限（1000）。在实践中这等同于没有限制。

默认情况下，`max_num` 只影响显示多少个表单，不影响验证。如果向 [`formset_factory()`](https://docs.djangoproject.com/en/6.1/ref/forms/formsets/#django.forms.formsets.formset_factory) 传入 `validate_max=True`，那么 `max_num` 将影响验证。参见 [validate_max](#validate-max)。

## 限制实例化表单的最大数量

[`formset_factory()`](https://docs.djangoproject.com/en/6.1/ref/forms/formsets/#django.forms.formsets.formset_factory) 的 `absolute_max` 参数允许限制在提供 `POST` 数据时可以实例化的表单数量。这可以防止利用伪造的 `POST` 请求发起的耗尽内存攻击：

```pycon
>>> from django.forms.formsets import formset_factory
>>> from myapp.forms import ArticleForm
>>> ArticleFormSet = formset_factory(ArticleForm, absolute_max=1500)
>>> data = {
...     "form-TOTAL_FORMS": "1501",
...     "form-INITIAL_FORMS": "0",
... }
>>> formset = ArticleFormSet(data)
>>> len(formset.forms)
1500
>>> formset.is_valid()
False
>>> formset.non_form_errors()
['Please submit at most 1000 forms.']
```

当 `absolute_max` 为 `None` 时，它默认为 `max_num + 1000`。（如果 `max_num` 为 `None`，则默认为 `2000`）。

如果 `absolute_max` 小于 `max_num`，将抛出 `ValueError`。

## 表单集验证

表单集验证与普通 `Form` 几乎完全相同。表单集上有一个 `is_valid` 方法，提供一种便捷的方式来验证表单集中的所有表单：

```pycon
>>> from django.forms import formset_factory
>>> from myapp.forms import ArticleForm
>>> ArticleFormSet = formset_factory(ArticleForm)
>>> data = {
...     "form-TOTAL_FORMS": "1",
...     "form-INITIAL_FORMS": "0",
... }
>>> formset = ArticleFormSet(data)
>>> formset.is_valid()
True
```

我们没有向表单集传入任何数据，结果得到一个有效的表单。表单集足够智能，会忽略未做更改的额外表单。如果我们提供一个无效的文章：

```pycon
>>> data = {
...     "form-TOTAL_FORMS": "2",
...     "form-INITIAL_FORMS": "0",
...     "form-0-title": "Test",
...     "form-0-pub_date": "1904-06-16",
...     "form-1-title": "Test",
...     "form-1-pub_date": "",  # <-- this date is missing but required
... }
>>> formset = ArticleFormSet(data)
>>> formset.is_valid()
False
>>> formset.errors
[{}, {'pub_date': ['This field is required.']}]
```

如我们所见，`formset.errors` 是一个列表，其条目对应表单集中的表单。对这两个表单都执行了验证，预期的错误消息出现在第二个条目上。

就像使用普通 `Form` 时一样，表单集中表单的每个字段都可能包含 HTML 属性，例如用于浏览器验证的 `maxlength`。不过，表单集的表单字段不会包含 `required` 属性，因为在添加和删除表单时该验证可能不正确。

**BaseFormSet.total_error_count()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/formsets.py#L369)**

要检查表单集中有多少个错误，我们可以使用 `total_error_count` 方法：

```pycon
>>> # Using the previous example
>>> formset.errors
[{}, {'pub_date': ['This field is required.']}]
>>> len(formset.errors)
2
>>> formset.total_error_count()
1
```

我们还可以检查表单数据是否与初始数据不同（即表单发送时未带任何数据）：

```pycon
>>> data = {
...     "form-TOTAL_FORMS": "1",
...     "form-INITIAL_FORMS": "0",
...     "form-0-title": "",
...     "form-0-pub_date": "",
... }
>>> formset = ArticleFormSet(data)
>>> formset.has_changed()
False
```

### 理解 `ManagementForm`

你可能已经注意到上面表单集的数据中所需的额外数据（`form-TOTAL_FORMS`、`form-INITIAL_FORMS`）。这些数据是 `ManagementForm` 所需要的。此表单被表单集用于管理表单集中包含的表单集合。如果你不提供这些管理数据，表单集将无效：

```pycon
>>> data = {
...     "form-0-title": "Test",
...     "form-0-pub_date": "",
... }
>>> formset = ArticleFormSet(data)
>>> formset.is_valid()
False
```

它用于记录正在显示多少个表单实例。如果你通过 JavaScript 添加新表单，也应该增加此表单中的计数字段。另一方面，如果你使用 JavaScript 允许删除现有对象，那么你需要通过在 `POST` 数据中包含 `form-#-DELETE`，确保被移除的对象被正确标记为删除。无论如何，预期所有表单都会出现在 `POST` 数据中。

管理表单可作为表单集自身的属性使用。在模板中渲染表单集时，你可以通过渲染 `{{ my_formset.management_form }}`（按需替换为你的表单集名称）来包含所有管理数据。

> **注意**
>
> 除了此处示例中显示的 `form-TOTAL_FORMS` 和 `form-INITIAL_FORMS` 字段外，管理表单还包含 `form-MIN_NUM_FORMS` 和 `form-MAX_NUM_FORMS` 字段。它们会与管理表单的其他部分一起输出，但只是为了方便客户端代码。这些字段不是必需的，因此示例 `POST` 数据中没有显示它们。

### `total_form_count` 与 `initial_form_count`

`BaseFormSet` 有几个与 `ManagementForm` 密切相关的方法：`total_form_count` 和 `initial_form_count`。

`total_form_count` 返回此表单集中的表单总数。`initial_form_count` 返回表单集中被预填的表单数量，也用于确定需要多少个表单。你大概永远不需要重写这两个方法中的任何一个，所以在这样做之前请务必理解它们的作用。

### `empty_form`

`BaseFormSet` 提供了一个额外的属性 `empty_form`，它返回一个前缀为 `__prefix__` 的表单实例，便于在 JavaScript 动态表单中使用。

### `error_messages`

`error_messages` 参数让你可以覆盖表单集将引发的默认消息。传入一个字典，其键与你想要覆盖的错误消息相匹配。错误消息的键包括 `'too_few_forms'`、`'too_many_forms'` 和 `'missing_management_form'`。`'too_few_forms'` 和 `'too_many_forms'` 错误消息可以包含 `%(num)d`，它将被分别替换为 `min_num` 和 `max_num`。

例如，下面是管理表单缺失时的默认错误消息：

```pycon
>>> formset = ArticleFormSet({})
>>> formset.is_valid()
False
>>> formset.non_form_errors()
['ManagementForm data is missing or has been tampered with. Missing fields: form-TOTAL_FORMS, form-INITIAL_FORMS. You may need to file a bug report if the issue persists.']
```

下面是一个自定义错误消息：

```pycon
>>> formset = ArticleFormSet(
...     {}, error_messages={"missing_management_form": "Sorry, something went wrong."}
... )
>>> formset.is_valid()
False
>>> formset.non_form_errors()
['Sorry, something went wrong.']
```

### 自定义表单集验证

表单集有一个类似于 `Form` 类上的 `clean` 方法。你可以在这里定义在表单集级别工作的自定义验证：

```pycon
>>> from django.core.exceptions import ValidationError
>>> from django.forms import BaseFormSet
>>> from django.forms import formset_factory
>>> from myapp.forms import ArticleForm

>>> class BaseArticleFormSet(BaseFormSet):
...     def clean(self):
...         """Checks that no two articles have the same title."""
...         if any(self.errors):
...             # Don't bother validating the formset unless each form is valid on its own
...             return
...         titles = set()
...         for form in self.forms:
...             if self.can_delete and self._should_delete_form(form):
...                 continue
...             title = form.cleaned_data.get("title")
...             if title in titles:
...                 raise ValidationError("Articles in a set must have distinct titles.")
...             titles.add(title)
...

>>> ArticleFormSet = formset_factory(ArticleForm, formset=BaseArticleFormSet)
>>> data = {
...     "form-TOTAL_FORMS": "2",
...     "form-INITIAL_FORMS": "0",
...     "form-0-title": "Test",
...     "form-0-pub_date": "1904-06-16",
...     "form-1-title": "Test",
...     "form-1-pub_date": "1912-06-23",
... }
>>> formset = ArticleFormSet(data)
>>> formset.is_valid()
False
>>> formset.errors
[{}, {}]
>>> formset.non_form_errors()
['Articles in a set must have distinct titles.']
```

表单集的 `clean` 方法在所有 `Form.clean` 方法都被调用之后调用。错误将通过表单集上的 `non_form_errors()` 方法查找。

非表单错误会额外带有一个 `nonform` 类渲染，以帮助把它们与特定表单的错误区分开。例如，`{{ formset.non_form_errors }}` 看起来会像这样：

```html+django
<ul class="errorlist nonform">
    <li>Articles in a set must have distinct titles.</li>
</ul>
```

## 验证表单集中表单的数量

Django 提供了几种方式来验证提交的表单数量的最小值或最大值。需要对表单数量进行更可定制验证的应用程序应使用自定义表单集验证。

### `validate_max`

如果向 [`formset_factory()`](https://docs.djangoproject.com/en/6.1/ref/forms/formsets/#django.forms.formsets.formset_factory) 传入 `validate_max=True`，验证还会检查数据集中的表单数量（减去标记为删除的表单）是否小于或等于 `max_num`。

```pycon
>>> from django.forms import formset_factory
>>> from myapp.forms import ArticleForm
>>> ArticleFormSet = formset_factory(ArticleForm, max_num=1, validate_max=True)
>>> data = {
...     "form-TOTAL_FORMS": "2",
...     "form-INITIAL_FORMS": "0",
...     "form-0-title": "Test",
...     "form-0-pub_date": "1904-06-16",
...     "form-1-title": "Test 2",
...     "form-1-pub_date": "1912-06-23",
... }
>>> formset = ArticleFormSet(data)
>>> formset.is_valid()
False
>>> formset.errors
[{}, {}]
>>> formset.non_form_errors()
['Please submit at most 1 form.']
```

即使 `max_num` 因为提供的初始数据过多而被超出，`validate_max=True` 也会严格依据 `max_num` 进行验证。

可以通过向 [error_messages](#formsets-error-messages) 参数传入 `'too_many_forms'` 消息来自定义错误消息。

> **注意**
>
> 无论 `validate_max` 如何，如果数据集中的表单数量超过 `absolute_max`，那么表单将验证失败，就像设置了 `validate_max` 一样，并且只有前 `absolute_max` 个表单会被验证。其余部分将被完全截断。这是为了防止利用伪造的 POST 请求发起的耗尽内存攻击。参见[限制实例化表单的最大数量](#formsets-absolute-max)。

### `validate_min`

如果向 [`formset_factory()`](https://docs.djangoproject.com/en/6.1/ref/forms/formsets/#django.forms.formsets.formset_factory) 传入 `validate_min=True`，验证还会检查数据集中的表单数量（减去标记为删除的表单）是否大于或等于 `min_num`。

```pycon
>>> from django.forms import formset_factory
>>> from myapp.forms import ArticleForm
>>> ArticleFormSet = formset_factory(ArticleForm, min_num=3, validate_min=True)
>>> data = {
...     "form-TOTAL_FORMS": "2",
...     "form-INITIAL_FORMS": "0",
...     "form-0-title": "Test",
...     "form-0-pub_date": "1904-06-16",
...     "form-1-title": "Test 2",
...     "form-1-pub_date": "1912-06-23",
... }
>>> formset = ArticleFormSet(data)
>>> formset.is_valid()
False
>>> formset.errors
[{}, {}]
>>> formset.non_form_errors()
['Please submit at least 3 forms.']
```

可以通过向 [error_messages](#formsets-error-messages) 参数传入 `'too_few_forms'` 消息来自定义错误消息。

> **注意**
>
> 无论 `validate_min` 如何，如果表单集不包含任何数据，那么将显示 `extra + min_num` 个空表单。

## 处理表单的排序和删除

[`formset_factory()`](https://docs.djangoproject.com/en/6.1/ref/forms/formsets/#django.forms.formsets.formset_factory) 提供了两个可选参数 `can_order` 和 `can_delete`，用于帮助对表单集中的表单排序以及从表单集中删除表单。

### `can_order`

**BaseFormSet.can_order**

默认值：`False`

让你创建一个能够排序的表单集：

```pycon
>>> from django.forms import formset_factory
>>> from myapp.forms import ArticleForm
>>> ArticleFormSet = formset_factory(ArticleForm, can_order=True)
>>> formset = ArticleFormSet(
...     initial=[
...         {"title": "Article #1", "pub_date": datetime.date(2008, 5, 10)},
...         {"title": "Article #2", "pub_date": datetime.date(2008, 5, 11)},
...     ]
... )
>>> for form in formset:
...     print(form)
...
<div><label for="id_form-0-title">Title:</label><input type="text" name="form-0-title" value="Article #1" id="id_form-0-title"></div>
<div><label for="id_form-0-pub_date">Pub date:</label><input type="text" name="form-0-pub_date" value="2008-05-10" id="id_form-0-pub_date"></div>
<div><label for="id_form-0-ORDER">Order:</label><input type="number" name="form-0-ORDER" value="1" id="id_form-0-ORDER"></div>
<div><label for="id_form-1-title">Title:</label><input type="text" name="form-1-title" value="Article #2" id="id_form-1-title"></div>
<div><label for="id_form-1-pub_date">Pub date:</label><input type="text" name="form-1-pub_date" value="2008-05-11" id="id_form-1-pub_date"></div>
<div><label for="id_form-1-ORDER">Order:</label><input type="number" name="form-1-ORDER" value="2" id="id_form-1-ORDER"></div>
<div><label for="id_form-2-title">Title:</label><input type="text" name="form-2-title" id="id_form-2-title"></div>
<div><label for="id_form-2-pub_date">Pub date:</label><input type="text" name="form-2-pub_date" id="id_form-2-pub_date"></div>
<div><label for="id_form-2-ORDER">Order:</label><input type="number" name="form-2-ORDER" id="id_form-2-ORDER"></div>
```

这会为每个表单添加一个额外的字段。这个新字段名为 `ORDER`，是一个 `forms.IntegerField`。对于来自初始数据的表单，它会自动为它们分配一个数值。让我们看看当用户更改这些值时会发生什么：

```pycon
>>> data = {
...     "form-TOTAL_FORMS": "3",
...     "form-INITIAL_FORMS": "2",
...     "form-0-title": "Article #1",
...     "form-0-pub_date": "2008-05-10",
...     "form-0-ORDER": "2",
...     "form-1-title": "Article #2",
...     "form-1-pub_date": "2008-05-11",
...     "form-1-ORDER": "1",
...     "form-2-title": "Article #3",
...     "form-2-pub_date": "2008-05-01",
...     "form-2-ORDER": "0",
... }

>>> formset = ArticleFormSet(
...     data,
...     initial=[
...         {"title": "Article #1", "pub_date": datetime.date(2008, 5, 10)},
...         {"title": "Article #2", "pub_date": datetime.date(2008, 5, 11)},
...     ],
... )
>>> for form in formset.ordered_forms:
...     print(form.cleaned_data)
...
{'title': 'Article #3', 'pub_date': datetime.date(2008, 5, 1), 'ORDER': 0}
{'title': 'Article #2', 'pub_date': datetime.date(2008, 5, 11), 'ORDER': 1}
{'title': 'Article #1', 'pub_date': datetime.date(2008, 5, 10), 'ORDER': 2}
```

[`BaseFormSet`](#django.forms.formsets.BaseFormSet) 还提供了 [`ordering_widget`](#django.forms.formsets.BaseFormSet.ordering_widget) 属性和 [`get_ordering_widget()`](#django.forms.formsets.BaseFormSet.get_ordering_widget) 方法，用于控制与 [`can_order`](#django.forms.formsets.BaseFormSet.can_order) 一起使用的控件。

#### `ordering_widget`

**BaseFormSet.ordering_widget**

默认值：[`NumberInput`](https://docs.djangoproject.com/en/6.1/ref/forms/widgets/#django.forms.NumberInput)

设置 `ordering_widget` 以指定与 `can_order` 一起使用的控件类：

```pycon
>>> from django.forms import BaseFormSet, formset_factory
>>> from myapp.forms import ArticleForm
>>> class BaseArticleFormSet(BaseFormSet):
...     ordering_widget = HiddenInput
...

>>> ArticleFormSet = formset_factory(
...     ArticleForm, formset=BaseArticleFormSet, can_order=True
... )
```

#### `get_ordering_widget`

**BaseFormSet.get_ordering_widget()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/formsets.py#L349)**

如果你需要提供一个与 `can_order` 一起使用的控件实例，请重写 `get_ordering_widget()`：

```pycon
>>> from django.forms import BaseFormSet, formset_factory
>>> from myapp.forms import ArticleForm
>>> class BaseArticleFormSet(BaseFormSet):
...     def get_ordering_widget(self):
...         return HiddenInput(attrs={"class": "ordering"})
...

>>> ArticleFormSet = formset_factory(
...     ArticleForm, formset=BaseArticleFormSet, can_order=True
... )
```

### `can_delete`

**BaseFormSet.can_delete**

默认值：`False`

让你创建一个能够选择要删除的表单的表单集：

```pycon
>>> from django.forms import formset_factory
>>> from myapp.forms import ArticleForm
>>> ArticleFormSet = formset_factory(ArticleForm, can_delete=True)
>>> formset = ArticleFormSet(
...     initial=[
...         {"title": "Article #1", "pub_date": datetime.date(2008, 5, 10)},
...         {"title": "Article #2", "pub_date": datetime.date(2008, 5, 11)},
...     ]
... )
>>> for form in formset:
...     print(form)
...
<div><label for="id_form-0-title">Title:</label><input type="text" name="form-0-title" value="Article #1" id="id_form-0-title"></div>
<div><label for="id_form-0-pub_date">Pub date:</label><input type="text" name="form-0-pub_date" value="2008-05-10" id="id_form-0-pub_date"></div>
<div><label for="id_form-0-DELETE">Delete:</label><input type="checkbox" name="form-0-DELETE" id="id_form-0-DELETE"></div>
<div><label for="id_form-1-title">Title:</label><input type="text" name="form-1-title" value="Article #2" id="id_form-1-title"></div>
<div><label for="id_form-1-pub_date">Pub date:</label><input type="text" name="form-1-pub_date" value="2008-05-11" id="id_form-1-pub_date"></div>
<div><label for="id_form-1-DELETE">Delete:</label><input type="checkbox" name="form-1-DELETE" id="id_form-1-DELETE"></div>
<div><label for="id_form-2-title">Title:</label><input type="text" name="form-2-title" id="id_form-2-title"></div>
<div><label for="id_form-2-pub_date">Pub date:</label><input type="text" name="form-2-pub_date" id="id_form-2-pub_date"></div>
<div><label for="id_form-2-DELETE">Delete:</label><input type="checkbox" name="form-2-DELETE" id="id_form-2-DELETE"></div>
```

与 `can_order` 类似，这会为每个表单添加一个名为 `DELETE` 的新字段，它是一个 `forms.BooleanField`。当数据传过来并标记了任何删除字段时，你可以用 `deleted_forms` 访问它们：

```pycon
>>> data = {
...     "form-TOTAL_FORMS": "3",
...     "form-INITIAL_FORMS": "2",
...     "form-0-title": "Article #1",
...     "form-0-pub_date": "2008-05-10",
...     "form-0-DELETE": "on",
...     "form-1-title": "Article #2",
...     "form-1-pub_date": "2008-05-11",
...     "form-1-DELETE": "",
...     "form-2-title": "",
...     "form-2-pub_date": "",
...     "form-2-DELETE": "",
... }

>>> formset = ArticleFormSet(
...     data,
...     initial=[
...         {"title": "Article #1", "pub_date": datetime.date(2008, 5, 10)},
...         {"title": "Article #2", "pub_date": datetime.date(2008, 5, 11)},
...     ],
... )
>>> [form.cleaned_data for form in formset.deleted_forms]
[{'title': 'Article #1', 'pub_date': datetime.date(2008, 5, 10), 'DELETE': True}]
```

如果你使用的是 [`ModelFormSet`](../modelforms/index.md#django.forms.models.BaseModelFormSet)，那么在你调用 `formset.save()` 时，被删除表单对应的模型实例将被删除。

如果你调用 `formset.save(commit=False)`，对象不会被自动删除。你需要对每个 [`formset.deleted_objects`](../modelforms/index.md#django.forms.models.BaseModelFormSet.deleted_objects) 调用 `delete()` 才能真正删除它们：

```pycon
>>> instances = formset.save(commit=False)
>>> for obj in formset.deleted_objects:
...     obj.delete()
...
```

另一方面，如果你使用的是普通的 `FormSet`，那么如何处理 `formset.deleted_forms` 就由你决定，也许可以在表单集的 `save()` 方法中处理，因为对于“删除表单”意味着什么并没有通用的概念。

[`BaseFormSet`](#django.forms.formsets.BaseFormSet) 还提供了 [`deletion_widget`](#django.forms.formsets.BaseFormSet.deletion_widget) 属性和 [`get_deletion_widget()`](#django.forms.formsets.BaseFormSet.get_deletion_widget) 方法，用于控制与 [`can_delete`](#django.forms.formsets.BaseFormSet.can_delete) 一起使用的控件。

#### `deletion_widget`

**BaseFormSet.deletion_widget**

默认值：[`CheckboxInput`](https://docs.djangoproject.com/en/6.1/ref/forms/widgets/#django.forms.CheckboxInput)

设置 `deletion_widget` 以指定与 `can_delete` 一起使用的控件类：

```pycon
>>> from django.forms import BaseFormSet, formset_factory
>>> from myapp.forms import ArticleForm
>>> class BaseArticleFormSet(BaseFormSet):
...     deletion_widget = HiddenInput
...

>>> ArticleFormSet = formset_factory(
...     ArticleForm, formset=BaseArticleFormSet, can_delete=True
... )
```

#### `get_deletion_widget`

**BaseFormSet.get_deletion_widget()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/formsets.py#L345)**

如果你需要提供一个与 `can_delete` 一起使用的控件实例，请重写 `get_deletion_widget()`：

```pycon
>>> from django.forms import BaseFormSet, formset_factory
>>> from myapp.forms import ArticleForm
>>> class BaseArticleFormSet(BaseFormSet):
...     def get_deletion_widget(self):
...         return HiddenInput(attrs={"class": "deletion"})
...

>>> ArticleFormSet = formset_factory(
...     ArticleForm, formset=BaseArticleFormSet, can_delete=True
... )
```

### `can_delete_extra`

**BaseFormSet.can_delete_extra**

默认值：`True`

在设置 `can_delete=True` 的同时指定 `can_delete_extra=False`，将移除删除额外表单的选项。

## 向表单集添加额外字段

如果你需要向表单集添加额外字段，这很容易实现。表单集基类提供了一个 `add_fields` 方法。你可以重写此方法来添加自己的字段，甚至重新定义排序字段和删除字段的默认字段／属性：

```pycon
>>> from django.forms import BaseFormSet
>>> from django.forms import formset_factory
>>> from myapp.forms import ArticleForm
>>> class BaseArticleFormSet(BaseFormSet):
...     def add_fields(self, form, index):
...         super().add_fields(form, index)
...         form.fields["my_field"] = forms.CharField()
...

>>> ArticleFormSet = formset_factory(ArticleForm, formset=BaseArticleFormSet)
>>> formset = ArticleFormSet()
>>> for form in formset:
...     print(form)
...
<div><label for="id_form-0-title">Title:</label><input type="text" name="form-0-title" id="id_form-0-title"></div>
<div><label for="id_form-0-pub_date">Pub date:</label><input type="text" name="form-0-pub_date" id="id_form-0-pub_date"></div>
<div><label for="id_form-0-my_field">My field:</label><input type="text" name="form-0-my_field" id="id_form-0-my_field"></div>
```

## 向表单集的表单传递自定义参数

有时你的表单类接受自定义参数，例如 `MyArticleForm`。你可以在实例化表单集时传递此参数：

```pycon
>>> from django.forms import BaseFormSet
>>> from django.forms import formset_factory
>>> from myapp.forms import ArticleForm

>>> class MyArticleForm(ArticleForm):
...     def __init__(self, *args, user, **kwargs):
...         self.user = user
...         super().__init__(*args, **kwargs)
...

>>> ArticleFormSet = formset_factory(MyArticleForm)
>>> formset = ArticleFormSet(form_kwargs={"user": request.user})
```

`form_kwargs` 也可能取决于具体的表单实例。表单集基类提供了一个 `get_form_kwargs` 方法。该方法接受一个参数——表单在表单集中的索引。对于 [empty_form](#empty-form)，索引为 `None`：

```pycon
>>> from django.forms import BaseFormSet
>>> from django.forms import formset_factory

>>> class BaseArticleFormSet(BaseFormSet):
...     def get_form_kwargs(self, index):
...         kwargs = super().get_form_kwargs(index)
...         kwargs["custom_kwarg"] = index
...         return kwargs
...

>>> ArticleFormSet = formset_factory(MyArticleForm, formset=BaseArticleFormSet)
>>> formset = ArticleFormSet()
```

## 自定义表单集的前缀

在渲染出的 HTML 中，表单集会为每个字段的名称添加一个前缀。默认情况下，前缀是 `'form'`，但可以通过表单集的 `prefix` 参数自定义。

例如，在默认情况下，你可能会看到：

```html
<label for="id_form-0-title">Title:</label>
<input type="text" name="form-0-title" id="id_form-0-title">
```

但使用 `ArticleFormset(prefix='article')` 后，它就变成了：

```html
<label for="id_article-0-title">Title:</label>
<input type="text" name="article-0-title" id="id_article-0-title">
```

如果你想[在视图中使用多个表单集](#multiple-formsets-in-view)，这会很有用。

## 在视图和模板中使用表单集

表单集（formset）具有以下与渲染相关的属性和方法：

**BaseFormSet.renderer**

指定用于该表单集的[渲染器](https://docs.djangoproject.com/en/6.1/ref/forms/renderers/)。默认使用 [`FORM_RENDERER`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-FORM_RENDERER) 配置指定的渲染器。

**BaseFormSet.template_name[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/formsets.py#L527)**

当表单集被转换为字符串时（例如通过 `print(formset)`，或在模板中通过 `{{ formset }}`）所渲染的模板名称。

默认情况下，这是一个返回渲染器 [`formset_template_name`](https://docs.djangoproject.com/en/6.1/ref/forms/renderers/#django.forms.renderers.BaseRenderer.formset_template_name) 值的属性。你可以把它设为一个字符串模板名，以便针对某个特定表单集类覆盖该值。

此模板将用于渲染表单集的管理表单，然后按照每个表单的 [`template_name`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.Form.template_name) 所定义的模板，渲染表单集中的每个表单。

**BaseFormSet.template_name_div**

调用 [`as_div()`](#django.forms.formsets.BaseFormSet.as_div) 时所使用的模板名称。默认是 `"django/forms/formsets/div.html"`。此模板会先渲染表单集的管理表单，然后按照表单的 [`as_div()`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.Form.as_div) 方法渲染表单集中的每个表单。

**BaseFormSet.template_name_p**

调用 [`as_p()`](#django.forms.formsets.BaseFormSet.as_p) 时所使用的模板名称。默认是 `"django/forms/formsets/p.html"`。此模板会先渲染表单集的管理表单，然后按照表单的 [`as_p()`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.Form.as_p) 方法渲染表单集中的每个表单。

**BaseFormSet.template_name_table**

调用 [`as_table()`](#django.forms.formsets.BaseFormSet.as_table) 时所使用的模板名称。默认是 `"django/forms/formsets/table.html"`。此模板会先渲染表单集的管理表单，然后按照表单的 [`as_table()`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.Form.as_table) 方法渲染表单集中的每个表单。

**BaseFormSet.template_name_ul**

调用 [`as_ul()`](#django.forms.formsets.BaseFormSet.as_ul) 时所使用的模板名称。默认是 `"django/forms/formsets/ul.html"`。此模板会先渲染表单集的管理表单，然后按照表单的 [`as_ul()`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.Form.as_ul) 方法渲染表单集中的每个表单。

**BaseFormSet.get_context()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/formsets.py#L530)**

返回在模板中渲染表单集所用的上下文。

可用的上下文为：

- `formset`：该表单集的实例。

**BaseFormSet.render(*template_name=None*, *context=None*, *renderer=None*)**

`__str__` 会调用此渲染方法，[`as_div()`](#django.forms.formsets.BaseFormSet.as_div)、[`as_p()`](#django.forms.formsets.BaseFormSet.as_p)、[`as_ul()`](#django.forms.formsets.BaseFormSet.as_ul) 和 [`as_table()`](#django.forms.formsets.BaseFormSet.as_table) 方法也会调用它。所有参数都是可选的，默认值为：

- `template_name`：[`template_name`](#django.forms.formsets.BaseFormSet.template_name)
- `context`：[`get_context()`](#django.forms.formsets.BaseFormSet.get_context) 的返回值
- `renderer`：[`renderer`](#django.forms.formsets.BaseFormSet.renderer) 的返回值

**BaseFormSet.as_div()**

使用 [`template_name_div`](#django.forms.formsets.BaseFormSet.template_name_div) 模板渲染表单集。

**BaseFormSet.as_p()**

使用 [`template_name_p`](#django.forms.formsets.BaseFormSet.template_name_p) 模板渲染表单集。

**BaseFormSet.as_table()**

使用 [`template_name_table`](#django.forms.formsets.BaseFormSet.template_name_table) 模板渲染表单集。

**BaseFormSet.as_ul()**

使用 [`template_name_ul`](#django.forms.formsets.BaseFormSet.template_name_ul) 模板渲染表单集。

在视图内使用表单集与使用普通 `Form` 类并没有太大区别。你唯一需要注意的，是确保在模板内使用管理表单。我们来看一个示例视图：

```python
from django.forms import formset_factory
from django.shortcuts import render
from myapp.forms import ArticleForm

def manage_articles(request):
    ArticleFormSet = formset_factory(ArticleForm)
    if request.method == "POST":
        formset = ArticleFormSet(request.POST, request.FILES)
        if formset.is_valid():
            # do something with the formset.cleaned_data
            pass
    else:
        formset = ArticleFormSet()
    return render(request, "manage_articles.html", {"formset": formset})
```

`manage_articles.html` 模板可能如下所示：

```html+django
<form method="post">
    {{ formset.management_form }}
    <table>
        {% for form in formset %}
        {{ form }}
        {% endfor %}
    </table>
</form>
```

不过，对于上面的写法有一个小捷径：让表单集自己处理管理表单：

```html+django
<form method="post">
    <table>
        {{ formset }}
    </table>
</form>
```

上面的写法最终会调用表单集类的 [`BaseFormSet.render()`](#django.forms.formsets.BaseFormSet.render) 方法。它会使用 [`template_name`](#django.forms.formsets.BaseFormSet.template_name) 属性指定的模板来渲染表单集。与表单类似，默认情况下表单集将以 `as_div` 形式渲染，另外还提供 `as_p`、`as_ul` 和 `as_table` 这些辅助方法。可以通过指定 `template_name` 属性来自定义表单集的渲染，或者更一般地，通过[覆盖默认模板](https://docs.djangoproject.com/en/6.1/ref/forms/renderers/#overriding-built-in-formset-templates)来实现。

### 手动渲染 `can_delete` 和 `can_order`

如果你在模板中手动渲染字段，可以用 `{{ form.DELETE }}` 渲染 `can_delete` 参数：

```html+django
<form method="post">
    {{ formset.management_form }}
    {% for form in formset %}
        <ul>
            <li>{{ form.title }}</li>
            <li>{{ form.pub_date }}</li>
            {% if formset.can_delete %}
                <li>{{ form.DELETE }}</li>
            {% endif %}
        </ul>
    {% endfor %}
</form>
```

类似地，如果表单集支持排序（`can_order=True`），也可以用 `{{ form.ORDER }}` 来渲染它。

### 在视图中使用多个表单集

如果愿意，你可以在一个视图中使用多个表单集。表单集的大部分行为都借自表单。话虽如此，你可以用 `prefix` 给表单集表单的字段名加上给定的前缀，从而允许把一个以上的表单集发送到视图中而不会发生名称冲突。我们来看看这可以如何实现：

```python
from django.forms import formset_factory
from django.shortcuts import render
from myapp.forms import ArticleForm, BookForm

def manage_articles(request):
    ArticleFormSet = formset_factory(ArticleForm)
    BookFormSet = formset_factory(BookForm)
    if request.method == "POST":
        article_formset = ArticleFormSet(request.POST, request.FILES, prefix="articles")
        book_formset = BookFormSet(request.POST, request.FILES, prefix="books")
        if article_formset.is_valid() and book_formset.is_valid():
            # do something with the cleaned_data on the formsets.
            pass
    else:
        article_formset = ArticleFormSet(prefix="articles")
        book_formset = BookFormSet(prefix="books")
    return render(
        request,
        "manage_articles.html",
        {
            "article_formset": article_formset,
            "book_formset": book_formset,
        },
    )
```

然后你就可以像平常一样渲染这些表单集。需要指出的是，在 POST 和非 POST 两种情况下都需要传入 `prefix`，这样才能正确渲染和处理。

每个表单集的[前缀](#formset-prefix)都会替换默认的 `form` 前缀，后者会被添加到每个字段的 `name` 和 `id` HTML 属性上。
