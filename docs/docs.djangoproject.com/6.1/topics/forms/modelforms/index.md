---
source_url: https://docs.djangoproject.com/en/6.1/topics/forms/modelforms/
source_hash: sha256:49d23f630ceba74f7a5c461cd4e81f92bbb708cf09fcb3c26881f086a5f3ebc1
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# 从模型创建表单

## `ModelForm`

**class ModelForm[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/models.py#L585)**

如果你正在构建数据库驱动的应用，那么很可能会有与 Django 模型紧密对应的表单。例如，你可能有一个 `BlogComment` 模型，并且想创建一个让人可以提交评论的表单。在这种情况下，在表单中再定义一遍字段类型就是多余的，因为你已经在模型中定义过这些字段了。

为此，Django 提供了一个辅助类，让你可以从一个 Django 模型创建 `Form` 类。

例如：

```pycon
>>> from django.forms import ModelForm
>>> from myapp.models import Article

# Create the form class.
>>> class ArticleForm(ModelForm):
...     class Meta:
...         model = Article
...         fields = ["pub_date", "headline", "content", "reporter"]
...

# Creating a form to add an article.
>>> form = ArticleForm()

# Creating a form to change an existing article.
>>> article = Article.objects.get(pk=1)
>>> form = ArticleForm(instance=article)
```

### 字段类型

生成的 `Form` 类会为所指定的每一个模型字段生成一个表单字段，顺序与 `fields` 属性中指定的顺序一致。

每个模型字段都有一个对应的默认表单字段。例如，模型上的 `CharField` 表示为表单上的 `CharField`。模型的 `ManyToManyField` 表示为 `MultipleChoiceField`。以下是完整的转换列表：

| 模型字段 | 表单字段 |
|---|---|
| [`AutoField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.AutoField) | 不在表单中表示 |
| [`BigAutoField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.BigAutoField) | 不在表单中表示 |
| [`BigIntegerField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.BigIntegerField) | [`IntegerField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.IntegerField)，其中 `min_value` 设为 -9223372036854775808、`max_value` 设为 9223372036854775807。 |
| [`BinaryField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.BinaryField) | 若模型字段的 [`editable`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.editable) 设为 `True`，则为 [`CharField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.CharField)，否则不在表单中表示。 |
| [`BooleanField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.BooleanField) | [`BooleanField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.BooleanField)；若 `null=True`，则为 [`NullBooleanField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.NullBooleanField)。 |
| [`CharField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.CharField) | [`CharField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.CharField)，其 `max_length` 设为模型字段的 `max_length`；若 `null=True`，则 [`empty_value`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.CharField.empty_value) 设为 `None`。 |
| [`DateField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.DateField) | [`DateField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.DateField) |
| [`DateTimeField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.DateTimeField) | [`DateTimeField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.DateTimeField) |
| [`DecimalField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.DecimalField) | [`DecimalField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.DecimalField) |
| [`DurationField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.DurationField) | [`DurationField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.DurationField) |
| [`EmailField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.EmailField) | [`EmailField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.EmailField) |
| [`FileField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.FileField) | [`FileField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.FileField) |
| [`FilePathField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.FilePathField) | [`FilePathField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.FilePathField) |
| [`FloatField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.FloatField) | [`FloatField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.FloatField) |
| [`ForeignKey`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ForeignKey) | [`ModelChoiceField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.ModelChoiceField)（见下文） |
| [`ImageField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ImageField) | [`ImageField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.ImageField) |
| [`IntegerField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.IntegerField) | [`IntegerField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.IntegerField) |
| `IPAddressField` | `IPAddressField` |
| [`GenericIPAddressField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.GenericIPAddressField) | [`GenericIPAddressField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.GenericIPAddressField) |
| [`JSONField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.JSONField) | [`JSONField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.JSONField) |
| [`ManyToManyField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ManyToManyField) | [`ModelMultipleChoiceField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.ModelMultipleChoiceField)（见下文） |
| [`PositiveBigIntegerField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.PositiveBigIntegerField) | [`IntegerField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.IntegerField) |
| [`PositiveIntegerField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.PositiveIntegerField) | [`IntegerField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.IntegerField) |
| [`PositiveSmallIntegerField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.PositiveSmallIntegerField) | [`IntegerField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.IntegerField) |
| [`SlugField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.SlugField) | [`SlugField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.SlugField) |
| [`SmallAutoField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.SmallAutoField) | 不在表单中表示 |
| [`SmallIntegerField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.SmallIntegerField) | [`IntegerField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.IntegerField) |
| [`TextField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.TextField) | [`CharField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.CharField)，`widget=forms.Textarea` |
| [`TimeField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.TimeField) | [`TimeField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.TimeField) |
| [`URLField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.URLField) | [`URLField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.URLField) |
| [`UUIDField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.UUIDField) | [`UUIDField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.UUIDField) |

如你所料，`ForeignKey` 和 `ManyToManyField` 这两种模型字段类型属于特殊情况：

- `ForeignKey` 由 `django.forms.ModelChoiceField` 表示，它是一个 `ChoiceField`，其可选项是一个模型的 `QuerySet`。
- `ManyToManyField` 由 `django.forms.ModelMultipleChoiceField` 表示，它是一个 `MultipleChoiceField`，其可选项是一个模型的 `QuerySet`。

此外，每个生成的表单字段都会按如下方式设置属性：

- 如果模型字段有 `blank=True`，那么表单字段的 `required` 被设为 `False`。否则为 `required=True`。
- 表单字段的 `label` 被设为模型字段的 `verbose_name`，并把首字母大写。
- 表单字段的 `help_text` 被设为模型字段的 `help_text`。
- 如果模型字段设置了 `choices`，那么表单字段的 `widget` 将被设为 `Select`，其可选项来自模型字段的 `choices`。可选项通常包括默认选中的空白选项。如果该字段是必填的，这会迫使用户做出选择。如果模型字段有 `blank=False` 且显式设置了 `default` 值，则不会包含空白选项（此时会改为初始选中 `default` 值）。

最后要注意，你可以覆盖某个模型字段所使用的表单字段。见下方的[覆盖默认字段](#overriding-the-default-fields)。

### 一个完整的例子

考虑下面这组模型：

```python
from django.db import models
from django.forms import ModelForm

TITLE_CHOICES = {
    "MR": "Mr.",
    "MRS": "Mrs.",
    "MS": "Ms.",
}

class Author(models.Model):
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=3, choices=TITLE_CHOICES)
    birth_date = models.DateField(blank=True, null=True)

    def __str__(self):
        return self.name

class Book(models.Model):
    name = models.CharField(max_length=100)
    authors = models.ManyToManyField(Author)

class AuthorForm(ModelForm):
    class Meta:
        model = Author
        fields = ["name", "title", "birth_date"]

class BookForm(ModelForm):
    class Meta:
        model = Book
        fields = ["name", "authors"]
```

有了这些模型，上面的 `ModelForm` 子类大致等价于下面这段代码（唯一的区别是 `save()` 方法，我们稍后会讨论它）：

```python
from django import forms

class AuthorForm(forms.Form):
    name = forms.CharField(max_length=100)
    title = forms.CharField(
        max_length=3,
        widget=forms.Select(choices=TITLE_CHOICES),
    )
    birth_date = forms.DateField(required=False)

class BookForm(forms.Form):
    name = forms.CharField(max_length=100)
    authors = forms.ModelMultipleChoiceField(queryset=Author.objects.all())
```

### `ModelForm` 上的校验

校验一个 `ModelForm` 主要涉及两个步骤：

1. [校验表单](https://docs.djangoproject.com/en/6.1/ref/forms/validation/)
2. [校验模型实例](https://docs.djangoproject.com/en/6.1/ref/models/instances/#validating-objects)

与普通的表单校验一样，模型表单的校验在调用 [`is_valid()`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.Form.is_valid) 或访问 [`errors`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.Form.errors) 属性时被隐式触发，在调用 `full_clean()` 时被显式触发，不过实践中你通常不会用到后一个方法。

`Model` 的校验是在表单校验步骤内部、紧接在表单的 `clean()` 方法被调用之后触发的。首先会以 `validate_unique=False` 和 `validate_constraints=False` 调用模型的 [`full_clean()`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model.full_clean)，然后依次调用模型的 [`validate_unique()`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model.validate_unique) 和 [`validate_constraints()`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model.validate_constraints) 方法。

> **警告**
>
> 清理过程会以各种方式修改传给 `ModelForm` 构造函数的模型实例。例如，模型上的任何日期字段都会被转换为真正的日期对象。校验失败可能让底层的模型实例处于不一致的状态，因此不建议重复使用它。

#### 覆盖 `clean()` 方法

你可以像在普通表单上那样，覆盖模型表单上的 `clean()` 方法以提供额外的校验。

绑定到某个模型对象的模型表单实例会包含一个 `instance` 属性，它让该实例的方法可以访问那个特定的模型实例。

> **警告**
>
> `ModelForm.clean()` 方法会设置一些标志，让[模型校验](https://docs.djangoproject.com/en/6.1/ref/models/instances/#validating-objects)步骤去校验那些被标记为 `unique`、`unique_together` 或 `unique_for_date|month|year` 的模型字段的唯一性，以及各项约束。
>
> 如果你想覆盖 `clean()` 方法又要保留这一校验，就必须调用父类的 `clean()` 方法。

#### 与模型校验的交互

作为校验过程的一部分，`ModelForm` 会为你模型上每个在表单中有对应字段的字段调用其 `clean()` 方法。如果你排除了某些模型字段，那么这些字段不会执行校验。关于字段清理与校验如何工作的更多内容，见[表单校验](https://docs.djangoproject.com/en/6.1/ref/forms/validation/)文档。

模型的 `clean()` 方法会在进行任何唯一性或约束检查之前被调用。关于模型的 `clean()` 钩子的更多信息，见[校验对象](https://docs.djangoproject.com/en/6.1/ref/models/instances/#validating-objects)。

#### 关于模型的 `error_messages` 的注意事项

在表单字段级别（[`django.forms.Field.error_messages`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.Field.error_messages)）或在[表单 Meta](#modelforms-overriding-default-fields) 级别定义的错误消息，始终优先于在模型字段级别（[`django.db.models.Field.error_messages`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.error_messages)）定义的错误消息。

在模型字段上定义的错误消息（[`django.db.models.Field.error_messages`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.error_messages)）只在 `ValidationError` 于[模型校验](https://docs.djangoproject.com/en/6.1/ref/models/instances/#validating-objects)步骤中被抛出、且表单级别没有定义对应错误消息时才会使用。

你可以通过把 [`NON_FIELD_ERRORS`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.core.exceptions.NON_FIELD_ERRORS) 键添加到 `ModelForm` 内部 `Meta` 类的 `error_messages` 字典中，来覆盖模型校验抛出的 `NON_FIELD_ERRORS` 错误消息：

```python
from django.core.exceptions import NON_FIELD_ERRORS
from django.forms import ModelForm

class ArticleForm(ModelForm):
    class Meta:
        error_messages = {
            NON_FIELD_ERRORS: {
                "unique_together": "%(model_name)s's %(field_labels)s are not unique.",
            }
        }
```

### `save()` 方法

每个 `ModelForm` 也都有一个 `save()` 方法。此方法会根据绑定到表单的数据创建并保存一个数据库对象。`ModelForm` 的子类可以接受一个已存在的模型实例作为关键字参数 `instance`；如果提供了它，`save()` 将更新该实例。如果没有提供，`save()` 将创建指定模型的一个新实例：

```pycon
>>> from myapp.models import Article
>>> from myapp.forms import ArticleForm

# Create a form instance from POST data.
>>> f = ArticleForm(request.POST)

# Save a new Article object from the form's data.
>>> new_article = f.save()

# Create a form to edit an existing Article, but use
# POST data to populate the form.
>>> a = Article.objects.get(pk=1)
>>> f = ArticleForm(request.POST, instance=a)
>>> f.save()
```

注意，如果表单[尚未经过校验](#validation-on-modelform)，调用 `save()` 会通过检查 `form.errors` 来执行校验。如果表单中的数据未通过校验（即 `form.errors` 求值为 `True`），就会抛出 `ValueError`。

如果某个可选字段没有出现在表单数据中，生成的模型实例会为该字段使用模型字段的 [`default`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.default)（如果有的话）。此行为不适用于使用 [`CheckboxInput`](https://docs.djangoproject.com/en/6.1/ref/forms/widgets/#django.forms.CheckboxInput)、[`CheckboxSelectMultiple`](https://docs.djangoproject.com/en/6.1/ref/forms/widgets/#django.forms.CheckboxSelectMultiple) 或 [`SelectMultiple`](https://docs.djangoproject.com/en/6.1/ref/forms/widgets/#django.forms.SelectMultiple) 的字段（也不适用于其 [`value_omitted_from_data()`](https://docs.djangoproject.com/en/6.1/ref/forms/widgets/#django.forms.Widget.value_omitted_from_data) 方法始终返回 `False` 的任何自定义部件），因为未勾选的复选框和未选中的 `<select multiple>` 不会出现在 HTML 表单提交的数据中。如果你在设计 API，并且希望使用这些部件之一的字段具有默认回退行为，请改用自定义表单字段或部件。

此 `save()` 方法接受一个可选的 `commit` 关键字参数，它可以是 `True` 或 `False`。如果你以 `commit=False` 调用 `save()`，它会返回一个尚未保存到数据库的对象。这种情况下，需要由你自行对得到的模型实例调用 `save()`。如果你想在保存对象之前对它做一些自定义处理，或者想使用某个专门的[模型保存选项](https://docs.djangoproject.com/en/6.1/ref/models/instances/#ref-models-force-insert)，这会很有用。`commit` 默认为 `True`。

使用 `commit=False` 的另一个副作用，体现在你的模型与另一个模型之间有多对多关系时。如果你的模型有多对多关系，而你在保存表单时指定了 `commit=False`，Django 无法立即保存多对多关系对应的表单数据。这是因为在实例存在于数据库中之前，无法为它保存多对多数据。

为了绕过这个问题，每次你用 `commit=False` 保存表单时，Django 会为你的 `ModelForm` 子类添加一个 `save_m2m()` 方法。在你手动保存了表单产生的实例之后，可以调用 `save_m2m()` 来保存多对多的表单数据。例如：

```pycon
# Create a form instance with POST data.
>>> f = AuthorForm(request.POST)

# Create, but don't save the new author instance.
>>> new_author = f.save(commit=False)

# Modify the author in some way.
>>> new_author.some_field = "some_value"

# Save the new instance.
>>> new_author.save()

# Now, save the many-to-many data for the form.
>>> f.save_m2m()
```

只有在你使用 `save(commit=False)` 时才需要调用 `save_m2m()`。当你在表单上使用 `save()` 时，所有数据（包括多对多数据）都会被保存，无需任何额外的方法调用。例如：

```pycon
# Create a form instance with POST data.
>>> a = Author()
>>> f = AuthorForm(request.POST, instance=a)

# Create and save the new author instance. There's no need to do anything else.
>>> new_author = f.save()
```

除了 `save()` 和 `save_m2m()` 方法之外，`ModelForm` 的工作方式与任何其他 `forms` 表单完全相同。例如，`is_valid()` 方法用于检查有效性，`is_multipart()` 方法用于判断表单是否需要多部分文件上传（因此也判断是否必须把 `request.FILES` 传给表单），等等。更多信息见[将上传的文件绑定到表单](https://docs.djangoproject.com/en/6.1/ref/forms/api/#binding-uploaded-files)。

### 选择要使用的字段

强烈建议你使用 `fields` 属性显式设置表单中应当可编辑的所有字段。不这样做很容易引发安全问题，例如无意中暴露新添加的模型字段，或者在表单中包含可编辑的[`主键字段`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.primary_key)时，允许用户改变哪个对象被更新。视表单的渲染方式而定，这个问题甚至可能在网页上根本看不出来。

另一种做法是自动包含所有字段，或者只移除其中某些字段。这种根本性的做法已知安全性要低得多，并且曾在各大网站上导致严重的漏洞利用（例如 [GitHub](https://github.blog/2012-03-04-public-key-security-vulnerability-and-mitigation/)）。

不过，如果你能保证这些安全顾虑不适用于你，有两种捷径可用：

1. 把 `fields` 属性设为特殊值 `'__all__'`，表示应使用模型中的所有字段。例如：

   ```python
   from django.forms import ModelForm

   class AuthorForm(ModelForm):
       class Meta:
           model = Author
           fields = "__all__"
   ```
2. 把 `ModelForm` 内部 `Meta` 类的 `exclude` 属性设为一个要从表单中排除的字段列表。

   例如：

   ```python
   class PartialAuthorForm(ModelForm):
       class Meta:
           model = Author
           exclude = ["title"]
   ```

   由于 `Author` 模型有 `name`、`title` 和 `birth_date` 这 3 个字段，因此表单中将出现 `name` 和 `birth_date` 这两个字段。

如果使用了其中任一方式，字段在表单中出现的顺序就是它们在模型中定义的顺序，其中 `ManyToManyField` 实例排在最后。

此外，Django 还应用以下规则：如果你在模型字段上设置了 `editable=False`，那么通过 `ModelForm` 从该模型创建的*任何*表单都不会包含该字段。

> **注意**
>
> 按上述逻辑未包含在表单中的任何字段，都不会被表单的 `save()` 方法设置。另外，如果你手动把被排除的字段加回表单，它们也不会从模型实例初始化。
>
> Django 会阻止任何保存不完整模型的尝试，因此如果模型不允许缺失字段为空、也没有为缺失字段提供默认值，那么任何保存字段缺失的 `ModelForm` 的尝试都会失败。为避免这种失败，你必须用缺失但必填字段的初始值来实例化模型：
>
> ```python
> author = Author(title="Mr")
> form = PartialAuthorForm(request.POST, instance=author)
> form.save()
> ```
>
> 另一种做法是使用 `save(commit=False)`，并手动设置任何额外必填字段：
>
> ```python
> form = PartialAuthorForm(request.POST)
> author = form.save(commit=False)
> author.title = "Mr"
> author.save()
> ```
>
> 关于使用 `save(commit=False)` 的更多细节，见[关于保存表单的一节](#the-save-method)。

### 覆盖默认字段

上面[字段类型](#field-types)表中描述的默认字段类型是合理的默认值。如果你模型中有一个 `DateField`，那么你很可能希望它在表单中表示为 `DateField`。但 `ModelForm` 给了你为某个给定模型更改表单字段的灵活性。

要为某个字段指定自定义部件，使用内部 `Meta` 类的 `widgets` 属性。它应当是一个把字段名映射到部件类或部件实例的字典。

例如，如果你希望 `Author` 的 `name` 属性对应的 `CharField` 用 `<textarea>` 而不是默认的 `<input type="text">` 来表示，就可以覆盖该字段的部件：

```python
from django.forms import ModelForm, Textarea
from myapp.models import Author

class AuthorForm(ModelForm):
    class Meta:
        model = Author
        fields = ["name", "title", "birth_date"]
        widgets = {
            "name": Textarea(attrs={"cols": 80, "rows": 20}),
        }
```

`widgets` 字典既可接受部件实例（例如 `Textarea(...)`），也可接受类（例如 `Textarea`）。注意，对于 `choices` 属性非空的模型字段，`widgets` 字典会被忽略。这种情况下，你必须覆盖表单字段才能使用不同的部件。

类似地，如果你想进一步自定义某个字段，可以指定内部 `Meta` 类的 `labels`、`help_texts` 和 `error_messages` 属性。

例如，如果你想自定义 `name` 字段所有面向用户的字符串的措辞：

```python
from django.utils.translation import gettext_lazy as _

class AuthorForm(ModelForm):
    class Meta:
        model = Author
        fields = ["name", "title", "birth_date"]
        labels = {
            "name": _("Writer"),
        }
        help_texts = {
            "name": _("Some useful help text."),
        }
        error_messages = {
            "name": {
                "max_length": _("This writer's name is too long."),
            },
        }
```

你还可以指定 `field_classes` 或 `formfield_callback`，来自定义表单所实例化的字段类型。

例如，如果你想为 `slug` 字段使用 `MySlugFormField`，可以这么做：

```python
from django.forms import ModelForm
from myapp.models import Article

class ArticleForm(ModelForm):
    class Meta:
        model = Article
        fields = ["pub_date", "headline", "content", "reporter", "slug"]
        field_classes = {
            "slug": MySlugFormField,
        }
```

或者：

```python
from django.forms import ModelForm
from myapp.models import Article

def formfield_for_dbfield(db_field, **kwargs):
    if db_field.name == "slug":
        return MySlugFormField()
    return db_field.formfield(**kwargs)

class ArticleForm(ModelForm):
    class Meta:
        model = Article
        fields = ["pub_date", "headline", "content", "reporter", "slug"]
        formfield_callback = formfield_for_dbfield
```

最后，如果你想完全控制某个字段（包括它的类型、校验器、是否必填等），可以像在普通 `Form` 中那样以声明式方式指定字段。

如果你想指定某个字段的校验器，可以通过声明式定义该字段并设置其 `validators` 参数来实现：

```python
from django.forms import CharField, ModelForm
from myapp.models import Article

class ArticleForm(ModelForm):
    slug = CharField(validators=[validate_slug])

    class Meta:
        model = Article
        fields = ["pub_date", "headline", "content", "reporter", "slug"]
```

> **注意**
>
> 当你像这样显式实例化一个表单字段时，理解 `ModelForm` 与普通 `Form` 之间的关系很重要。
>
> `ModelForm` 是一个可以自动生成某些字段的普通 `Form`。自动生成的字段取决于 `Meta` 类的内容，以及哪些字段已经被声明式地定义过。基本上，`ModelForm` **只会**生成表单中**缺失**的字段，换句话说，就是那些未以声明式方式定义的字段。
>
> 声明式定义的字段会保持原样，因此对 `Meta` 属性（如 `widgets`、`labels`、`help_texts` 或 `error_messages`）所做的任何定制都会被忽略；这些定制只适用于自动生成的字段。
>
> 类似地，声明式定义的字段不会从对应的模型获取 `max_length` 或 `required` 之类的属性。如果你想保持模型中指定的行为，就必须在声明表单字段时显式设置相关参数。
>
> 例如，如果 `Article` 模型如下所示：
>
> ```python
> class Article(models.Model):
>     headline = models.CharField(
>         max_length=200,
>         null=True,
>         blank=True,
>         help_text="Use puns liberally",
>     )
>     content = models.TextField()
> ```
>
> 而你想对 `headline` 做一些自定义校验，同时保持指定的 `blank` 和 `help_text` 值，那么可以像这样定义 `ArticleForm`：
>
> ```python
> class ArticleForm(ModelForm):
>     headline = MyFormField(
>         max_length=200,
>         required=False,
>         help_text="Use puns liberally",
>     )
>
>     class Meta:
>         model = Article
>         fields = ["headline", "content"]
> ```
>
> 你必须确保表单字段的类型可以用来设置对应模型字段的内容。当两者不兼容时，你会得到 `ValueError`，因为不会发生隐式转换。
>
> 关于字段及其参数的更多信息，见[表单字段文档](https://docs.djangoproject.com/en/6.1/ref/forms/fields/)。

### 启用字段的本地化

默认情况下，`ModelForm` 中的字段不会本地化其数据。要为字段启用本地化，可以使用 `Meta` 类上的 `localized_fields` 属性。

```python
>>> from django.forms import ModelForm
>>> from myapp.models import Author
>>> class AuthorForm(ModelForm):
...     class Meta:
...         model = Author
...         localized_fields = ['birth_date']
```

如果 `localized_fields` 被设为特殊值 `'__all__'`，所有字段都会被本地化。

### 表单继承

与基本表单一样，你可以通过继承来扩展和复用 `ModelForm` 类。如果你需要在父类上声明额外字段或额外方法，以供多个派生自模型的表单使用，这会很有用。例如，使用之前的 `ArticleForm` 类：

```pycon
>>> class EnhancedArticleForm(ArticleForm):
...     def clean_pub_date(self): ...
...
```

这会创建一个行为与 `ArticleForm` 完全相同的表单，只是对 `pub_date` 字段多了一些额外的校验和清理。

如果你想更改 `Meta.fields` 或 `Meta.exclude` 列表，也可以子类化父类的 `Meta` 内部类：

```pycon
>>> class RestrictedArticleForm(EnhancedArticleForm):
...     class Meta(ArticleForm.Meta):
...         exclude = ["body"]
...
```

这会添加来自 `EnhancedArticleForm` 的额外方法，并修改原来的 `ArticleForm.Meta` 以移除一个字段。

不过，有几点需要注意。

- 普通的 Python 名称解析规则适用。如果你有多个基类都声明了 `Meta` 内部类，只有第一个会被使用。这意味着子类的 `Meta`（如果存在），否则是第一个父类的 `Meta`，以此类推。
- 可以同时继承 `Form` 和 `ModelForm`，但你必须确保 `ModelForm` 在 MRO 中排在前面。这是因为这些类依赖不同的元类，而一个类只能有一个元类。
- 可以把字段名设为 `None`，从而以声明式方式移除从父类继承的 `Field`。

  你只能用这种技巧来取消父类以声明式方式定义的字段；它无法阻止 `ModelForm` 元类生成默认字段。要取消默认字段，见[选择要使用的字段](#modelforms-selecting-fields)。

### 提供初始值

与普通表单一样，可以通过在实例化表单时指定 `initial` 参数来为表单指定初始数据。以这种方式提供的初始值会同时覆盖来自表单字段的初始值和来自所绑定模型实例的值。例如：

```pycon
>>> article = Article.objects.get(pk=1)
>>> article.headline
'My headline'
>>> form = ArticleForm(initial={"headline": "Initial headline"}, instance=article)
>>> form["headline"].value()
'Initial headline'
```

### ModelForm 工厂函数

你可以使用独立函数 [`modelform_factory()`](https://docs.djangoproject.com/en/6.1/ref/forms/models/#django.forms.models.modelform_factory) 从给定模型创建表单，而不必使用类定义。如果你没有太多定制要做，这可能更方便：

```pycon
>>> from django.forms import modelform_factory
>>> from myapp.models import Book
>>> BookForm = modelform_factory(Book, fields=["author", "title"])
```

它也可以用来修改已有的表单，例如为某个给定字段指定要使用的部件：

```pycon
>>> from django.forms import Textarea
>>> Form = modelform_factory(Book, form=BookForm, widgets={"title": Textarea()})
```

要包含的字段可以用 `fields` 和 `exclude` 关键字参数指定，也可以用 `ModelForm` 内部 `Meta` 类上对应的属性指定。请参阅 `ModelForm` 的[选择要使用的字段](#modelforms-selecting-fields)文档。

……或者为特定字段启用本地化：

```pycon
>>> Form = modelform_factory(Author, form=AuthorForm, localized_fields=["birth_date"])
```

## 模型表单集

**class models.BaseModelFormSet**

与[普通表单集](../formsets/index.md)一样，Django 提供了几个增强的表单集类，让配合 Django 模型工作更方便。我们沿用上面的 `Author` 模型：

```pycon
>>> from django.forms import modelformset_factory
>>> from myapp.models import Author
>>> AuthorFormSet = modelformset_factory(Author, fields=["name", "title"])
```

使用 `fields` 会把表单集限制为只使用给定的字段。另一种做法是采用“排除式”方法，指定要排除哪些字段：

```pycon
>>> AuthorFormSet = modelformset_factory(Author, exclude=["birth_date"])
```

这会创建一个能够处理 `Author` 模型相关数据的表单集。它的用法与普通表单集完全一样：

```pycon
>>> formset = AuthorFormSet()
>>> print(formset)
<input type="hidden" name="form-TOTAL_FORMS" value="1" id="id_form-TOTAL_FORMS"><input type="hidden" name="form-INITIAL_FORMS" value="0" id="id_form-INITIAL_FORMS"><input type="hidden" name="form-MIN_NUM_FORMS" value="0" id="id_form-MIN_NUM_FORMS"><input type="hidden" name="form-MAX_NUM_FORMS" value="1000" id="id_form-MAX_NUM_FORMS">
<div><label for="id_form-0-name">Name:</label><input id="id_form-0-name" type="text" name="form-0-name" maxlength="100"></div>
<div><label for="id_form-0-title">Title:</label><select name="form-0-title" id="id_form-0-title">
<option value="" selected>---------</option>
<option value="MR">Mr.</option>
<option value="MRS">Mrs.</option>
<option value="MS">Ms.</option>
</select><input type="hidden" name="form-0-id" id="id_form-0-id"></div>
```

> **注意**
>
> [`modelformset_factory()`](https://docs.djangoproject.com/en/6.1/ref/forms/models/#django.forms.models.modelformset_factory) 使用 [`formset_factory()`](https://docs.djangoproject.com/en/6.1/ref/forms/formsets/#django.forms.formsets.formset_factory) 来生成表单集。这意味着模型表单集是基本表单集的扩展，它知道如何与某个特定模型交互。

> **注意**
>
> 使用[多表继承](../../db/models/index.md#multi-table-inheritance)时，表单集工厂生成的表单会包含一个父链接字段（默认名为 `<parent_model_name>_ptr`），而不是 `id` 字段。

### 更改查询集

默认情况下，当你从模型创建表单集时，表单集使用的查询集会包含该模型中的所有对象（例如 `Author.objects.all()`）。你可以用 `queryset` 参数覆盖这一行为：

```pycon
>>> formset = AuthorFormSet(queryset=Author.objects.filter(name__startswith="O"))
```

另一种做法是创建一个子类，在 `__init__` 中设置 `self.queryset`：

```python
from django.forms import BaseModelFormSet
from myapp.models import Author

class BaseAuthorFormSet(BaseModelFormSet):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.queryset = Author.objects.filter(name__startswith="O")
```

然后，把你的 `BaseAuthorFormSet` 类传给工厂函数：

```pycon
>>> AuthorFormSet = modelformset_factory(
...     Author, fields=["name", "title"], formset=BaseAuthorFormSet
... )
```

如果你想返回一个不包含该模型*任何*既有实例的表单集，可以指定一个空的 QuerySet：

```pycon
>>> AuthorFormSet(queryset=Author.objects.none())
```

### 更改表单

默认情况下，当你使用 `modelformset_factory` 时，会使用 [`modelform_factory()`](https://docs.djangoproject.com/en/6.1/ref/forms/models/#django.forms.models.modelform_factory) 创建一个模型表单。指定一个自定义模型表单常常很有用。例如，你可以创建一个带自定义校验的自定义模型表单：

```python
class AuthorForm(forms.ModelForm):
    class Meta:
        model = Author
        fields = ["name", "title"]

    def clean_name(self):
        # custom validation for the name field
        ...
```

然后，把你的模型表单传给工厂函数：

```python
AuthorFormSet = modelformset_factory(Author, form=AuthorForm)
```

并不一定非要定义自定义模型表单。`modelformset_factory` 函数有几个参数会传递给 `modelform_factory`，下面会介绍它们。

### 用 `widgets` 指定表单中要使用的部件

使用 `widgets` 参数，你可以指定一个字典，为某个特定字段自定义 `ModelForm` 的部件类。它的工作方式与 `ModelForm` 内部 `Meta` 类上的 `widgets` 字典相同：

```pycon
>>> AuthorFormSet = modelformset_factory(
...     Author,
...     fields=["name", "title"],
...     widgets={"name": Textarea(attrs={"cols": 80, "rows": 20})},
... )
```

### 用 `localized_fields` 为字段启用本地化

使用 `localized_fields` 参数，你可以为表单中的字段启用本地化。

```python
>>> AuthorFormSet = modelformset_factory(
...     Author, fields=['name', 'title', 'birth_date'],
...     localized_fields=['birth_date'])
```

如果 `localized_fields` 被设为特殊值 `'__all__'`，所有字段都会被本地化。

### 提供初始值

与普通表单集一样，可以在实例化 [`modelformset_factory()`](https://docs.djangoproject.com/en/6.1/ref/forms/models/#django.forms.models.modelformset_factory) 返回的模型表单集类时指定 `initial` 参数，从而为表单集中的表单[指定初始数据](../formsets/index.md#formsets-initial-data)。不过，对于模型表单集，初始值只适用于额外的表单，也就是那些未绑定到既有模型实例的表单。如果 `initial` 的长度超过了额外表单的数量，多余的初始数据会被忽略。如果带初始值的额外表单没有被用户修改，它们不会被校验，也不会被保存。

### 保存表单集中的对象

与 `ModelForm` 一样，你可以把数据保存为模型对象。这通过表单集的 `save()` 方法完成：

```pycon
# Create a formset instance with POST data.
>>> formset = AuthorFormSet(request.POST)

# Assuming all is valid, save the data.
>>> instances = formset.save()
```

`save()` 方法返回已保存到数据库的实例。如果某个实例的数据在所绑定的数据中没有变化，该实例不会被保存到数据库，也不会包含在返回值中（上面的例子里是 `instances`）。

当表单中缺少某些字段时（例如因为它们被排除了），这些字段不会被 `save()` 方法设置。关于这一限制（普通模型表单也同样适用）的更多信息，见[选择要使用的字段](#selecting-the-fields-to-use)。

传入 `commit=False` 可以返回未保存的模型实例：

```pycon
# don't save to the database
>>> instances = formset.save(commit=False)
>>> for instance in instances:
...     # do something with instance
...     instance.save()
...
```

这让你能够在把实例保存到数据库之前给它们附加数据。如果你的表单集包含 `ManyToManyField`，你还需要调用 `formset.save_m2m()`，以确保多对多关系被正确保存。

调用 `save()` 之后，你的模型表单集会有三个新属性，包含表单集的变更：

**models.BaseModelFormSet.changed_objects**

**models.BaseModelFormSet.deleted_objects**

**models.BaseModelFormSet.new_objects**

### 限制可编辑对象的数量

与普通表单集一样，你可以用传给 [`modelformset_factory()`](https://docs.djangoproject.com/en/6.1/ref/forms/models/#django.forms.models.modelformset_factory) 的 `max_num` 和 `extra` 参数来限制显示的额外表单数量。

`max_num` 不会阻止既有对象被显示：

```pycon
>>> Author.objects.order_by("name")
<QuerySet [<Author: Charles Baudelaire>, <Author: Paul Verlaine>, <Author: Walt Whitman>]>

>>> AuthorFormSet = modelformset_factory(Author, fields=["name"], max_num=1)
>>> formset = AuthorFormSet(queryset=Author.objects.order_by("name"))
>>> [x.name for x in formset.get_queryset()]
['Charles Baudelaire', 'Paul Verlaine', 'Walt Whitman']
```

另外，`extra=0` 也不会阻止创建新的模型实例，因为你可以[用 JavaScript 添加额外的表单](../formsets/index.md#understanding-the-managementform)，或者发送额外的 POST 数据。关于如何阻止这种做法，见[防止创建新对象](#model-formsets-edit-only)。

如果 `max_num` 的值大于既有相关对象的数量，最多会向表单集添加 `extra` 个额外的空白表单，只要表单总数不超过 `max_num`：

```pycon
>>> AuthorFormSet = modelformset_factory(Author, fields=["name"], max_num=4, extra=2)
>>> formset = AuthorFormSet(queryset=Author.objects.order_by("name"))
>>> for form in formset:
...     print(form)
...
<div><label for="id_form-0-name">Name:</label><input id="id_form-0-name" type="text" name="form-0-name" value="Charles Baudelaire" maxlength="100"><input type="hidden" name="form-0-id" value="1" id="id_form-0-id"></div>
<div><label for="id_form-1-name">Name:</label><input id="id_form-1-name" type="text" name="form-1-name" value="Paul Verlaine" maxlength="100"><input type="hidden" name="form-1-id" value="3" id="id_form-1-id"></div>
<div><label for="id_form-2-name">Name:</label><input id="id_form-2-name" type="text" name="form-2-name" value="Walt Whitman" maxlength="100"><input type="hidden" name="form-2-id" value="2" id="id_form-2-id"></div>
<div><label for="id_form-3-name">Name:</label><input id="id_form-3-name" type="text" name="form-3-name" maxlength="100"><input type="hidden" name="form-3-id" id="id_form-3-id"></div>
```

`max_num` 值为 `None`（默认值）时，显示的表单数量会有一个很高的上限（1000）。实践中这等同于没有限制。

### 防止创建新对象

使用 `edit_only` 参数，你可以阻止创建任何新对象：

```pycon
>>> AuthorFormSet = modelformset_factory(
...     Author,
...     fields=["name", "title"],
...     edit_only=True,
... )
```

这里，表单集只会编辑既有的 `Author` 实例。不会创建或编辑任何其他对象。

### 在视图中使用模型表单集

模型表单集与表单集非常相似。假设我们想呈现一个用于编辑 `Author` 模型实例的表单集：

```python
from django.forms import modelformset_factory
from django.shortcuts import render
from myapp.models import Author

def manage_authors(request):
    AuthorFormSet = modelformset_factory(Author, fields=["name", "title"])
    if request.method == "POST":
        formset = AuthorFormSet(request.POST, request.FILES)
        if formset.is_valid():
            formset.save()
            # do something.
    else:
        formset = AuthorFormSet()
    return render(request, "manage_authors.html", {"formset": formset})
```

如你所见，模型表单集的视图逻辑与“普通”表单集的视图逻辑并没有本质区别。唯一的区别是我们调用 `formset.save()` 把数据保存到数据库。（这一点已在上面的[保存表单集中的对象](#saving-objects-in-the-formset)中描述过。）

### 在 `ModelFormSet` 上覆盖 `clean()`

与 `ModelForm` 一样，默认情况下 `ModelFormSet` 的 `clean()` 方法会校验表单集中的任何条目都不违反模型上的唯一性约束（`unique`、`unique_together` 或 `unique_for_date|month|year`）。如果你想覆盖 `ModelFormSet` 上的 `clean()` 方法又要保留这一校验，就必须调用父类的 `clean` 方法：

```python
from django.forms import BaseModelFormSet

class MyModelFormSet(BaseModelFormSet):
    def clean(self):
        super().clean()
        # example custom validation across forms in the formset
        for form in self.forms:
            # your custom formset validation
            ...
```

另请注意，当你执行到这一步时，每个 `Form` 对应的模型实例都已经被创建好了。仅修改 `form.cleaned_data` 中的值不足以影响被保存的值。如果你想在 `ModelFormSet.clean()` 中修改某个值，必须修改 `form.instance`：

```python
from django.forms import BaseModelFormSet

class MyModelFormSet(BaseModelFormSet):
    def clean(self):
        super().clean()

        for form in self.forms:
            name = form.cleaned_data["name"].upper()
            form.cleaned_data["name"] = name
            # update the instance value.
            form.instance.name = name
```

### 使用自定义查询集

如前所述，你可以覆盖模型表单集使用的默认查询集：

```python
from django.forms import modelformset_factory
from django.shortcuts import render
from myapp.models import Author

def manage_authors(request):
    AuthorFormSet = modelformset_factory(Author, fields=["name", "title"])
    queryset = Author.objects.filter(name__startswith="O")
    if request.method == "POST":
        formset = AuthorFormSet(
            request.POST,
            request.FILES,
            queryset=queryset,
        )
        if formset.is_valid():
            formset.save()
            # Do something.
    else:
        formset = AuthorFormSet(queryset=queryset)
    return render(request, "manage_authors.html", {"formset": formset})
```

注意，在这个例子中，我们在 `POST` 和 `GET` 两种情况下都传入了 `queryset` 参数。

### 在模板中使用表单集

在 Django 模板中渲染表单集有三种方式。

第一，你可以让表单集完成大部分工作：

```html+django
<form method="post">
    {{ formset }}
</form>
```

第二，你可以手动渲染表单集，但让表单自行处理：

```html+django
<form method="post">
    {{ formset.management_form }}
    {% for form in formset %}
        {{ form }}
    {% endfor %}
</form>
```

当你自己手动渲染表单时，务必如上所示渲染管理表单。见[管理表单文档](../formsets/index.md#understanding-the-managementform)。

第三，你可以手动渲染每个字段：

```html+django
<form method="post">
    {{ formset.management_form }}
    {% for form in formset %}
        {% for field in form %}
            {{ field.label_tag }} {{ field }}
        {% endfor %}
    {% endfor %}
</form>
```

如果你选择使用第三种方式，并且不用 `{% for %}` 循环遍历字段，就需要渲染主键字段。例如，如果你在渲染模型的 `name` 和 `age` 字段：

```html+django
<form method="post">
    {{ formset.management_form }}
    {% for form in formset %}
        {{ form.id }}
        <ul>
            <li>{{ form.name }}</li>
            <li>{{ form.age }}</li>
        </ul>
    {% endfor %}
</form>
```

注意我们如何需要显式渲染 `{{ form.id }}`。这确保模型表单集在 `POST` 情况下能正常工作。（此例假定主键名为 `id`。如果你显式定义了自己的主键且不叫 `id`，请确保它被渲染。）

## 内联表单集

**class models.BaseInlineFormSet**

内联表单集是建立在模型表单集之上的一个小抽象层。它们简化了通过外键处理相关对象的情形。假设你有以下两个模型：

```python
from django.db import models

class Author(models.Model):
    name = models.CharField(max_length=100)

class Book(models.Model):
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
```

如果你想创建一个能编辑属于某个特定作者的书目的表单集，可以这样做：

```pycon
>>> from django.forms import inlineformset_factory
>>> BookFormSet = inlineformset_factory(Author, Book, fields=["title"])
>>> author = Author.objects.get(name="Mike Royko")
>>> formset = BookFormSet(instance=author)
```

`BookFormSet` 的[前缀](../formsets/index.md#formset-prefix)是 `'book_set'`（`<model name>_set`）。如果 `Book` 指向 `Author` 的 `ForeignKey` 有 [`related_name`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ForeignKey.related_name)，则改用那个。

> **注意**
>
> [`inlineformset_factory()`](https://docs.djangoproject.com/en/6.1/ref/forms/models/#django.forms.models.inlineformset_factory) 使用 [`modelformset_factory()`](https://docs.djangoproject.com/en/6.1/ref/forms/models/#django.forms.models.modelformset_factory)，并把 `can_delete=True` 标记。

> **另见**
>
> [手动渲染 can_delete 和 can_order](../formsets/index.md#manually-rendered-can-delete-and-can-order)。

### 在 `InlineFormSet` 上覆盖方法

在 `InlineFormSet` 上覆盖方法时，你应当子类化 [`BaseInlineFormSet`](#django.forms.models.BaseInlineFormSet)，而不是 [`BaseModelFormSet`](#django.forms.models.BaseModelFormSet)。

例如，如果你想覆盖 `clean()`：

```python
from django.forms import BaseInlineFormSet

class CustomInlineFormSet(BaseInlineFormSet):
    def clean(self):
        super().clean()
        # example custom validation across forms in the formset
        for form in self.forms:
            # your custom formset validation
            ...
```

另见[在 ModelFormSet 上覆盖 clean()](#model-formsets-overriding-clean)。

然后在你创建内联表单集时，传入可选参数 `formset`：

```pycon
>>> from django.forms import inlineformset_factory
>>> BookFormSet = inlineformset_factory(
...     Author, Book, fields=["title"], formset=CustomInlineFormSet
... )
>>> author = Author.objects.get(name="Mike Royko")
>>> formset = BookFormSet(instance=author)
```

### 指向同一模型的多个外键

如果你的模型包含指向同一模型的多个外键，你需要用 `fk_name` 手动消除歧义。例如，考虑以下模型：

```python
class Friendship(models.Model):
    from_friend = models.ForeignKey(
        Friend,
        on_delete=models.CASCADE,
        related_name="from_friends",
    )
    to_friend = models.ForeignKey(
        Friend,
        on_delete=models.CASCADE,
        related_name="friends",
    )
    length_in_months = models.IntegerField()
```

要解决这个问题，你可以把 `fk_name` 传给 [`inlineformset_factory()`](https://docs.djangoproject.com/en/6.1/ref/forms/models/#django.forms.models.inlineformset_factory)：

```pycon
>>> FriendshipFormSet = inlineformset_factory(
...     Friend, Friendship, fk_name="from_friend", fields=["to_friend", "length_in_months"]
... )
```

### 在视图中使用内联表单集

你可能想提供一个视图，让用户可以编辑某个模型的相关对象。做法如下：

```python
def manage_books(request, author_id):
    author = Author.objects.get(pk=author_id)
    BookInlineFormSet = inlineformset_factory(Author, Book, fields=["title"])
    if request.method == "POST":
        formset = BookInlineFormSet(request.POST, request.FILES, instance=author)
        if formset.is_valid():
            formset.save()
            # Do something. Should generally end with a redirect. For example:
            return HttpResponseRedirect(author.get_absolute_url())
    else:
        formset = BookInlineFormSet(instance=author)
    return render(request, "manage_books.html", {"formset": formset})
```

注意我们如何在 `POST` 和 `GET` 两种情况下都传入 `instance`。

### 指定内联表单中要使用的部件

`inlineformset_factory` 使用 `modelformset_factory`，并把它的绝大多数参数传给 `modelformset_factory`。这意味着你可以用 `widgets` 参数，用法与把它传给 `modelformset_factory` 基本相同。见上文的[用 widgets 指定表单中要使用的部件](#specifying-widgets-to-use-in-the-form-with-widgets)。
