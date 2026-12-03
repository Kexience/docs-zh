---
source_url: https://docs.djangoproject.com/en/6.1/topics/forms/
source_hash: sha256:39bcaa75430eceae2938df20805dae5fb8b60e101ba505170ef0aa58926f437b
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 使用表单

> **关于本文档**
>
> 本文档介绍 Web 表单的基础知识以及在 Django 中如何处理它们。关于表单 API 中特定领域的更详细介绍，参见[表单 API](https://docs.djangoproject.com/en/6.1/ref/forms/api/)、[表单字段](https://docs.djangoproject.com/en/6.1/ref/forms/fields/)和[表单与字段验证](https://docs.djangoproject.com/en/6.1/ref/forms/validation/)。

除非你打算构建只是发布内容、不接受访客输入的网站和应用程序，否则你就需要理解并使用表单。

Django 提供了一系列工具和库，帮助你构建接受站点访客输入的表单，然后处理并响应这些输入。

## HTML 表单

在 HTML 中，表单是 `<form>...</form>` 内部的一组元素，它们让访客可以执行诸如输入文本、选择选项、操作对象或控件等操作，然后把这些信息发送回服务器。

这些表单界面元素中，有些——文本输入框或复选框——是 HTML 本身内置的。其他的则复杂得多；弹出日期选择器、允许你移动滑块或操作控件的界面，通常除了 HTML 表单的 `<input>` 元素外，还会使用 JavaScript 和 CSS 来实现这些效果。

除了 `<input>` 元素，表单还必须指定两件事：

- *在哪里*：用户输入对应的数据应返回到的 URL
- *如何*：数据应以何种 HTTP 方法返回

例如，Django 管理后台的登录表单包含多个 `<input>` 元素：一个 `type="text"` 的用于用户名，一个 `type="password"` 的用于 password，还有一个 `type="submit"` 的用于“登录”按钮。它还包含一些用户看不到的隐藏文本字段，Django 用它们来确定下一步做什么。

它还告诉浏览器，表单数据应发送到 `<form>` 的 `action` 属性所指定的 URL——`/admin/`，并且应使用 `method` 属性所指定的 HTTP 机制——`post` 来发送。

当 `<input type="submit" value="Log in">` 元素被触发时，数据会被返回给 `/admin/`。

### `GET` 和 `POST`

处理表单时，`GET` 和 `POST` 是唯一应使用的 HTTP 方法。

Django 的登录表单使用 `POST` 方法返回，浏览器会把表单数据打包、编码以便传输、发送给服务器，然后接收返回的响应。

相比之下，`GET` 会把提交的数据打包成一个字符串，并用它来组成 URL。该 URL 既包含数据必须发送到的地址，也包含数据的键和值。如果你在 Django 文档中进行搜索，就能看到这一过程实际发生：它会生成形如 `https://docs.djangoproject.com/search/?q=forms&release=1` 的 URL。

`GET` 和 `POST` 通常用于不同的目的。

任何可能被用于改变系统状态的请求——例如会在数据库中做出更改的请求——都应使用 `POST`。`GET` 只应用于不影响系统状态的请求。

`GET` 也不适合用于 password 表单，因为 password 会出现在 URL 中，从而也以纯文本形式出现在浏览器历史和服务器日志中。它也不适合用于大量数据，或诸如图像之类的二进制数据。对管理表单使用 `GET` 请求的 Web 应用程序存在安全风险：攻击者很容易仿造表单的请求，以获取系统敏感部分的访问权限。`POST` 与 Django 的 [CSRF 防护](https://docs.djangoproject.com/en/6.1/ref/csrf/)等其他保护措施配合，可以提供对访问更多的控制。

另一方面，`GET` 适合用于网页搜索表单之类的东西，因为表示 `GET` 请求的 URL 可以很容易地被加入书签、分享或重新提交。

## Django 在表单中的角色

处理表单是一件复杂的事情。想想 Django 的管理后台：可能需要把多种不同类型的众多数据准备好以便在表单中显示、渲染为 HTML、用便捷的界面进行编辑、返回给服务器、验证并清理，然后保存或传递出去做进一步处理。

Django 的表单功能可以简化和自动化这项工作的大部分，而且比大多数程序员自己编写的代码更安全。

Django 处理表单工作涉及的三个不同部分：

- 准备并重组数据，使其可供渲染
- 为数据创建 HTML 表单
- 接收并处理来自客户端的已提交表单和数据

*有可能*编写手动完成所有这些工作的代码，但 Django 可以替你处理这一切。

> **有社区维护的解决方案！**
>
> Django 拥有活跃的生态系统。[社区生态](https://www.djangoproject.com/community/ecosystem/#forms-views)页面重点介绍了一些用于定制表单渲染方式的解决方案。Django Packages 的[表单网格](https://djangopackages.org/grids/g/forms/)为你提供了更多选择！

## Django 中的表单

我们已经简要描述了 HTML 表单，但 HTML 的 `<form>` 只是所需机制的一部分。

在 Web 应用程序的语境中，“表单”可能指的是那个 HTML `<form>`，或者指生成它的 Django [`Form`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.Form)，或者指提交后返回的结构化数据，或者指这些部分端到端协作的整体。

### Django 的 [`Form`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.Form) 类

这个组件系统的核心是 Django 的 [`Form`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.Form) 类。就像 Django 模型描述对象的逻辑结构、它的行为以及它的各个部分如何呈现给我们一样，[`Form`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.Form) 类描述一个表单，并决定它如何工作以及如何显示。

与模型类的字段映射到数据库字段类似，表单类的字段映射到 HTML 表单的 `<input>` 元素。（[`ModelForm`](modelforms/index.md#django.forms.ModelForm) 通过 [`Form`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.Form) 把模型类的字段映射到 HTML 表单的 `<input>` 元素；Django 管理后台正是以此为基础的。）

表单的字段本身也是类；它们管理表单数据，并在表单提交时执行验证。[`DateField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.DateField) 和 [`FileField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.FileField) 处理非常不同类型的数据，必须对数据做不同的事情。

表单字段在浏览器中向用户呈现为一个 HTML“控件”——一部分用户界面机制。每种字段类型都有一个合适的默认[控件类](https://docs.djangoproject.com/en/6.1/ref/forms/widgets/)，但这些都可以根据需要被覆盖。

### 实例化、处理和渲染表单

在 Django 中渲染对象时，我们通常：

1. 在视图中获取它（例如从数据库中取出）
2. 把它传给模板上下文
3. 使用模板变量把它展开为 HTML 标记

在模板中渲染表单所做的几乎与渲染任何其他类型的对象相同，但有一些关键区别。

对于一个不包含任何数据的模型实例，在模板中对它做任何事很少有、甚至从不会有意义。另一方面，渲染一个未填充的表单则完全合理——这正是我们希望让用户来填充它时所做的事情。

因此，当我们在视图中处理模型实例时，通常会从数据库中取出它。当我们处理表单时，通常会在视图中实例化它。

实例化表单时，我们可以选择让它为空，或者预先填充它，例如用：

- 来自已保存模型实例的数据（如编辑用的管理表单那样）
- 我们从其他来源整理的数据
- 从之前一次 HTML 表单提交中收到的数据

最后一种情况最有趣，因为正是它使得用户不仅能够阅读网站，还能够向网站发送信息。

## 构建一个表单

### 需要完成的工作

假设你想在网站上创建一个简单的表单，以获取用户的名字。你的模板里需要有类似这样的内容：

```html+django
<form action="/your-name/" method="post">
    <label for="your_name">Your name: </label>
    <input id="your_name" type="text" name="your_name" value="{{ current_name }}">
    <input type="submit" value="OK">
</form>
```

这会告诉浏览器使用 `POST` 方法把表单数据返回到 URL `/your-name/`。它将显示一个标有“Your name:”的文本字段，以及一个标有“OK”的按钮。如果模板上下文包含 `current_name` 变量，就用它来预填 `your_name` 字段。

你还需要一个视图来渲染包含该 HTML 表单的模板，并能按需提供 `current_name` 字段。

表单提交时，发送到服务器的 `POST` 请求将包含表单数据。

现在你还需要一个与 `/your-name/` URL 对应的视图，它会在请求中找到合适的键/值对，然后处理它们。

这是一个非常简单的表单。在实践中，表单可能包含几十甚至几百个字段，其中许多可能需要预填充，而且我们可能预期用户要经历几次编辑—提交的循环才能完成操作。

我们可能要求在表单提交之前就在浏览器中执行某些验证；我们可能想使用复杂得多的字段，让用户可以做诸如从日历中挑选日期之类的事情。

此时，让 Django 替我们完成大部分工作要容易得多。

### 在 Django 中构建表单

#### [`Form`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.Form) 类

我们已经知道希望 HTML 表单长什么样。在 Django 中的起点是这样的：

**forms.py**

```python
from django import forms

class NameForm(forms.Form):
    your_name = forms.CharField(label="Your name", max_length=100)
```

这定义了一个只有一个字段（`your_name`）的 [`Form`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.Form) 类。我们为该字段指定了一个对人类友好的标签，它会在渲染时出现在 `<label>` 中（不过在本例中，我们指定的 [`label`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.Field.label) 实际上与省略它时自动生成的标签相同）。

该字段允许的最大长度由 [`max_length`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.CharField.max_length) 定义。这做了两件事。它在 HTML `<input>` 上放置了 `maxlength="100"`（这样浏览器就应当首先阻止用户输入超过该数量的字符）。它还意味着当 Django 从浏览器收到表单时，会验证数据的长度。

[`Form`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.Form) 实例有一个 [`is_valid()`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.Form.is_valid) 方法，它会为所有字段运行验证例程。调用此方法时，如果所有字段都包含有效数据，它将：

- 返回 `True`
- 把表单的数据放入其 [`cleaned_data`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.Form.cleaned_data) 属性。

整个表单首次渲染时看起来会像这样：

```html+django
<label for="your_name">Your name: </label>
<input id="your_name" type="text" name="your_name" maxlength="100" required>
```

请注意，它**不**包含 `<form>` 标签，也不包含提交按钮。我们得在模板中自己提供这些。

#### 视图

发送回 Django 网站的表单数据由视图处理，通常就是发布该表单的同一个视图。这让我们可以复用一些相同的逻辑。

要处理表单，我们需要在视图中为希望发布表单的 URL 实例化它：

**views.py**

```python
from django.http import HttpResponseRedirect
from django.shortcuts import render

from .forms import NameForm

def get_name(request):
    # if this is a POST request we need to process the form data
    if request.method == "POST":
        # create a form instance and populate it with data from the request:
        form = NameForm(request.POST)
        # check whether it's valid:
        if form.is_valid():
            # process the data in form.cleaned_data as required
            # ...
            # redirect to a new URL:
            return HttpResponseRedirect("/thanks/")

    # if a GET (or any other method) we'll create a blank form
    else:
        form = NameForm()

    return render(request, "name.html", {"form": form})
```

如果我们用 `GET` 请求到达这个视图，它会创建一个空表单实例并将其放入模板上下文中以便渲染。这就是我们首次访问该 URL 时预期会发生的情况。

如果表单使用 `POST` 请求提交，视图会再次创建一个表单实例，并用请求中的数据填充它：`form =
NameForm(request.POST)` 这被称为“把数据绑定到表单”（现在它是一个*绑定的*表单）。

我们调用表单的 `is_valid()` 方法；如果它不是 `True`，我们就带着该表单回到模板。这次表单不再是空的（*未绑定*），因此 HTML 表单会被填入先前提交的数据，可以按需编辑和修正。

如果 `is_valid()` 为 `True`，我们现在就能在其 `cleaned_data` 属性中找到所有经过验证的表单数据。我们可以用这些数据更新数据库，或做其他处理，然后向浏览器发送 HTTP 重定向，告诉它下一步去哪里。

#### 模板

在 `name.html` 模板中我们不需要做太多事情：

```html+django
<form action="/your-name/" method="post">
    {% csrf_token %}
    {{ form }}
    <input type="submit" value="Submit">
</form>
```

表单的所有字段及其属性将由 Django 的模板语言从那个 `{{ form }}` 展开为 HTML 标记。

> **表单与跨站请求伪造防护**
>
> Django 附带了一个易用的[跨站请求伪造防护](https://docs.djangoproject.com/en/6.1/ref/csrf/)。在启用 CSRF 防护的情况下通过 `POST` 提交表单时，你必须像前面的示例那样使用 [`csrf_token`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatetag-csrf_token) 模板标签。不过，由于 CSRF 防护并不直接与模板中的表单绑定，本文档后续示例中省略了该标签。

> **HTML5 输入类型与浏览器验证**
>
> 如果你的表单包含 [`URLField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.URLField)、[`EmailField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.EmailField) 或任何整数类型的字段，Django 将使用 `url`、`email` 和 `number` 这些 HTML5 输入类型。默认情况下，浏览器可能会对这些字段应用自己的验证，这可能比 Django 的验证更严格。如果你想禁用此行为，请在 `form` 标签上设置 `novalidate` 属性，或者为该字段指定不同的控件，例如 [`TextInput`](https://docs.djangoproject.com/en/6.1/ref/forms/widgets/#django.forms.TextInput)。

现在我们有了一个可用的 Web 表单，它由一个 Django [`Form`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.Form) 描述，由视图处理，并渲染为 HTML `<form>`。

这些就是入门所需的全部内容，但表单框架还为你提供了更多便利。一旦你理解了上述过程的基础，就应该能够理解表单系统的其他功能，并准备好进一步了解底层机制。

## 关于 Django [`Form`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.Form) 类的更多内容

所有表单类都作为 [`django.forms.Form`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.Form) 或 [`django.forms.ModelForm`](modelforms/index.md#django.forms.ModelForm) 的子类创建。你可以把 `ModelForm` 看作 `Form` 的子类。`Form` 和 `ModelForm` 实际上都从（私有的）`BaseForm` 类继承了通用功能，但这个实现细节很少重要。

> **模型与表单**
>
> 事实上，如果你的表单将被用于直接添加或编辑 Django 模型，[ModelForm](modelforms/index.md) 能为你节省大量时间、精力和代码，因为它会根据一个 `Model` 类构建表单，以及合适的字段及其属性。

### 绑定与未绑定的表单实例

[绑定与未绑定表单](https://docs.djangoproject.com/en/6.1/ref/forms/api/#ref-forms-api-bound-unbound)之间的区别很重要：

- 未绑定的表单没有与之关联的数据。渲染给用户时，它将是空的，或者包含默认值。
- 绑定的表单有已提交的数据，因此可用于判断该数据是否有效。如果渲染一个无效的绑定表单，它可以包含内联的错误消息，告诉用户需要更正哪些数据。

表单的 [`is_bound`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.Form.is_bound) 属性将告诉你表单是否绑定了数据。

### 关于字段的更多内容

考虑一个比上面最小示例更有用的表单，我们可以用它来实现个人网站上的“联系我”功能：

**forms.py**

```python
from django import forms

class ContactForm(forms.Form):
    subject = forms.CharField(max_length=100)
    message = forms.CharField(widget=forms.Textarea)
    contact_email = forms.EmailField()
    urgent = forms.BooleanField(required=False)
```

我们之前的表单使用了一个字段 `your_name`，它是一个 [`CharField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.CharField)。在本例中，我们的表单有四个字段：`subject`、`message`、`contact_email` 和 `urgent`。[`CharField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.CharField)、[`EmailField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.EmailField) 和 [`BooleanField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.BooleanField) 只是可用字段类型中的三种；完整列表见[表单字段](https://docs.djangoproject.com/en/6.1/ref/forms/fields/)。

#### 控件

每个表单字段都有一个对应的[控件类](https://docs.djangoproject.com/en/6.1/ref/forms/widgets/)，而控件类又对应一个 HTML 表单控件，例如 `<input
type="text">`。

在大多数情况下，字段会有一个合理的默认控件。例如，默认情况下 [`CharField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.CharField) 会有一个 [`TextInput`](https://docs.djangoproject.com/en/6.1/ref/forms/widgets/#django.forms.TextInput) 控件，它在 HTML 中生成 `<input type="text">`。如果你需要 `<textarea>`，就要在定义表单字段时指定合适的控件，就像我们为 `message` 字段所做的那样。

#### 字段数据

无论表单提交的是什么数据，一旦它通过调用 `is_valid()` 成功验证（并且 `is_valid()` 返回了 `True`），经过验证的表单数据就会在 `form.cleaned_data` 字典中。这些数据会被很好地转换为 Python 类型。

> **注意**
>
> 此时你仍然可以直接从 `request.POST` 访问未验证的数据，但经过验证的数据更好。

在上面的联系表单示例中，`urgent` 将是一个布尔值。同样，[`IntegerField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.IntegerField) 和 [`FloatField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.FloatField) 之类的字段会把值分别转换为 Python 的 `int` 和 `float`。

以下是处理这个表单的视图可以如何处理表单数据：

**views.py**

```python
from django.core.mail import EmailMessage

if form.is_valid():
    subject = form.cleaned_data["subject"]
    message = form.cleaned_data["message"]
    contact_email = form.cleaned_data["contact_email"]
    urgent = form.cleaned_data["urgent"]

    body = (
        "Submitted through the contact form.\n"
        f"Contact email (unverified): {contact_email}\n"
        f"Marked urgent: {'yes' if urgent else 'no'}\n"
        f"Message:\n{message}"
    )

    # Send the message, directing replies to the contact_email.
    EmailMessage(
        subject=f"[contact form] {subject}",
        body=body,
        from_email="contact-form@example.com",
        to=["info@example.com"],
        headers={"Importance": "high"} if urgent else None,
        reply_to=[contact_email],
    ).send()

    return HttpResponseRedirect("/thanks/")
```

> **提示**
>
> 关于在 Django 中发送邮件的更多内容，参见[发送邮件](../email/index.md)。

有些字段类型需要一些额外处理。例如，通过表单上传的文件需要以不同方式处理（它们可以从 `request.FILES` 中获取，而不是 `request.POST`）。关于如何处理表单中的文件上传的细节，参见[把上传的文件绑定到表单](https://docs.djangoproject.com/en/6.1/ref/forms/api/#binding-uploaded-files)。

## 使用表单模板

要把表单放入模板，你只需把表单实例放入模板上下文。因此，如果你的表单在上下文中名为 `form`，`{{ form }}` 就会适当地渲染它的 `<label>` 和 `<input>` 元素。

> **表单模板的其他配件**
>
> 别忘了表单的输出*不*包含周围的 `<form>` 标签，也不包含表单的 `submit` 控件。你需要自己提供这些。

### 可复用的表单模板

渲染表单时的 HTML 输出本身也是通过模板生成的。你可以通过创建一个合适的模板文件，并设置自定义的 [`FORM_RENDERER`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-FORM_RENDERER) 来在站点范围内使用该 [`form_template_name`](https://docs.djangoproject.com/en/6.1/ref/forms/renderers/#django.forms.renderers.BaseRenderer.form_template_name)，从而控制这一点。你也可以按表单进行定制，方法是覆盖表单的 [`template_name`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.Form.template_name) 属性以使用自定义模板渲染表单，或者把模板名直接传给 [`Form.render()`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.Form.render)。

下面的示例将使 `{{ form }}` 被渲染为 `form_snippet.html` 模板的输出。

在你的模板中：

```html+django
# In your template:
{{ form }}

# In form_snippet.html:
{% for field in form %}
    <div class="fieldWrapper">
        {{ field.errors }}
        {{ field.label_tag }} {{ field }}
    </div>
{% endfor %}
```

然后你可以配置 [`FORM_RENDERER`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-FORM_RENDERER) 配置：

**settings.py**

```python
from django.forms.renderers import TemplatesSetting

class CustomFormRenderer(TemplatesSetting):
    form_template_name = "form_snippet.html"

FORM_RENDERER = "project.settings.CustomFormRenderer"
```

……或者针对单个表单：

```python
class MyForm(forms.Form):
    template_name = "form_snippet.html"
    ...
```

……或者针对表单实例的单次渲染，把模板名传给 [`Form.render()`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.Form.render)。下面是在视图中使用它的示例：

```python
def index(request):
    form = MyForm()
    rendered_form = form.render("form_snippet.html")
    context = {"form": rendered_form}
    return render(request, "index.html", context)
```

更多细节参见[以 HTML 输出表单](https://docs.djangoproject.com/en/6.1/ref/forms/api/#ref-forms-api-outputting-html)。

### 可复用的字段组模板

每个字段都可以作为表单的属性访问，在模板中使用 `{{ form.name_of_field }}`。字段有一个 [`as_field_group()`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.BoundField.as_field_group) 方法，它把该字段的相关元素渲染为一个组：它的标签、控件、错误和帮助文本。

这使得可以编写通用模板，把每个字段的元素按所需布局排列。例如：

```html+django
{{ form.non_field_errors }}
<div class="fieldWrapper">
  {{ form.subject.as_field_group }}
</div>
<div class="fieldWrapper">
  {{ form.message.as_field_group }}
</div>
<div class="fieldWrapper">
  {{ form.contact_email.as_field_group }}
</div>
<div class="fieldWrapper">
  {{ form.urgent.as_field_group }}
</div>
```

默认情况下 Django 使用 `"django/forms/field.html"` 模板，它是为配合默认的 `"django/forms/div.html"` 表单样式而设计的。

可以通过在项目级 [`FORM_RENDERER`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-FORM_RENDERER) 中设置 [`field_template_name`](https://docs.djangoproject.com/en/6.1/ref/forms/renderers/#django.forms.renderers.BaseRenderer.field_template_name) 来自定义默认模板：

```python
from django.forms.renderers import TemplatesSetting

class CustomFormRenderer(TemplatesSetting):
    field_template_name = "field_snippet.html"
```

……或者在单个字段上设置：

```python
class MyForm(forms.Form):
    subject = forms.CharField(template_name="my_custom_template.html")
    ...
```

……或者按请求进行，调用 [`BoundField.render()`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.BoundField.render) 并提供模板名：

```python
def index(request):
    form = ContactForm()
    subject = form["subject"]
    context = {"subject": subject.render("my_custom_template.html")}
    return render(request, "index.html", context)
```

### 手动渲染字段

对字段渲染进行更精细的控制也是可能的。这很可能发生在自定义字段模板中，以便模板只写一次并在每个字段上复用。不过，也可以直接从表单上的字段属性访问。例如：

```html+django
{{ form.non_field_errors }}
<div class="fieldWrapper">
    {{ form.subject.errors }}
    <label for="{{ form.subject.id_for_label }}">Email subject:</label>
    {{ form.subject }}
</div>
<div class="fieldWrapper">
    {{ form.message.errors }}
    <label for="{{ form.message.id_for_label }}">Your message:</label>
    {{ form.message }}
</div>
<div class="fieldWrapper">
    {{ form.contact_email.errors }}
    <label for="{{ form.contact_email.id_for_label }}">Your email address:</label>
    {{ form.contact_email }}
</div>
<div class="fieldWrapper">
    {{ form.urgent.errors }}
    <label for="{{ form.urgent.id_for_label }}">Urgent reply needed?</label>
    {{ form.urgent }}
</div>
```

完整的 `<label>` 元素也可以使用 [`label_tag()`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.BoundField.label_tag) 生成。例如：

```html+django
<div class="fieldWrapper">
    {{ form.subject.errors }}
    {{ form.subject.label_tag }}
    {{ form.subject }}
</div>
```

#### 渲染表单错误消息

这种灵活性的代价是要多做一点工作。到目前为止我们还不必担心如何显示表单错误，因为那已经为我们处理好了。在本例中，我们必须确保处理好每个字段的任何错误以及整个表单的任何错误。注意表单顶部的 `{{ form.non_field_errors }}`，以及针对每个字段错误的模板查找。

使用 `{{ form.name_of_field.errors }}` 会显示表单错误的列表，渲染为无序列表。它可能看起来像这样：

```html+django
<ul class="errorlist">
    <li>Contact email is required.</li>
</ul>
```

该列表带有一个 CSS 类 `errorlist`，以便你为其外观设置样式。如果你想进一步自定义错误的显示方式，可以通过遍历它们来实现：

```html+django
{% if form.subject.errors %}
    <ol>
    {% for error in form.subject.errors %}
        <li><strong>{{ error|escape }}</strong></li>
    {% endfor %}
    </ol>
{% endif %}
```

非字段错误（以及／或者在使用 `form.as_p()` 之类辅助方法时会渲染在表单顶部的隐藏字段错误）会额外带有一个 `nonfield` 类渲染，以帮助把它们与特定字段的错误区分开。例如，`{{ form.non_field_errors }}` 看起来会像这样：

```html+django
<ul class="errorlist nonfield">
    <li>Generic validation error</li>
</ul>
```

关于错误、样式以及在模板中处理表单属性的更多内容，参见[表单 API](https://docs.djangoproject.com/en/6.1/ref/forms/api/)。

### 遍历表单的字段

如果你对每个表单字段都使用相同的 HTML，可以使用 `{% for %}` 循环依次遍历每个字段来减少重复代码：

```html+django
{% for field in form %}
    <div class="fieldWrapper">
        {{ field.errors }}
        {{ field.label_tag }} {{ field }}
        {% if field.help_text %}
          <p class="help" id="{{ field.auto_id }}_helptext">
            {{ field.help_text|safe }}
          </p>
        {% endif %}
    </div>
{% endfor %}
```

`{{ field }}` 上有用的属性包括：

**`{{ field.errors }}`**

输出一个 `<ul class="errorlist">`，其中包含与该字段对应的任何验证错误。你可以用 `{% for error in field.errors %}` 循环自定义错误的呈现方式。在这种情况下，循环中的每个对象都是包含错误消息的字符串。

**`{{ field.field }}`**

表单类中的 [`Field`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.Field) 实例，也就是这个 [`BoundField`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.BoundField) 所包装的那个。你可以用它访问 [`Field`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.Field) 属性，例如 `{{ char_field.field.max_length }}`。

**`{{ field.help_text }}`**

与该字段关联的任何帮助文本。

**`{{ field.html_name }}`**

将用于输入元素的 name 字段的字段名称。如果设置了表单前缀，则会考虑该前缀。

**`{{ field.id_for_label }}`**

将用于该字段的 ID（在上面的示例中是 `id_contact_email`）。如果你在手动构造标签，可能想用它来代替 `label_tag`。它也有其他用处，例如当你有内联 JavaScript 并希望避免硬编码字段 ID 时。

**`{{ field.is_hidden }}`**

如果表单字段是隐藏字段，该属性为 `True`，否则为 `False`。它作为模板变量并不特别有用，但在如下条件测试中可能有用：

```html+django
{% if field.is_hidden %}
   {# Do something special #}
{% endif %}
```

**`{{ field.label }}`**

字段的标签，例如 `Contact email`。

**`{{ field.label_tag }}`**

该字段的标签，包裹在合适的 HTML `<label>` 标签中。这包含表单的 [`label_suffix`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.Form.label_suffix)。例如，默认的 `label_suffix` 是一个冒号：

```html+django
<label for="id_contact_email">Contact email:</label>
```

**`{{ field.legend_tag }}`**

类似于 `field.label_tag`，但使用 `<legend>` 标签代替 `<label>`，适用于包含多个输入且包裹在 `<fieldset>` 中的控件。

**`{{ field.use_fieldset }}`**

如果表单字段的控件包含多个输入，并且为了提升可访问性应在 `<fieldset>` 中配合 `<legend>` 做语义分组，则该属性为 `True`。下面是在模板中使用它的示例：

```html+django
{% if field.use_fieldset %}
  <fieldset>
  {% if field.label %}{{ field.legend_tag }}{% endif %}
{% else %}
  {% if field.label %}{{ field.label_tag }}{% endif %}
{% endif %}
{{ field }}
{% if field.use_fieldset %}</fieldset>{% endif %}
```

**`{{ field.value }}`**

字段的值，例如 `someone@example.com`。

完整的属性和方法列表，参见 [`BoundField`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.BoundField) 的参考指南。

#### 遍历隐藏字段和可见字段

如果你在模板中手动布局表单，而不是依赖 Django 的默认表单布局，你可能想以不同于非隐藏字段的方式处理 `<input type="hidden">` 字段。例如，因为隐藏字段不显示任何内容，把错误消息放在字段“旁边”可能会让用户困惑——所以那些字段的错误应该以不同方式处理。

Django 在表单上提供了两个方法，让你可以独立地遍历隐藏字段和可见字段：`hidden_fields()` 和 `visible_fields()`。下面是使用这两个方法对前面一个示例的修改：

```html+django
{# Include the hidden fields #}
{% for hidden in form.hidden_fields %}
{{ hidden }}
{% endfor %}
{# Include the visible fields #}
{% for field in form.visible_fields %}
    <div class="fieldWrapper">
        {{ field.errors }}
        {{ field.label_tag }} {{ field }}
    </div>
{% endfor %}
```

此示例不处理隐藏字段中的任何错误。通常，隐藏字段中的错误是表单被篡改的迹象，因为正常的表单交互不会改动它们。不过，你也很容易为这些表单错误插入一些错误显示。

## 进一步的主题

本文涵盖了基础知识，但表单能做的事情还有很多：

- 表单集

  - 在表单集中使用初始数据
  - 限制表单的最大数量
  - 限制实例化表单的最大数量
  - 表单集验证
  - 验证表单集中表单的数量
  - 处理表单的排序和删除
  - 向表单集添加额外字段
  - 向表单集的表单传递自定义参数
  - 自定义表单集的前缀
  - 在视图和模板中使用表单集
- 从模型创建表单

  - `ModelForm`
  - 模型表单集
  - 内联表单集
- 表单资源（`Media` 类）

  - 作为静态定义的资源
  - 作为动态属性的 `Media`
  - 资源定义中的路径
  - `Media` 对象
  - 表单上的 `Media`

> **另请参见**
>
> **[表单参考](https://docs.djangoproject.com/en/6.1/ref/forms/)**
>
> 涵盖完整的 API 参考，包括表单字段、表单控件以及表单和字段验证。
>
> **[django-formtools](https://pypi.org/project/django-formtools/)**
>
> 提供额外的表单工具，例如表单预览和向导（[文档](https://django-formtools.readthedocs.io/)）。
