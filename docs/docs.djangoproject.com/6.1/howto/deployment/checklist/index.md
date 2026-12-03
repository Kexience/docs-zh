---
source_url: https://docs.djangoproject.com/en/6.1/howto/deployment/checklist/
source_hash: sha256:16ffcae12ba3f119e2075742ef7d09262bc41f97ff823416db89a2bde2150db3
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 部署检查清单

互联网是一个充满敌意的环境。在部署 Django 项目之前，你应当花些时间，从安全性、性能和运维的角度审视你的配置。

Django 包含许多[安全特性](../../../topics/security/index.md)。有些是内置的且始终启用。其它一些是可选的，因为它们并不总是合适，或者因为它们对开发来说不方便。例如，强制使用 HTTPS 可能不适用于所有网站，而对本地开发来说也不切实际。

性能优化是另一类需要与便利性权衡的东西。例如，缓存在生产环境中有用，在本地开发中则不那么有用。错误报告的需求也千差万别。

下面的检查清单包含这样一些配置：

- 必须正确设置，Django 才能提供预期的安全级别；
- 预期在每个环境中都不同；
- 启用可选的安全特性；
- 启用性能优化；
- 提供错误报告。

这些配置中有许多是敏感的，应被视为机密。如果你要发布项目的源代码，一种常见做法是发布适合开发的配置，而在生产环境中使用一个私有的 settings 模块。

## 运行 `manage.py check --deploy`

