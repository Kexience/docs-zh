---
source_url: https://docs.djangoproject.com/en/6.1/howto/outputting-csv/
source_hash: sha256:a4ea9a1c65ac61697fbccd579e1277751b864c9daf359f49c14a97b81cfa68bb
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 如何生成 CSV 输出

本文档说明如何用 Django 视图动态输出 CSV（逗号分隔值）。要做到这一点，你可以使用 Python 的 CSV 库，也可以使用 Django 模板系统。

## 使用 Python 的 CSV 库

Python 自带一个 CSV 库：[`csv`](https://docs.python.org/3/library/csv.html#module-csv)。把它与 Django 配合使用的关键在于：[`csv`](https://docs.python.org/3/library/csv.html#module-csv) 模块生成 CSV 的能力作用于类文件对象，而 Django 的 [`HttpResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse) 对象正是类文件对象。

下面是一个例子：

```python
import csv
from django.http import HttpResponse

def some_view(request):
    # Create the HttpResponse object with the appropriate CSV header.
    response = HttpResponse(
        content_type="text/csv",
        headers={"Content-Disposition": 'attachment; filename="somefilename.csv"'},
    )

    writer = csv.writer(response)
    writer.writerow(["First row", "Foo", "Bar", "Baz"])
    writer.writerow(["Second row", "A", "B", "C", '"Testing"', "Here's a quote"])

    return response
```

代码和注释应当已经不言自明，不过有几点值得提一下：

- 响应带有一个特殊的 MIME 类型 *text/csv*。这告诉浏览器该文档是 CSV 文件，而不是 HTML 文件。如果省略它，浏览器很可能把输出当作 HTML 来解释，从而在浏览器窗口里显示成又丑又吓人的乱码。
- 响应会多出一个 `Content-Disposition` 头，其中包含 CSV 文件的名称。这个文件名是任意的，你想叫什么都行。浏览器会在“另存为……”对话框等地方使用它。
- 你可以把 `response` 作为 `csv.writer` 的第一个参数传入，从而接入 CSV 生成 API。`csv.writer` 函数期望一个类文件对象，而 [`HttpResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse) 对象正好符合要求。
- 对 CSV 文件中的每一行，调用 `writer.writerow`，并给它传入一个[可迭代对象](https://docs.python.org/3/glossary.html#term-iterable)。
- CSV 模块会替你处理引号问题，因此你不必担心转义含有引号或逗号的字符串。把原始字符串交给 `writerow()`，它会处理妥当。

### 流式输出大型 CSV 文件

处理会生成超大响应的视图时，你可能需要考虑改用 Django 的 [`StreamingHttpResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.StreamingHttpResponse)。例如，把一个生成耗时很长的文件改为流式输出，就可以避免在服务器生成响应期间，负载均衡器把本来会超时的连接断开。

在这个示例中，我们充分利用 Python 生成器来高效地组装和传输一个大型 CSV 文件。各行被分批处理，以减少 HTTP 开销，并在配合 [`GZipMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.middleware.gzip.GZipMiddleware) 使用时提高压缩效率：

```python
import csv
from itertools import batched

from django.http import StreamingHttpResponse

class Echo:
    """An object that implements just the write method of the file-like
    interface.
    """

    def write(self, value):
        """Write the value by returning it, instead of storing in a buffer."""
        return value

def some_streaming_csv_view(request):
    """A view that streams a large CSV file."""
    # Generate a sequence of rows. The range is based on the maximum number of
    # rows that can be handled by a single sheet in most spreadsheet
    # applications.
    rows = (["Row {}".format(idx), str(idx)] for idx in range(65536))
    pseudo_buffer = Echo()
    writer = csv.writer(pseudo_buffer)

    def stream_batched_rows():
        for batch in batched(rows, 100):
            yield "".join(writer.writerow(row) for row in batch)

    return StreamingHttpResponse(
        stream_batched_rows(),
        content_type="text/csv",
        headers={"Content-Disposition": 'attachment; filename="somefilename.csv"'},
    )
```

## 使用模板系统

另一种做法是使用 [Django 模板系统](../../topics/templates/index.md) 来生成 CSV。这比使用方便的 Python [`csv`](https://docs.python.org/3/library/csv.html#module-csv) 模块更底层一些，但为了完整性，这里也给出这种方案。

这里的思路是把一个项目列表传给模板，让模板在 [`for`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatetag-for) 循环中输出逗号。

下面是一个例子，它生成与上面相同的 CSV 文件：

```python
from django.http import HttpResponse
from django.template import loader

def some_view(request):
    # Create the HttpResponse object with the appropriate CSV header.
    response = HttpResponse(
        content_type="text/csv",
        headers={"Content-Disposition": 'attachment; filename="somefilename.csv"'},
    )

    # The data is hardcoded here, but you could load it from a database or
    # some other source.
    csv_data = (
        ("First row", "Foo", "Bar", "Baz"),
        ("Second row", "A", "B", "C", '"Testing"', "Here's a quote"),
    )

    t = loader.get_template("my_template_name.txt")
    c = {"data": csv_data}
    response.write(t.render(c))
    return response
```

这个例子与前一个例子唯一的区别在于：这里用的是模板加载，而不是 CSV 模块。其余代码——例如 `content_type='text/csv'`——完全一样。

然后，创建模板 `my_template_name.txt`，内容如下：

```html+django
{% for row in data %}"{{ row.0|addslashes }}", "{{ row.1|addslashes }}", "{{ row.2|addslashes }}", "{{ row.3|addslashes }}", "{{ row.4|addslashes }}"
{% endfor %}
```

这个简短的模板遍历给定的数据，为每一行输出一行 CSV。它使用 [`addslashes`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatefilter-addslashes) 模板过滤器来确保引号不会引起问题。

## 其他基于文本的格式

请注意，这里并没有多少内容是 CSV 专用的——只是输出格式特殊而已。你可以用这两种技术中的任意一种来输出任何你能想到的基于文本的格式。你还可以用类似的技术生成任意二进制数据；参见[如何生成 PDF 文件](../outputting-pdf/index.md) 中的例子。
