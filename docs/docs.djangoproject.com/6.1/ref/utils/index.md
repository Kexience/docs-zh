---
source_url: https://docs.djangoproject.com/en/6.1/ref/utils/
source_hash: sha256:55aa879fc57ad448a7d80b0e47a0069fda8b2877c1f20ecf3677c2abc0fc7a7b
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# Django 工具

本文档涵盖 `django.utils` 中所有稳定的模块。`django.utils` 中的大多数模块是为内部使用而设计的，只有以下部分可被视为稳定，从而按照[内部发布弃用策略](../../internals/release-process/index.md#internal-release-deprecation-policy)保持向后兼容。

## `django.utils.cache`

该模块包含用于控制 HTTP 缓存的辅助函数。它通过管理响应的 `Vary` 头来实现这一点。其中既包含直接修补响应对象头的函数，也包含把函数改成自行修补该头的装饰器。

关于 `Vary` 头的信息，请参阅 [**RFC 9110 第 12.5.5 节**](https://datatracker.ietf.org/doc/html/rfc9110.html#section-12.5.5)。

本质上，`Vary` HTTP 头定义了缓存在构建其缓存键时应考虑哪些头。路径相同、但在 `Vary` 中列出的头的内容不同的请求，需要得到不同的缓存键，以防止返回错误的内容。

例如，[国际化](../../topics/i18n/index.md)中间件就需要按 `Accept-language` 头来区分缓存。

**patch_cache_control(*response*, ***kwargs*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/cache.py#L37)**

该函数通过把所有关键字参数添加到 `Cache-Control` 头中来修补它。转换方式如下：

- 所有关键字参数名都转为小写，下划线转换成连字符。
- 如果某个参数的值为 `True`（必须是 `True` 本身，而不只是真值），则只把参数名添加到该头中。
- 所有其他参数在对其应用 `str()` 之后，连值一起添加。

**get_max_age(*response*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/cache.py#L106)**

从响应的 Cache-Control 头中返回 max-age 的整数值（如果未找到或不是整数则返回 `None`）。

**patch_response_headers(*response*, *cache_timeout=None*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/cache.py#L274)**

给给定的 `HttpResponse` 对象添加一些有用的头：

- `Expires`
- `Cache-Control`

每个头只在尚未设置时才添加。

`cache_timeout` 以秒为单位。默认使用 [`CACHE_MIDDLEWARE_SECONDS`](../settings/index.md#std-setting-CACHE_MIDDLEWARE_SECONDS) 配置。

**add_never_cache_headers(*response*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/cache.py#L293)**

添加一个 `Expires` 头，值为当前日期/时间。

向响应添加 `Cache-Control: max-age=0, no-cache, no-store, must-revalidate,
private` 头，表明该页面永远不应被缓存。

每个头只在尚未设置时才添加。

**patch_vary_headers(*response*, *newheaders*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/cache.py#L303)**

在给定的 `HttpResponse` 对象中添加（或更新）`Vary` 头。`newheaders` 是应该出现在 `Vary` 中的头名称列表。如果头中包含星号，那么根据 [**RFC 9110 第 12.5.5 节**](https://datatracker.ietf.org/doc/html/rfc9110.html#section-12.5.5)，`Vary` 头将由单个星号 `'*'` 组成。否则，`Vary` 中已有的头不会被移除。

**get_cache_key(*request*, *key_prefix=None*, *method='GET'*, *cache=None*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/cache.py#L388)**

基于请求路径返回一个缓存键。它可用于请求阶段，因为它从全局路径注册表中取出需要考虑的头列表，并用这些头构建缓存键来进行比对。

如果没有存储的头列表，说明页面需要重建，因此该函数返回 `None`。

**learn_cache_key(*request*, *response*, *cache_timeout=None*, *key_prefix=None*, *cache=None*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/cache.py#L410)**

从响应对象中获知某个请求路径需要考虑哪些头。它把这些头存入全局路径注册表，以便以后访问该路径时知道需要考虑哪些头，而无需构建响应对象本身。这些头在响应的 `Vary` 头中命名，但我们希望避免生成响应。

用于生成缓存键的头列表与页面本身存储在同一缓存中。如果缓存让某些数据因过期而被移出缓存，这意味着我们必须构建一次响应，才能读到 Vary 头，从而得到用于缓存键的头列表。

## `django.utils.dateparse`

该模块中定义的函数具有以下共同属性：

- 它们接受 ISO 8601 日期/时间格式（或一些相近的替代格式）的字符串，并返回 Python 的 [`datetime`](https://docs.python.org/3/library/datetime.html#module-datetime) 模块中相应类的对象。
- 如果输入格式良好但不是有效的日期或时间，它们会抛出 [`ValueError`](https://docs.python.org/3/builtins/exceptions.html#ValueError)。
- 如果输入格式完全不合规，它们返回 `None`。
- 它们接受最高到皮秒分辨率的输入，但会截断到微秒，因为这是 Python 所支持的。

**parse_date(*value*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/dateparse.py#L68)**

解析字符串并返回 [`datetime.date`](https://docs.python.org/3/library/datetime.html#datetime.date)。

**parse_time(*value*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/dateparse.py#L82)**

解析字符串并返回 [`datetime.time`](https://docs.python.org/3/library/datetime.html#datetime.time)。

不支持 UTC 偏移量；如果 `value` 描述了偏移量，该偏移量会被忽略，返回一个不带时区信息的 [`datetime.time`](https://docs.python.org/3/library/datetime.html#datetime.time)。

**parse_datetime(*value*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/dateparse.py#L104)**

解析字符串并返回 [`datetime.datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime)。

支持 UTC 偏移量；如果 `value` 描述了偏移量，结果的 `tzinfo` 属性是一个 [`datetime.timezone`](https://docs.python.org/3/library/datetime.html#datetime.timezone) 实例。

**parse_duration(*value*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/dateparse.py#L132)**

解析字符串并返回 [`datetime.timedelta`](https://docs.python.org/3/library/datetime.html#datetime.timedelta)。

期望数据格式为 `"DD HH:MM:SS.uuuuuu"`、`"DD HH:MM:SS,uuuuuu"`，或 ISO 8601 规定的格式（例如 `P4DT1H15M20S`，等价于 `4 1:15:20`），或 PostgreSQL 的日-时间间隔格式（例如 `3 days 04:05:06`）。

> **不支持年和月**
>
> 不支持 ISO 8601 的年（`Y`）和月（`M`），因为它们无法用 [`timedelta`](https://docs.python.org/3/library/datetime.html#datetime.timedelta) 表示。

Django 6.1 中的变更：

ISO 8601 时长解析现在支持周（`PnW`）。

## `django.utils.decorators`

**method_decorator(*decorator*, *name=''*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/decorators.py#L61)**

把函数装饰器转换成方法装饰器。它可用于装饰方法或类；在后一种情况下，`name` 是要装饰的方法的名称，并且是必需的。

`decorator` 也可以是一个函数列表或元组。它们会按相反的顺序被包装，从而使调用顺序与这些函数在列表/元组中出现的顺序一致。

示例用法请参阅[装饰基于类的视图](../../topics/class-based-views/intro/index.md#id1)。

**decorator_from_middleware(*middleware_class*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/decorators.py#L114)**

给定一个中间件类，返回一个视图装饰器。这让你可以按视图使用中间件功能。创建的中间件不传入任何参数。

它假定中间件与 Django 1.9 及更早版本的旧式风格兼容（具有 `process_request()`、`process_exception()` 和 `process_response()` 之类的方法）。

**decorator_from_middleware_with_args(*middleware_class*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/decorators.py#L98)**

类似 `decorator_from_middleware`，但返回一个接受要传给 middleware_class 的参数函数。例如，[`cache_page()`](../../topics/cache/index.md#django.views.decorators.cache.cache_page) 装饰器就是这样从 `CacheMiddleware` 创建的：

```python
cache_page = decorator_from_middleware_with_args(CacheMiddleware)

@cache_page(3600)
def my_view(request):
    pass
```

**sync_only_middleware(*middleware*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/decorators.py#L214)**

把中间件标记为[仅同步](../../topics/http/middleware/index.md#async-middleware)。（这是 Django 的默认行为，但这样可以在未来某个发行版中默认值发生变化时让你保持前瞻性。）

**async_only_middleware(*middleware*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/decorators.py#L224)**

把中间件标记为[仅异步](../../topics/http/middleware/index.md#async-middleware)。当从 WSGI 请求路径调用它时，Django 会把它包装在异步事件循环中。

**sync_and_async_middleware(*middleware*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/decorators.py#L204)**

把中间件标记为[同步与异步兼容](../../topics/http/middleware/index.md#async-middleware)，这样可以避免转换请求。要使用这个装饰器，你必须实现对当前请求类型的检测。细节请参阅[异步中间件文档](../../topics/http/middleware/index.md#async-middleware)。

## `django.utils.encoding`

**smart_str(*s*, *encoding='utf-8'*, *strings_only=False*, *errors='strict'*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/encoding.py#L20)**

返回表示任意对象 `s` 的 `str` 对象。使用 `encoding` 编解码器处理字节串。

如果 `strings_only` 为 `True`，则不转换（某些）不像字符串的对象。

**is_protected_type(*obj*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/encoding.py#L44)**

判断该对象实例是否属于受保护类型。

受保护类型的对象在传给 `force_str(strings_only=True)` 时会被原样保留。

**force_str(*s*, *encoding='utf-8'*, *strings_only=False*, *errors='strict'*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/encoding.py#L53)**

类似 `smart_str()`，区别在于惰性实例会被解析成字符串，而不是保留为惰性对象。

如果 `strings_only` 为 `True`，则不转换（某些）不像字符串的对象。

**smart_bytes(*s*, *encoding='utf-8'*, *strings_only=False*, *errors='strict'*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/encoding.py#L75)**

返回任意对象 `s` 的字节串版本，按 `encoding` 中指定的方式编码。

如果 `strings_only` 为 `True`，则不转换（某些）不像字符串的对象。

**force_bytes(*s*, *encoding='utf-8'*, *strings_only=False*, *errors='strict'*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/encoding.py#L87)**

类似 `smart_bytes`，区别在于惰性实例会被解析成字节串，而不是保留为惰性对象。

如果 `strings_only` 为 `True`，则不转换（某些）不像字符串的对象。

**iri_to_uri(*iri*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/encoding.py#L107)**

把国际化资源标识符（IRI）的一部分转换成适合纳入 URL 的 URI 部分。

这是 [**RFC 3987 第 3.1 节**](https://datatracker.ietf.org/doc/html/rfc3987.html#section-3.1) 中的算法，略有简化，因为这里假定输入是字符串而非任意字节流。

接受一个 IRI（字符串或 UTF-8 字节），返回包含编码结果的字符串。

**uri_to_iri(*uri*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/encoding.py#L155)**

把统一资源标识符转换成国际化资源标识符。

这是 [**RFC 3987 第 3.2 节**](https://datatracker.ietf.org/doc/html/rfc3987.html#section-3.2) 中的算法。

接受 ASCII 字节形式的 URI，返回包含编码结果的字符串。

**filepath_to_uri(*path*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/encoding.py#L233)**

把文件系统路径转换成适合纳入 URL 的 URI 部分。假定路径是 UTF-8 字节、字符串或 [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path)。

该方法会编码某些通常会被识别为 URI 特殊字符的字符。注意该方法不编码 ‘ 字符，因为它在 URI 中是合法字符。更多细节请参阅 JavaScript 的 `encodeURIComponent()` 函数。

返回包含编码结果的 ASCII 字符串。

**escape_uri_path(*path*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/encoding.py#L191)**

转义统一资源标识符（URI）路径部分中的不安全字符。

## `django.utils.feedgenerator`

示例用法：

```pycon
>>> from django.utils import feedgenerator
>>> feed = feedgenerator.Rss201rev2Feed(
...     title="Poynter E-Media Tidbits",
...     link="https://www.poynter.org/tag/e-media-tidbits/",
...     description="A group blog by the sharpest minds in online media/journalism/publishing.",
...     language="en",
... )
>>> feed.add_item(
...     title="Hello",
...     link="https://www.holovaty.com/test/",
...     description="Testing.",
... )
>>> with open("test.rss", "w") as fp:
...     feed.write(fp, "utf-8")
...
```

为了简化生成器的选择，可以使用 `feedgenerator.DefaultFeed`，它目前是 `Rss201rev2Feed`。

关于 RSS 各版本的定义，请参阅[关于 RSS 兼容性的迷思](https://web.archive.org/web/20110718035220/http://diveintomark.org/archives/2004/02/04/incompatible-rss)。

**get_tag_uri(*url*, *date*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/feedgenerator.py#L48)**

创建一个 TagURI。

请参阅[如何在 Atom 中生成好的 ID](https://web.archive.org/web/20110514113830/http://diveintomark.org/archives/2004/05/28/howto-atom-id)。

### `Stylesheet`

**class Stylesheet(*url*, *mimetype=''*, *media='screen'*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/feedgenerator.py#L78)**

表示一个 RSS 样式表。

**url[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/feedgenerator.py#L89)**

必需参数。样式表所在的 URL。

**mimetype[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/feedgenerator.py#L93)**

一个可选的字符串，包含样式表的 MIME 类型。如果未指定，Django 会尝试通过 Python 的 [`mimetypes.guess_type()`](https://docs.python.org/3/library/mimetypes.html#mimetypes.guess_type) 来猜测。如果你不想让自己的样式表指定 MIME 类型，请使用 `mimetype=None`。

**media**

一个可选的字符串，将用作样式表的 `media` 属性。默认为 `"screen"`。如果你不想让自己的样式表带有 `media` 属性，请使用 `media=None`。

### `SyndicationFeed`

**class SyndicationFeed[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/feedgenerator.py#L110)**

所有聚合源（syndication feed）的基类。子类应提供 `write()`。

**__init__(*title*, *link*, *description*, *language=None*, *author_email=None*, *author_name=None*, *author_link=None*, *subtitle=None*, *categories=None*, *feed_url=None*, *feed_copyright=None*, *feed_guid=None*, *ttl=None*, *stylesheets=None*, ***kwargs*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/feedgenerator.py#L113)**

用给定的元数据字典初始化该源，这些元数据适用于整个源。

你传给 `__init__` 的任何额外关键字参数都会存储在 `self.feed` 中。

除以下两个之外，所有参数都应为字符串：

- `categories` 应为字符串序列。
- `stylesheets` 应为字符串或 [`Stylesheet`](#django.utils.feedgenerator.Stylesheet) 实例的序列。

**add_item(*title*, *link*, *description*, *author_email=None*, *author_name=None*, *author_link=None*, *pubdate=None*, *comments=None*, *unique_id=None*, *categories=()*, *item_copyright=None*, *ttl=None*, *updateddate=None*, *enclosures=None*, ***kwargs*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/feedgenerator.py#L165)**

向该源添加一个条目。除 `pubdate` 和 `updateddate`（它们是 `datetime.datetime` 对象）以及 `enclosures`（`Enclosure` 实例的列表）之外，所有参数都应是字符串。

**num_items()[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/feedgenerator.py#L215)**

**root_attributes()[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/feedgenerator.py#L218)**

返回要放置在根（即 feed/channel）元素上的额外属性。由 `write()` 调用。

**add_root_elements(*handler*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/feedgenerator.py#L225)**

添加根（即 feed/channel）元素中的元素。由 `write()` 调用。

**add_stylesheets(*self*, *handler*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/feedgenerator.py#L232)**

向文档添加样式表信息。由 `write()` 调用。

**item_attributes(*item*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/feedgenerator.py#L238)**

返回要放置在每个条目（即 item/entry）元素上的额外属性。

**add_item_elements(*handler*, *item*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/feedgenerator.py#L245)**

添加每个条目（即 item/entry）元素上的元素。

**write(*outfile*, *encoding*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/feedgenerator.py#L251)**

以给定编码把该源输出到 `outfile`，它是一个类文件对象。子类应重写此方法。

**writeString(*encoding*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/feedgenerator.py#L260)**

以给定编码把该源作为字符串返回。

**latest_post_date()[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/feedgenerator.py#L268)**

返回该源中所有条目里最新的 `pubdate` 或 `updateddate`。如果没有任何条目具有这两个属性，则返回当前 UTC 日期/时间。

### `Enclosure`

**class Enclosure[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/feedgenerator.py#L286)**

表示一个 RSS 附件（enclosure）

### `RssFeed`

**class RssFeed(*SyndicationFeed*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/feedgenerator.py#L295)**

### `Rss201rev2Feed`

**class Rss201rev2Feed(*RssFeed*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/feedgenerator.py#L359)**

规范：[https://cyber.harvard.edu/rss/rss.html](https://cyber.harvard.edu/rss/rss.html)

### `RssUserland091Feed`

**class RssUserland091Feed(*RssFeed*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/feedgenerator.py#L349)**

规范：[http://backend.userland.com/rss091](http://backend.userland.com/rss091)

### `Atom1Feed`

**class Atom1Feed(*SyndicationFeed*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/feedgenerator.py#L419)**

规范：[**RFC 4287**](https://datatracker.ietf.org/doc/html/rfc4287.html)

## `django.utils.functional`

**class cached_property(*func*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/functional.py#L7)**

`@cached_property` 装饰器会把带有单个 `self` 参数的方法的结果缓存为属性。缓存的结果会随实例存在而一直保留，所以如果该实例被四处传递，随后又调用了该函数，返回的将是缓存的结果。

考虑一个典型场景：视图可能需要调用模型的某个方法做一些计算，然后把模型实例放入上下文，而模板可能再次调用该方法：

```python
# the model
class Person(models.Model):
    def friends(self):
        # expensive computation
        ...
        return friends

# in the view:
if person.friends():
    ...
```

而在模板中你会这样写：

```html+django
{% for friend in person.friends %}
```

这里 `friends()` 会被调用两次。由于视图中的实例 `person` 与模板中的是同一个，用 `@cached_property` 装饰 `friends()` 方法就可以避免这一点：

```python
from django.utils.functional import cached_property

class Person(models.Model):
    @cached_property
    def friends(self): ...
```

注意，由于该方法现在是一个属性，在 Python 代码中需要以适当的方式访问它：

```python
# in the view:
if person.friends:
    ...
```

缓存的值可以像实例的普通属性一样使用：

```python
# clear it, requiring re-computation next time it's called
person.__dict__.pop("friends", None)

# set a value manually, that will persist on the instance until cleared
person.friends = ["Huckleberry Finn", "Tom Sawyer"]
```

由于[描述符协议](https://docs.python.org/3/reference/datamodel.html#descriptor-invocation)的工作方式，对一个尚未访问过的 `cached_property` 使用 `del`（或 `delattr`）会抛出 `AttributeError`。

除了可能带来性能优势之外，`@cached_property` 还能确保属性的值在实例的整个生命周期内不会意外变化。对于计算基于 `datetime.now()` 的方法，或者在同一个实例上后续两次调用某个方法之间的短暂间隔里有另一个进程把更改保存到了数据库的情况，就可能发生这种变化。

你可以为方法创建缓存属性。例如，如果你有一个开销很大的 `get_friends()` 方法，并且希望能在不取缓存值的情况下调用它，可以这样写：

```python
friends = cached_property(get_friends)
```

`person.get_friends()` 每次调用都会重新计算好友，而缓存属性的值会一直保留，直到你像上面描述的那样删除它：

```python
x = person.friends  # calls first time
y = person.get_friends()  # calls again
z = person.friends  # does not call
x is z  # is True
```

**class classproperty(*method=None*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/functional.py#L51)**

与 [`@classmethod`](https://docs.python.org/3/builtins/functions.html#classmethod) 类似，`@classproperty` 装饰器把带有单个 `cls` 参数的方法的结果转换成可直接从类访问的属性。

**keep_lazy(*func*, **resultclasses*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/functional.py#L211)**

Django 提供了许多工具函数（特别是在 `django.utils` 中），它们把字符串作为第一个参数并对其做一些处理。模板过滤器以及直接在其他代码中都会使用这些函数。

如果你编写类似的函数并处理翻译，就会面临当第一个参数是惰性翻译对象时该怎么办的问题。你不会想立即把它转换成字符串，因为你可能在视图之外使用这个函数（从而当前线程的语言环境设置并不正确）。

对于这种情况，请使用 `django.utils.functional.keep_lazy()` 装饰器。它会修改函数，使得 *如果* 调用时其某个参数是惰性翻译，函数求值就会被推迟到需要把它转换成字符串时。

例如：

```python
from django.utils.functional import keep_lazy, keep_lazy_text

def fancy_utility_function(s, *args, **kwargs):
    # Do some conversion on string 's'
    ...

fancy_utility_function = keep_lazy(str)(fancy_utility_function)

# Or more succinctly:
@keep_lazy(str)
def fancy_utility_function(s, *args, **kwargs): ...
```

`keep_lazy()` 装饰器接受若干额外参数（`*args`），用于指定原函数可以返回的类型。一个常见用例是返回文本的函数。对于这类函数，你可以把 `str` 类型传给 `keep_lazy`（或者使用下一节介绍的 [`keep_lazy_text()`](#django.utils.functional.keep_lazy_text) 装饰器）。

使用这个装饰器意味着你可以编写函数时假定输入是正常的字符串，然后在最后加入对惰性翻译对象的支持。

**keep_lazy_text(*func*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/functional.py#L238)**

`keep_lazy(str)(func)` 的快捷方式。

如果你有一个返回文本的函数，并且希望它能接受惰性参数同时推迟对它们的求值，可以使用这个装饰器：

```python
from django.utils.functional import keep_lazy, keep_lazy_text

# Our previous example was:
@keep_lazy(str)
def fancy_utility_function(s, *args, **kwargs): ...

# Which can be rewritten as:
@keep_lazy_text
def fancy_utility_function(s, *args, **kwargs): ...
```

## `django.utils.html`

通常你应该使用 Django 的模板来构建 HTML，以利用其自动转义机制，并在适当的地方使用 [`django.utils.safestring`](#module-django.utils.safestring) 中的工具。该模块提供了一些额外的用于转义 HTML 的底层工具。

**escape(*text*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/html.py#L53)**

返回给定文本，其中与号、引号和尖括号已被编码以便在 HTML 中使用。输入会先被强制转换成字符串，输出则应用了 [`mark_safe()`](#django.utils.safestring.mark_safe)。

**conditional_escape(*text*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/html.py#L120)**

类似 `escape()`，区别在于它不处理已转义过的字符串，因此不会二次转义。

**format_html(*format_string*, **args*, ***kwargs*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/html.py#L135)**

这类似于 [`str.format()`](https://docs.python.org/3/builtins/stdtypes.html#str.format)，区别在于它适合用来构建 HTML 片段。第一个参数 `format_string` 不被转义，但所有其他 args 和 kwargs 在传给 `str.format()` 之前都会经过 [`conditional_escape()`](#django.utils.html.conditional_escape)。最后，输出会应用 [`mark_safe()`](#django.utils.safestring.mark_safe)。

对于构建小型 HTML 片段的情况，应优先使用该函数，而不是直接用 `%` 或 `str.format()` 做字符串插值，因为它会对所有参数应用转义——就像模板系统默认应用转义一样。

所以，不要这样写：

```python
mark_safe(
    "%s <b>%s</b> %s"
    % (
        some_html,
        escape(some_text),
        escape(some_other_text),
    )
)
```

而应该使用：

```python
format_html(
    "{} <b>{}</b> {}",
    mark_safe(some_html),
    some_text,
    some_other_text,
)
```

这样做的好处是你不需要对每个参数应用 [`escape()`](#django.utils.html.escape)，从而避免因忘记一个而产生缺陷和 XSS 漏洞。

注意，尽管该函数使用 `str.format()` 来做插值，但 `str.format()` 提供的某些格式化选项（例如数字格式化）不会生效，因为所有参数都会经过 [`conditional_escape()`](#django.utils.html.conditional_escape)，而它（最终）会对这些值调用 [`force_str()`](#django.utils.encoding.force_str)。

**format_html_join(*sep*, *format_string*, *args_generator*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/html.py#L148)**

[`format_html()`](#django.utils.html.format_html) 的包装器，适用于一组参数需要用同一个格式字符串格式化、然后用 `sep` 连接起来的常见情况。`sep` 也会经过 [`conditional_escape()`](#django.utils.html.conditional_escape)。

`args_generator` 应该是一个迭代器，产生要传给 [`format_html()`](#django.utils.html.format_html) 的参数，可以是位置参数的序列，也可以是关键字参数的映射。

例如，可以用元组表示位置参数：

```python
format_html_join(
    "\n",
    "<li>{} {}</li>",
    ((u.first_name, u.last_name) for u in users),
)
```

也可以用字典表示关键字参数：

```python
format_html_join(
    "\n",
    '<li data-id="{id}">{id} {title}</li>',
    ({"id": b.id, "title": b.title} for b in books),
)
```

**json_script(*value*, *element_id=None*, *encoder=None*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/html.py#L100)**

用 Unicode 转义序列转义所有 HTML/XML 特殊字符，使该值可以安全地与 JavaScript 一起使用。同时把转义后的 JSON 包裹在 `<script>` 标签中。如果 `element_id` 参数不是 `None`，则给 `<script>` 标签指定传入的 id。例如：

```pycon
>>> json_script({"hello": "world"}, element_id="hello-data")
'<script id="hello-data" type="application/json">{"hello": "world"}</script>'
```

`encoder` 默认为 [`django.core.serializers.json.DjangoJSONEncoder`](../../topics/serialization/index.md#django.core.serializers.json.DjangoJSONEncoder)，将用于序列化数据。关于该序列化器的更多细节，请参阅 [JSON 序列化](../../topics/serialization/index.md#serialization-formats-json)。

**strip_tags(*value*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/html.py#L216)**

尝试从字符串中移除任何看起来像 HTML 标签的内容，即 `<>` 之内的任何内容。

完全不保证结果字符串对 HTML 是安全的。所以千万不要在未先转义的情况下把 `strip_tags` 调用的结果标记为安全，例如先用 [`escape()`](#django.utils.html.escape) 转义。

例如：

```python
strip_tags(value)
```

如果 `value` 是 `"<b>Joel</b> <button>is</button> a <span>slug</span>"`，返回值将是 `"Joel is a slug"`。

如果你在寻找更健壮的解决方案，可以考虑使用第三方的 HTML 清理工具。

**html_safe()[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/html.py#L516)**

类上的 `__html__()` 方法帮助非 Django 模板识别那些输出不需要 HTML 转义的类。

该装饰器通过把 `__str__()` 包装在 [`mark_safe()`](#django.utils.safestring.mark_safe) 中，在被装饰的类上定义 `__html__()` 方法。请确保 `__str__()` 方法确实返回不需要 HTML 转义的文本。

## `django.utils.http`

**urlencode(*query*, *doseq=False*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/http.py#L47)**

Python 的 [`urllib.parse.urlencode()`](https://docs.python.org/3/library/urllib.parse.html#urllib.parse.urlencode) 函数的一个版本，可以处理 `MultiValueDict` 和非字符串值。

**http_date(*epoch_seconds=None*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/http.py#L88)**

把时间格式化为符合 [**RFC 1123 第 5.2.14 节**](https://datatracker.ietf.org/doc/html/rfc1123.html#section-5.2.14) 日期格式的形式，这是 HTTP 的 [**RFC 9110 第 5.6.7 节**](https://datatracker.ietf.org/doc/html/rfc9110.html#section-5.6.7) 所规定的。

接受以 UTC 纪元以来的秒数表示的浮点数——例如 `time.time()` 输出的那种。如果设为 `None`，则默认为当前时间。

按 `Wdy, DD Mon YYYY HH:MM:SS GMT` 格式输出字符串。

**content_disposition_header(*as_attachment*, *filename*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/http.py#L391)**

按照 [**RFC 6266**](https://datatracker.ietf.org/doc/html/rfc6266.html) 的规定，由给定的 `filename` 构造 `Content-Disposition` HTTP 头的值。如果 `as_attachment` 为 `False` 且 `filename` 为 `None`，则返回 `None`，否则返回适合用于 `Content-Disposition` HTTP 头的字符串。

**base36_to_int(*s*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/http.py#L155)**

把 36 进制字符串转换成整数。

**int_to_base36(*i*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/http.py#L168)**

把正整数转换成 36 进制字符串。

**urlsafe_base64_encode(*s*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/http.py#L182)**

把字节串编码成可用于 URL 的 base64 字符串，并去掉末尾的等号。

**urlsafe_base64_decode(*s*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/http.py#L190)**

解码 base64 编码的字符串，并补回可能被去掉的末尾等号。

## `django.utils.module_loading`

用于处理 Python 模块的函数。

**import_string(*dotted_path*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/module_loading.py#L19)**

导入点分模块路径，并返回该路径中最后一个名称所指的属性/类。如果导入失败则抛出 `ImportError`。例如：

```python
from django.utils.module_loading import import_string

ValidationError = import_string("django.core.exceptions.ValidationError")
```

等价于：

```python
from django.core.exceptions import ValidationError
```

## `django.utils.safestring`

用于处理“安全字符串”的函数和类：“安全字符串”是指可以安全地显示、在 HTML 中无需进一步转义的字符串。把某个东西标记为“安全字符串”意味着该字符串的生成者已经把那些不应被 HTML 引擎解释的字符（例如 ‘<’）转换成了合适的实体。

**class SafeString[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/safestring.py#L25)**

一个 `str` 子类，它被特别标记为对 HTML 输出来说是“安全的”（不需要进一步转义）。

**mark_safe(*s*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/safestring.py#L65)**

显式地把字符串标记为对（HTML）输出安全。返回的对象可以用在任何适合字符串的地方。

可以对同一个字符串多次调用。

也可以用作装饰器。

如果要构建 HTML 片段，通常应改用 [`django.utils.html.format_html()`](#django.utils.html.format_html)。

标记为安全的字符串在修改后会重新变为不安全。例如：

```pycon
>>> mystr = "<b>Hello World</b>   "
>>> mystr = mark_safe(mystr)
>>> type(mystr)
<class 'django.utils.safestring.SafeString'>

>>> mystr = mystr.strip()  # removing whitespace
>>> type(mystr)
<type 'str'>
```

## `django.utils.text`

**format_lazy(*format_string*, **args*, ***kwargs*)**

[`str.format()`](https://docs.python.org/3/builtins/stdtypes.html#str.format) 的一个版本，用于 `format_string`、`args` 和/或 `kwargs` 包含惰性对象的情况。第一个参数是要格式化的字符串。例如：

```python
from django.utils.text import format_lazy
from django.utils.translation import pgettext_lazy

urlpatterns = [
    path(
        format_lazy("{person}/<int:pk>/", person=pgettext_lazy("URL", "person")),
        PersonDetailView.as_view(),
    ),
]
```

这个例子让翻译者可以翻译 URL 的一部分。如果 “person” 被翻译为 “persona”，该正则表达式将匹配 `persona/(?P<pk>\d+)/$`，例如 `persona/5/`。

**slugify(*value*, *allow_unicode=False*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/text.py#L483)**

通过以下步骤把字符串转换成 URL slug：

1. 如果 `allow_unicode` 为 `False`（默认值），则转换成 ASCII。
2. 转换成小写。
3. 移除不是字母数字、下划线、连字符或空白的字符。
4. 把任何空白或连续多个连字符替换成单个连字符。
5. 移除开头和结尾的空白、连字符和下划线。

例如：

```pycon
>>> slugify(" Joel is a slug ")
'joel-is-a-slug'
```

如果你想允许 Unicode 字符，请传入 `allow_unicode=True`。例如：

```pycon
>>> slugify("你好 World", allow_unicode=True)
'你好-world'
```

## `django.utils.timezone`

**get_fixed_timezone(*offset*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/timezone.py#L33)**

返回一个 [`tzinfo`](https://docs.python.org/3/library/datetime.html#datetime.tzinfo) 实例，表示一个与 UTC 有固定偏移量的时区。

`offset` 是一个 [`datetime.timedelta`](https://docs.python.org/3/library/datetime.html#datetime.timedelta)，或者以分钟为单位的整数。对于 UTC 以东的时区使用正值，UTC 以西的时区使用负值。

**get_default_timezone()[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/timezone.py#L46)**

返回一个 [`tzinfo`](https://docs.python.org/3/library/datetime.html#datetime.tzinfo) 实例，表示[默认时区](../../topics/i18n/timezones/index.md#default-current-time-zone)。

**get_default_timezone_name()[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/timezone.py#L56)**

返回[默认时区](../../topics/i18n/timezones/index.md#default-current-time-zone)的名称。

**get_current_timezone()[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/timezone.py#L64)**

返回一个 [`tzinfo`](https://docs.python.org/3/library/datetime.html#datetime.tzinfo) 实例，表示[当前时区](../../topics/i18n/timezones/index.md#default-current-time-zone)。

**get_current_timezone_name()[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/timezone.py#L69)**

返回[当前时区](../../topics/i18n/timezones/index.md#default-current-time-zone)的名称。

**activate(*timezone*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/timezone.py#L88)**

设置[当前时区](../../topics/i18n/timezones/index.md#default-current-time-zone)。`timezone` 参数必须是 [`tzinfo`](https://docs.python.org/3/library/datetime.html#datetime.tzinfo) 子类的实例，或一个时区名称。

**deactivate()[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/timezone.py#L103)**

取消设置[当前时区](../../topics/i18n/timezones/index.md#default-current-time-zone)。

**override(*timezone*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/timezone.py#L113)**

这是一个 Python 上下文管理器，在进入时用 [`activate()`](#django.utils.timezone.activate) 设置[当前时区](../../topics/i18n/timezones/index.md#default-current-time-zone)，在退出时恢复先前激活的时区。如果 `timezone` 参数为 `None`，则在进入时改用 [`deactivate()`](#django.utils.timezone.deactivate) 取消设置[当前时区](../../topics/i18n/timezones/index.md#default-current-time-zone)。

`override` 也可以用作函数装饰器。

**localtime(*value=None*, *timezone=None*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/timezone.py#L167)**

把一个带时区信息的 [`datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime) 转换成另一个时区，默认为[当前时区](../../topics/i18n/timezones/index.md#default-current-time-zone)。

省略 `value` 时，它默认为 [`now()`](#django.utils.timezone.now)。

该函数不适用于不带时区信息的日期时间；请改用 [`make_aware()`](#django.utils.timezone.make_aware)。

**localdate(*value=None*, *timezone=None*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/timezone.py#L187)**

使用 [`localtime()`](#django.utils.timezone.localtime) 把一个带时区信息的 [`datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime) 转换成另一个时区中的 [`date()`](https://docs.python.org/3/library/datetime.html#datetime.datetime.date)，默认为[当前时区](../../topics/i18n/timezones/index.md#default-current-time-zone)。

省略 `value` 时，它默认为 [`now()`](#django.utils.timezone.now)。

该函数不适用于不带时区信息的日期时间。

**now()[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/timezone.py#L200)**

返回一个表示当前时间点的 [`datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime)。具体返回什么取决于 [`USE_TZ`](../settings/index.md#std-setting-USE_TZ) 的值：

- 如果 [`USE_TZ`](../settings/index.md#std-setting-USE_TZ) 为 `False`，这将是表示系统本地时区当前时间的[不带时区信息](../../topics/i18n/timezones/index.md#naive-vs-aware-datetimes)的日期时间（即没有关联时区的日期时间）。
- 如果 [`USE_TZ`](../settings/index.md#std-setting-USE_TZ) 为 `True`，这将是表示 UTC 当前时间的[带时区信息](../../topics/i18n/timezones/index.md#naive-vs-aware-datetimes)的日期时间。注意 [`now()`](#django.utils.timezone.now) 无论 [`TIME_ZONE`](../settings/index.md#std-setting-TIME_ZONE) 的值如何都始终返回 UTC 时间；你可以使用 [`localtime()`](#django.utils.timezone.localtime) 获取当前时区的时间。

**is_aware(*value*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/timezone.py#L211)**

如果 `value` 带时区信息则返回 `True`，如果不带则返回 `False`。该函数假定 `value` 是一个 [`datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime)。

**is_naive(*value*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/timezone.py#L224)**

如果 `value` 不带时区信息则返回 `True`，如果带则返回 `False`。该函数假定 `value` 是一个 [`datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime)。

**make_aware(*value*, *timezone=None*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/timezone.py#L237)**

返回一个带时区信息的 [`datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime)，表示与 `value` 在 `timezone` 中相同的时间点，其中 `value` 是一个不带时区信息的 [`datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime)。如果 `timezone` 设为 `None`，则默认为[当前时区](../../topics/i18n/timezones/index.md#default-current-time-zone)。

**make_naive(*value*, *timezone=None*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/timezone.py#L248)**

返回一个不带时区信息的 [`datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime)，表示在 `timezone` 中与 `value` 相同的时间点，其中 `value` 是一个带时区信息的 [`datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime)。如果 `timezone` 设为 `None`，则默认为[当前时区](../../topics/i18n/timezones/index.md#default-current-time-zone)。

## `django.utils.translation`

关于以下内容的完整讨论，请参阅[翻译文档](../../topics/i18n/translation/index.md)。

**gettext(*message*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/translation/__init__.py#L95)**

翻译 `message` 并以字符串返回。

**pgettext(*context*, *message*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/translation/__init__.py#L103)**

在给定 `context` 的情况下翻译 `message` 并以字符串返回。

更多信息请参阅[上下文标记](../../topics/i18n/translation/index.md#contextual-markers)。

**gettext_lazy(*message*)**

**pgettext_lazy(*context*, *message*)**

与上面非惰性的版本相同，但使用惰性执行。

请参阅[惰性翻译文档](../../topics/i18n/translation/index.md#lazy-translations)。

**gettext_noop(*message*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/translation/__init__.py#L91)**

把字符串标记为需要翻译，但现在不翻译。这可用于把字符串存入全局变量，这些字符串应保持基础语言（因为它们可能在外部被使用）并在稍后翻译。

**ngettext(*singular*, *plural*, *number*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/translation/__init__.py#L99)**

翻译 `singular` 和 `plural`，并根据 `number` 返回合适的字符串。

**npgettext(*context*, *singular*, *plural*, *number*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/translation/__init__.py#L107)**

翻译 `singular` 和 `plural`，并根据 `number` 和 `context` 返回合适的字符串。

**ngettext_lazy(*singular*, *plural*, *number*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/translation/__init__.py#L171)**

**npgettext_lazy(*context*, *singular*, *plural*, *number*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/translation/__init__.py#L175)**

与上面非惰性的版本相同，但使用惰性执行。

请参阅[惰性翻译文档](../../topics/i18n/translation/index.md#lazy-translations)。

**activate(*language*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/translation/__init__.py#L181)**

取得给定语言的翻译对象，并把它激活为当前线程的当前翻译对象。

**deactivate()[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/translation/__init__.py#L185)**

取消激活当前活跃的翻译对象，使后续的 _ 调用再次对默认翻译对象进行解析。

**deactivate_all()[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/translation/__init__.py#L265)**

把活跃的翻译对象设为 `NullTranslations()` 实例。由于某种原因我们希望延迟的翻译显示为原始字符串时，这很有用。

**override(*language*, *deactivate=False*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/translation/__init__.py#L189)**

一个 Python 上下文管理器，它使用 [`django.utils.translation.activate()`](#django.utils.translation.activate) 取得给定语言的翻译对象，把它激活为当前线程的翻译对象，并在退出时重新激活先前活跃的语言。可选地，如果 `deactivate` 参数为 `True`，它可以在退出时用 [`django.utils.translation.deactivate()`](#django.utils.translation.deactivate) 取消激活这个临时翻译。如果你把 `None` 作为语言参数传入，则会在上下文中激活一个 `NullTranslations()` 实例。

`override` 也可以用作函数装饰器。

**check_for_language(*lang_code*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/translation/__init__.py#L218)**

检查给定语言代码（例如 ‘fr’、‘pt_BR’）是否存在全局语言文件。这用于判断用户提供的语言是否可用。

`lang_code` 接受的最大长度为 500 个字符。如果超出该限制，会在做任何语言文件查找之前返回 `False`。

**get_language()[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/translation/__init__.py#L210)**

返回当前选定的语言代码。如果翻译被临时取消激活（通过 [`deactivate_all()`](#django.utils.translation.deactivate_all)，或当传给 [`override()`](#django.utils.translation.override) 的是 `None` 时），则返回 `None`。

**get_language_bidi()[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/translation/__init__.py#L214)**

返回所选语言的 BiDi 布局：

- `False` = 从左到右布局
- `True` = 从右到左布局

**get_language_from_request(*request*, *check_path=False*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/translation/__init__.py#L247)**

分析请求，以找出用户希望系统显示哪种语言。只会考虑 settings.LANGUAGES 中列出的语言。如果用户请求的是我们有主语言的子语言，我们会发出该主语言。

如果 `check_path` 为 `True`，该函数会先检查请求的 URL，看其路径是否以 [`LANGUAGES`](../settings/index.md#std-setting-LANGUAGES) 配置中列出的语言代码开头。

**get_supported_language_variant(*lang_code*, *strict=False*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/translation/__init__.py#L255)**

如果 `lang_code` 在 [`LANGUAGES`](../settings/index.md#std-setting-LANGUAGES) 配置中，则返回它，并可能选择一个更通用的变体。例如，如果 `lang_code` 是 `'es-ar'`，且 [`LANGUAGES`](../settings/index.md#std-setting-LANGUAGES) 中有 `'es'` 但没有 `'es-ar'`，则返回 `'es'`。

`lang_code` 接受的最大长度为 500 个字符。如果 `lang_code` 超出该限制且 `strict` 为 `True`，或者没有通用变体且 `strict` 为 `False`，则抛出 [`LookupError`](https://docs.python.org/3/builtins/exceptions.html#LookupError)。

如果 `strict` 为 `False`（默认值），当既找不到该语言代码也找不到其通用变体时，可能会返回某个特定国家/地区的变体。例如，如果 [`LANGUAGES`](../settings/index.md#std-setting-LANGUAGES) 中只有 `'es-co'`，那么对于 `'es'` 和 `'es-ar'` 之类的 `lang_code` 就会返回它。如果 `strict=True`，则不会返回这些匹配项。

如果什么也没找到则抛出 [`LookupError`](https://docs.python.org/3/builtins/exceptions.html#LookupError)。

**to_locale(*language*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/translation/__init__.py#L231)**

把语言名称（en-us）转换成区域设置名称（en_US）。

**templatize(*src*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/utils/translation/__init__.py#L259)**

把 Django 模板转换成 `xgettext` 能理解的形式。它通过把 Django 翻译标签转换成标准的 `gettext` 函数调用来实现这一点。
