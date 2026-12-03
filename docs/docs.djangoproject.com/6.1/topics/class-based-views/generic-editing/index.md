---
source_url: https://docs.djangoproject.com/en/6.1/topics/class-based-views/generic-editing/
source_hash: sha256:0d7ca4e570dd721a5ea37b50384414523f2750629eb9a3cbaff2a28bb1bdc87a
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# 用基于类的视图处理表单

表单处理通常有 3 条路径：

- 初始 GET（空白表单或预填表单）
- 带无效数据的 POST（通常是重新显示带错误的表单）
- 带有效数据的 POST（处理数据，通常会重定向）

自己实现这一点往往会产生大量重复的样板代码（参见[在视图中使用表单](../../forms/index.md#using-a-form-in-a-view)）。为了帮助避免这种情况，Django 提供了一组用于表单处理的通用基于类的视图。

## 基本表单

给定一个联系表单：

**forms.py**

```python
from django import forms

class ContactForm(forms.Form):
    name = forms.CharField()
    message = forms.CharField(widget=forms.Textarea)

    def send_email(self):
        # send email using the self.cleaned_data dictionary
        pass
```

视图可以用 `FormView` 来构建：

**views.py**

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

注意：

- FormView 继承自 [`TemplateResponseMixin`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-simple/#django.views.generic.base.TemplateResponseMixin)，所以这里可以使用 [`template_name`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-simple/#django.views.generic.base.TemplateResponseMixin.template_name)。
- [`form_valid()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-editing/#django.views.generic.edit.FormMixin.form_valid) 的默认实现只是重定向到 [`success_url`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-editing/#django.views.generic.edit.FormMixin.success_url)。

## 模型表单

通用视图在处理模型时才真正大放异彩。只要这些通用视图能确定该用哪个模型类，它们就会自动创建一个 [`ModelForm`](../../forms/modelforms/index.md#django.forms.ModelForm)：

- 如果给出了 [`model`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-editing/#django.views.generic.edit.ModelFormMixin.model) 属性，就会使用该模型类。
- 如果 [`get_object()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-single-object/#django.views.generic.detail.SingleObjectMixin.get_object) 返回一个对象，就会使用该对象的类。
- 如果给出了 [`queryset`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-single-object/#django.views.generic.detail.SingleObjectMixin.queryset)，就会使用该查询集对应的模型。

模型表单视图提供了一个会自动保存模型的 [`form_valid()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-editing/#django.views.generic.edit.ModelFormMixin.form_valid) 实现。如果你有特殊需求，可以覆盖它；示例见下文。

你甚至不需要为 [`CreateView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/generic-editing/#django.views.generic.edit.CreateView) 或 [`UpdateView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/generic-editing/#django.views.generic.edit.UpdateView) 提供 `success_url`——如果模型对象上有 [`get_absolute_url()`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model.get_absolute_url)，它们会使用它。

如果你想使用自定义的 [`ModelForm`](../../forms/modelforms/index.md#django.forms.ModelForm)（例如添加额外的校验），请在视图上设置 [`form_class`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-editing/#django.views.generic.edit.FormMixin.form_class)。

> **注意**
>
> 指定自定义表单类时，你仍然必须指定模型，即使 [`form_class`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-editing/#django.views.generic.edit.FormMixin.form_class) 可能就是一个 [`ModelForm`](../../forms/modelforms/index.md#django.forms.ModelForm)。

首先我们需要给 `Author` 类添加 [`get_absolute_url()`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model.get_absolute_url)：

**models.py**

```python
from django.db import models
from django.urls import reverse

class Author(models.Model):
    name = models.CharField(max_length=200)

    def get_absolute_url(self):
        return reverse("author-detail", kwargs={"pk": self.pk})
```

然后我们就可以用 [`CreateView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/flattened-index/#CreateView) 及其同类来完成实际工作。注意这里我们只是在配置基于类的通用视图；我们自己不必写任何逻辑：

**views.py**

```python
from django.urls import reverse_lazy
from django.views.generic.edit import CreateView, DeleteView, UpdateView
from myapp.models import Author

class AuthorCreateView(CreateView):
    model = Author
    fields = ["name"]

class AuthorUpdateView(UpdateView):
    model = Author
    fields = ["name"]

class AuthorDeleteView(DeleteView):
    model = Author
    success_url = reverse_lazy("author-list")
```

> **注意**
>
> 我们必须使用 [`reverse_lazy()`](https://docs.djangoproject.com/en/6.1/ref/urlresolvers/#django.urls.reverse_lazy) 而不是 `reverse()`，因为在导入该文件时 urls 还没有加载。

`fields` 属性的工作方式与 [`ModelForm`](../../forms/modelforms/index.md#django.forms.ModelForm) 内部 `Meta` 类上的 `fields` 属性相同。除非你以其他方式定义表单类，否则这个属性是必需的，若没有设置，视图会抛出 [`ImproperlyConfigured`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.core.exceptions.ImproperlyConfigured) 异常。

如果你同时指定了 [`fields`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-editing/#django.views.generic.edit.ModelFormMixin.fields) 和 [`form_class`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-editing/#django.views.generic.edit.FormMixin.form_class) 两个属性，会抛出 [`ImproperlyConfigured`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.core.exceptions.ImproperlyConfigured) 异常。

最后，我们把这两个新视图挂到 URLconf 中：

**urls.py**

```python
from django.urls import path
from myapp.views import AuthorCreateView, AuthorDeleteView, AuthorUpdateView

urlpatterns = [
    # ...
    path("author/add/", AuthorCreateView.as_view(), name="author-add"),
    path("author/<int:pk>/", AuthorUpdateView.as_view(), name="author-update"),
    path("author/<int:pk>/delete/", AuthorDeleteView.as_view(), name="author-delete"),
]
```

> **注意**
>
> 这些视图继承 [`SingleObjectTemplateResponseMixin`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-single-object/#django.views.generic.detail.SingleObjectTemplateResponseMixin)，它使用 [`template_name_suffix`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-single-object/#django.views.generic.detail.SingleObjectTemplateResponseMixin.template_name_suffix) 基于模型来构造 [`template_name`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-simple/#django.views.generic.base.TemplateResponseMixin.template_name)。
>
> 在这个例子中：
>
> - [`CreateView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/flattened-index/#CreateView) 和 [`UpdateView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/flattened-index/#UpdateView) 使用 `myapp/author_form.html`
> - [`DeleteView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/flattened-index/#DeleteView) 使用 `myapp/author_confirm_delete.html`
>
> 如果你希望为 [`CreateView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/flattened-index/#CreateView) 和 [`UpdateView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/flattened-index/#UpdateView) 使用不同的模板，可以在视图类上设置 [`template_name`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-simple/#django.views.generic.base.TemplateResponseMixin.template_name) 或 [`template_name_suffix`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-single-object/#django.views.generic.detail.SingleObjectTemplateResponseMixin.template_name_suffix)。

## 模型与 `request.user`

要用 [`CreateView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/flattened-index/#CreateView) 跟踪创建对象的是哪个用户，你可以用一个自定义的 [`ModelForm`](../../forms/modelforms/index.md#django.forms.ModelForm) 来实现。首先，给模型添加外键关系：

**models.py**

```python
from django.contrib.auth.models import User
from django.db import models

class Author(models.Model):
    name = models.CharField(max_length=200)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)

    # ...
```

在视图中，确保不要把 `created_by` 包含在要编辑的字段列表里，并覆盖 [`form_valid()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-editing/#django.views.generic.edit.ModelFormMixin.form_valid) 来添加用户：

**views.py**

```python
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic.edit import CreateView
from myapp.models import Author

class AuthorCreateView(LoginRequiredMixin, CreateView):
    model = Author
    fields = ["name"]

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)
```

[`LoginRequiredMixin`](../../auth/default/index.md#django.contrib.auth.mixins.LoginRequiredMixin) 会阻止未登录用户访问该表单。如果你省略了它，就需要在 [`form_valid()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-editing/#django.views.generic.edit.ModelFormMixin.form_valid) 中处理未授权用户。

## 内容协商示例

下面是一个例子，展示如何实现一个既能配合基于 API 的工作流、也能处理“普通”表单 POST 的表单：

```python
from django.http import JsonResponse
from django.views.generic.edit import CreateView
from myapp.models import Author

class JsonableResponseMixin:
    """
    Mixin to add JSON support to a form.
    Must be used with an object-based FormView (e.g. CreateView)
    """

    def form_invalid(self, form):
        response = super().form_invalid(form)
        if self.request.accepts("text/html"):
            return response
        else:
            return JsonResponse(form.errors, status=400)

    def form_valid(self, form):
        # We make sure to call the parent's form_valid() method because
        # it might do some processing (in the case of CreateView, it will
        # call form.save() for example).
        response = super().form_valid(form)
        if self.request.accepts("text/html"):
            return response
        else:
            data = {
                "pk": self.object.pk,
            }
            return JsonResponse(data)

class AuthorCreateView(JsonableResponseMixin, CreateView):
    model = Author
    fields = ["name"]
```

上面的例子假定只要客户端支持 `text/html`，它们就会优先选择它。然而，这并不总是成立。在请求 `.css` 文件时，许多浏览器会发送 `Accept: text/css,*/*;q=0.1` 头，表示它们更偏好 CSS，但别的什么也都可以。这意味着 `request.accepts("text/html")` 会返回 `True`。

要考虑到客户端的偏好来确定正确的格式，请使用 [`django.http.HttpRequest.get_preferred_type()`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest.get_preferred_type)：

```python
class JsonableResponseMixin:
    """
    Mixin to add JSON support to a form.
    Must be used with an object-based FormView (e.g. CreateView).
    """

    accepted_media_types = ["text/html", "application/json"]

    def dispatch(self, request, *args, **kwargs):
        if request.get_preferred_type(self.accepted_media_types) is None:
            # No format in common.
            return HttpResponse(
                status_code=406, headers={"Accept": ",".join(self.accepted_media_types)}
            )

        return super().dispatch(request, *args, **kwargs)

    def form_invalid(self, form):
        response = super().form_invalid(form)
        accepted_type = self.request.get_preferred_type(self.accepted_media_types)
        if accepted_type == "text/html":
            return response
        elif accepted_type == "application/json":
            return JsonResponse(form.errors, status=400)

    def form_valid(self, form):
        # We make sure to call the parent's form_valid() method because
        # it might do some processing (in the case of CreateView, it will
        # call form.save() for example).
        response = super().form_valid(form)
        accepted_type = self.request.get_preferred_type(self.accepted_media_types)
        if accepted_type == "text/html":
            return response
        elif accepted_type == "application/json":
            data = {
                "pk": self.object.pk,
            }
            return JsonResponse(data)
```
