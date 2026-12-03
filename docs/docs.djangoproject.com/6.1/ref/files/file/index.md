---
source_url: https://docs.djangoproject.com/en/6.1/ref/files/file/
source_hash: sha256:ea2866ca2ad60a5fc5df72099668876976f39d556e02a3741e963ee7488962d4
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# `File` 对象

[`django.core.files`](../index.md#module-django.core.files) 模块及其子模块包含 Django 中用于基本文件处理的内置类。

## `File` 类

**class File(*file_object*, *name=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/base.py#L8)**

[`File`](#django.core.files.File) 类是对 Python [file object](https://docs.python.org/3/glossary.html#term-file-object) 的一层薄封装，并加入了一些 Django 特有的附加功能。在内部，Django 需要表示文件时便使用这个类。

[`File`](#django.core.files.File) 对象具有以下属性和方法：

**name**

文件的名称，包含相对于 [`MEDIA_ROOT`](../../settings/index.md#std-setting-MEDIA_ROOT) 的相对路径。

**size[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/base.py#L32)**

文件的大小，以字节为单位。

**file**

该类所封装的底层 [file object](https://docs.python.org/3/glossary.html#term-file-object)。

> **在子类中使用此属性时要小心。**
>
> [`File`](#django.core.files.File) 的一些子类，包括 [`ContentFile`](#django.core.files.base.ContentFile) 和 [`FieldFile`](../../models/fields/index.md#django.db.models.fields.files.FieldFile)，可能会把这个属性替换为 Python [file object](https://docs.python.org/3/glossary.html#term-file-object) 之外的对象。在这些情况下，这个属性本身可能就是某个 [`File`](#django.core.files.File) 子类（而且不一定是同一个子类）。只要可能，就应使用子类自身的属性和方法，而不是子类的 `file` 属性的那些。

**mode**

文件的读/写模式。

**open(*mode=None*, **args*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/base.py#L111)**

打开或重新打开文件（这还会执行 `File.seek(0)`）。`mode` 参数接受的值与 Python 内置的 [`open()`](https://docs.python.org/3/builtins/functions.html#open) 相同。`*args` 和 `**kwargs` 会在 `mode` 之后传给 Python 内置的 [`open()`](https://docs.python.org/3/builtins/functions.html#open)。

重新打开文件时，`mode` 会覆盖文件最初打开时所用的模式；`None` 表示以原始模式重新打开。

它可以用作上下文管理器，例如 `with file.open() as f:`。

**__iter__()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/base.py#L75)**

遍历文件，每次产出一行。

**chunks(*chunk_size=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/base.py#L48)**

遍历文件，按给定大小产出“块”。`chunk_size` 默认为 64 KB。

这对于非常大的文件尤其有用，因为它允许从磁盘流式读取，避免把整个文件都保存在内存中。

**multiple_chunks(*chunk_size=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/base.py#L65)**

给定 `chunk_size` 时，如果文件大到需要多个块才能访问其全部内容，则返回 `True`。

**close()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/base.py#L120)**

关闭文件。

除了上面列出的方法之外，[`File`](#django.core.files.File) 还暴露了其 `file` 对象的以下属性和方法：`encoding`、`fileno`、`flush`、`isatty`、`newlines`、`read`、`readinto`、`readline`、`readlines`、`seek`、`tell`、`truncate`、`write`、`writelines`、`readable()`、`writable()` 和 `seekable()`。

## `ContentFile` 类

**class ContentFile(*content*, *name=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/base.py#L124)**

`ContentFile` 类继承自 [`File`](#django.core.files.File)，但与 [`File`](#django.core.files.File) 不同，它操作的是字符串内容（也支持字节），而不是真正的文件。例如：

```python
from django.core.files.base import ContentFile

f1 = ContentFile("esta frase está en español")
f2 = ContentFile(b"these are bytes")
```

## `ImageFile` 类

**class ImageFile(*file_object*, *name=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/images.py#L13)**

Django 提供了一个专门用于图像的内置类。[`django.core.files.images.ImageFile`](#django.core.files.images.ImageFile) 继承了 [`File`](#django.core.files.File) 的全部属性和方法，并额外提供以下内容：

**width[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/images.py#L20)**

图像的宽度，以像素为单位。

**height[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/images.py#L24)**

图像的高度，以像素为单位。

## 附加到对象上的文件的其他方法

任何与对象关联的 [`File`](#django.core.files.File)（如下文中的 `Car.photo`）还会多出几个方法：

**File.save(*name*, *content*, *save=True*)**

用提供的文件名和内容保存一个新文件。这不会替换现有文件，而是创建一个新文件，并把对象更新为指向它。如果 `save` 为 `True`，则在文件保存后调用模型的 `save()` 方法。也就是说，下面这两行：

```pycon
>>> car.photo.save("myphoto.jpg", content, save=False)
>>> car.save()
```

等价于：

```pycon
>>> car.photo.save("myphoto.jpg", content, save=True)
```

注意，`content` 参数必须是 [`File`](#django.core.files.File) 的实例，或者 [`File`](#django.core.files.File) 的子类（例如 [`ContentFile`](#django.core.files.base.ContentFile)）的实例。

**File.delete(*save=True*)**

从模型实例中移除该文件，并删除底层文件。如果 `save` 为 `True`，则在文件删除后调用模型的 `save()` 方法。
