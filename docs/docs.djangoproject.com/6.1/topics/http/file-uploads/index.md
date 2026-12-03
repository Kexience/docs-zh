---
source_url: https://docs.djangoproject.com/en/6.1/topics/http/file-uploads/
source_hash: sha256:310a8343270c969971df5ac70e49889eac2355db902922f8ee71106f60b849f5
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# 文件上传

当 Django 处理文件上传时，文件数据最终会被放到 [`request.FILES`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest.FILES) 中（关于 `request` 对象的更多内容，见[请求与响应对象](https://docs.djangoproject.com/en/6.1/ref/request-response/)文档）。本文档说明文件如何存储在磁盘和内存中，以及如何自定义默认行为。

> **警告**
>
> 如果你接受来自不受信任用户的上传内容，会存在安全风险！关于缓解措施的细节，见安全指南中关于[用户上传内容](../../security/index.md#user-uploaded-content-security)的主题。

## 基本文件上传

考虑一个包含 [`FileField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.FileField) 的表单：

**forms.py**

```python
from django import forms

class UploadFileForm(forms.Form):
    title = forms.CharField(max_length=50)
    file = forms.FileField()
```

处理此表单的视图会在 [`request.FILES`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest.FILES) 中收到文件数据，它是一个字典，为表单中的每个 [`FileField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.FileField)（或 [`ImageField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.ImageField)，或其他 [`FileField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.FileField) 子类）包含一个键。因此上面表单的数据可以通过 `request.FILES['file']` 访问。

注意，只有当请求方法是 `POST`、至少有一个文件字段确实被提交、且提交该请求的 `<form>` 具有 `enctype="multipart/form-data"` 属性时，[`request.FILES`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest.FILES) 才会包含数据。否则，`request.FILES` 将是空的。

大多数情况下，你会按[将上传的文件绑定到表单](https://docs.djangoproject.com/en/6.1/ref/forms/api/#binding-uploaded-files)中所述，把 `request` 中的文件数据传给表单。大致如下所示：

**views.py**

```python
from django.http import HttpResponseRedirect
from django.shortcuts import render
from .forms import UploadFileForm

# Imaginary function to handle an uploaded file.
from somewhere import handle_uploaded_file

def upload_file(request):
    if request.method == "POST":
        form = UploadFileForm(request.POST, request.FILES)
        if form.is_valid():
            handle_uploaded_file(request.FILES["file"])
            return HttpResponseRedirect("/success/url/")
    else:
        form = UploadFileForm()
    return render(request, "upload.html", {"form": form})
```

注意我们必须把 [`request.FILES`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest.FILES) 传给表单的构造函数；这就是文件数据被绑定到表单的方式。

下面是处理上传文件的一种常见方式：

```python
def handle_uploaded_file(f):
    with open("some/file/name.txt", "wb+") as destination:
        for chunk in f.chunks():
            destination.write(chunk)
```

循环遍历 `UploadedFile.chunks()` 而不是使用 `read()`，可以确保大文件不会压垮系统的内存。

`UploadedFile` 对象上还有若干其他方法和属性可用；完整参考见 [`UploadedFile`](https://docs.djangoproject.com/en/6.1/ref/files/uploads/#django.core.files.uploadedfile.UploadedFile)。

### 配合模型处理上传的文件

如果你要把文件保存到带有 [`FileField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.FileField) 的 [`Model`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model) 上，使用 [`ModelForm`](../../forms/modelforms/index.md#django.forms.ModelForm) 会让这个过程容易得多。调用 `form.save()` 时，文件对象会被保存到相应 [`FileField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.FileField) 的 [`upload_to`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.FileField.upload_to) 参数所指定的位置：

```python
from django.http import HttpResponseRedirect
from django.shortcuts import render
from .forms import ModelFormWithFileField

def upload_file(request):
    if request.method == "POST":
        form = ModelFormWithFileField(request.POST, request.FILES)
        if form.is_valid():
            # file is saved
            form.save()
            return HttpResponseRedirect("/success/url/")
    else:
        form = ModelFormWithFileField()
    return render(request, "upload.html", {"form": form})
```

如果你是手动构造对象，可以把 [`request.FILES`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest.FILES) 中的文件对象赋给模型中的文件字段：

```python
from django.http import HttpResponseRedirect
from django.shortcuts import render
from .forms import UploadFileForm
from .models import ModelWithFileField

def upload_file(request):
    if request.method == "POST":
        form = UploadFileForm(request.POST, request.FILES)
        if form.is_valid():
            instance = ModelWithFileField(file_field=request.FILES["file"])
            instance.save()
            return HttpResponseRedirect("/success/url/")
    else:
        form = UploadFileForm()
    return render(request, "upload.html", {"form": form})
```

如果你是在请求之外手动构造对象，可以把一个类似 [`File`](https://docs.djangoproject.com/en/6.1/ref/files/file/#django.core.files.File) 的对象赋给 [`FileField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.FileField)：

```python
from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile

class MyCommand(BaseCommand):
    def handle(self, *args, **options):
        content_file = ContentFile(b"Hello world!", name="hello-world.txt")
        instance = ModelWithFileField(file_field=content_file)
        instance.save()
```

### 上传多个文件

如果你想用同一个表单字段上传多个文件，就创建该字段部件的子类，并把它 `allow_multiple_selected` 类属性设为 `True`。

为了让这些文件全部由表单进行校验（并让该字段的值包含它们全部），你还必须子类化 `FileField`。示例见下文。

> **多文件字段**
>
> Django 将来很可能会正式支持多文件字段。

**forms.py**

```python
from django import forms

class MultipleFileInput(forms.ClearableFileInput):
    allow_multiple_selected = True

class MultipleFileField(forms.FileField):
    def __init__(self, *args, **kwargs):
        kwargs.setdefault("widget", MultipleFileInput())
        super().__init__(*args, **kwargs)

    def clean(self, data, initial=None):
        single_file_clean = super().clean
        if isinstance(data, (list, tuple)):
            result = [single_file_clean(d, initial) for d in data]
        else:
            result = [single_file_clean(data, initial)]
        return result

class FileFieldForm(forms.Form):
    file_field = MultipleFileField()
```

然后覆盖 [`FormView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/generic-editing/#django.views.generic.edit.FormView) 子类的 `form_valid()` 方法，以处理多文件上传：

**views.py**

```python
from django.views.generic.edit import FormView
from .forms import FileFieldForm

class FileFieldFormView(FormView):
    form_class = FileFieldForm
    template_name = "upload.html"  # Replace with your template.
    success_url = "..."  # Replace with your URL or reverse().

    def form_valid(self, form):
        files = form.cleaned_data["file_field"]
        for f in files:
            ...  # Do something with each file.
        return super().form_valid(form)
```

> **警告**
>
> 这只允许你在表单层面处理多个文件。请注意，即使该自定义部件被用于与模型 `FileField` 相关联的表单字段，你也不能用它把多个文件放到单个模型实例上（同一个字段中）。

## 上传处理器

当用户上传文件时，Django 会把文件数据交给一个*上传处理器*——一个在上传过程中处理文件数据的小类。上传处理器最初在 [`FILE_UPLOAD_HANDLERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-FILE_UPLOAD_HANDLERS) 配置中定义，其默认值为：

```python
[
    "django.core.files.uploadhandler.MemoryFileUploadHandler",
    "django.core.files.uploadhandler.TemporaryFileUploadHandler",
]
```

[`MemoryFileUploadHandler`](https://docs.djangoproject.com/en/6.1/ref/files/uploads/#django.core.files.uploadhandler.MemoryFileUploadHandler) 和 [`TemporaryFileUploadHandler`](https://docs.djangoproject.com/en/6.1/ref/files/uploads/#django.core.files.uploadhandler.TemporaryFileUploadHandler) 一起提供了 Django 的默认文件上传行为：把小文件读入内存，把大文件写到磁盘上。

你可以编写自定义处理器，自定义 Django 处理文件的方式。例如，你可以用自定义处理器实施用户级配额、即时压缩数据、渲染进度条，甚至直接把数据发送到另一个存储位置而不在本地保存。关于如何自定义或彻底替换上传行为的细节，见[编写自定义上传处理器](https://docs.djangoproject.com/en/6.1/ref/files/uploads/#custom-upload-handlers)。

### 上传数据的存放位置

在保存上传的文件之前，数据需要存放在某个地方。

默认情况下，如果上传的文件小于 2.5 MB，Django 会把上传的全部内容保存在内存中。这意味着保存文件只涉及一次内存读取和一次磁盘写入，因此非常快。

然而，如果上传的文件太大，Django 会把上传的文件写入存放在系统临时目录中的临时文件。在类 Unix 平台上，这意味着你可以预期 Django 生成一个类似 `/tmp/tmpzfp6I6.upload` 的文件。如果上传足够大，你可以看着这个文件随着 Django 把数据流式写入磁盘而不断增长。

这些具体数值——2.5 MB；`/tmp`；等等——都是“合理的默认值”，可以按下一节所述进行自定义。

### 更改上传处理器行为

有几个配置项控制 Django 的文件上传行为。细节见[文件上传配置](https://docs.djangoproject.com/en/6.1/ref/settings/#file-upload-settings)。

### 即时修改上传处理器

有时特定视图需要不同的上传行为。这种情况下，你可以通过修改 `request.upload_handlers`，以单个请求为粒度覆盖上传处理器。默认情况下，这个列表会包含 [`FILE_UPLOAD_HANDLERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-FILE_UPLOAD_HANDLERS) 给出的上传处理器，但你可以像修改任何其他列表那样修改它。

例如，假设你编写了一个 `ProgressBarUploadHandler`，用来向某种 AJAX 部件提供上传进度反馈。你会这样把这个处理器添加到上传处理器中：

```python
request.upload_handlers.insert(0, ProgressBarUploadHandler(request))
```

如上所示使用 `list.insert()`，可以确保进度条处理器被放在列表开头。由于上传处理器是按顺序执行的，这一位置保证了进度条处理器在默认处理器之前运行，从而能够跟踪整个上传过程的进度。

如果你想彻底替换上传处理器，可以赋一个新列表：

```python
request.upload_handlers = [ProgressBarUploadHandler(request)]
```

> **注意**
>
> 你只能在访问 `request.POST` 或 `request.FILES` *之前*修改上传处理器——在上传处理已经开始之后再更改上传处理器是没有意义的。如果你在读取 `request.POST` 或 `request.FILES` 之后尝试修改 `request.upload_handlers`，Django 会抛出一个错误。
>
> 因此，你应当始终在视图中尽可能早地修改上传处理器。
>
> 另外，[`CsrfViewMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.middleware.csrf.CsrfViewMiddleware) 会访问 `request.POST`，而它是默认启用的。这意味着你需要在视图上使用 [`csrf_exempt()`](https://docs.djangoproject.com/en/6.1/ref/csrf/#django.views.decorators.csrf.csrf_exempt) 才能更改上传处理器。然后你需要在真正处理请求的函数上使用 [`csrf_protect()`](https://docs.djangoproject.com/en/6.1/ref/csrf/#django.views.decorators.csrf.csrf_protect)。注意，这意味着处理器可能在 CSRF 检查完成之前就开始接收文件上传。示例代码：
>
> ```python
> from django.views.decorators.csrf import csrf_exempt, csrf_protect
>
>
> @csrf_exempt
> def upload_file_view(request):
>     request.upload_handlers.insert(0, ProgressBarUploadHandler(request))
>     return _upload_file_view(request)
>
>
> @csrf_protect
> def _upload_file_view(request):
>     # Process request
>     ...
> ```
>
> 如果你使用的是基于类的视图，则需要在它的 [`dispatch()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/base/#django.views.generic.base.View.dispatch) 方法上使用 [`csrf_exempt()`](https://docs.djangoproject.com/en/6.1/ref/csrf/#django.views.decorators.csrf.csrf_exempt)，并在真正处理请求的方法上使用 [`csrf_protect()`](https://docs.djangoproject.com/en/6.1/ref/csrf/#django.views.decorators.csrf.csrf_protect)。示例代码：
>
> ```python
> from django.utils.decorators import method_decorator
> from django.views import View
> from django.views.decorators.csrf import csrf_exempt, csrf_protect
>
>
> @method_decorator(csrf_exempt, name="dispatch")
> class UploadFileView(View):
>     def setup(self, request, *args, **kwargs):
>         request.upload_handlers.insert(0, ProgressBarUploadHandler(request))
>         super().setup(request, *args, **kwargs)
>
>     @method_decorator(csrf_protect)
>     def post(self, request, *args, **kwargs):
>         # Process request
>         ...
> ```
