---
source_url: https://docs.djangoproject.com/en/6.1/howto/custom-file-storage/
source_hash: sha256:c9168270ff12f081a21889575f58824f9c417d130ad65284973ead6dafbc9ce1
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 如何编写自定义存储类

如果你需要提供自定义文件存储——一个常见的例子是把文件存储在某个远程系统上——可以通过定义自定义存储类来实现。你需要遵循以下步骤：

1. 你的自定义存储系统必须是 `django.core.files.storage.Storage` 的子类：

   ```python
   from django.core.files.storage import Storage

   class MyStorage(Storage): ...
   ```
2. Django 必须能够在不传入任何参数的情况下实例化你的存储系统。这意味着任何配置都应从 `django.conf.settings` 中获取：

   ```python
   from django.conf import settings
   from django.core.files.storage import Storage

   class MyStorage(Storage):
       def __init__(self, option=None):
           if not option:
               option = settings.CUSTOM_STORAGE_OPTIONS
           ...
   ```
3. 你的存储类必须实现 [`_open()`](#django.core.files.storage._open) 和 [`_save()`](#django.core.files.storage._save) 方法，以及任何其他适合你的存储类的方法。关于这些方法的更多内容见下文。

   此外，如果你的类提供本地文件存储，它必须覆盖 `path()` 方法。
4. 你的存储类必须是[可反构造的](../../topics/migrations/index.md#custom-deconstruct-method)，这样当它被用在迁移中的字段上时才能被序列化。只要你的字段具有本身[可序列化](../../topics/migrations/index.md#migration-serializing)的参数，就可以为此使用 `django.utils.deconstruct.deconstructible` 类装饰器（Django 在 FileSystemStorage 上用的就是它）。

默认情况下，以下方法会抛出 `NotImplementedError`，通常必须被覆盖：

- [`Storage.delete()`](https://docs.djangoproject.com/en/6.1/ref/files/storage/#django.core.files.storage.Storage.delete)
- [`Storage.exists()`](https://docs.djangoproject.com/en/6.1/ref/files/storage/#django.core.files.storage.Storage.exists)
- [`Storage.listdir()`](https://docs.djangoproject.com/en/6.1/ref/files/storage/#django.core.files.storage.Storage.listdir)
- [`Storage.size()`](https://docs.djangoproject.com/en/6.1/ref/files/storage/#django.core.files.storage.Storage.size)
- [`Storage.url()`](https://docs.djangoproject.com/en/6.1/ref/files/storage/#django.core.files.storage.Storage.url)

不过请注意，这些方法并非全都必需，可能会被有意省略。事实上，可以让每个方法都不实现，存储仍然能工作。

举例来说，如果列出某些存储后端的内容代价高昂，你可能会决定不实现 `Storage.listdir()`。

另一个例子是只处理文件写入的后端。在这种情况下，你不需要实现上述任何方法。

最终，实现这些方法中的哪些由你决定。让某些方法保持未实现，会得到一个部分（可能损坏）的接口。

你通常还会用到专为自定义存储对象设计的钩子。它们包括：

**_open(*name*, *mode='rb'*)**

**必需**。

由 `Storage.open()` 调用，这是存储类实际打开文件的机制。它必须返回一个 `File` 对象，不过在大多数情况下，你会希望在这里返回某个子类，以实现后端存储系统特有的逻辑。当文件不存在时，应抛出 [`FileNotFoundError`](https://docs.python.org/3/builtins/exceptions.html#FileNotFoundError) 异常。

**_save(*name*, *content*)**

由 `Storage.save()` 调用。`name` 此时已经过 `get_valid_name()` 和 `get_available_name()` 处理，而 `content` 本身是一个 `File` 对象。

应返回所保存文件的实际名称（通常是传入的 `name`，但如果存储需要更改文件名，则返回新名称）。

**get_valid_name(*name*)**

返回适合底层存储系统使用的文件名。传给该方法的 `name` 参数要么是发送到服务器的原始文件名，要么（如果 `upload_to` 是可调用对象）是该可调用对象在去掉任何路径信息之后返回的文件名。覆盖此方法可自定义非标准字符如何转换为安全的文件名。

`Storage` 上提供的代码只保留原始文件名中的字母数字字符、句点和下划线，移除其他所有内容。

**get_alternative_name(*file_root*, *file_ext*)**

根据 `file_root` 和 `file_ext` 参数返回一个替代文件名。默认情况下，会在扩展名之前的文件名后追加一个下划线加随机的 7 个字母数字字符。

**get_available_name(*name*, *max_length=None*)**

返回一个在存储机制中可用的文件名，可能会参考所提供的文件名。传给该方法的 `name` 参数已经按上文所述的 `get_valid_name()` 方法清理为对存储系统有效的文件名。

如果提供了 `max_length`，文件名长度将不超过它。如果找不到可用的唯一文件名，则抛出 [`SuspiciousFileOperation`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.core.exceptions.SuspiciousOperation) 异常。

如果已存在名为 `name` 的文件，则会调用 `get_alternative_name()` 来获取替代名称。

## 使用你的自定义存储引擎

在 Django 中使用自定义存储的第一步，是告诉 Django 你将使用的文件存储后端。这通过 [`STORAGES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STORAGES) 配置完成。该配置把存储别名（一种在整个 Django 中引用特定存储的方式）映射到该特定存储后端的配置字典。内部字典中的配置项在 [`STORAGES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STORAGES) 文档中有完整说明。

之后即可通过别名从 [`django.core.files.storage.storages`](https://docs.djangoproject.com/en/6.1/ref/files/storage/#django.core.files.storage.storages) 字典访问存储：

```python
from django.core.files.storage import storages

example_storage = storages["example"]
```
