---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/sites/
source_hash: sha256:58c389cb391382d1ef786c49158e8cd9adcccd3b06f7c894d1dd335e2a76c654
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# “站点”框架

Django 附带一个可选的“站点”框架。它是一个把对象与功能和特定网站关联起来的钩子，也是存放由 Django 驱动的站点的域名与“详细”名称的地方。

如果你的单个 Django 安装为多个站点提供服务，并且你需要以某种方式区分这些站点，就使用它。

站点框架主要基于这个模型：

**class models.Site**

一个用于存储网站的 `domain` 和 `name` 属性的模型。

**domain**

与该网站关联的完全限定域名。例如 `www.example.com`。

**name**

网站的人类可读的“详细”名称。

[`SITE_ID`](../../settings/index.md#std-setting-SITE_ID) 配置指定与特定配置文件相关联的 [`Site`](#django.contrib.sites.models.Site) 对象的数据库 ID。如果省略该配置，[`get_current_site()`](#django.contrib.sites.shortcuts.get_current_site) 函数会尝试通过比较 [`domain`](#django.contrib.sites.models.Site.domain) 与 [`request.get_host()`](../../request-response/index.md#django.http.HttpRequest.get_host) 方法返回的主机名来获取当前站点。

如何使用它由你决定，但 Django 通过几项约定自动以几种方式使用它。

## 用法示例

为什么要使用站点？最好通过示例来解释。

### 把内容关联到多个站点

[LJWorld.com](https://www2.ljworld.com/) 和 Lawrence.com 这两个站点由同一家新闻机构运营——位于堪萨斯州劳伦斯的 Lawrence Journal-World 报社。LJWorld.com 专注于新闻，而 Lawrence.com 专注于本地娱乐。但有时编辑希望在*两个*站点上都发布同一篇文章。

解决这个问题的朴素做法是要求站点编辑把同一篇报道发布两次：一次给 LJWorld.com，一次给 Lawrence.com。但这对于站点编辑来说效率低下，而且在数据库中存储同一篇报道的多份副本也是多余的。

更好的解决方案消除了内容重复：两个站点使用同一个文章数据库，而一篇文章关联到一个或多个站点。用 Django 模型的术语来说，这由 `Article` 模型中的一个 [`ManyToManyField`](../../models/fields/index.md#django.db.models.ManyToManyField) 表示：

```python
from django.contrib.sites.models import Site
from django.db import models

class Article(models.Model):
    headline = models.CharField(max_length=200)
    # ...
    sites = models.ManyToManyField(Site)
```

这相当漂亮地实现了几件事：

- 它让站点编辑可以在一个界面（Django 管理后台）中编辑所有内容——两个站点的内容。
- 这意味着同一篇报道不必在数据库中发布两次；它在数据库中只有一条记录。
- 它让站点开发者可以为两个站点使用相同的 Django 视图代码。显示给定报道的视图代码会检查所请求的报道是否属于当前站点。它看起来像这样：

  ```python
  from django.contrib.sites.shortcuts import get_current_site

  def article_detail(request, article_id):
      try:
          a = Article.objects.get(id=article_id, sites__id=get_current_site(request).id)
      except Article.DoesNotExist:
          raise Http404("Article does not exist on this site")
      # ...
  ```

### 把内容关联到单个站点

同样，你可以使用 [`ForeignKey`](../../models/fields/index.md#django.db.models.ForeignKey)，以多对一关系把模型关联到 [`Site`](#django.contrib.sites.models.Site) 模型。

例如，如果一篇文章只允许出现在单个站点上，你会使用像这样的模型：

```python
from django.contrib.sites.models import Site
from django.db import models

class Article(models.Model):
    headline = models.CharField(max_length=200)
    # ...
    site = models.ForeignKey(Site, on_delete=models.CASCADE)
```

这具有上一节所述的相同好处。

### 在视图中接入当前站点

你可以在 Django 视图中使用站点框架，根据调用视图的站点执行特定操作。例如：

```python
from django.conf import settings

def my_view(request):
    if settings.SITE_ID == 3:
        # Do something.
        pass
    else:
        # Do something else.
        pass
```

像那样硬编码站点 ID 很脆弱，因为它们可能变化。实现同样目标的更简洁做法是检查当前站点的域名：

```python
from django.contrib.sites.shortcuts import get_current_site

def my_view(request):
    current_site = get_current_site(request)
    if current_site.domain == "foo.com":
        # Do something
        pass
    else:
        # Do something else.
        pass
```

这还有一个好处：会检查站点框架是否已安装，若未安装则返回一个 [`RequestSite`](#django.contrib.sites.requests.RequestSite) 实例。

如果你无法访问请求对象，可以使用 [`Site`](#django.contrib.sites.models.Site) 模型管理器的 `get_current()` 方法。这时你应当确保配置文件确实包含 [`SITE_ID`](../../settings/index.md#std-setting-SITE_ID) 配置。这个示例等同于前一个：

```python
from django.contrib.sites.models import Site

def my_function_without_request():
    current_site = Site.objects.get_current()
    if current_site.domain == "foo.com":
        # Do something
        pass
    else:
        # Do something else.
        pass
```

### 获取当前域名用于显示

LJWorld.com 和 Lawrence.com 都有电子邮件提醒功能，让读者可以注册，在有新闻时收到通知。它相当基础：读者在网页表单上注册，然后立即收到一封邮件说“感谢你的订阅”。

把这段注册处理代码实现两次既低效又冗余，因此两个站点在后台使用同一份代码。但“感谢注册”的通知需要对每个站点不同。通过使用 [`Site`](#django.contrib.sites.models.Site) 对象，我们可以把“感谢”通知抽象出来，使用当前站点的 [`name`](#django.contrib.sites.models.Site.name) 和 [`domain`](#django.contrib.sites.models.Site.domain) 值。

下面是处理表单的视图的一个示例：

```python
from django.contrib.sites.shortcuts import get_current_site
from django.core.mail import send_mail

def register_for_newsletter(request):
    # Check form values, etc., and subscribe the user.
    # ...

    current_site = get_current_site(request)
    send_mail(
        "Thanks for subscribing to %s alerts" % current_site.name,
        "Thanks for your subscription. We appreciate it.\n\n-The %s team."
        % (current_site.name,),
        "editor@%s" % current_site.domain,
        [user.email],
    )

    # ...
```

在 Lawrence.com 上，这封邮件的主题行是“Thanks for subscribing to lawrence.com alerts.”。在 LJWorld.com 上，邮件的主题是“Thanks for subscribing to LJWorld.com alerts.”。邮件的正文同样如此。

注意，一种更灵活（但也更重量级）的做法是使用 Django 的模板系统。假设 Lawrence.com 和 LJWorld.com 有不同的模板目录（[`DIRS`](../../settings/index.md#std-setting-TEMPLATES-DIRS)），你可以像这样交给模板系统处理：

```python
from django.core.mail import send_mail
from django.template import loader

def register_for_newsletter(request):
    # Check form values, etc., and subscribe the user.
    # ...

    subject = loader.get_template("alerts/subject.txt").render({})
    message = loader.get_template("alerts/message.txt").render({})
    send_mail(subject, message, "editor@ljworld.com", [user.email])

    # ...
```

在这种情况下，你必须为 LJWorld.com 和 Lawrence.com 两个模板目录都创建 `subject.txt` 和 `message.txt` 模板文件。这给你更大的灵活性，但也更复杂。

尽可能利用 [`Site`](#django.contrib.sites.models.Site) 对象是个好主意，可以去除不必要的复杂性和冗余。

### 获取当前域名以生成完整 URL

Django 的 `get_absolute_url()` 约定很适合在不带域名的情况下获取对象的 URL，但有时你可能希望为一个对象显示完整 URL——带上 `https://`、域名以及其他一切。要做到这一点，你可以使用站点框架。一个示例：

```pycon
>>> from django.contrib.sites.models import Site
>>> obj = MyModel.objects.get(id=3)
>>> obj.get_absolute_url()
'/mymodel/objects/3/'
>>> Site.objects.get_current().domain
'example.com'
>>> "https://%s%s" % (Site.objects.get_current().domain, obj.get_absolute_url())
'https://example.com/mymodel/objects/3/'
```

## 启用站点框架

要启用站点框架，请按以下步骤操作：

1. 把 `'django.contrib.sites'` 添加到 [`INSTALLED_APPS`](../../settings/index.md#std-setting-INSTALLED_APPS) 配置中。
2. 定义一个 [`SITE_ID`](../../settings/index.md#std-setting-SITE_ID) 配置：

   ```python
   SITE_ID = 1
   ```
3. 运行 [`migrate`](../../django-admin/index.md#django-admin-migrate)。

`django.contrib.sites` 注册了一个 [`post_migrate`](../../signals/index.md#django.db.models.signals.post_migrate) 信号处理器，它会创建一个名为 `example.com`、域名为 `example.com` 的默认站点。这个站点也会在 Django 创建测试数据库之后被创建。要为你的项目设置正确的名称和域名，你可以使用[数据迁移](../../../topics/migrations/index.md#data-migrations)。

为了在生产环境中服务不同的站点，你会为每个 `SITE_ID` 创建一个单独的配置文件（也许从公共配置文件导入以避免重复共享配置），然后为每个站点指定相应的 [`DJANGO_SETTINGS_MODULE`](../../../topics/settings/index.md#envvar-DJANGO_SETTINGS_MODULE)。

## 缓存当前 `Site` 对象

由于当前站点存储在数据库中，每次调用 `Site.objects.get_current()` 都可能导致一次数据库查询。但 Django 比这稍微聪明一些：在第一次请求时，当前站点会被缓存，之后任何调用都返回缓存数据，而不再访问数据库。

如果出于任何原因你想强制进行数据库查询，可以告诉 Django 用 `Site.objects.clear_cache()` 清除缓存：

```python
# First call; current site fetched from database.
current_site = Site.objects.get_current()
# ...

# Second call; current site fetched from cache.
current_site = Site.objects.get_current()
# ...

# Force a database query for the third call.
Site.objects.clear_cache()
current_site = Site.objects.get_current()
```

## `CurrentSiteManager`

**class managers.CurrentSiteManager**

如果 [`Site`](#django.contrib.sites.models.Site) 在你的应用中扮演关键角色，请考虑在你的模型中使用方便的 [`CurrentSiteManager`](#django.contrib.sites.managers.CurrentSiteManager)。它是一个模型[管理器](../../../topics/db/managers/index.md)，会自动把其查询过滤为只包含与当前 [`Site`](#django.contrib.sites.models.Site) 关联的对象。

> **[`SITE_ID`](../../settings/index.md#std-setting-SITE_ID) 为必需**
>
> `CurrentSiteManager` 只有在你的配置中定义了 [`SITE_ID`](../../settings/index.md#std-setting-SITE_ID) 配置时才可用。

通过在模型中显式添加 [`CurrentSiteManager`](#django.contrib.sites.managers.CurrentSiteManager) 来使用它。例如：

```python
from django.contrib.sites.models import Site
from django.contrib.sites.managers import CurrentSiteManager
from django.db import models

class Photo(models.Model):
    photo = models.FileField(upload_to="photos")
    photographer_name = models.CharField(max_length=100)
    pub_date = models.DateField()
    site = models.ForeignKey(Site, on_delete=models.CASCADE)
    objects = models.Manager()
    on_site = CurrentSiteManager()
```

使用这个模型，`Photo.objects.all()` 会返回数据库中所有的 `Photo` 对象，而 `Photo.on_site.all()` 只会依据 [`SITE_ID`](../../settings/index.md#std-setting-SITE_ID) 配置返回与当前站点关联的 `Photo` 对象。

换句话说，下面两条语句是等价的：

```python
Photo.objects.filter(site=settings.SITE_ID)
Photo.on_site.all()
```

[`CurrentSiteManager`](#django.contrib.sites.managers.CurrentSiteManager) 是如何知道 `Photo` 的哪个字段是 [`Site`](#django.contrib.sites.models.Site) 的？默认情况下，[`CurrentSiteManager`](#django.contrib.sites.managers.CurrentSiteManager) 会查找名为 `site` 的 [`ForeignKey`](../../models/fields/index.md#django.db.models.ForeignKey) 或名为 `sites` 的 [`ManyToManyField`](../../models/fields/index.md#django.db.models.ManyToManyField) 来进行过滤。如果你使用 `site` 或 `sites` 之外名称的字段来标识你的对象关联到哪些 [`Site`](#django.contrib.sites.models.Site) 对象，那么你需要在模型上把自定义字段名作为参数显式传给 [`CurrentSiteManager`](#django.contrib.sites.managers.CurrentSiteManager)。下面这个带有名为 `publish_on` 字段的模型演示了这一点：

```python
from django.contrib.sites.models import Site
from django.contrib.sites.managers import CurrentSiteManager
from django.db import models

class Photo(models.Model):
    photo = models.FileField(upload_to="photos")
    photographer_name = models.CharField(max_length=100)
    pub_date = models.DateField()
    publish_on = models.ForeignKey(Site, on_delete=models.CASCADE)
    objects = models.Manager()
    on_site = CurrentSiteManager("publish_on")
```

如果你尝试使用 [`CurrentSiteManager`](#django.contrib.sites.managers.CurrentSiteManager) 并传入一个不存在的字段名，Django 会抛出 `ValueError`。

最后请注意，即使你使用了 [`CurrentSiteManager`](#django.contrib.sites.managers.CurrentSiteManager)，你大概还是希望在模型上保留一个普通的（非站点特定的）`Manager`。正如[管理器文档](../../../topics/db/managers/index.md)中所解释的，如果你手动定义了一个管理器，Django 就不会为你自动创建 `objects = models.Manager()` 管理器。另外注意，Django 的某些部分——即 Django 管理站点和通用视图——会使用模型中*最先*定义的那个管理器，因此如果你希望管理站点能访问所有对象（而不仅是站点特定的对象），请在定义 [`CurrentSiteManager`](#django.contrib.sites.managers.CurrentSiteManager) 之前把 `objects = models.Manager()` 放在模型中。

## 站点中间件

如果你经常使用这种模式：

```python
from django.contrib.sites.models import Site

def my_view(request):
    site = Site.objects.get_current()
    ...
```

为避免重复，请把 [`django.contrib.sites.middleware.CurrentSiteMiddleware`](../../middleware/index.md#django.contrib.sites.middleware.CurrentSiteMiddleware) 添加到 [`MIDDLEWARE`](../../settings/index.md#std-setting-MIDDLEWARE)。该中间件会在每个请求对象上设置 `site` 属性，因此你可以用 `request.site` 获取当前站点。

## Django 如何使用站点框架

虽然并不要求你必须使用站点框架，但强烈建议使用，因为 Django 在几个地方利用了它。即使你的 Django 安装只为一个站点提供服务，你也应该花这两秒钟创建带有你的 `domain` 和 `name` 的站点对象，并在 [`SITE_ID`](../../settings/index.md#std-setting-SITE_ID) 配置中指向它的 ID。

以下是 Django 使用站点框架的方式：

- 在[重定向框架](../redirects/index.md#module-django.contrib.redirects)中，每个重定向对象都关联到特定站点。当 Django 查找重定向时，会考虑当前站点。
- 在[简单页面框架](../flatpages/index.md#module-django.contrib.flatpages)中，每个简单页面都关联到特定站点。创建简单页面时，你指定它的 [`Site`](#django.contrib.sites.models.Site)，而 [`FlatpageFallbackMiddleware`](../flatpages/index.md#django.contrib.flatpages.middleware.FlatpageFallbackMiddleware) 在取出要显示的简单页面时会检查当前站点。
- 在[聚合框架](../syndication/index.md#module-django.contrib.syndication)中，`title` 和 `description` 的模板自动可以访问变量 `{{ site }}`，即表示当前站点的 [`Site`](#django.contrib.sites.models.Site) 对象。此外，如果你没有指定完全限定域名，用于提供条目 URL 的钩子会使用当前 [`Site`](#django.contrib.sites.models.Site) 对象的 `domain`。
- 在[认证框架](../../../topics/auth/index.md#module-django.contrib.auth)中，[`django.contrib.auth.views.LoginView`](../../../topics/auth/default/index.md#django.contrib.auth.views.LoginView) 会把当前 [`Site`](#django.contrib.sites.models.Site) 的名称作为 `{{ site_name }}` 传给模板。
- 快捷视图（`django.contrib.contenttypes.views.shortcut`）在计算对象 URL 时，会使用当前 [`Site`](#django.contrib.sites.models.Site) 对象的域名。
- 在管理框架中，“在站点上查看”链接会使用当前 [`Site`](#django.contrib.sites.models.Site) 来算出它将重定向到的站点的域名。

## `RequestSite` 对象

一些 [django.contrib](../index.md) 应用利用站点框架，但其架构设计并不*要求*在你的数据库中安装站点框架。（有些人不愿意，或者只是*无法*安装站点框架所需的额外数据库表。）对于这些情况，框架提供了 [`django.contrib.sites.requests.RequestSite`](#django.contrib.sites.requests.RequestSite) 类，当基于数据库的站点框架不可用时，可以用作回退。

**class requests.RequestSite**

一个共享 [`Site`](#django.contrib.sites.models.Site) 主要接口（即它具有 `domain` 和 `name` 属性）的类，但其数据来自 Django 的 [`HttpRequest`](../../request-response/index.md#django.http.HttpRequest) 对象，而不是来自数据库。

**__init__(*request*)**

把 `name` 和 `domain` 属性设为 [`get_host()`](../../request-response/index.md#django.http.HttpRequest.get_host) 的值。

[`RequestSite`](#django.contrib.sites.requests.RequestSite) 对象具有与普通 [`Site`](#django.contrib.sites.models.Site) 对象相似的接口，只是其 [`__init__()`](#django.contrib.sites.requests.RequestSite.__init__) 方法接受一个 [`HttpRequest`](../../request-response/index.md#django.http.HttpRequest) 对象。它可以通过查看请求的域名推导出 `domain` 和 `name`。它有与 [`Site`](#django.contrib.sites.models.Site) 接口相匹配的 `save()` 和 `delete()` 方法，但这些方法会抛出 [`NotImplementedError`](https://docs.python.org/3/builtins/exceptions.html#NotImplementedError)。

## `get_current_site` 快捷方式

最后，为避免重复的回退代码，框架提供了 [`django.contrib.sites.shortcuts.get_current_site()`](#django.contrib.sites.shortcuts.get_current_site) 函数。

**shortcuts.get_current_site(*request*)**

一个检查 `django.contrib.sites` 是否已安装，并根据请求返回当前 [`Site`](#django.contrib.sites.models.Site) 对象或 [`RequestSite`](#django.contrib.sites.requests.RequestSite) 对象的函数。如果没有定义 [`SITE_ID`](../../settings/index.md#std-setting-SITE_ID) 配置，它会基于 [`request.get_host()`](../../request-response/index.md#django.http.HttpRequest.get_host) 查找当前站点。

当 Host 头部显式指定了端口时（例如 `example.com:80`），[`request.get_host()`](../../request-response/index.md#django.http.HttpRequest.get_host) 可能同时返回域名和端口。在这种情况下，如果因为主机与数据库中的记录不匹配而导致查找失败，端口会被去掉，并只用域名部分重试查找。这不适用于 [`RequestSite`](#django.contrib.sites.requests.RequestSite)，它始终使用未经修改的主机。
