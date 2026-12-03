---
source_url: https://docs.djangoproject.com/en/6.1/ref/files/storage/
source_hash: sha256:1cfa38a02c4872d24b72e5aca4d962fcc5b5adfde1be47fe6a868abf4b78adf4
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 文件存储 API

## 获取默认存储类

Django 提供了便捷的方式访问默认存储类：

**storages**

一个类字典对象，允许使用 [`STORAGES`](../../settings/index.md#std-setting-STORAGES) 中定义的别名来获取存储实例。

`storages` 有一个属性 `backends`，其默认值是 [`STORAGES`](../../settings/index.md#std-setting-STORAGES) 中提供的原始值。

此外，`storages` 提供了一个 `create_storage()` 方法，接受 [`STORAGES`](../../settings/index.md#std-setting-STORAGES) 中为某个后端使用的字典，并基于该后端定义返回一个存储实例。这对于需要在测试中实例化存储的第三方包可能很有用：

```pycon
>>> from django.core.files.storage import storages
>>> storages.backends
{'default': {'BACKEND': 'django.core.files.storage.FileSystemStorage'},
 'staticfiles': {'BACKEND': 'django.contrib.staticfiles.storage.StaticFilesStorage'},
 'custom': {'BACKEND': 'package.storage.CustomStorage'}}
>>> storage_instance = storages.create_storage({"BACKEND": "package.storage.CustomStorage"})
```

**class DefaultStorage[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/storage/__init__.py#L21)**

[`DefaultStorage`](#django.core.files.storage.DefaultStorage) 提供对默认存储系统的惰性访问，该存储系统由 [`STORAGES`](../../settings/index.md#std-setting-STORAGES) 中的 `default` 键定义。[`DefaultStorage`](#django.core.files.storage.DefaultStorage) 内部使用 [`storages`](#django.core.files.storage.storages)。

**default_storage**

[`default_storage`](#django.core.files.storage.default_storage) 是 [`DefaultStorage`](#django.core.files.storage.DefaultStorage) 的一个实例。

## `FileSystemStorage` 类

**class FileSystemStorage(*location=None*, *base_url=None*, *file_permissions_mode=None*, *directory_permissions_mode=None*, *allow_overwrite=False*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/storage/filesystem.py#L19)**

[`FileSystemStorage`](#django.core.files.storage.FileSystemStorage) 类在本地文件系统上实现基本的文件存储。它继承自 [`Storage`](#django.core.files.storage.Storage)，并为它的所有公开方法提供了实现。

> **注意**
>
> 如果给定的文件名不存在，`FileSystemStorage.delete()` 方法不会抛出异常。

**location[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/storage/filesystem.py#L44)**

用于存放文件的目录的绝对路径。默认为 [`MEDIA_ROOT`](../../settings/index.md#std-setting-MEDIA_ROOT) 配置的值。

**base_url[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/storage/filesystem.py#L48)**

用于提供存储在此位置的文件访问的 URL。默认为 [`MEDIA_URL`](../../settings/index.md#std-setting-MEDIA_URL) 配置的值。

**file_permissions_mode[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/storage/filesystem.py#L54)**

文件保存时获得的文件系统权限。默认为 [`FILE_UPLOAD_PERMISSIONS`](../../settings/index.md#std-setting-FILE_UPLOAD_PERMISSIONS)。

**directory_permissions_mode[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/storage/filesystem.py#L60)**

目录保存时获得的文件系统权限。默认为 [`FILE_UPLOAD_DIRECTORY_PERMISSIONS`](../../settings/index.md#std-setting-FILE_UPLOAD_DIRECTORY_PERMISSIONS)。

**allow_overwrite**

控制是否允许用新文件覆盖已有文件的标志。默认为 `False`。

**get_created_time(*name*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/storage/filesystem.py#L220)**

返回系统 ctime（即 [`os.path.getctime()`](https://docs.python.org/3/library/os.path.html#os.path.getctime)）的 [`datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime)。在某些系统（如 Unix）上，这是最后一次元数据更改的时间；而在另一些系统（如 Windows）上，它是文件的创建时间。

## `InMemoryStorage` 类

**class InMemoryStorage(*location=None*, *base_url=None*, *file_permissions_mode=None*, *directory_permissions_mode=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/storage/memory.py#L168)**

[`InMemoryStorage`](#django.core.files.storage.InMemoryStorage) 类实现基于内存的文件存储。它没有持久化，但可以通过避免磁盘访问来加速测试。

**location[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/storage/memory.py#L193)**

分配给文件的目录名称的绝对路径。默认为 [`MEDIA_ROOT`](../../settings/index.md#std-setting-MEDIA_ROOT) 配置的值。

**base_url[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/storage/memory.py#L197)**

用于提供存储在此位置的文件访问的 URL。默认为 [`MEDIA_URL`](../../settings/index.md#std-setting-MEDIA_URL) 配置的值。

**file_permissions_mode[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/storage/memory.py#L203)**

分配给文件的文件系统权限，为与 `FileSystemStorage` 兼容而提供。默认为 [`FILE_UPLOAD_PERMISSIONS`](../../settings/index.md#std-setting-FILE_UPLOAD_PERMISSIONS)。

**directory_permissions_mode[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/storage/memory.py#L209)**

分配给目录的文件系统权限，为与 `FileSystemStorage` 兼容而提供。默认为 [`FILE_UPLOAD_DIRECTORY_PERMISSIONS`](../../settings/index.md#std-setting-FILE_UPLOAD_DIRECTORY_PERMISSIONS)。

## `Storage` 类

**class Storage[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/storage/base.py#L11)**

[`Storage`](#django.core.files.storage.Storage) 类提供了用于存储文件的标准化 API，以及一组所有其他存储系统都可以按需继承或覆盖的默认行为。

> **注意**
>
> 当方法返回不带时区信息的 `datetime` 对象时，所使用的有效时区将是 `os.environ['TZ']` 的当前值；注意这通常由 Django 的 [`TIME_ZONE`](../../settings/index.md#std-setting-TIME_ZONE) 设置。

**delete(*name*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/storage/base.py#L142)**

删除 `name` 引用的文件。如果目标存储系统不支持删除，则会改为抛出 `NotImplementedError`。

**exists(*name*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/storage/base.py#L150)**

如果存储系统中已存在给定名称引用的文件，则返回 `True`。

**get_accessed_time(*name*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/storage/base.py#L181)**

返回文件最后访问时间的 [`datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime)。对于无法返回最后访问时间的存储系统，会改为抛出 [`NotImplementedError`](https://docs.python.org/3/builtins/exceptions.html#NotImplementedError)。

如果 [`USE_TZ`](../../settings/index.md#std-setting-USE_TZ) 为 `True`，则返回一个带时区信息的 `datetime`；否则返回本地时区中不带时区信息的 `datetime`。

**get_alternative_name(*file_root*, *file_ext*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/storage/base.py#L67)**

基于 `file_root` 和 `file_ext` 参数返回一个替代文件名，在扩展名之前的文件名后会附加一个下划线加 7 个字符的随机字母数字字符串。

**get_available_name(*name*, *max_length=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/storage/base.py#L75)**

基于 `name` 参数返回一个在目标存储系统上可用于写入新内容的空闲且可用的文件名。

如果提供了 `max_length`，文件名的长度不会超过它。如果找不到空闲的唯一文件名，则会抛出 [`SuspiciousFileOperation`](../../exceptions/index.md#django.core.exceptions.SuspiciousOperation) 异常。

如果已存在名为 `name` 的文件，则会调用 [`get_alternative_name()`](../../../howto/custom-file-storage/index.md#django.core.files.storage.get_alternative_name) 来获得替代名称。

**get_created_time(*name*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/storage/base.py#L190)**

返回文件创建时间的 [`datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime)。对于无法返回创建时间的存储系统，会改为抛出 [`NotImplementedError`](https://docs.python.org/3/builtins/exceptions.html#NotImplementedError)。

如果 [`USE_TZ`](../../settings/index.md#std-setting-USE_TZ) 为 `True`，则返回一个带时区信息的 `datetime`；否则返回本地时区中不带时区信息的 `datetime`。

**get_modified_time(*name*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/storage/base.py#L199)**

返回文件最后修改时间的 [`datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime)。对于无法返回最后修改时间的存储系统，会改为抛出 [`NotImplementedError`](https://docs.python.org/3/builtins/exceptions.html#NotImplementedError)。

如果 [`USE_TZ`](../../settings/index.md#std-setting-USE_TZ) 为 `True`，则返回一个带时区信息的 `datetime`；否则返回本地时区中不带时区信息的 `datetime`。

**get_valid_name(*name*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/storage/base.py#L60)**

基于 `name` 参数返回一个适合在目标存储系统上使用的文件名。

**generate_filename(*filename*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/storage/base.py#L117)**

通过调用 [`get_valid_name`](../../../howto/custom-file-storage/index.md#django.core.files.storage.get_valid_name) 验证 `filename`，并返回一个将传给 [`save()`](#django.core.files.storage.Storage.save) 方法的文件名。

`filename` 参数可以包含由 [`FileField.upload_to`](../../models/fields/index.md#django.db.models.FileField.upload_to) 返回的路径。这种情况下，该路径不会被传给 [`get_valid_name`](../../../howto/custom-file-storage/index.md#django.core.files.storage.get_valid_name)，而是会被重新前置到结果名称之前。

默认实现使用 [`os.path`](https://docs.python.org/3/library/os.path.html#module-os.path) 操作。如果这不适合你的存储系统，请覆盖此方法。

**listdir(*path*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/storage/base.py#L159)**

列出指定路径的内容，返回两个列表组成的元组；第一项是目录，第二项是文件。对于无法提供此类列表的存储系统，会改为抛出 `NotImplementedError`。

**open(*name*, *mode='rb'*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/storage/base.py#L20)**

打开 `name` 指定的文件。注意，尽管返回的文件保证是一个 `File` 对象，但它实际上可能是某个子类。对于远程文件存储，这意味着读取/写入可能相当慢，因此请注意。

**path(*name*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/storage/base.py#L131)**

可以用 Python 标准的 `open()` 打开该文件的本地文件系统路径。对于无法从本地文件系统访问的存储系统，会改为抛出 `NotImplementedError`。

**save(*name*, *content*, *max_length=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/storage/base.py#L24)**

使用存储系统保存一个新文件，最好使用指定的名称。如果已存在名为 `name` 的文件，存储系统可能会修改文件名以获得唯一的名称。将返回所存储文件的实际名称。

`max_length` 参数会被传给 [`get_available_name()`](../../../howto/custom-file-storage/index.md#django.core.files.storage.get_available_name)。

`content` 参数必须是 [`django.core.files.File`](../file/index.md#django.core.files.File) 的实例，或者是可以被 `File` 包装的类文件对象。

**size(*name*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/storage/base.py#L168)**

返回 `name` 引用的文件的总大小，以字节为单位。对于无法返回文件大小的存储系统，会改为抛出 `NotImplementedError`。

**url(*name*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/storage/base.py#L174)**

返回可以访问 `name` 引用的文件内容的 URL。对于不支持通过 URL 访问的存储系统，会改为抛出 `NotImplementedError`。

> **还有社区维护的解决方案！**
>
> Django 拥有一个充满活力的生态系统。[社区生态](https://www.djangoproject.com/community/ecosystem/#storage-and-static-files) 页面中重点介绍了各种存储后端。Django Packages 的 [存储后端一览表](https://djangopackages.org/grids/g/storage-backends/) 提供了更多选择！
