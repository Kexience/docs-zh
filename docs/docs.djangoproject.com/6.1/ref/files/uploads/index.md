---
source_url: https://docs.djangoproject.com/en/6.1/ref/files/uploads/
source_hash: sha256:e4fc55463634301adbe8a6ab21470bf09e329d34c36d3228dd08e5ac12cb7273
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 上传的文件与上传处理器

## 上传的文件

**class UploadedFile[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/uploadedfile.py#L21)**

在文件上传过程中，实际的文件数据存储在 [`request.FILES`](../../request-response/index.md#django.http.HttpRequest.FILES) 中。这个字典中的每个条目都是一个 `UploadedFile` 对象（或其子类）——对一个已上传文件的包装。通常你会使用下列方法之一来访问上传的内容：

**UploadedFile.read()**

从文件中读取全部已上传数据。使用这个方法时务必小心：如果上传的文件很大，而你试图把它读入内存，就可能压垮系统。你大概想改用 `chunks()`，见下文。

**UploadedFile.multiple_chunks(*chunk_size=None*)**

如果上传的文件足够大，需要分多块读取，则返回 `True`。默认情况下，任何大于 2.5 MB 的文件都会如此，但这是可配置的，见下文。

**UploadedFile.chunks(*chunk_size=None*)**

返回文件各数据块的生成器。如果 `multiple_chunks()` 为 `True`，你应当改用这个方法在循环中读取，而不要用 `read()`。

在实践中，通常最方便的做法是一直使用 `chunks()`。用循环遍历 `chunks()` 而不是使用 `read()`，可以确保大文件不会压垮系统的内存。

以下是 `UploadedFile` 的一些有用属性：

**UploadedFile.name**

已上传文件的名称（例如 `my_file.txt`）。

**UploadedFile.size**

已上传文件的大小，以字节为单位。

**UploadedFile.content_type**

随文件一起上传的内容类型头部（例如 *text/plain* 或 *application/pdf*）。和任何由用户提供的数据一样，你不应信任上传的文件真的是这种类型。你仍然需要验证文件内容确实符合内容类型头部所声称的类型——“信任，但要核实”。

**UploadedFile.content_type_extra**

一个字典，包含传给 `content-type` 头部的额外参数。这通常由替你拦截并处理文件上传的服务（例如 Google App Engine）提供。因此你的处理器可能不会收到上传的文件内容，而是收到一个指向该文件的 URL 或其他引用（见 [**RFC 2388**](https://datatracker.ietf.org/doc/html/rfc2388.html#section-5.3)）。

**UploadedFile.charset**

对于 *text/** 内容类型，这是浏览器提供的字符集（即 `utf8`）。同样，这里最好的策略是“信任，但要核实”。

> **注意**
>
> 与普通的 Python 文件一样，你可以迭代已上传文件来逐行读取：
>
> ```python
> for line in uploadedfile:
>     do_something_with(line)
> ```
>
> 行是用 [通用换行符](https://docs.python.org/3/glossary.html#term-universal-newlines) 切分的。以下写法都被视为行结束：Unix 的换行约定 `'\n'`、Windows 的约定 `'\r\n'`，以及旧式 Macintosh 的约定 `'\r'`。

`UploadedFile` 的子类包括：

**class TemporaryUploadedFile[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/uploadedfile.py#L74)**

上传到临时位置的文件（即流式写入磁盘）。此类由 [`TemporaryFileUploadHandler`](#django.core.files.uploadhandler.TemporaryFileUploadHandler) 使用。除了 [`UploadedFile`](#django.core.files.uploadedfile.UploadedFile) 的方法之外，它还有一个额外的方法：

**TemporaryUploadedFile.temporary_file_path()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/uploadedfile.py#L86)**

返回临时上传文件的完整路径。

**class InMemoryUploadedFile[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/uploadedfile.py#L100)**

上传到内存中的文件（即流式写入内存）。此类由 [`MemoryFileUploadHandler`](#django.core.files.uploadhandler.MemoryFileUploadHandler) 使用。

## 内置上传处理器

[`MemoryFileUploadHandler`](#django.core.files.uploadhandler.MemoryFileUploadHandler) 与 [`TemporaryFileUploadHandler`](#django.core.files.uploadhandler.TemporaryFileUploadHandler) 一起提供了 Django 默认的文件上传行为：把小的文件读入内存，把大的文件写到磁盘。它们位于 `django.core.files.uploadhandler` 中。

**class MemoryFileUploadHandler[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/uploadhandler.py#L194)**

把上传数据流式写入内存的文件上传处理器（用于小文件）。

**class TemporaryFileUploadHandler[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/uploadhandler.py#L162)**

使用 [`TemporaryUploadedFile`](#django.core.files.uploadedfile.TemporaryUploadedFile) 把数据流式写入临时文件的上传处理器。

## 编写自定义上传处理器

**class FileUploadHandler[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/uploadhandler.py#L70)**

所有文件上传处理器都应当继承 `django.core.files.uploadhandler.FileUploadHandler`。你可以在任何地方定义上传处理器。

### 必需的方法

自定义的文件上传处理器**必须**定义下列方法：

**FileUploadHandler.receive_data_chunk(*raw_data*, *start*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/uploadhandler.py#L127)**

接收来自文件上传的一块“数据”。

`raw_data` 是一个字节串，包含上传的数据。

`start` 是文件中该 `raw_data` 数据块的起始位置。

你返回的数据会被送入后续上传处理器的 `receive_data_chunk` 方法。这样一来，一个处理器可以充当其他处理器的“过滤器”。

在 `receive_data_chunk` 中返回 `None`，就能让其余的上传处理器跳过这一数据块。如果你自己存储上传数据，并且不希望后续处理器再保存一份副本，这会很有用。

如果你抛出 `StopUpload` 或 `SkipFile` 异常，上传会被中止，或者文件会被完全跳过。

**FileUploadHandler.file_complete(*file_size*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/uploadhandler.py#L136)**

在一个文件上传完成时调用。

该处理器应当返回一个 `UploadedFile` 对象，它会被存入 `request.FILES`。处理器也可以返回 `None`，表示该 `UploadedFile` 对象应当由后续上传处理器提供。

### 可选的方法

自定义上传处理器也可以定义下列任一可选方法或属性：

**FileUploadHandler.chunk_size**

Django 应当存入内存并送入处理器的“数据块”大小，以字节为单位。也就是说，该属性控制送入 `FileUploadHandler.receive_data_chunk` 的数据块大小。

为获得最佳性能，数据块大小应当能被 `4` 整除，并且不应超过 2 GB（2³¹ 字节）。当多个处理器提供了多个数据块大小时，Django 会使用任一处理器定义的最小数据块大小。

默认值是 64\*2¹⁰ 字节，即 64 KB。

**FileUploadHandler.new_file(*field_name*, *file_name*, *content_type*, *content_length*, *charset*, *content_type_extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/uploadhandler.py#L105)**

回调，表示一个新的文件上传正在开始。它会在任何数据被送入任何上传处理器之前被调用。

`field_name` 是文件 `<input>` 字段的字符串名称。

`file_name` 是浏览器提供的文件名。

`content_type` 是浏览器提供的 MIME 类型——例如 `'image/jpeg'`。

`content_length` 是浏览器给出的图片长度。有时不会提供，此时为 `None`。

`charset` 是浏览器给出的字符集（即 `utf8`）。与 `content_length` 一样，有时不会提供。

`content_type_extra` 是关于该文件的来自 `content-type` 头部的额外信息。见 [`UploadedFile.content_type_extra`](#django.core.files.uploadedfile.UploadedFile.content_type_extra)。

该方法可以抛出 `StopFutureHandlers` 异常，以阻止后续处理器处理此文件。

**FileUploadHandler.upload_complete()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/uploadhandler.py#L147)**

回调，表示整个上传（所有文件）已完成。

**FileUploadHandler.upload_interrupted()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/uploadhandler.py#L154)**

回调，表示上传被中断，例如用户在文件上传过程中关闭了浏览器。

**FileUploadHandler.handle_raw_input(*input_data*, *META*, *content_length*, *boundary*, *encoding*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/files/uploadhandler.py#L85)**

允许处理器完全接管原始 HTTP 输入的解析。

`input_data` 是一个支持 `read()` 的类文件对象。

`META` 与 `request.META` 是同一个对象。

`content_length` 是 `input_data` 中数据的长度。不要从 `input_data` 中读取超过 `content_length` 字节的数据。

`boundary` 是此请求的 MIME 边界。

`encoding` 是请求的编码。

如果你希望上传处理继续进行，返回 `None`；如果你想直接返回适合该请求的新数据结构，则返回 `(POST, FILES)` 元组。
