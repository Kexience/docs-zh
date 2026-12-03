---
source_url: https://docs.djangoproject.com/en/6.1/howto/outputting-pdf/
source_hash: sha256:edd6c61e4c72136825c647f4ff4eeb08cd85803811cf738117f040b2b8e9f135
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 如何生成 PDF 文件

本文档说明如何用 Django 视图动态输出 PDF 文件。这要归功于优秀的开源 Python PDF 库 [ReportLab](https://docs.reportlab.com/)。

动态生成 PDF 文件的好处在于：你可以为不同的用途创建定制的 PDF——比如，为不同的用户或不同的内容片段生成。

例如，[kusports.com](https://www2.kusports.com/) 曾用 Django 为参加“三月疯狂”竞猜活动的人生成定制的、便于打印的 NCAA 锦标赛对阵表，格式为 PDF。

## 安装 ReportLab

ReportLab 库[可以在 PyPI 上获取](https://pypi.org/project/reportlab/)。此外还可以下载一份[用户指南](https://www.reportlab.com/docs/reportlab-userguide.pdf)（它恰好也是一个 PDF 文件，这并非巧合）。你可以用 `pip` 安装 ReportLab：

**Linux/macOS**

```console
$ python -m pip install reportlab
```

**Windows**

```text
...\> py -m pip install reportlab
```

在 Python 交互式解释器中导入它，以测试安装是否成功：

```pycon
>>> import reportlab
```

如果该命令没有抛出任何错误，说明安装成功。

## 编写视图

用 Django 动态生成 PDF 的关键在于：ReportLab 的 API 作用于类文件对象，而 Django 的 [`FileResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.FileResponse) 对象接受类文件对象。

下面是一个“Hello World”示例：

```python
import io
from django.http import FileResponse
from reportlab.pdfgen import canvas

def some_view(request):
    # Create a file-like buffer to receive PDF data.
    buffer = io.BytesIO()

    # Create the PDF object, using the buffer as its "file."
    p = canvas.Canvas(buffer)

    # Draw things on the PDF. Here's where the PDF generation happens.
    # See the ReportLab documentation for the full list of functionality.
    p.drawString(100, 100, "Hello world.")

    # Close the PDF object cleanly, and we're done.
    p.showPage()
    p.save()

    # FileResponse sets the Content-Disposition header so that browsers
    # present the option to save the file.
    buffer.seek(0)
    return FileResponse(buffer, as_attachment=True, filename="hello.pdf")
```

代码和注释应当已经不言自明，不过有几点值得提一下：

- 响应会根据文件扩展名自动把 MIME 类型设为 *application/pdf*。这告诉浏览器该文档是 PDF 文件，而不是 HTML 文件或一般的 *application/octet-stream* 二进制内容。
- 当把 `as_attachment=True` 传给 `FileResponse` 时，它会设置合适的 `Content-Disposition` 头，从而告诉浏览器弹出对话框，提示/确认如何处理该文档，即使该机器上已设置了默认程序。如果省略 `as_attachment` 参数，浏览器会用其配置的 PDF 程序/插件来处理该 PDF。
- 你可以提供任意的 `filename` 参数。浏览器会在“另存为……”对话框中使用它。
- 你可以接入 ReportLab 的 API：作为第一个参数传给 `canvas.Canvas` 的同一个缓冲区，也可以交给 [`FileResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.FileResponse) 类。
- 注意，后续所有生成 PDF 的方法都是在 PDF 对象（本例中是 `p`）上调用，而不是在 `buffer` 上调用。
- 最后，重要的是要调用 PDF 文件的 `showPage()` 和 `save()`。

> **注意**
>
> ReportLab 不是线程安全的。我们的一些用户报告过这样的奇怪问题：生成 PDF 的 Django 视图在被许多人同时访问时会出现异常。

## 其他格式

请注意，这些示例中没有多少内容是 PDF 专用的——只有用到 `reportlab` 的那几处。你可以用类似的技术生成任何你能找到对应 Python 库的任意格式。另请参见[如何生成 CSV 输出](../outputting-csv/index.md)，那里有另一个示例，以及一些在生成基于文本的格式时可以使用的技巧。

> **另见**
>
> Django Packages 提供了一份[包比较](https://djangopackages.org/grids/g/pdf/)，列出有助于从 Django 生成 PDF 文件的包。
