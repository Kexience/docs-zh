---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/syndication/
source_hash: sha256:746ce681ed41ddbf8f27e9b2c961f6c7ed42d579963549abf304d5a0d662d8e0
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 聚合订阅源框架

Django 附带一个高层级的聚合订阅源生成框架，用于创建 [RSS](https://developer.mozilla.org/en-US/docs/Glossary/RSS) 和 [**Atom**](https://datatracker.ietf.org/doc/html/rfc4287.html) 订阅源。

要创建任何聚合订阅源，你只需编写一个简短的 Python 类。你可以创建任意多个订阅源。

Django 还附带一个更低层的订阅源生成 API。如果你想在 Web 上下文之外，或以其他更低层的方式生成订阅源，就使用它。

## 高层框架

### 概览

高层级的订阅源生成框架由 [`Feed`](#django.contrib.syndication.views.Feed) 类提供。要创建订阅源，请编写一个 [`Feed`](#django.contrib.syndication.views.Feed) 类，并在你的 [URLconf](../../../topics/http/urls/index.md) 中指向它的一个实例。

### `Feed` 类

[`Feed`](#django.contrib.syndication.views.Feed) 类是一个表示聚合订阅源的 Python 类。订阅源可以很简单（例如一个“站点新闻”订阅源，或一个显示博客最新条目的基础订阅源），也可以更复杂（例如一个显示某个特定分类下所有博客条目的订阅源，其中分类是可变的）。

订阅源类继承 [`django.contrib.syndication.views.Feed`](#django.contrib.syndication.views.Feed)。它们可以放在你代码库中的任何位置。

[`Feed`](#django.contrib.syndication.views.Feed) 类的实例是视图，可用于你的 [URLconf](../../../topics/http/urls/index.md)。

### 一个简单示例

下面这个简单示例取自一个假想的警区新闻网站，描述了一个包含最新五条新闻的订阅源：

```python
from django.contrib.syndication.views import Feed
from django.urls import reverse
from policebeat.models import NewsItem

class LatestEntriesFeed(Feed):
    title = "Police beat site news"
    link = "/sitenews/"
    description = "Updates on changes and additions to police beat central."

    def items(self):
        return NewsItem.objects.order_by("-pub_date")[:5]

    def item_title(self, item):
        return item.title

    def item_description(self, item):
        return item.description

    # item_link is only needed if NewsItem has no get_absolute_url method.
    def item_link(self, item):
        return reverse("news-item", args=[item.pk])
```

要把 URL 连接到这个订阅源，请把 Feed 对象的一个实例放进你的 [URLconf](../../../topics/http/urls/index.md)。例如：

```python
from django.urls import path
from myproject.feeds import LatestEntriesFeed

urlpatterns = [
    # ...
    path("latest/feed/", LatestEntriesFeed()),
    # ...
]
```

注意：

- 这个 Feed 类继承了 [`django.contrib.syndication.views.Feed`](#django.contrib.syndication.views.Feed)。
- `title`、`link` 和 `description` 分别对应标准的 RSS `<title>`、`<link>` 和 `<description>` 元素。
- `items()` 是一个返回对象列表的方法，这些对象应作为 `<item>` 元素包含在订阅源中。尽管这个示例使用 Django 的[对象关系映射器](../../models/querysets/index.md)返回 `NewsItem` 对象，但 `items()` 并不一定要返回模型实例。尽管使用 Django 模型能“免费”得到一些功能，但 `items()` 可以返回你想要的任何类型的对象。
- 如果你创建的是 Atom 订阅源而不是 RSS 订阅源，请设置 `subtitle` 属性而不是 `description` 属性。示例见后文[同时发布 Atom 和 RSS 订阅源](#publishing-atom-and-rss-feeds-in-tandem)。

还剩下最后一件事。在 RSS 订阅源中，每个 `<item>` 都有 `<title>`、`<link>` 和 `<description>`。我们需要告诉框架要把什么数据放进这些元素中。

- 对于 `<title>` 和 `<description>` 的内容，Django 会尝试调用 [`Feed`](#django.contrib.syndication.views.Feed) 类上的 `item_title()` 和 `item_description()` 方法。它们只接受一个参数 `item`，即对象本身。这两个都是可选的；默认情况下，两者都使用对象的字符串表示。

  如果你希望对标题或描述做任何特殊格式化，可以改用 [Django 模板](../../templates/language/index.md)。它们的路径可以通过 [`Feed`](#django.contrib.syndication.views.Feed) 类上的 `title_template` 和 `description_template` 属性指定。这些模板会为每个条目渲染，并接收两个模板上下文变量：

  - `{{ obj }}` —— 当前对象（你在 `items()` 中返回的对象之一）。
  - `{{ site }}` —— 一个表示当前站点的 [`django.contrib.sites.models.Site`](../sites/index.md#django.contrib.sites.models.Site) 对象。这对于 `{{ site.domain
    }}` 或 `{{ site.name }}` 很有用。如果你*没有*安装 Django 站点框架，这会被设为一个 [`RequestSite`](../sites/index.md#django.contrib.sites.requests.RequestSite) 对象。更多内容见[站点框架文档中的 RequestSite 部分](../sites/index.md#id3)。

  见下文[一个复杂示例](#a-complex-example)，它使用了描述模板。

  **Feed.get_context_data(***kwargs*)**

  如果你需要提供比前面提到的两个变量更多的信息，还有一种方式可以把额外信息传给标题和描述模板。你可以在 `Feed` 子类中提供你对 `get_context_data` 方法的实现。例如：

  ```python
  from mysite.models import Article
  from django.contrib.syndication.views import Feed

  class ArticlesFeed(Feed):
      title = "My articles"
      description_template = "feeds/articles.html"

      def items(self):
          return Article.objects.order_by("-pub_date")[:5]

      def get_context_data(self, **kwargs):
          context = super().get_context_data(**kwargs)
          context["foo"] = "bar"
          return context
  ```

  以及模板：

  ```html+django
  Something about {{ foo }}: {{ obj.description }}
  ```

  这个方法会为 `items()` 返回的列表中的每个条目调用一次，并带有以下关键字参数：

  - `item`：当前条目。出于向后兼容的原因，这个上下文变量的名称是 `{{ obj }}`。
  - `obj`：由 `get_object()` 返回的对象。默认情况下它不会暴露给模板，以避免与 `{{ obj }}`（见上文）混淆，但你可以在 `get_context_data()` 的实现中使用它。
  - `site`：如上所述的当前站点。
  - `request`：当前请求。

  `get_context_data()` 的行为模仿[通用视图](../../../topics/class-based-views/generic-display/index.md#adding-extra-context)——你应当调用 `super()` 从父类获取上下文数据，添加你的数据并返回修改后的字典。
- 要指定 `<link>` 的内容，你有两个选择。对于 `items()` 中的每个条目，Django 首先尝试调用 [`Feed`](#django.contrib.syndication.views.Feed) 类上的 `item_link()` 方法。与标题和描述类似，它只接受一个参数 `item`。如果该方法不存在，Django 会尝试在该对象上执行 `get_absolute_url()` 方法。`get_absolute_url()` 和 `item_link()` 都应把条目的 URL 作为普通 Python 字符串返回。与 `get_absolute_url()` 一样，`item_link()` 的结果会被直接包含在 URL 中，因此你需要负责在该方法内部完成所有必要的 URL 引号处理和到 ASCII 的转换。

### 一个复杂示例

该框架还通过参数支持更复杂的订阅源。

例如，一个网站可以为城市中的每个警区提供近期犯罪的 RSS 订阅源。为每个警区创建一个单独的 [`Feed`](#django.contrib.syndication.views.Feed) 类很愚蠢；那会违反 [DRY 原则](../../../misc/design-philosophies/index.md#dry)，并且会把数据与编程逻辑耦合在一起。相反，聚合框架让你可以访问从 [URLconf](../../../topics/http/urls/index.md) 传入的参数，这样订阅源就能根据订阅源 URL 中的信息输出条目。

这些警区订阅源可以通过类似这样的 URL 访问：

- `/beats/613/rss/` —— 返回警区 613 的近期犯罪。
- `/beats/1424/rss/` —— 返回警区 1424 的近期犯罪。

它们可以由类似下面这样的 [URLconf](../../../topics/http/urls/index.md) 行来匹配：

```python
path("beats/<int:beat_id>/rss/", BeatFeed()),
```

与视图一样，URL 中的参数会连同请求对象一起传给 `get_object()` 方法。

下面是这些特定警区订阅源的代码：

```python
from django.contrib.syndication.views import Feed

class BeatFeed(Feed):
    description_template = "feeds/beat_description.html"

    def get_object(self, request, beat_id):
        return Beat.objects.get(pk=beat_id)

    def title(self, obj):
        return "Police beat central: Crimes for beat %s" % obj.beat

    def link(self, obj):
        return obj.get_absolute_url()

    def description(self, obj):
        return "Crimes recently reported in police beat %s" % obj.beat

    def items(self, obj):
        return Crime.objects.filter(beat=obj).order_by("-crime_date")[:30]
```

为生成订阅源的 `<title>`、`<link>` 和 `<description>`，Django 使用 `title()`、`link()` 和 `description()` 方法。在前一个示例中，它们是字符串类属性，但这个示例说明它们既可以是字符串*也*可以是方法。对于 `title`、`link` 和 `description` 中的每一个，Django 都遵循这个算法：

- 首先，它尝试调用方法，传入 `obj` 参数，其中 `obj` 是由 `get_object()` 返回的对象。
- 如果失败，它尝试调用不带参数的方法。
- 如果仍然失败，它使用类属性。

另请注意，`items()` 也遵循同样的算法——首先尝试 `items(obj)`，然后尝试 `items()`，最后是 `items` 类属性（应为一个列表）。

我们为条目描述使用了模板。它可以像这样极简：

```html+django
{{ obj.description }}
```

不过，你可以随意添加想要的格式。

下面的 `ExampleFeed` 类给出了 [`Feed`](#django.contrib.syndication.views.Feed) 类的方法和属性的完整文档。

### 指定订阅源类型

默认情况下，该框架产生的订阅源使用 RSS 2.0。

要改变这一点，请给 [`Feed`](#django.contrib.syndication.views.Feed) 类添加一个 `feed_type` 属性，像这样：

```python
from django.utils.feedgenerator import Atom1Feed

class MyFeed(Feed):
    feed_type = Atom1Feed
```

注意，你把 `feed_type` 设为类对象，而不是实例。

目前可用的订阅源类型有：

- [`django.utils.feedgenerator.Rss201rev2Feed`](../../utils/index.md#django.utils.feedgenerator.Rss201rev2Feed)（RSS 2.01。默认。）
- [`django.utils.feedgenerator.RssUserland091Feed`](../../utils/index.md#django.utils.feedgenerator.RssUserland091Feed)（RSS 0.91。）
- [`django.utils.feedgenerator.Atom1Feed`](../../utils/index.md#django.utils.feedgenerator.Atom1Feed)（Atom 1.0。）

### 附件

要指定附件，例如创建播客订阅源时使用的那种，请使用 `item_enclosures` 钩子；或者，如果你每个条目只有一个附件，可以使用 `item_enclosure_url`、`item_enclosure_length` 和 `item_enclosure_mime_type` 钩子。用法示例见下文 `ExampleFeed` 类。

### 语言

由聚合框架创建的订阅源会自动包含适当的 `<language>` 标签（RSS 2.0）或 `xml:lang` 属性（Atom）。默认情况下，这是 [`django.utils.translation.get_language()`](../../utils/index.md#django.utils.translation.get_language)。你可以通过设置 `language` 类属性来改变它。

### URL

`link` 方法/属性可以返回绝对路径（例如 `"/blog/"`），也可以返回带完全限定域名和协议的 URL（例如 `"https://www.example.com/blog/"`）。如果 `link` 没有返回域名，聚合框架会根据你的 [`SITE_ID 配置`](../../settings/index.md#std-setting-SITE_ID)插入当前站点的域名。

Atom 订阅源需要一个定义订阅源当前位置的 `<link rel="self">`。聚合框架会自动填充它，并根据 [`SITE_ID`](../../settings/index.md#std-setting-SITE_ID) 配置使用当前站点的域名。

### 同时发布 Atom 和 RSS 订阅源

一些开发者喜欢同时提供订阅源的 Atom *和* RSS 版本。要做到这一点，你可以创建 [`Feed`](#django.contrib.syndication.views.Feed) 类的子类，并把 `feed_type` 设为其他值。然后更新你的 URLconf 以添加额外的版本。

下面是一个完整示例：

```python
from django.contrib.syndication.views import Feed
from policebeat.models import NewsItem
from django.utils.feedgenerator import Atom1Feed

class RssSiteNewsFeed(Feed):
    title = "Police beat site news"
    link = "/sitenews/"
    description = "Updates on changes and additions to police beat central."

    def items(self):
        return NewsItem.objects.order_by("-pub_date")[:5]

class AtomSiteNewsFeed(RssSiteNewsFeed):
    feed_type = Atom1Feed
    subtitle = RssSiteNewsFeed.description
```

> **注意**
>
> 在这个示例中，RSS 订阅源使用 `description`，而 Atom 订阅源使用 `subtitle`。这是因为 Atom 订阅源不提供订阅源级别的“description”，但它们*确实*提供“subtitle”。
>
> 如果你在 [`Feed`](#django.contrib.syndication.views.Feed) 类中提供了 `description`，Django *不会*自动把它放进 `subtitle` 元素，因为副标题和描述不一定是一回事。相反，你应该定义一个 `subtitle` 属性。
>
> 在上面的示例中，我们把 Atom 订阅源的 `subtitle` 设为 RSS 订阅源的 `description`，因为它已经相当短了。

以及配套的 URLconf：

```python
from django.urls import path
from myproject.feeds import AtomSiteNewsFeed, RssSiteNewsFeed

urlpatterns = [
    # ...
    path("sitenews/rss/", RssSiteNewsFeed()),
    path("sitenews/atom/", AtomSiteNewsFeed()),
    # ...
]
```

### `Feed` 类参考

**class views.Feed**

这个示例说明了 [`Feed`](#django.contrib.syndication.views.Feed) 类所有可能的属性和方法：

```python
from django.contrib.syndication.views import Feed
from django.utils import feedgenerator

class ExampleFeed(Feed):
    # FEED TYPE -- Optional. This should be a class that subclasses
    # django.utils.feedgenerator.SyndicationFeed. This designates
    # which type of feed this should be: RSS 2.0, Atom 1.0, etc. If
    # you don't specify feed_type, your feed will be RSS 2.0. This
    # should be a class, not an instance of the class.

    feed_type = feedgenerator.Rss201rev2Feed

    # TEMPLATE NAMES -- Optional. These should be strings
    # representing names of Django templates that the system should
    # use in rendering the title and description of your feed items.
    # Both are optional. If a template is not specified, the
    # item_title() or item_description() methods are used instead.

    title_template = None
    description_template = None

    # LANGUAGE -- Optional. This should be a string specifying a language
    # code. Defaults to django.utils.translation.get_language().
    language = "de"

    # TITLE -- One of the following three is required. The framework
    # looks for them in this order.

    def title(self, obj):
        """
        Takes the object returned by get_object() and returns the
        feed's title as a normal Python string.
        """

    def title(self):
        """
        Returns the feed's title as a normal Python string.
        """

    title = "foo"  # Hard-coded title.

    # LINK -- One of the following three is required. The framework
    # looks for them in this order.

    def link(self, obj):
        """
        # Takes the object returned by get_object() and returns the URL
        # of the HTML version of the feed as a normal Python string.
        """

    def link(self):
        """
        Returns the URL of the HTML version of the feed as a normal Python
        string.
        """

    link = "/blog/"  # Hard-coded URL.

    # FEED_URL -- One of the following three is optional. The framework
    # looks for them in this order.

    def feed_url(self, obj):
        """
        # Takes the object returned by get_object() and returns the feed's
        # own URL as a normal Python string.
        """

    def feed_url(self):
        """
        Returns the feed's own URL as a normal Python string.
        """

    feed_url = "/blog/rss/"  # Hard-coded URL.

    # GUID -- One of the following three is optional. The framework looks
    # for them in this order. This property is only used for Atom feeds
    # (where it is the feed-level ID element). If not provided, the feed
    # link is used as the ID.

    def feed_guid(self, obj):
        """
        Takes the object returned by get_object() and returns the globally
        unique ID for the feed as a normal Python string.
        """

    def feed_guid(self):
        """
        Returns the feed's globally unique ID as a normal Python string.
        """

    feed_guid = "/foo/bar/1234"  # Hard-coded guid.

    # DESCRIPTION -- One of the following three is required. The framework
    # looks for them in this order.

    def description(self, obj):
        """
        Takes the object returned by get_object() and returns the feed's
        description as a normal Python string.
        """

    def description(self):
        """
        Returns the feed's description as a normal Python string.
        """

    description = "Foo bar baz."  # Hard-coded description.

    # AUTHOR NAME --One of the following three is optional. The framework
    # looks for them in this order.

    def author_name(self, obj):
        """
        Takes the object returned by get_object() and returns the feed's
        author's name as a normal Python string.
        """

    def author_name(self):
        """
        Returns the feed's author's name as a normal Python string.
        """

    author_name = "Sally Smith"  # Hard-coded author name.

    # AUTHOR EMAIL --One of the following three is optional. The framework
    # looks for them in this order.

    def author_email(self, obj):
        """
        Takes the object returned by get_object() and returns the feed's
        author's email as a normal Python string.
        """

    def author_email(self):
        """
        Returns the feed's author's email as a normal Python string.
        """

    author_email = "test@example.com"  # Hard-coded author email.

    # AUTHOR LINK --One of the following three is optional. The framework
    # looks for them in this order. In each case, the URL should include
    # the scheme (such as "https://") and domain name.

    def author_link(self, obj):
        """
        Takes the object returned by get_object() and returns the feed's
        author's URL as a normal Python string.
        """

    def author_link(self):
        """
        Returns the feed's author's URL as a normal Python string.
        """

    author_link = "https://www.example.com/"  # Hard-coded author URL.

    # CATEGORIES -- One of the following three is optional. The framework
    # looks for them in this order. In each case, the method/attribute
    # should return an iterable object that returns strings.

    def categories(self, obj):
        """
        Takes the object returned by get_object() and returns the feed's
        categories as iterable over strings.
        """

    def categories(self):
        """
        Returns the feed's categories as iterable over strings.
        """

    categories = ["python", "django"]  # Hard-coded list of categories.

    # COPYRIGHT NOTICE -- One of the following three is optional. The
    # framework looks for them in this order.

    def feed_copyright(self, obj):
        """
        Takes the object returned by get_object() and returns the feed's
        copyright notice as a normal Python string.
        """

    def feed_copyright(self):
        """
        Returns the feed's copyright notice as a normal Python string.
        """

    feed_copyright = "Copyright (c) 2007, Sally Smith"  # Hard-coded copyright notice.

    # TTL -- One of the following three is optional. The framework looks
    # for them in this order. Ignored for Atom feeds.

    def ttl(self, obj):
        """
        Takes the object returned by get_object() and returns the feed's
        TTL (Time To Live) as a normal Python string.
        """

    def ttl(self):
        """
        Returns the feed's TTL as a normal Python string.
        """

    ttl = 600  # Hard-coded Time To Live.

    # STYLESHEETS -- Optional. To set, provide one of the following three.
    # The framework looks for them in this order.

    def stylesheets(self, obj):
        """
        Takes the object returned by get_object() and returns the feed's
        stylesheets (as URL strings or as Stylesheet instances).
        """

    def stylesheets(self):
        """
        Returns the feed's stylesheets (as URL strings or Stylesheet
        instances).
        """

    # Hardcoded stylesheets.
    stylesheets = ["/stylesheet1.xsl", "stylesheet2.xsl"]

    # ITEMS -- One of the following three is required. The framework looks
    # for them in this order.

    def items(self, obj):
        """
        Takes the object returned by get_object() and returns a list of
        items to publish in this feed.
        """

    def items(self):
        """
        Returns a list of items to publish in this feed.
        """

    items = ["Item 1", "Item 2"]  # Hard-coded items.

    # GET_OBJECT -- This is required for feeds that publish different data
    # for different URL parameters. (See "A complex example" above.)

    def get_object(self, request, *args, **kwargs):
        """
        Takes the current request and the arguments from the URL, and
        returns an object represented by this feed. Raises
        django.core.exceptions.ObjectDoesNotExist on error.
        """

    # ITEM TITLE AND DESCRIPTION -- If title_template or
    # description_template are not defined, these are used instead. Both are
    # optional, by default they will use the string representation of the
    # item.

    def item_title(self, item):
        """
        Takes an item, as returned by items(), and returns the item's
        title as a normal Python string.
        """

    def item_title(self):
        """
        Returns the title for every item in the feed.
        """

    item_title = "Breaking News: Nothing Happening"  # Hard-coded title.

    def item_description(self, item):
        """
        Takes an item, as returned by items(), and returns the item's
        description as a normal Python string.
        """

    def item_description(self):
        """
        Returns the description for every item in the feed.
        """

    item_description = "A description of the item."  # Hard-coded description.

    def get_context_data(self, **kwargs):
        """
        Returns a dictionary to use as extra context if either
        description_template or item_template are used.

        Default implementation preserves the old behavior
        of using {'obj': item, 'site': current_site} as the context.
        """

    # ITEM LINK -- One of these three is required. The framework looks for
    # them in this order.

    # First, the framework tries the two methods below, in
    # order. Failing that, it falls back to the get_absolute_url()
    # method on each item returned by items().

    def item_link(self, item):
        """
        Takes an item, as returned by items(), and returns the item's URL.
        """

    def item_link(self):
        """
        Returns the URL for every item in the feed.
        """

    # ITEM_GUID -- The following method is optional. If not provided, the
    # item's link is used by default.

    def item_guid(self, obj):
        """
        Takes an item, as return by items(), and returns the item's ID.
        """

    # ITEM_GUID_IS_PERMALINK -- The following method is optional. If
    # provided, it sets the 'isPermaLink' attribute of an item's
    # GUID element. This method is used only when 'item_guid' is
    # specified.

    def item_guid_is_permalink(self, obj):
        """
        Takes an item, as returned by items(), and returns a boolean.
        """

    item_guid_is_permalink = False  # Hardcoded value

    # ITEM AUTHOR NAME -- One of the following three is optional. The
    # framework looks for them in this order.

    def item_author_name(self, item):
        """
        Takes an item, as returned by items(), and returns the item's
        author's name as a normal Python string.
        """

    def item_author_name(self):
        """
        Returns the author name for every item in the feed.
        """

    item_author_name = "Sally Smith"  # Hard-coded author name.

    # ITEM AUTHOR EMAIL --One of the following three is optional. The
    # framework looks for them in this order.
    #
    # If you specify this, you must specify item_author_name.

    def item_author_email(self, obj):
        """
        Takes an item, as returned by items(), and returns the item's
        author's email as a normal Python string.
        """

    def item_author_email(self):
        """
        Returns the author email for every item in the feed.
        """

    item_author_email = "test@example.com"  # Hard-coded author email.

    # ITEM AUTHOR LINK -- One of the following three is optional. The
    # framework looks for them in this order. In each case, the URL should
    # include the scheme (such as "https://") and domain name.
    #
    # If you specify this, you must specify item_author_name.

    def item_author_link(self, obj):
        """
        Takes an item, as returned by items(), and returns the item's
        author's URL as a normal Python string.
        """

    def item_author_link(self):
        """
        Returns the author URL for every item in the feed.
        """

    item_author_link = "https://www.example.com/"  # Hard-coded author URL.

    # ITEM ENCLOSURES -- One of the following three is optional. The
    # framework looks for them in this order. If one of them is defined,
    # ``item_enclosure_url``, ``item_enclosure_length``, and
    # ``item_enclosure_mime_type`` will have no effect.

    def item_enclosures(self, item):
        """
        Takes an item, as returned by items(), and returns a list of
        ``django.utils.feedgenerator.Enclosure`` objects.
        """

    def item_enclosures(self):
        """
        Returns the ``django.utils.feedgenerator.Enclosure`` list for every
        item in the feed.
        """

    item_enclosures = []  # Hard-coded enclosure list

    # ITEM ENCLOSURE URL -- One of these three is required if you're
    # publishing enclosures and you're not using ``item_enclosures``. The
    # framework looks for them in this order.

    def item_enclosure_url(self, item):
        """
        Takes an item, as returned by items(), and returns the item's
        enclosure URL.
        """

    def item_enclosure_url(self):
        """
        Returns the enclosure URL for every item in the feed.
        """

    item_enclosure_url = "/foo/bar.mp3"  # Hard-coded enclosure link.

    # ITEM ENCLOSURE LENGTH -- One of these three is required if you're
    # publishing enclosures and you're not using ``item_enclosures``. The
    # framework looks for them in this order. In each case, the returned
    # value should be either an integer, or a string representation of the
    # integer, in bytes.

    def item_enclosure_length(self, item):
        """
        Takes an item, as returned by items(), and returns the item's
        enclosure length.
        """

    def item_enclosure_length(self):
        """
        Returns the enclosure length for every item in the feed.
        """

    item_enclosure_length = 32000  # Hard-coded enclosure length.

    # ITEM ENCLOSURE MIME TYPE -- One of these three is required if you're
    # publishing enclosures and you're not using ``item_enclosures``. The
    # framework looks for them in this order.

    def item_enclosure_mime_type(self, item):
        """
        Takes an item, as returned by items(), and returns the item's
        enclosure MIME type.
        """

    def item_enclosure_mime_type(self):
        """
        Returns the enclosure MIME type for every item in the feed.
        """

    item_enclosure_mime_type = "audio/mpeg"  # Hard-coded enclosure MIME type.

    # ITEM PUBDATE -- It's optional to use one of these three. This is a
    # hook that specifies how to get the pubdate for a given item.
    # In each case, the method/attribute should return a Python
    # datetime.datetime object.

    def item_pubdate(self, item):
        """
        Takes an item, as returned by items(), and returns the item's
        pubdate.
        """

    def item_pubdate(self):
        """
        Returns the pubdate for every item in the feed.
        """

    item_pubdate = datetime.datetime(2005, 5, 3)  # Hard-coded pubdate.

    # ITEM UPDATED -- It's optional to use one of these three. This is a
    # hook that specifies how to get the updateddate for a given item.
    # In each case, the method/attribute should return a Python
    # datetime.datetime object.

    def item_updateddate(self, item):
        """
        Takes an item, as returned by items(), and returns the item's
        updateddate.
        """

    def item_updateddate(self):
        """
        Returns the updateddate for every item in the feed.
        """

    item_updateddate = datetime.datetime(2005, 5, 3)  # Hard-coded updateddate.

    # ITEM CATEGORIES -- It's optional to use one of these three. This is
    # a hook that specifies how to get the list of categories for a given
    # item. In each case, the method/attribute should return an iterable
    # object that returns strings.

    def item_categories(self, item):
        """
        Takes an item, as returned by items(), and returns the item's
        categories.
        """

    def item_categories(self):
        """
        Returns the categories for every item in the feed.
        """

    item_categories = ["python", "django"]  # Hard-coded categories.

    # ITEM COPYRIGHT NOTICE (only applicable to Atom feeds) -- One of the
    # following three is optional. The framework looks for them in this
    # order.

    def item_copyright(self, obj):
        """
        Takes an item, as returned by items(), and returns the item's
        copyright notice as a normal Python string.
        """

    def item_copyright(self):
        """
        Returns the copyright notice for every item in the feed.
        """

    item_copyright = "Copyright (c) 2007, Sally Smith"  # Hard-coded copyright notice.

    # ITEM COMMENTS URL -- It's optional to use one of these three. This is
    # a hook that specifies how to get the URL of a page for comments for a
    # given item.

    def item_comments(self, obj):
        """
        Takes an item, as returned by items(), and returns the item's
        comments URL as a normal Python string.
        """

    def item_comments(self):
        """
        Returns the comments URL for every item in the feed.
        """

    item_comments = "https://www.example.com/comments"  # Hard-coded comments URL
```

## 低层框架

在幕后，高层 RSS 框架使用一个低层框架来生成 feed 的 XML。该框架位于单个模块中：[django/utils/feedgenerator.py](https://github.com/django/django/blob/main/django/utils/feedgenerator.py)。

你也可以自行使用该框架来进行低层 feed 生成。你还可以创建自定义 feed 生成器子类，用于 `feed_type` 的 `Feed` 选项。

### `SyndicationFeed` 类

[`feedgenerator`](../../utils/index.md#module-django.utils.feedgenerator) 模块包含一个基类：

- [`django.utils.feedgenerator.SyndicationFeed`](../../utils/index.md#django.utils.feedgenerator.SyndicationFeed)

以及若干子类：

- [`django.utils.feedgenerator.RssUserland091Feed`](../../utils/index.md#django.utils.feedgenerator.RssUserland091Feed)
- [`django.utils.feedgenerator.Rss201rev2Feed`](../../utils/index.md#django.utils.feedgenerator.Rss201rev2Feed)
- [`django.utils.feedgenerator.Atom1Feed`](../../utils/index.md#django.utils.feedgenerator.Atom1Feed)

这三个类各自都懂得如何把某种特定类型的 feed 渲染为 XML。它们共享以下接口：

**[`SyndicationFeed.__init__()`](../../utils/index.md#django.utils.feedgenerator.SyndicationFeed.__init__)**

用给定的元数据字典初始化 feed，这些元数据作用于整个 feed。必需的关键字参数有：

- `title`
- `link`
- `description`

此外还有一批其他可选的关键字：

- `language`
- `author_email`
- `author_name`
- `author_link`
- `subtitle`
- `categories`
- `feed_url`
- `feed_copyright`
- `feed_guid`
- `ttl`
- `stylesheets`

你传给 `__init__` 的任何额外关键字参数都会存放在 `self.feed` 中，供[自定义 feed 生成器](#custom-feed-generators)使用。

除两个参数外，所有参数都应为字符串：

- `categories` 应为字符串序列。
- `stylesheets` 应为字符串或 [`Stylesheet`](../../utils/index.md#django.utils.feedgenerator.Stylesheet) 实例的序列。

请注意，某些控制字符在 XML 文档中是[不允许的](https://www.w3.org/International/questions/qa-controls)。如果你的内容中包含这类字符，在生成 feed 时可能会遇到 [`ValueError`](https://docs.python.org/3/builtins/exceptions.html#ValueError)。

**[`SyndicationFeed.add_item()`](../../utils/index.md#django.utils.feedgenerator.SyndicationFeed.add_item)**

用给定的参数向 feed 添加一个条目。

必需的关键字参数有：

- `title`
- `link`
- `description`

可选关键字参数有：

- `author_email`
- `author_name`
- `author_link`
- `pubdate`
- `comments`
- `unique_id`
- `enclosures`
- `categories`
- `item_copyright`
- `ttl`
- `updateddate`

额外的关键字参数会被保存下来，供[自定义 feed 生成器](#custom-feed-generators)使用。

所有参数（如果提供）都应为字符串，但以下情况除外：

- `pubdate` 应为 Python [`datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime) 对象。
- `updateddate` 应为 Python [`datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime) 对象。
- `enclosures` 应为 [`django.utils.feedgenerator.Enclosure`](../../utils/index.md#django.utils.feedgenerator.Enclosure) 实例的列表。
- `categories` 应为字符串序列。

**[`SyndicationFeed.write()`](../../utils/index.md#django.utils.feedgenerator.SyndicationFeed.write)**

以给定编码把 feed 输出到 outfile，outfile 是一个类文件对象。

**[`SyndicationFeed.writeString()`](../../utils/index.md#django.utils.feedgenerator.SyndicationFeed.writeString)**

以给定编码把 feed 作为字符串返回。

例如，要创建一个 Atom 1.0 feed 并将其打印到标准输出：

```pycon
>>> from django.utils import feedgenerator
>>> from datetime import datetime
>>> f = feedgenerator.Atom1Feed(
...     title="My Blog",
...     link="https://www.example.com/",
...     description="In which I write about what I ate today.",
...     language="en",
...     author_name="Myself",
...     feed_url="https://example.com/atom.xml",
... )
>>> f.add_item(
...     title="Hot dog today",
...     link="https://www.example.com/entries/1/",
...     pubdate=datetime.now(),
...     description="<p>Today I had a Vienna Beef hot dog. It was pink, plump and perfect.</p>",
... )
>>> print(f.writeString("UTF-8"))
<?xml version="1.0" encoding="UTF-8"?>
<feed xmlns="http://www.w3.org/2005/Atom" xml:lang="en">
...
</feed>
```

### 自定义 feed 生成器

如果你需要生成自定义的 feed 格式，有两种选择。

如果 feed 格式完全是自定义的，你会想子类化 `SyndicationFeed`，并完全替换 `write()` 和 `writeString()` 方法。

不过，如果 feed 格式是 RSS 或 Atom 的衍生格式（即 [GeoRSS](https://georss.org)、Apple 的 [iTunes podcast 格式](https://help.apple.com/itc/podcasts_connect/#/itcb54353390)等），你有更好的选择。这类 feed 通常会在底层格式上添加额外的元素和/或属性，而 `SyndicationFeed` 会调用一组方法来获取这些额外属性。因此，你可以子类化相应的 feed 生成器类（`Atom1Feed` 或 `Rss201rev2Feed`）并扩展这些回调。它们是：

**`SyndicationFeed.root_attributes(self)`**

返回一个 `dict`，其中的属性会被添加到根 feed 元素（`feed`/`channel`）上。

**`SyndicationFeed.add_root_elements(self, handler)`**

用于在根 feed 元素（`feed`/`channel`）内添加元素的回调。`handler` 是来自 Python 内置 SAX 库的 [`XMLGenerator`](https://docs.python.org/3/library/xml.sax.utils.html#xml.sax.saxutils.XMLGenerator)；你会调用它的方法来向正在处理的 XML 文档中添加内容。

**`SyndicationFeed.item_attributes(self, item)`**

返回一个 `dict`，其中的属性会被添加到每个条目（`item`/`entry`）元素上。参数 `item` 是一个字典，包含传给 `SyndicationFeed.add_item()` 的全部数据。

**`SyndicationFeed.add_item_elements(self, handler, item)`**

用于向每个条目（`item`/`entry`）元素添加元素的回调。`handler` 和 `item` 同上。

> **警告**
>
> 如果你覆盖了其中任何方法，务必调用父类方法，因为它们会为每种 feed 格式添加必需的元素。

例如，你可能会这样开始实现一个 iTunes RSS feed 生成器：

```python
class iTunesFeed(Rss201rev2Feed):
    def root_attributes(self):
        attrs = super().root_attributes()
        attrs["xmlns:itunes"] = "http://www.itunes.com/dtds/podcast-1.0.dtd"
        return attrs

    def add_root_elements(self, handler):
        super().add_root_elements(handler)
        handler.addQuickElement("itunes:explicit", "clean")
```

要写出完整的自定义 feed 类还有很多工作要做，但上面的例子应该展示了基本思路。

### Feed 样式表

如果你希望 RSS feed 在浏览器中渲染得漂亮，就需要为 XML 文件提供样式信息，通常采用 [XSLT](https://developer.mozilla.org/en-US/docs/Web/XSLT/Transforming_XML_with_XSLT) 或 CSS 格式。

你可以通过在 feed 类上设置 `stylesheets` 属性，把它加到 RSS feed 中。

这可以是一个硬编码的 URL：

```python
from django.contrib.syndication.views import Feed

class FeedWithHardcodedStylesheet(Feed):
    stylesheets = [
        "https://example.com/rss_stylesheet.xslt",
    ]
```

你也可以使用 Django 的静态文件系统：

```python
from django.contrib.syndication.views import Feed
from django.templatetags.static import static

class FeedWithStaticFileStylesheet(Feed):
    stylesheets = [
        static("rss_styles.xslt"),
    ]
```

另一种选择是在项目中用一个视图来渲染 XSLT 文档。然后你可以这样链接它：

```python
from django.contrib.syndication.views import Feed
from django.urls import reverse_lazy

class FeedWithStylesheetView(Feed):
    stylesheets = [
        reverse_lazy("your-custom-view-name"),
    ]
```

Django 通常会根据扩展名猜测给定 URL 的 MIME 类型，但如果猜测失败，你可以使用 [`Stylesheet`](../../utils/index.md#django.utils.feedgenerator.Stylesheet) 类来指定它：

```python
from django.contrib.syndication.views import Feed
from django.utils.feedgenerator import Stylesheet

class FeedWithHardcodedStylesheet(Feed):
    stylesheets = [
        Stylesheet("https://example.com/rss_stylesheet", mimetype="text/xsl"),
    ]
```

同样，如果你想使用不同于 `screen`（Django 的默认值）的 `media` 属性，可以再次使用 [`Stylesheet`](../../utils/index.md#django.utils.feedgenerator.Stylesheet) 类：

```python
from django.contrib.syndication.views import Feed
from django.utils.feedgenerator import Stylesheet

class FeedWithHardcodedStylesheet(Feed):
    stylesheets = [
        Stylesheet("https://example.com/rss_stylesheet.xslt", media="print"),
    ]
```

在使用多个样式表时，这些选项可以任意组合：

```python
from django.contrib.syndication.views import Feed
from django.utils.feedgenerator import Stylesheet

class MultiStylesheetFeed(Feed):
    stylesheets = [
        "/stylesheet1.xsl",
        Stylesheet("/stylesheet2.xsl"),
    ]
```
