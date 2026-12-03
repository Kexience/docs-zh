---
source_url: https://docs.djangoproject.com/en/6.1/ref/class-based-views/generic-editing/
source_hash: sha256:a7a4810343e5a24c48fedb5d12b412bfbef00b315b06c5a59db33e22e664c385
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 通用编辑视图

本页介绍以下视图，它们为编辑内容提供基础：

- [`django.views.generic.edit.FormView`](#django.views.generic.edit.FormView)
- [`django.views.generic.edit.CreateView`](#django.views.generic.edit.CreateView)
- [`django.views.generic.edit.UpdateView`](#django.views.generic.edit.UpdateView)
- [`django.views.generic.edit.DeleteView`](#django.views.generic.edit.DeleteView)

> **参见**
>
> [messages 框架](https://docs.djangoproject.com/en/6.1/ref/contrib/messages/)包含 [`SuccessMessageMixin`](https://docs.djangoproject.com/en/6.1/ref/contrib/messages/#django.contrib.messages.views.SuccessMessageMixin)，它便于展示表单成功提交的消息。

> **说明**
>
> 本页中有些示例假定已在 `myapp/models.py` 中定义了如下 `Author` 模型：
>
> ```python
> from django.db import models
> from django.urls import reverse
>
>
> class Author(models.Model):
>     name = models.CharField(max_length=200)
>
>     def get_absolute_url(self):
>         return reverse("author-detail", kwargs={"pk": self.pk})
> ```

## `FormView`

**class django.views.generic.edit.FormView**

一个显示表单的视图。出错时，带着验证错误重新显示表单；成功时，重定向到新的 URL。

**祖先类（MRO）**

此视图从以下视图继承方法和属性：

- [`django.views.generic.base.TemplateResponseMixin`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin)
- [`django.views.generic.edit.BaseFormView`](#django.views.generic.edit.BaseFormView)
- [`django.views.generic.edit.FormMixin`](../mixins-editing/index.md#django.views.generic.edit.FormMixin)
- [`django.views.generic.edit.ProcessFormView`](../mixins-editing/index.md#django.views.generic.edit.ProcessFormView)
- [`django.views.generic.base.View`](../base/index.md#django.views.generic.base.View)

**示例 myapp/forms.py**：

```python
from django import forms

class ContactForm(forms.Form):
    name = forms.CharField()
    message = forms.CharField(widget=forms.Textarea)

    def send_email(self):
        # send email using the self.cleaned_data dictionary
        pass
```

**示例 myapp/views.py**：

```python
from myapp.forms import ContactForm
from django.views.generic.edit import FormView

class ContactFormView(FormView):
    template_name = "contact.html"
    form_class = ContactForm
    success_url = "/thanks/"

    def form_valid(self, form):
        # This method is called when valid form data has been POSTed.
        # It should return an HttpResponse.
        form.send_email()
        return super().form_valid(form)
```

**示例 myapp/contact.html**：

```html+django
<form method="post">{% csrf_token %}
    {{ form.as_p }}
    <input type="submit" value="Send message">
</form>
```

**class django.views.generic.edit.BaseFormView**

用于显示表单的基视图。它不打算被直接使用，而是作为 [`django.views.generic.edit.FormView`](#django.views.generic.edit.FormView) 或其他显示表单的视图的父类。

**祖先类（MRO）**

此视图从以下视图继承方法和属性：

- [`django.views.generic.edit.FormMixin`](../mixins-editing/index.md#django.views.generic.edit.FormMixin)
- [`django.views.generic.edit.ProcessFormView`](../mixins-editing/index.md#django.views.generic.edit.ProcessFormView)

## `CreateView`

**class django.views.generic.edit.CreateView**

一个显示用于创建对象的表单的视图，会带着验证错误（如果有的话）重新显示表单，并保存对象。

**祖先类（MRO）**

此视图从以下视图继承方法和属性：

- [`django.views.generic.detail.SingleObjectTemplateResponseMixin`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectTemplateResponseMixin)
- [`django.views.generic.base.TemplateResponseMixin`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin)
- [`django.views.generic.edit.BaseCreateView`](#django.views.generic.edit.BaseCreateView)
- [`django.views.generic.edit.ModelFormMixin`](../mixins-editing/index.md#django.views.generic.edit.ModelFormMixin)
- [`django.views.generic.edit.FormMixin`](../mixins-editing/index.md#django.views.generic.edit.FormMixin)
- [`django.views.generic.detail.SingleObjectMixin`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin)
- [`django.views.generic.edit.ProcessFormView`](../mixins-editing/index.md#django.views.generic.edit.ProcessFormView)
- [`django.views.generic.base.View`](../base/index.md#django.views.generic.base.View)

**属性**

**template_name_suffix**

响应 `GET` 请求而显示的 `CreateView` 页面使用后缀为 `'_form'` 的 `template_name_suffix`。例如，为示例 `Author` 模型创建对象的视图把该属性改为 `'_create_form'`，会使默认的 `template_name` 为 `'myapp/author_create_form.html'`。

**object**

使用 `CreateView` 时你可以访问 `self.object`，它是正在被创建的对象。如果对象尚未创建，该值为 `None`。

**示例 myapp/views.py**：

```python
from django.views.generic.edit import CreateView
from myapp.models import Author

class AuthorCreateView(CreateView):
    model = Author
    fields = ["name"]
```

**示例 myapp/author_form.html**：

```html+django
<form method="post">{% csrf_token %}
    {{ form.as_p }}
    <input type="submit" value="Save">
</form>
```

**class django.views.generic.edit.BaseCreateView**

用于创建新对象实例的基视图。它不打算被直接使用，而是作为 [`django.views.generic.edit.CreateView`](#django.views.generic.edit.CreateView) 的父类。

**祖先类（MRO）**

此视图从以下视图继承方法和属性：

- [`django.views.generic.edit.ModelFormMixin`](../mixins-editing/index.md#django.views.generic.edit.ModelFormMixin)
- [`django.views.generic.edit.ProcessFormView`](../mixins-editing/index.md#django.views.generic.edit.ProcessFormView)

**方法**

**get(*request*, **args*, ***kwargs*)**

把当前对象实例（`self.object`）设为 `None`。

**post(*request*, **args*, ***kwargs*)**

把当前对象实例（`self.object`）设为 `None`。

## `UpdateView`

**class django.views.generic.edit.UpdateView**

一个显示用于编辑已有对象的表单的视图，会带着验证错误（如果有的话）重新显示表单，并保存对对象的更改。它使用根据对象模型类自动生成的表单（除非手动指定表单类）。

**祖先类（MRO）**

此视图从以下视图继承方法和属性：

- [`django.views.generic.detail.SingleObjectTemplateResponseMixin`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectTemplateResponseMixin)
- [`django.views.generic.base.TemplateResponseMixin`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin)
- [`django.views.generic.edit.BaseUpdateView`](#django.views.generic.edit.BaseUpdateView)
- [`django.views.generic.edit.ModelFormMixin`](../mixins-editing/index.md#django.views.generic.edit.ModelFormMixin)
- [`django.views.generic.edit.FormMixin`](../mixins-editing/index.md#django.views.generic.edit.FormMixin)
- [`django.views.generic.detail.SingleObjectMixin`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin)
- [`django.views.generic.edit.ProcessFormView`](../mixins-editing/index.md#django.views.generic.edit.ProcessFormView)
- [`django.views.generic.base.View`](../base/index.md#django.views.generic.base.View)

**属性**

**template_name_suffix**

响应 `GET` 请求而显示的 `UpdateView` 页面使用后缀为 `'_form'` 的 `template_name_suffix`。例如，为示例 `Author` 模型更新对象的视图把该属性改为 `'_update_form'`，会使默认的 `template_name` 为 `'myapp/author_update_form.html'`。

**object**

使用 `UpdateView` 时你可以访问 `self.object`，它是正在被更新的对象。

**示例 myapp/views.py**：

```python
from django.views.generic.edit import UpdateView
from myapp.models import Author

class AuthorUpdateView(UpdateView):
    model = Author
    fields = ["name"]
    template_name_suffix = "_update_form"
```

**示例 myapp/author_update_form.html**：

```html+django
<form method="post">{% csrf_token %}
    {{ form.as_p }}
    <input type="submit" value="Update">
</form>
```

**class django.views.generic.edit.BaseUpdateView**

用于更新已有对象实例的基视图。它不打算被直接使用，而是作为 [`django.views.generic.edit.UpdateView`](#django.views.generic.edit.UpdateView) 的父类。

**祖先类（MRO）**

此视图从以下视图继承方法和属性：

- [`django.views.generic.edit.ModelFormMixin`](../mixins-editing/index.md#django.views.generic.edit.ModelFormMixin)
- [`django.views.generic.edit.ProcessFormView`](../mixins-editing/index.md#django.views.generic.edit.ProcessFormView)

**方法**

**get(*request*, **args*, ***kwargs*)**

设置当前对象实例（`self.object`）。

**post(*request*, **args*, ***kwargs*)**

设置当前对象实例（`self.object`）。

## `DeleteView`

**class django.views.generic.edit.DeleteView**

一个显示确认页面并删除已有对象的视图。只有请求方法是 `POST` 时才会删除给定的对象。如果通过 `GET` 获取此视图，它将显示一个确认页面，该页面应包含一个向同一 URL 发送 POST 的表单。

**祖先类（MRO）**

此视图从以下视图继承方法和属性：

- [`django.views.generic.detail.SingleObjectTemplateResponseMixin`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectTemplateResponseMixin)
- [`django.views.generic.base.TemplateResponseMixin`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin)
- [`django.views.generic.edit.BaseDeleteView`](#django.views.generic.edit.BaseDeleteView)
- [`django.views.generic.edit.DeletionMixin`](../mixins-editing/index.md#django.views.generic.edit.DeletionMixin)
- [`django.views.generic.edit.FormMixin`](../mixins-editing/index.md#django.views.generic.edit.FormMixin)
- [`django.views.generic.base.ContextMixin`](../mixins-simple/index.md#django.views.generic.base.ContextMixin)
- [`django.views.generic.detail.BaseDetailView`](../generic-display/index.md#django.views.generic.detail.BaseDetailView)
- [`django.views.generic.detail.SingleObjectMixin`](../mixins-single-object/index.md#django.views.generic.detail.SingleObjectMixin)
- [`django.views.generic.base.View`](../base/index.md#django.views.generic.base.View)

**属性**

**form_class**

继承自 [`BaseDeleteView`](#django.views.generic.edit.BaseDeleteView)。用于确认请求的表单类。默认是 [`django.forms.Form`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.Form)，结果是一个始终有效的空表单。

通过提供你自己的 `Form` 子类，可以添加额外要求，例如一个确认复选框。

**template_name_suffix**

响应 `GET` 请求而显示的 `DeleteView` 页面使用后缀为 `'_confirm_delete'` 的 `template_name_suffix`。例如，为示例 `Author` 模型删除对象的视图把该属性改为 `'_check_delete'`，会使默认的 `template_name` 为 `'myapp/author_check_delete.html'`。

**示例 myapp/views.py**：

```python
from django.urls import reverse_lazy
from django.views.generic.edit import DeleteView
from myapp.models import Author

class AuthorDeleteView(DeleteView):
    model = Author
    success_url = reverse_lazy("author-list")
```

**示例 myapp/author_confirm_delete.html**：

```html+django
<form method="post">{% csrf_token %}
    <p>Are you sure you want to delete "{{ object }}"?</p>
    {{ form }}
    <input type="submit" value="Confirm">
</form>
```

**class django.views.generic.edit.BaseDeleteView**

用于删除对象实例的基视图。它不打算被直接使用，而是作为 [`django.views.generic.edit.DeleteView`](#django.views.generic.edit.DeleteView) 的父类。

**祖先类（MRO）**

此视图从以下视图继承方法和属性：

- [`django.views.generic.edit.DeletionMixin`](../mixins-editing/index.md#django.views.generic.edit.DeletionMixin)
- [`django.views.generic.edit.FormMixin`](../mixins-editing/index.md#django.views.generic.edit.FormMixin)
- [`django.views.generic.detail.BaseDetailView`](../generic-display/index.md#django.views.generic.detail.BaseDetailView)
