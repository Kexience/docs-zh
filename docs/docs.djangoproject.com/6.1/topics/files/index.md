---
source_url: https://docs.djangoproject.com/en/6.1/topics/files/
source_hash: sha256:0103f044d97eb15afbc1345a0eeb3a9da31e9b0449f51d115b880e6898bd651d
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# 管理文件

本文介绍 Django 针对文件（例如用户上传的文件）的文件访问 API。较底层的 API 足够通用，你也可以把它们用于其他目的。如果你想处理“静态文件”（JS、CSS 等），参见[如何管理静态文件（例如图片、JavaScript、CSS）](https://docs.djangoproject.com/en/6.1/howto/static-files/)。

默认情况下，Django 使用 [`MEDIA_ROOT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MEDIA_ROOT) 和 [`MEDIA_URL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MEDIA_URL) 配置在本地存储文件。下面的示例假定你使用的是这些默认值。

不过，Django 提供了编写自定义[文件存储系统](#file-storage)的方式，让你可以完全定制 Django 存储文件的位置和方式。本文的后半部分介绍这些存储系统如何工作。

## 在模型中使用文件

当你使用 [`FileField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.FileField) 或 [`ImageField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ImageField) 时，Django 提供了一组可用于处理该文件的 API。

考虑以下模型，它使用 [`ImageField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ImageField) 来存储照片：

```python
from django.db import models

class Car(models.Model):
    name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=5, decimal_places=2)
    photo = models.ImageField(upload_to="cars")
    specs = models.FileField(upload_to="specs")
```

任何 `Car` 实例都会有一个 `photo` 属性，你可以用它获取所附加照片的详细信息：

```pycon
>>> car = Car.objects.get(name="57 Chevy")
>>> car.photo
<ImageFieldFile: cars/chevy.jpg>
>>> car.photo.name
'cars/chevy.jpg'
>>> car.photo.path
'/media/cars/chevy.jpg'
>>> car.photo.url
'https://media.example.com/cars/chevy.jpg'
```

这个对象——示例中的 `car.photo`——是一个 `File` 对象，这意味着它具有下面介绍的所有方法和属性。

> **注意**
>
> 文件是随模型保存到数据库的过程一起保存的，因此在模型保存完成之前，不能依赖磁盘上实际使用的文件名。

例如，你可以把文件的 [`name`](https://docs.djangoproject.com/en/6.1/ref/files/file/#django.core.files.File.name) 设置为相对于文件存储位置（如果你使用默认的 [`FileSystemStorage`](https://docs.djangoproject.com/en/6.1/ref/files/storage/#django.core.files.storage.FileSystemStorage)，则为 [`MEDIA_ROOT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MEDIA_ROOT)）的路径，从而更改文件名：

```pycon
>>> import os
>>> from django.conf import settings
>>> initial_path = car.photo.path
>>> car.photo.name = "cars/chevy_ii.jpg"
>>> new_path = os.path.join(settings.MEDIA_ROOT, car.photo.name)
>>> # Move the file on the filesystem
>>> os.rename(initial_path, new_path)
>>> car.save()
>>> car.photo.path
'/media/cars/chevy_ii.jpg'
>>> car.photo.path == new_path
True
```

要把磁盘上已有的文件保存到 [`FileField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.FileField)：

```pycon
>>> from pathlib import Path
>>> from django.core.files import File
>>> path = Path("/some/external/specs.pdf")
>>> car = Car.objects.get(name="57 Chevy")
>>> with path.open(mode="rb") as f:
...     car.specs = File(f, name=path.name)
...     car.save()
...
```

> **注意**
>
> 虽然 [`ImageField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ImageField) 的非图像数据属性（例如 `height`、`width` 和 `size`）在实例上可用，但如果不重新打开图像，就无法使用底层的图像数据。例如：
>
> ```pycon
> >>> from PIL import Image
> >>> car = Car.objects.get(name="57 Chevy")
> >>> car.photo.width
> 191
> >>> car.photo.height
> 287
> >>> image = Image.open(car.photo)
> # Raises ValueError: seek of closed file.
> >>> car.photo.open()
> <ImageFieldFile: cars/chevy.jpg>
> >>> image = Image.open(car.photo)
> >>> image
> <PIL.JpegImagePlugin.JpegImageFile image mode=RGB size=191x287 at 0x7F99A94E9048>
> ```

## `File` 对象

在内部，Django 在需要表示文件时都会使用一个 [`django.core.files.File`](https://docs.djangoproject.com/en/6.1/ref/files/file/#django.core.files.File) 实例。

大多数时候，你使用的是 Django 已经给你的 `File`（即上面附加到模型上的文件，或者可能是一个上传的文件）。

如果你需要自己构造 `File`，最简单的方式是使用 Python 内置的 `file` 对象创建一个：

```pycon
>>> from django.core.files import File

# Create a Python file object using open()
>>> f = open("/path/to/hello.world", "w")
>>> myfile = File(f)
```

现在你就可以使用 [`File`](https://docs.djangoproject.com/en/6.1/ref/files/file/#django.core.files.File) 类文档中介绍的任何属性和方法了。

请注意，以这种方式创建的文件不会自动关闭。可以使用下面的做法来自动关闭文件：

```pycon
>>> from django.core.files import File

# Create a Python file object using open() and the with statement
>>> with open("/path/to/hello.world", "w") as f:
...     myfile = File(f)
...     myfile.write("Hello World")
...
>>> myfile.closed
True
>>> f.closed
True
```

在遍历大量对象并访问文件字段时，关闭文件尤为重要。如果访问文件后没有手动关闭它们，就可能出现用完文件描述符的风险。这可能导致以下错误：

```pytb
OSError: [Errno 24] Too many open files
```

## 文件存储

在幕后，Django 把如何以及在哪里存储文件的决定委托给文件存储系统。这个对象才真正理解文件系统、打开和读取文件等事情。

Django 的默认文件存储是 `'`[`django.core.files.storage.FileSystemStorage`](https://docs.djangoproject.com/en/6.1/ref/files/storage/#django.core.files.storage.FileSystemStorage)`'`。如果你没有在 [`STORAGES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STORAGES) 配置的 `default` 键中显式提供存储系统，就会使用这一个。

内置默认文件存储系统的细节见下文；关于编写自己的文件存储系统的信息，参见[如何编写自定义存储类](https://docs.djangoproject.com/en/6.1/howto/custom-file-storage/)。

### 存储对象

尽管大多数时候你想使用 `File` 对象（它会为该文件委托给合适的存储），你也可以直接使用文件存储系统。你可以创建某个自定义文件存储类的实例，或者——通常更有用——使用全局的默认存储系统：

```pycon
>>> from django.core.files.base import ContentFile
>>> from django.core.files.storage import default_storage

>>> path = default_storage.save("path/to/file", ContentFile(b"new content"))
>>> path
'path/to/file'

>>> default_storage.size(path)
11
>>> default_storage.open(path).read()
b'new content'

>>> default_storage.delete(path)
>>> default_storage.exists(path)
False
```

文件存储 API 参见[文件存储 API](https://docs.djangoproject.com/en/6.1/ref/files/storage/)。

### 内置的文件系统存储类

Django 附带一个 [`django.core.files.storage.FileSystemStorage`](https://docs.djangoproject.com/en/6.1/ref/files/storage/#django.core.files.storage.FileSystemStorage) 类，它实现了基本的本地文件系统文件存储。

例如，无论你的 [`MEDIA_ROOT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MEDIA_ROOT) 配置是什么，以下代码都会把上传的文件存储在 `/media/photos` 下：

```python
from django.core.files.storage import FileSystemStorage
from django.db import models

fs = FileSystemStorage(location="/media/photos")

class Car(models.Model):
    ...
    photo = models.ImageField(storage=fs)
```

[自定义存储系统](https://docs.djangoproject.com/en/6.1/howto/custom-file-storage/)的工作方式相同：你可以把它们作为 `storage` 参数传给 [`FileField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.FileField)。

### 使用可调用对象

你可以把一个可调用对象用作 [`FileField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.FileField) 或 [`ImageField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ImageField) 的 [`storage`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.FileField.storage) 参数。这让你可以在运行时修改所使用的存储，例如为不同环境选择不同的存储。

你的可调用对象会在加载模型类时被求值，并且必须返回 [`Storage`](https://docs.djangoproject.com/en/6.1/ref/files/storage/#django.core.files.storage.Storage) 的实例。

例如：

```python
from django.conf import settings
from django.db import models
from .storages import MyLocalStorage, MyRemoteStorage

def select_storage():
    return MyLocalStorage() if settings.DEBUG else MyRemoteStorage()

class MyModel(models.Model):
    my_file = models.FileField(storage=select_storage)
```

要设置 [`STORAGES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STORAGES) 配置中定义的存储，可以使用 [`storages`](https://docs.djangoproject.com/en/6.1/ref/files/storage/#django.core.files.storage.storages)：

```python
from django.core.files.storage import storages

def select_storage():
    return storages["mystorage"]

class MyModel(models.Model):
    upload = models.FileField(storage=select_storage)
```

由于可调用对象会在加载模型类时被求值，如果你需要在测试中覆盖 [`STORAGES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STORAGES) 配置，应该改用 `LazyObject` 子类：

```python
from django.core.files.storage import storages
from django.utils.functional import LazyObject

class OtherStorage(LazyObject):
    def _setup(self):
        self._wrapped = storages["mystorage"]

my_storage = OtherStorage()

class MyModel(models.Model):
    upload = models.FileField(storage=my_storage)
```

`LazyObject` 会延迟对存储的求值，直到真正需要时才进行，从而使 [`override_settings()`](../testing/tools/index.md#django.test.override_settings) 得以生效：

```python
@override_settings(
    STORAGES={
        "mystorage": {
            "BACKEND": "django.core.files.storage.InMemoryStorage",
        }
    }
)
def test_storage():
    model = MyModel()
    assert isinstance(model.upload.storage, InMemoryStorage)
```
