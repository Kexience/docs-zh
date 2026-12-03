---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/
source_hash: sha256:c8bcf8d5e0c28fa630beabb417975ae5941bf3289085de8490f1ea547ad8c553
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# `staticfiles` 应用

`django.contrib.staticfiles` 从你的每个应用（以及你指定的任何其他位置）收集静态文件，放入一个便于在生产环境中提供的单一位置。

> **另请参阅**
>
> 关于静态文件应用的介绍和一些用法示例，请参阅[如何管理静态文件（例如图片、JavaScript、CSS）](../../../howto/static-files/index.md)。关于部署静态文件的指南，请参阅[如何部署静态文件](../../../howto/static-files/deployment/index.md)。

## 配置

以下配置项的详情见[静态文件配置](../../settings/index.md#settings-staticfiles)：

- [`STORAGES`](../../settings/index.md#std-setting-STORAGES)
- [`STATIC_ROOT`](../../settings/index.md#std-setting-STATIC_ROOT)
- [`STATIC_URL`](../../settings/index.md#std-setting-STATIC_URL)
- [`STATICFILES_DIRS`](../../settings/index.md#std-setting-STATICFILES_DIRS)
- [`STATICFILES_FINDERS`](../../settings/index.md#std-setting-STATICFILES_FINDERS)

## 管理命令

`django.contrib.staticfiles` 提供三个管理命令。

### `collectstatic`

**django-admin collectstatic**

把静态文件收集到 [`STATIC_ROOT`](../../settings/index.md#std-setting-STATIC_ROOT)。

默认情况下，重名文件的解析方式与模板解析的方式类似：最先在指定位置之一找到的文件会被使用。如果你感到困惑，[`findstatic`](#django-admin-findstatic) 命令可以帮助显示找到了哪些文件。

在后续的 `collectstatic` 运行中（如果 `STATIC_ROOT` 不为空），只有当文件的修改时间戳大于 `STATIC_ROOT` 中该文件的时间戳时才会复制该文件。因此，如果你从 [`INSTALLED_APPS`](../../settings/index.md#std-setting-INSTALLED_APPS) 中移除了某个应用，最好使用 [`collectstatic
--clear`](#cmdoption-collectstatic-clear) 选项来移除过时的静态文件。

文件是通过[已启用的查找器](../../settings/index.md#std-setting-STATICFILES_FINDERS)搜索的。默认会在 [`STATICFILES_DIRS`](../../settings/index.md#std-setting-STATICFILES_DIRS) 中定义的所有位置以及 [`INSTALLED_APPS`](../../settings/index.md#std-setting-INSTALLED_APPS) 配置所指定的各应用的 `'static'` 目录中查找。

[`collectstatic`](#django-admin-collectstatic) 管理命令在每次运行之后都会调用 [`STORAGES`](../../settings/index.md#std-setting-STORAGES) 中 `staticfiles` 存储后端的 [`post_process()`](#django.contrib.staticfiles.storage.StaticFilesStorage.post_process) 方法，并把该管理命令找到的路径列表传给它。它还会接收 [`collectstatic`](#django-admin-collectstatic) 的所有命令行选项。默认情况下 [`ManifestStaticFilesStorage`](#django.contrib.staticfiles.storage.ManifestStaticFilesStorage) 会使用它。

默认情况下，收集到的文件从 [`FILE_UPLOAD_PERMISSIONS`](../../settings/index.md#std-setting-FILE_UPLOAD_PERMISSIONS) 获得权限，收集到的目录从 [`FILE_UPLOAD_DIRECTORY_PERMISSIONS`](../../settings/index.md#std-setting-FILE_UPLOAD_DIRECTORY_PERMISSIONS) 获得权限。如果你希望这些文件和/或目录使用不同的权限，可以继承[静态文件存储类](#staticfiles-storages)之一，并分别指定 `file_permissions_mode` 和/或 `directory_permissions_mode` 参数。例如：

```python
from django.contrib.staticfiles import storage

class MyStaticFilesStorage(storage.StaticFilesStorage):
    def __init__(self, *args, **kwargs):
        kwargs["file_permissions_mode"] = 0o640
        kwargs["directory_permissions_mode"] = 0o760
        super().__init__(*args, **kwargs)
```

然后把 [`STORAGES`](../../settings/index.md#std-setting-STORAGES) 配置中的 `staticfiles` 存储后端设为 `'path.to.MyStaticFilesStorage'`。

一些常用选项：

**--noinput, --no-input**

不要以任何形式提示用户输入。

**--ignore PATTERN, -i PATTERN**

忽略匹配该 glob 风格模式的文件、目录或路径。可多次使用以忽略更多。指定路径时始终使用正斜杠，即使在 Windows 上也是如此。

**--dry-run, -n**

做所有事情，但不修改文件系统。

**--clear, -c**

在尝试复制或链接原始文件之前清除已有文件。

**--link, -l**

为每个文件创建符号链接而不是复制。

**--no-post-process**

不调用 [`STORAGES`](../../settings/index.md#std-setting-STORAGES) 中所配置 `staticfiles` 存储后端的 [`post_process()`](#django.contrib.staticfiles.storage.StaticFilesStorage.post_process) 方法。

**--no-default-ignore**

不忽略常见的私有 glob 风格模式 `'CVS'`、`'.*'` 和 `'*~'`。

关于完整的选项列表，请通过运行以下命令参考命令自带的帮助：

**Linux/macOS**

```console
$ python manage.py collectstatic --help
```

**Windows**

```text
...\> py manage.py collectstatic --help
```

#### 定制被忽略的模式列表

默认的被忽略模式列表 `['CVS', '.*', '*~']` 可以用一种比每次调用 `collectstatic` 时提供 `--ignore` 命令行选项更持久的方式来定制。提供一个自定义的 [`AppConfig`](../../applications/index.md#django.apps.AppConfig) 类，覆盖该类的 `ignore_patterns` 属性，并在 [`INSTALLED_APPS`](../../settings/index.md#std-setting-INSTALLED_APPS) 配置中把 `'django.contrib.staticfiles'` 替换为该类的路径：

```python
from django.contrib.staticfiles.apps import StaticFilesConfig

class MyStaticFilesConfig(StaticFilesConfig):
    ignore_patterns = [...]  # your custom ignore list
```

### `findstatic`

**django-admin findstatic staticfile [staticfile ...]**

使用已启用的查找器搜索一个或多个相对路径。

例如：

**Linux/macOS**

```console
$ python manage.py findstatic css/base.css admin/js/core.js
Found 'css/base.css' here:
  /home/special.polls.com/core/static/css/base.css
  /home/polls.com/core/static/css/base.css
Found 'admin/js/core.js' here:
  /home/polls.com/src/django/contrib/admin/media/js/core.js
```

**Windows**

```text
...\> py manage.py findstatic css\base.css admin\js\core.js
Found 'css/base.css' here:
  /home/special.polls.com/core/static/css/base.css
  /home/polls.com/core/static/css/base.css
Found 'admin/js/core.js' here:
  /home/polls.com/src/django/contrib/admin/media/js/core.js
```

**findstatic --first**

默认情况下，会找到所有匹配的位置。若要对每个相对路径只返回第一个匹配项，请使用 `--first` 选项：

**Linux/macOS**

```console
$ python manage.py findstatic css/base.css --first
Found 'css/base.css' here:
  /home/special.polls.com/core/static/css/base.css
```

**Windows**

```text
...\> py manage.py findstatic css\base.css --first
Found 'css/base.css' here:
  /home/special.polls.com/core/static/css/base.css
```

这是一个调试辅助工具；它会准确显示给定路径将收集哪个静态文件。

通过把 `--verbosity` 标志设为 0，你可以抑制额外输出，只得到路径名：

**Linux/macOS**

```console
$ python manage.py findstatic css/base.css --verbosity 0
/home/special.polls.com/core/static/css/base.css
/home/polls.com/core/static/css/base.css
```

**Windows**

```text
...\> py manage.py findstatic css\base.css --verbosity 0
/home/special.polls.com/core/static/css/base.css
/home/polls.com/core/static/css/base.css
```

另一方面，通过把 `--verbosity` 标志设为 2，你可以得到所有被搜索过的目录：

**Linux/macOS**

```console
$ python manage.py findstatic css/base.css --verbosity 2
Found 'css/base.css' here:
  /home/special.polls.com/core/static/css/base.css
  /home/polls.com/core/static/css/base.css
Looking in the following locations:
  /home/special.polls.com/core/static
  /home/polls.com/core/static
  /some/other/path/static
```

**Windows**

```text
...\> py manage.py findstatic css\base.css --verbosity 2
Found 'css/base.css' here:
  /home/special.polls.com/core/static/css/base.css
  /home/polls.com/core/static/css/base.css
Looking in the following locations:
  /home/special.polls.com/core/static
  /home/polls.com/core/static
  /some/other/path/static
```

### `runserver`

**django-admin runserver [addrport]**

如果 `staticfiles` 应用[已安装](../../settings/index.md#std-setting-INSTALLED_APPS)，则覆盖核心的 [`runserver`](../../django-admin/index.md#django-admin-runserver) 命令，并添加静态文件的自动提供。文件提供不经过 [`MIDDLEWARE`](../../settings/index.md#std-setting-MIDDLEWARE)。

该命令添加了这些选项：

**--nostatic**

使用 `--nostatic` 选项可完全禁用通过 staticfiles 应用提供静态文件。仅当 staticfiles 应用位于你项目的 [`INSTALLED_APPS`](../../settings/index.md#std-setting-INSTALLED_APPS) 配置中时，该选项才可用。

用法示例：

**Linux/macOS**

```console
$ django-admin runserver --nostatic
```

**Windows**

```text
...\> django-admin runserver --nostatic
```

**--insecure**

使用 `--insecure` 选项可强制通过 staticfiles 应用提供静态文件，即使 [`DEBUG`](../../settings/index.md#std-setting-DEBUG) 配置为 `False`。使用它即表示你承认这一事实：它**效率极低**且很可能**不安全**。它仅用于本地开发，**绝不应用于生产环境**，并且仅当 staticfiles 应用位于你项目的 [`INSTALLED_APPS`](../../settings/index.md#std-setting-INSTALLED_APPS) 配置中时才可用。

`--insecure` 与 [`ManifestStaticFilesStorage`](#django.contrib.staticfiles.storage.ManifestStaticFilesStorage) 不兼容。

用法示例：

**Linux/macOS**

```console
$ django-admin runserver --insecure
```

**Windows**

```text
...\> django-admin runserver --insecure
```

## 存储

### `StaticFilesStorage`

**class storage.StaticFilesStorage**

[`FileSystemStorage`](../../files/storage/index.md#django.core.files.storage.FileSystemStorage) 存储后端的子类，分别使用 [`STATIC_ROOT`](../../settings/index.md#std-setting-STATIC_ROOT) 配置作为基础文件系统位置，使用 [`STATIC_URL`](../../settings/index.md#std-setting-STATIC_URL) 配置作为基础 URL。

**storage.StaticFilesStorage.post_process(*paths*, ***options*)**

如果存储上定义了这个方法，[`collectstatic`](#django-admin-collectstatic) 管理命令会在每次运行之后调用它，并以字典形式传入已找到文件的本地存储和路径，以及命令行选项。它生成三个值的元组：`original_path, processed_path, processed`。路径值是字符串，`processed` 是一个布尔值，表示该值是否被后处理过；如果后处理失败，则为异常。

[`ManifestStaticFilesStorage`](#django.contrib.staticfiles.storage.ManifestStaticFilesStorage) 在后台使用它把路径替换为带哈希的对应路径，并适当地更新缓存。

### `ManifestStaticFilesStorage`

**class storage.ManifestStaticFilesStorage**

[`StaticFilesStorage`](#django.contrib.staticfiles.storage.StaticFilesStorage) 存储后端的子类，它通过在文件名后附加文件内容的 MD5 哈希来存储所处理的文件名。例如，文件 `css/styles.css` 也会被保存为 `css/styles.55e7cbb9ba48.css`。

这个存储的目的是在某些页面仍然引用旧文件时继续提供这些旧文件，例如因为它们被你或第三方代理服务器缓存了。此外，如果你希望对部署的文件应用[远期 Expires 头部](https://developer.yahoo.com/performance/rules.html#expires)以加快后续页面访问的加载时间，这也非常有帮助。

该存储后端会自动把已保存文件中匹配其他已保存文件的路径替换为缓存副本的路径（使用 [`post_process()`](#django.contrib.staticfiles.storage.StaticFilesStorage.post_process) 方法）。用于查找这些路径的正则表达式（`django.contrib.staticfiles.storage.HashedFilesMixin.patterns`）覆盖：

- [层叠样式表](https://www.w3.org/Style/CSS/)的 [@import](https://www.w3.org/TR/CSS2/cascade.html#at-import) 规则和 [url()](https://www.w3.org/TR/CSS2/syndata.html#uri) 语句。
- CSS 和 JavaScript 文件中的[源映射](https://firefox-source-docs.mozilla.org/devtools-user/debugger/how_to/use_a_source_map/)注释。

如果你想使用实验性的正则表达式来覆盖以下内容，请继承 `ManifestStaticFilesStorage` 并把 `support_js_module_import_aggregation` 属性设为 `True`：

- JavaScript 中的[模块导入](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules#importing_features_into_your_script)。
- JavaScript 中的[模块聚合](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules#aggregating_modules)。

例如，内容如下的 `'css/styles.css'` 文件：

```css
@import url("../admin/css/base.css");
```

…在调用 `ManifestStaticFilesStorage` 存储后端的 [`url()`](../../files/storage/index.md#django.core.files.storage.Storage.url) 方法后会被替换，最终会保存一个内容如下的 `'css/styles.55e7cbb9ba48.css'` 文件：

```css
@import url("../admin/css/base.27e20196a850.css");
```

> **在本地文件上使用 `integrity` HTML 属性**
>
> 在 `<script>` 或 `<link>` 之类的标签内使用可选的 `integrity` 属性时，它的值应基于文件被提供时的样子计算，而不是文件系统中存储的样子。这一点尤其重要，因为取决于静态文件的收集方式，它们的校验和可能已经改变（例如使用 [`collectstatic`](#django-admin-collectstatic) 时）。目前还没有开箱即用的工具可以做到这一点。

你可以通过使用自定义的 `ManifestStaticFilesStorage` 子类并设置 `manifest_storage` 参数来改变清单文件的位置。例如：

```python
from django.conf import settings
from django.contrib.staticfiles.storage import (
    ManifestStaticFilesStorage,
    StaticFilesStorage,
)

class MyManifestStaticFilesStorage(ManifestStaticFilesStorage):
    def __init__(self, *args, **kwargs):
        manifest_storage = StaticFilesStorage(location=settings.BASE_DIR)
        super().__init__(*args, manifest_storage=manifest_storage, **kwargs)
```

**storage.ManifestStaticFilesStorage.manifest_hash**

这个属性提供一个单一哈希值，只要清单中的某个文件发生变化，它就会改变。这对于告知 SPA 服务器上的资源已发生变化（因为新的部署）可能很有用。

**storage.ManifestStaticFilesStorage.max_post_process_passes**

由于静态文件可能引用其他需要替换路径的静态文件，可能需要多轮路径替换，直到文件哈希收敛。为防止因哈希不收敛（例如 `'foo.css'` 引用 `'bar.css'`，而后者又引用 `'foo.css'`）导致无限循环，在放弃后处理之前有一个最大轮数。在引用数量很多的情况下，可能需要更多轮数。通过继承 `ManifestStaticFilesStorage` 并设置 `max_post_process_passes` 属性来增加最大轮数。它默认为 5。

要启用 `ManifestStaticFilesStorage`，你必须确保满足以下要求：

- [`STORAGES`](../../settings/index.md#std-setting-STORAGES) 配置中的 `staticfiles` 存储后端被设为 `'django.contrib.staticfiles.storage.ManifestStaticFilesStorage'`
- [`DEBUG`](../../settings/index.md#std-setting-DEBUG) 配置被设为 `False`
- 你已使用 [`collectstatic`](#django-admin-collectstatic) 管理命令收集了所有静态文件

由于在运行时创建 MD5 哈希可能给网站带来性能负担，`staticfiles` 会自动把所有已处理文件的带哈希名称映射存储在一个名为 `staticfiles.json` 的文件中。这在你运行 [`collectstatic`](#django-admin-collectstatic) 管理命令时发生一次。

**storage.ManifestStaticFilesStorage.manifest_strict**

如果运行时在 `staticfiles.json` 清单中找不到某个文件，会抛出 `ValueError`。可以通过继承 `ManifestStaticFilesStorage` 并把 `manifest_strict` 属性设为 `False` 来禁用这种行为——不存在的路径将保持原样。

由于需要运行 [`collectstatic`](#django-admin-collectstatic)，而这个存储通常不应在运行测试时使用，因为 `collectstatic` 不作为常规测试设置的一部分运行。在测试期间，请确保 [`STORAGES`](../../settings/index.md#std-setting-STORAGES) 配置中的 `staticfiles` 存储后端被设为其他值，例如 `'django.contrib.staticfiles.storage.StaticFilesStorage'`（默认值）。

**storage.ManifestStaticFilesStorage.file_hash(*name*, *content=None*)**

创建文件带哈希名称时使用的方法。需要为给定的文件名和内容返回一个哈希值。默认情况下，它如前述根据内容的各个块计算 MD5 哈希。欢迎覆盖此方法以使用你自己的哈希算法。

### `ManifestFilesMixin`

**class storage.ManifestFilesMixin**

把这个 mixin 与自定义存储一起使用，以像 [`ManifestStaticFilesStorage`](#django.contrib.staticfiles.storage.ManifestStaticFilesStorage) 那样把文件内容的 MD5 哈希附加到文件名后。

## 查找器模块

`staticfiles` 查找器有一个 `searched_locations` 属性，它是一个由查找器搜索过的目录路径组成的列表。用法示例：

```python
from django.contrib.staticfiles import finders

result = finders.find("css/base.css")
searched_locations = finders.searched_locations
```

## 其他辅助工具

在 [`staticfiles`](#module-django.contrib.staticfiles) 应用之外，还有几个用于处理静态文件的辅助工具：

- [`django.template.context_processors.static()`](../../templates/api/index.md#django.template.context_processors.static) 上下文处理器，它会把 [`STATIC_URL`](../../settings/index.md#std-setting-STATIC_URL) 添加到用 [`RequestContext`](../../templates/api/index.md#django.template.RequestContext) 上下文渲染的每个模板上下文中。
- 内置模板标签 [`static`](../../templates/builtins/index.md#std-templatetag-static)，它接受一个路径，并把它与静态前缀 [`STATIC_URL`](../../settings/index.md#std-setting-STATIC_URL) 做 urljoin。如果安装了 `django.contrib.staticfiles`，该标签会改用 [`STORAGES`](../../settings/index.md#std-setting-STORAGES) 中 `staticfiles` 存储后端的 `url()` 方法。
- 内置模板标签 [`get_static_prefix`](../../templates/builtins/index.md#std-templatetag-get_static_prefix)，它把静态前缀 [`STATIC_URL`](../../settings/index.md#std-setting-STATIC_URL) 填入一个模板变量，可作为变量使用或直接使用。
- 类似的模板标签 [`get_media_prefix`](../../templates/builtins/index.md#std-templatetag-get_media_prefix)，它的工作方式与 [`get_static_prefix`](../../templates/builtins/index.md#std-templatetag-get_static_prefix) 相同，但使用 [`MEDIA_URL`](../../settings/index.md#std-setting-MEDIA_URL)。
- [`django.core.files.storage.storages`](../../files/storage/index.md#django.core.files.storage.storages) 中的 `staticfiles` 键包含一个可直接使用的 staticfiles 存储后端实例。

### 静态文件开发视图

静态文件工具主要是为了帮助把静态文件成功部署到生产环境而设计的。这通常意味着要一个单独的、专用的静态文件服务器，而在本地开发时折腾这些开销很大。因此，`staticfiles` 应用附带了一个**快速而粗糙的辅助视图**，你可以用它来在开发环境本地提供文件。

**views.serve(*request*, *path*)**

这个视图函数在开发环境中提供静态文件。

> **警告**
>
> 这个视图只有在 [`DEBUG`](../../settings/index.md#std-setting-DEBUG) 为 `True` 时才能工作。
>
> 因为这个视图**效率极低**且很可能**不安全**。它仅用于本地开发，**绝不应用于生产环境**。

> **注意**
>
> 为了推断所提供文件的内容类型，这个视图依赖 Python 标准库的 [`mimetypes`](https://docs.python.org/3/library/mimetypes.html#module-mimetypes) 模块，而该模块自身又依赖底层平台的映射文件。如果你发现这个视图对某些文件没有返回正确的内容类型，最可能的原因是平台的映射文件不正确或需要更新。这可以通过例如在 Red Hat 发行版上安装或更新 `mailcap` 包、在 Debian 发行版上安装 `mime-support`，或编辑 Windows 注册表中 `HKEY_CLASSES_ROOT` 下的键来实现。

这个视图由 [`runserver`](../../django-admin/index.md#django-admin-runserver) 自动启用（当 [`DEBUG`](../../settings/index.md#std-setting-DEBUG) 配置为 `True` 时）。要在其他本地开发服务器中使用这个视图，请把下面的代码片段添加到主 URL 配置末尾：

```python
from django.conf import settings
from django.contrib.staticfiles import views
from django.urls import re_path

if settings.DEBUG:
    urlpatterns += [
        re_path(r"^static/(?P<path>.*)$", views.serve),
    ]
```

注意，模式的起始部分（`r'^static/'`）应当是你的 [`STATIC_URL`](../../settings/index.md#std-setting-STATIC_URL) 配置。

由于这有点繁琐，还有一个辅助函数可以为你完成这件事：

**urls.staticfiles_urlpatterns()**

这会为服务静态文件返回正确的 URL 模式，并添加到你已经定义好的模式列表中。像这样使用它：

```python
from django.contrib.staticfiles.urls import staticfiles_urlpatterns

# ... the rest of your URLconf here ...

urlpatterns += staticfiles_urlpatterns()
```

这会检查你的 [`STATIC_URL`](../../settings/index.md#std-setting-STATIC_URL) 配置，并相应地接好提供静态文件的视图。不要忘了适当地设置 [`STATICFILES_DIRS`](../../settings/index.md#std-setting-STATICFILES_DIRS) 配置，让 `django.contrib.staticfiles` 知道除了应用目录中的文件之外还要到哪里查找文件。

> **警告**
>
> 这个辅助函数只有在 [`DEBUG`](../../settings/index.md#std-setting-DEBUG) 为 `True`，且你的 [`STATIC_URL`](../../settings/index.md#std-setting-STATIC_URL) 配置既不为空也不是像 `http://static.example.com/` 这样的完整 URL 时才能工作。
>
> 因为这个视图**效率极低**且很可能**不安全**。它仅用于本地开发，**绝不应用于生产环境**。

### 支持“实时测试”的专用测试用例

**class testing.StaticLiveServerTestCase**

这个 unittest TestCase 子类扩展了 [`django.test.LiveServerTestCase`](../../../topics/testing/tools/index.md#django.test.LiveServerTestCase)。

与它的父类一样，你可以用它编写测试：运行被测代码，并通过 HTTP 用测试工具（例如 Selenium、PhantomJS 等）消费它。因此也需要把静态资源一并发布出来。

但鉴于它使用了上文描述的 [`django.contrib.staticfiles.views.serve()`](#django.contrib.staticfiles.views.serve) 视图，它可以在测试执行时透明地叠加由 `staticfiles` 查找器提供的资源。这意味着你无需在测试设置之前或作为其一部分运行 [`collectstatic`](#django-admin-collectstatic)。
