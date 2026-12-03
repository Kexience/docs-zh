---
source_url: https://docs.djangoproject.com/en/6.1/ref/unicode/
source_hash: sha256:5db21a770a08e8210bcd176a873158fd80d6dafa15df86b72a7c996aac13d416
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# Unicode 数据

Django 在各处都支持 Unicode 数据。

如果你编写的应用中使用的数据或模板采用 ASCII 之外的编码，本文档会告诉你需要了解的内容。

## 创建数据库

确保你的数据库配置为能够存储任意字符串数据。通常这意味着为它指定 UTF-8 或 UTF-16 编码。如果你使用限制更强的编码——例如 latin1（iso8859-1）——就无法在数据库中存储某些字符，信息会丢失。

- MySQL 用户请参阅 [MySQL 手册](https://dev.mysql.com/doc/refman/en/charset-database.html)，了解如何设置或更改数据库字符集编码。
- PostgreSQL 用户请参阅 [PostgreSQL 手册](https://www.postgresql.org/docs/current/multibyte.html#MULTIBYTE-SETTING)，了解如何以正确的编码创建数据库。
- Oracle 用户请参阅 [Oracle 手册](https://docs.oracle.com/en/database/oracle/oracle-database/21/nlspg/index.html)，了解如何设置（[第 2 节](https://docs.oracle.com/en/database/oracle/oracle-database/21/nlspg/choosing-character-set.html)）或更改（[第 11 节](https://docs.oracle.com/en/database/oracle/oracle-database/21/nlspg/character-set-migration.html)）数据库字符集编码。
- SQLite 用户无需做任何事。SQLite 内部始终使用 UTF-8 编码。

Django 的所有数据库后端都会自动把字符串转换成与数据库通信所需的合适编码。它们也会自动把从数据库取回的字符串转换成字符串。你甚至不需要告诉 Django 你的数据库使用什么编码：这一切都是透明处理的。

更多内容请参阅下文的“数据库 API”一节。

## 通用字符串处理

每当你在 Django 中使用字符串——例如在数据库查找中、模板渲染中或其他任何地方——编码这些字符串时都有两种选择。你可以使用普通字符串或字节串（以 ‘b’ 开头）。

> **警告**
>
> 字节串不携带任何关于其编码的信息。因此我们必须做某种假设，Django 假定所有字节串都是 UTF-8。
>
> 如果你把以其他格式编码的字符串传给 Django，事情会以各种有趣的方式出错。通常 Django 会在某个时刻抛出 `UnicodeDecodeError`。

如果你的代码只使用 ASCII 数据，那么使用普通字符串是安全的，可以随意传递它们，因为 ASCII 是 UTF-8 的子集。

不要被误导，以为如果 [`DEFAULT_CHARSET`](../settings/index.md#std-setting-DEFAULT_CHARSET) 配置被设为 `'utf-8'` 之外的值，你就可以在字节串中使用那种编码！[`DEFAULT_CHARSET`](../settings/index.md#std-setting-DEFAULT_CHARSET) 只适用于模板渲染（以及电子邮件）所产生的字符串。Django 始终假定内部字节串使用 UTF-8 编码。原因是 [`DEFAULT_CHARSET`](../settings/index.md#std-setting-DEFAULT_CHARSET) 配置实际上并不由你（如果你是该应用的开发者）控制。它由安装和使用你的应用的人控制——而如果那个人选择了不同的配置，你的代码仍然必须继续正常工作。因此，它不能依赖该配置。

在大多数情况下，Django 处理字符串时会先把它们转换成字符串，然后再做其他事情。所以作为一般规则，如果你传入的是字节串，就要做好在结果中收到字符串的准备。

### 已翻译的字符串

除了字符串和字节串之外，使用 Django 时你还会遇到第三种类似字符串的对象。框架的国际化功能引入了“惰性翻译”（lazy translation）的概念——一个已标记为需要翻译、但实际翻译结果要等到该对象在字符串中被使用时才确定的字符串。当翻译的语言环境直到字符串被使用时才知道（尽管该字符串可能最初是在代码首次导入时创建的）时，这个功能很有用。

通常情况下你不必担心惰性翻译。只需注意，如果你检查一个对象而它声称是 `django.utils.functional.__proxy__` 对象，那么它就是惰性翻译。以该惰性翻译为参数调用 `str()` 会生成当前语言环境下的字符串。

关于惰性翻译对象的更多细节，请参阅[国际化](../../topics/i18n/index.md)文档。

### 有用的工具函数

因为有些字符串操作会反复出现，Django 附带了一些有用的函数，使处理字符串和字节串对象稍微容易一些。

#### 转换函数

`django.utils.encoding` 模块包含一些便于在字符串和字节串之间来回转换的函数。

- `smart_str(s, encoding='utf-8', strings_only=False, errors='strict')` 把它的输入转换成字符串。`encoding` 参数指定输入编码。（例如，Django 在处理表单输入数据时会内部使用它，因为这些数据可能不是 UTF-8 编码的。）`strings_only` 参数如果设为 True，则 Python 的数字、布尔值和 `None` 不会被转换成字符串（它们保持原来的类型）。`errors` 参数接受 Python 的 `str()` 函数在错误处理方面所接受的任何值。
- `force_str(s, encoding='utf-8', strings_only=False, errors='strict')` 在几乎所有情况下都与 `smart_str()` 完全相同。区别在于第一个参数是[惰性翻译](../../topics/i18n/translation/index.md#lazy-translations)实例时。`smart_str()` 保留惰性翻译，而 `force_str()` 强制把这些对象转成字符串（从而触发翻译）。通常你会想用 `smart_str()`。然而，在那些绝对 *必须* 拿到字符串（而不只是能转换成字符串的东西）才能工作的模板标签和过滤器中，`force_str()` 很有用。
- `smart_bytes(s, encoding='utf-8', strings_only=False, errors='strict')` 本质上是 `smart_str()` 的反向操作。它强制把第一个参数转成字节串。`strings_only` 参数的行为与 `smart_str()` 和 `force_str()` 相同。这与 Python 内置 `str()` 函数的语义略有不同，但在 Django 内部的少数地方需要这种差异。

通常你只需要用 `force_str()`。在任何可能是字符串或字节串的输入数据上尽早调用它，从那时起，你就可以把结果当作始终是字符串来处理。

#### URI 与 IRI 处理

Web 框架必须处理 URL（它是一类 IRI）。URL 的一项要求是它们只使用 ASCII 字符编码。然而在国际化环境中，你可能需要从一个 [**IRI**](https://datatracker.ietf.org/doc/html/rfc3987.html) 构造 URL——非常宽泛地说，IRI 是一种可以包含 Unicode 字符的 [**URI**](https://datatracker.ietf.org/doc/html/rfc3986.html)。请使用以下函数来引用和把 IRI 转换成 URI：

- [`django.utils.encoding.iri_to_uri()`](../utils/index.md#django.utils.encoding.iri_to_uri) 函数，它实现了 [**RFC 3987 第 3.1 节**](https://datatracker.ietf.org/doc/html/rfc3987.html#section-3.1) 所要求的从 IRI 到 URI 的转换。
- Python 标准库中的 [`urllib.parse.quote()`](https://docs.python.org/3/library/urllib.parse.html#urllib.parse.quote) 和 [`urllib.parse.quote_plus()`](https://docs.python.org/3/library/urllib.parse.html#urllib.parse.quote_plus) 函数。

这两组函数的用途略有不同，把它们区分清楚很重要。通常你会对 IRI 或 URI 路径的各个部分使用 `quote()`，以便像 ‘&’ 或 ‘%’ 这样的保留字符被正确编码。然后，你对完整的 IRI 应用 `iri_to_uri()`，它会把任何非 ASCII 字符转换成正确的编码值。

> **备注**
>
> 严格来说，说 `iri_to_uri()` 实现了 IRI 规范中的完整算法并不正确。它（尚）不执行该算法中的国际域名编码部分。

`iri_to_uri()` 函数不会改变那些在 URL 中本来就被允许的 ASCII 字符。所以举例来说，字符 ‘%’ 在传给 `iri_to_uri()` 时不会被进一步编码。这意味着你可以把完整的 URL 传给这个函数，而它不会搞乱查询字符串之类的东西。

一个例子也许能说明这一点：

```pycon
>>> from urllib.parse import quote
>>> from django.utils.encoding import iri_to_uri
>>> quote("Paris & Orléans")
'Paris%20%26%20Orl%C3%A9ans'
>>> iri_to_uri("/favorites/François/%s" % quote("Paris & Orléans"))
'/favorites/Fran%C3%A7ois/Paris%20%26%20Orl%C3%A9ans'
```

如果你仔细看，可以看到在第二个例子中由 `quote()` 生成的部分在传给 `iri_to_uri()` 时没有被二次引用。这是一个非常重要且有用的特性。它意味着你可以在构造 IRI 时不必担心它是否包含非 ASCII 字符，然后在最后直接对结果调用 `iri_to_uri()`。

类似地，Django 提供了 [`django.utils.encoding.uri_to_iri()`](../utils/index.md#django.utils.encoding.uri_to_iri)，它按照 [**RFC 3987 第 3.2 节**](https://datatracker.ietf.org/doc/html/rfc3987.html#section-3.2) 实现从 URI 到 IRI 的转换。

一个演示示例：

```pycon
>>> from django.utils.encoding import uri_to_iri
>>> uri_to_iri("/%E2%99%A5%E2%99%A5/?utf8=%E2%9C%93")
'/♥♥/?utf8=✓'
>>> uri_to_iri("%A9hello%3Fworld")
'%A9hello%3Fworld'
```

在第一个例子中，UTF-8 字符被解除引用。在第二个例子中，百分号编码保持不变，因为它们落在有效的 UTF-8 范围之外，或者表示保留字符。

`iri_to_uri()` 和 `uri_to_iri()` 两个函数都是幂等的，这意味着下面这一点始终成立：

```python
iri_to_uri(iri_to_uri(some_string)) == iri_to_uri(some_string)
uri_to_iri(uri_to_iri(some_string)) == uri_to_iri(some_string)
```

所以你可以在同一个 URI/IRI 上安全地多次调用它，而不用担心二次引用的问题。

## 模型

由于所有字符串都以 `str` 对象的形式从数据库返回，当 Django 从数据库取回数据时，基于字符的模型字段（CharField、TextField、URLField 等）会包含 Unicode 值。这 *始终* 如此，即使数据能放进 ASCII 字节串也是如此。

你可以在创建模型或填充字段时传入字节串，Django 会在需要时把它转换成字符串。

### 在 `get_absolute_url()` 中小心处理

URL 只能包含 ASCII 字符。如果你要用可能非 ASCII 的数据片段构造 URL，请注意以适合 URL 的方式对结果进行编码。[`reverse()`](../urlresolvers/index.md#django.urls.reverse) 函数会自动为你处理这一点。

如果你是手动构造 URL（即 *不* 使用 `reverse()` 函数），就需要自己处理编码。在这种情况下，请使用[上文](#id1)记录的 `iri_to_uri()` 和 `quote()` 函数。例如：

```python
from urllib.parse import quote
from django.utils.encoding import iri_to_uri

def get_absolute_url(self):
    url = "/person/%s/?x=0&y=0" % quote(self.location)
    return iri_to_uri(url)
```

即使 `self.location` 是类似 “Jack visited Paris & Orléans” 这样的内容，这个函数也会返回正确编码的 URL。（实际上，在上面的例子中 `iri_to_uri()` 调用并不是严格必需的，因为所有非 ASCII 字符在第一行的引用中就已经被移除了。）

## 模板

手动创建模板时使用字符串：

```python
from django.template import Template

t2 = Template("This is a string template.")
```

但常见的情况是从文件系统读取模板。如果你的模板文件不是以 UTF-8 编码存储的，请调整 [`TEMPLATES`](../settings/index.md#std-setting-TEMPLATES) 配置。内置的 [`django`](../../topics/templates/index.md#module-django.template.backends.django) 后端提供了 `'file_charset'` 选项，用于更改从磁盘读取文件时使用的编码。

[`DEFAULT_CHARSET`](../settings/index.md#std-setting-DEFAULT_CHARSET) 配置控制渲染后模板的编码。它默认为 UTF-8。

### 模板标签与过滤器

编写自己的模板标签和过滤器时，有几点提示值得记住：

- 模板标签的 `render()` 方法和模板过滤器始终返回字符串。
- 在这些地方优先使用 `force_str()` 而不是 `smart_str()`。标签渲染和过滤器调用发生在模板渲染过程中，因此把惰性翻译对象转换成字符串这件事推迟没有好处。在那个时候只处理字符串会更简单。

## 文件

如果你打算允许用户上传文件，必须确保用来运行 Django 的环境配置为能处理非 ASCII 文件名。如果你的环境配置不正确，在保存文件名或内容包含非 ASCII 字符的文件时，你会遇到 `UnicodeEncodeError` 异常。

文件系统对 UTF-8 文件名的支持各不相同，并且可能取决于环境。可以在交互式 Python shell 中运行以下命令来检查你当前的配置：

```python
import sys

sys.getfilesystemencoding()
```

它应该输出 “UTF-8”。

`LANG` 环境变量负责在 Unix 平台上设置期望的编码。关于设置该变量的合适语法和位置，请查阅你的操作系统和应用服务器的文档。示例请参阅[如何配合 Apache 和 mod_wsgi 使用 Django](../../howto/deployment/wsgi/modwsgi/index.md)。

在你的开发环境中，你可能需要在 `~.bashrc` 中添加类似下面这样的设置：

```bash
export LANG="en_US.UTF-8"
```

## 表单提交

HTML 表单提交是个棘手的领域。无法保证提交内容会包含编码信息，这意味着框架可能不得不猜测所提交数据的编码。

Django 采用“惰性”的方式来解码表单数据。`HttpRequest` 对象中的数据只在你访问它时才解码。实际上，大多数数据根本不会被解码。只有 `HttpRequest.GET` 和 `HttpRequest.POST` 这两个数据结构会应用解码。这两个字段会把其成员作为 Unicode 数据返回。`HttpRequest` 的所有其他属性和方法都完全按客户端提交的方式返回数据。

默认情况下，[`DEFAULT_CHARSET`](../settings/index.md#std-setting-DEFAULT_CHARSET) 配置被用作表单数据的假定编码。如果你需要为某个特定表单更改这一点，可以在 `HttpRequest` 实例上设置 `encoding` 属性。例如：

```python
def some_view(request):
    # We know that the data must be encoded as KOI8-R (for some reason).
    request.encoding = "koi8-r"
    ...
```

你甚至可以在访问过 `request.GET` 或 `request.POST` 之后更改编码，之后的所有访问都会使用新编码。

大多数开发者不需要操心更改表单编码，但对于要与编码不受你控制的遗留系统通信的应用来说，这是一个有用的特性。

Django 不会解码文件上传的数据，因为这些数据通常被当作字节集合而非字符串处理。那里的任何自动解码都会改变字节流的含义。