下面描述的部分检查可以用 [`check --deploy`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#cmdoption-check-deploy) 选项自动化。请务必按该选项文档所述，针对生产环境的 settings 文件运行它。

## 不再使用 `manage.py runserver`

[`runserver`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-runserver) 命令不是为生产环境设计的。请务必切换到可用于生产的 WSGI 或 ASGI 服务器。关于几个常见选项，参见 [WSGI 服务器](../wsgi/index.md)或 [ASGI 服务器](../asgi/index.md)。

## 关键配置

### [`SECRET_KEY`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECRET_KEY)

**密钥必须是一个大的随机值，并且必须保密。**

确保生产环境中使用的密钥没有在其它任何地方使用，并避免把它提交到源码控制中。这减少了攻击者获取该密钥的途径数量。

与其在 settings 模块中硬编码密钥，不如考虑从环境变量加载它：

```python
import os

SECRET_KEY = os.environ["SECRET_KEY"]
```

或者从文件加载：

```python
with open("/etc/secret_key.txt") as f:
    SECRET_KEY = f.read().strip()
```

如果要轮换密钥，可以使用 [`SECRET_KEY_FALLBACKS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECRET_KEY_FALLBACKS)：

```python
import os

SECRET_KEY = os.environ["CURRENT_SECRET_KEY"]
SECRET_KEY_FALLBACKS = [
    os.environ["OLD_SECRET_KEY"],
]
```

请确保及时从 `SECRET_KEY_FALLBACKS` 中移除旧的密钥。

### [`DEBUG`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEBUG)

**绝不能在 production 中启用调试。**

你在开发项目时肯定是用 [`DEBUG = True`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEBUG)，因为这会启用诸如在浏览器中显示完整回溯信息之类的便利特性。

然而对生产环境来说，这真是个糟糕的主意，因为它会泄漏大量关于你项目的信息：源代码片段、局部变量、配置、使用的库等等。

## 环境相关的配置

### [`ALLOWED_HOSTS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-ALLOWED_HOSTS)

当 [`DEBUG = False`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEBUG) 时，如果没有为 [`ALLOWED_HOSTS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-ALLOWED_HOSTS) 设置合适的值，Django 根本无法工作。

这个配置是保护站点免受某些 CSRF 攻击所必需的。如果你使用通配符，你必须自己对 `Host` HTTP 头进行校验，或者以其它方式确保你不会受到这类攻击的影响。

你还应配置位于 Django 前面的 Web 服务器来校验主机名。它应当对不正确的主机返回静态错误页，或者忽略这些请求而不是把请求转发给 Django。这样你就能避免 Django 日志中出现虚假错误（如果你的错误报告那样配置的话，也会避免收到虚假邮件）。例如，在 nginx 上，你可以设置一个默认服务器，对无法识别的主机返回 “444 No Response”：

```nginx
server {
    listen 80 default_server;
    return 444;
}
```

### [`CACHES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES)

如果你使用缓存，连接参数在开发和生产环境中可能不同。Django 默认使用按进程的[本地内存缓存](../../../topics/cache/index.md#local-memory-caching)，这可能并不理想。

缓存服务器的认证往往很弱。确保它们只接受来自应用服务器的连接。

### [`DATABASES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATABASES)

数据库连接参数在开发和生产环境中多半不同。

数据库密码非常敏感。你应当完全像保护 [`SECRET_KEY`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECRET_KEY) 那样保护它们。

为了最大程度的安全，请确保数据库服务器只接受来自应用服务器的连接。

如果你还没有为数据库设置备份，现在就去做！

### [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 及相关配置

如果你的站点发送电子邮件，这些值需要正确设置。

在开发环境中，电子邮件通常被配置为打印到控制台或存储在本地文件中。对生产环境而言，你大概想发送真实的邮件。[配置电子邮件](../../../topics/email/index.md#topic-email-configuration)中有关于设置 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 以使用生产邮件服务器的更多信息。

默认情况下，Django 从 `webmaster@localhost` 和 `root@localhost` 发送电子邮件。然而，许多邮件提供商拒绝来自这些地址的邮件。要使用不同的发件人地址，请修改 [`DEFAULT_FROM_EMAIL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEFAULT_FROM_EMAIL) 和 [`SERVER_EMAIL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SERVER_EMAIL) 配置。

### [`STATIC_ROOT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STATIC_ROOT) 和 [`STATIC_URL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STATIC_URL)

静态文件由开发服务器自动提供。在生产环境中，你必须定义一个 [`STATIC_ROOT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STATIC_ROOT) 目录，[`collectstatic`](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/#django-admin-collectstatic) 会把它们复制到那里。

参见[如何管理静态文件（例如图片、JavaScript、CSS）](../../static-files/index.md)了解更多信息。

### [`MEDIA_ROOT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MEDIA_ROOT) 和 [`MEDIA_URL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MEDIA_URL)

媒体文件由你的用户上传。它们是不可信的！确保你的 Web 服务器绝不尝试解释它们。例如，如果用户上传了一个 `.php` 文件，Web 服务器不应执行它。

现在是检查这些文件备份策略的好时机。

## HTTPS

任何允许用户登录的网站都应强制全站 HTTPS，以免以明文传输访问令牌。在 Django 中，访问令牌包括登录/password、会话 cookie 以及 password 重置令牌。（如果重置令牌是通过电子邮件发送的，你几乎无法为它们提供保护。）

只保护用户账户或 admin 等敏感区域是不够的，因为同一个会话 cookie 同时用于 HTTP 和 HTTPS。你的 Web 服务器必须把所有 HTTP 流量重定向到 HTTPS，并且只把 HTTPS 请求传输给 Django。

设置好 HTTPS 之后，请启用以下配置。

### [`CSRF_COOKIE_SECURE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CSRF_COOKIE_SECURE)

把它设为 `True`，以免意外地通过 HTTP 传输 CSRF cookie。

### [`SESSION_COOKIE_SECURE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_COOKIE_SECURE)

把它设为 `True`，以免意外地通过 HTTP 传输会话 cookie。

## 性能优化

设置 [`DEBUG = False`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEBUG) 会禁用若干只在开发中有用的特性。此外，你还可以调优以下配置。

### 会话

考虑使用[缓存会话](../../../topics/http/sessions/index.md#cached-sessions-backend)来提升性能。

如果使用数据库支持的会话，请定期[清理旧会话](../../../topics/http/sessions/index.md#clearing-the-session-store)，避免存储不必要的数据。

### [`CONN_MAX_AGE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CONN_MAX_AGE)

启用[持久数据库连接](https://docs.djangoproject.com/en/6.1/ref/databases/#persistent-database-connections)可以带来不错的速度提升，尤其是在连接数据库占了请求处理时间的相当大一部分时。

这在网络性能有限的虚拟化主机上帮助很大。

### [`TEMPLATES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES)

启用缓存模板加载器通常能大幅提升性能，因为它避免了每次需要渲染时都编译每个模板。当 [`DEBUG = False`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEBUG) 时，缓存模板加载器会自动启用。更多信息参见 [`django.template.loaders.cached.Loader`](https://docs.djangoproject.com/en/6.1/ref/templates/api/#django.template.loaders.cached.Loader)。

## 错误报告

当你的代码上线到生产环境时，但愿它是健壮的，但你无法排除意外错误。幸运的是，Django 可以捕获错误并相应地通知你。

### [`LOGGING`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LOGGING)

在把网站投入生产之前，检查你的日志配置，并在收到一些流量后立即确认它按预期工作。

关于日志的细节，参见[日志](../../../topics/logging/index.md)。

### [`ADMINS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-ADMINS) 和 [`MANAGERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MANAGERS)

[`ADMINS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-ADMINS) 将通过电子邮件收到 500 错误通知。

[`MANAGERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MANAGERS) 将收到 404 错误通知。[`IGNORABLE_404_URLS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-IGNORABLE_404_URLS) 可以帮助过滤掉虚假报告。

关于通过电子邮件进行错误报告的细节，参见[如何管理错误报告](../../error-reporting/index.md)。

> **通过电子邮件进行错误报告的扩展性很差**
>
> 考虑在你的收件箱被报告淹没之前使用一个错误监控系统，例如 [Sentry](https://docs.sentry.io/)。Sentry 还可以聚合日志。

### 自定义默认错误视图

Django 为若干 HTTP 错误码包含默认的视图和模板。你可能想通过在根模板目录中创建以下模板来覆盖默认模板：`404.html`、`500.html`、`403.html` 和 `400.html`。使用这些模板的[默认错误视图](https://docs.djangoproject.com/en/6.1/ref/views/#error-views)对 99% 的 Web 应用来说应当够用，但你也可以[自定义它们](../../../topics/http/views/index.md#customizing-error-views)。
