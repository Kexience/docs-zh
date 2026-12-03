---
source_url: https://docs.djangoproject.com/en/6.1/howto/auth-remote-user/
source_hash: sha256:b554036dd7b5b13bd9ed32da03b10019dc2a675eba1a21d23a208cb81482b1fd
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 如何使用 `REMOTE_USER` 进行认证

本文档介绍如何在 Django 应用中使用外部认证来源。这类认证解决方案通常见于内网站点，配合单点登录方案，例如 IIS 与集成 Windows 身份验证，或 Apache 与 [mod_authnz_ldap](https://httpd.apache.org/docs/current/mod/mod_authnz_ldap.html)、[CAS](https://www.apereo.org/projects/cas)、[WebAuth](https://uit.stanford.edu/service/authentication)、[mod_auth_sspi](https://sourceforge.net/projects/mod-auth-sspi) 等。

当 Web 服务器负责认证时，它通常把已认证的用户作为 `REMOTE_USER` 提供出来。在 Django 中，这个值可通过 [`request.META`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest.META) 获取（在 WSGI 下作为环境变量提供时为 `REMOTE_USER`，在 ASGI 下通过 HTTP 头部提供时为 `HTTP_REMOTE_USER`）。可以把 Django 配置为使用 `REMOTE_USER` 值，方法是使用 [`django.contrib.auth`](../../topics/auth/index.md#module-django.contrib.auth) 中的 `RemoteUserMiddleware` 或 `PersistentRemoteUserMiddleware`，以及 [`RemoteUserBackend`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.backends.RemoteUserBackend) 类。

## 配置

首先，必须把 [`django.contrib.auth.middleware.RemoteUserMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.contrib.auth.middleware.RemoteUserMiddleware) 添加到 [`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE) 配置中，位置在 [`django.contrib.auth.middleware.AuthenticationMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.contrib.auth.middleware.AuthenticationMiddleware) **之后**：

```python
MIDDLEWARE = [
    "...",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.auth.middleware.RemoteUserMiddleware",
    "...",
]
```

接下来，必须把 [`AUTHENTICATION_BACKENDS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-AUTHENTICATION_BACKENDS) 配置中的 [`ModelBackend`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.backends.ModelBackend) 替换为 [`RemoteUserBackend`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.backends.RemoteUserBackend)：

```python
AUTHENTICATION_BACKENDS = [
    "django.contrib.auth.backends.RemoteUserBackend",
]
```

通过这一设置，`RemoteUserMiddleware` 会在 `request.META['REMOTE_USER']`（或 ASGI 下的 `request.META['HTTP_REMOTE_USER']`）中检测用户名，并使用 [`RemoteUserBackend`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.backends.RemoteUserBackend) 对该用户进行认证并自动登录。

请注意，这一特定设置会禁用默认 `ModelBackend` 的认证。这意味着如果未设置 `REMOTE_USER` 值，用户就无法登录，即使使用 Django 的管理界面也不行。把 `'django.contrib.auth.backends.ModelBackend'` 添加到 `AUTHENTICATION_BACKENDS` 列表中，会在 `REMOTE_USER` 缺失时使用 `ModelBackend` 作为后备，从而解决这些问题。

Django 的用户管理，例如 `contrib.admin` 中的视图和 [`createsuperuser`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-createsuperuser) 管理命令，并不与远程用户集成。这些界面操作的是存储在数据库中的用户，与 `AUTHENTICATION_BACKENDS` 无关。

> **备注**
>
> 由于 `RemoteUserBackend` 继承自 `ModelBackend`，你仍然拥有在 `ModelBackend` 中实现的全部相同权限检查。
>
> 具有 [`is_active=False`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.is_active) 的用户不允许通过认证。如果希望允许他们通过认证，请使用 [`AllowAllUsersRemoteUserBackend`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.backends.AllowAllUsersRemoteUserBackend)。

如果你的认证机制使用自定义 HTTP 头部而不是 `REMOTE_USER`，可以子类化 `RemoteUserMiddleware`，并把 `header` 属性设置为所需的 `request.META` 键。例如：

**mysite/middleware.py**

```python
 from django.contrib.auth.middleware import RemoteUserMiddleware

 class CustomHeaderRemoteUserMiddleware(RemoteUserMiddleware):
     header = "HTTP_AUTHUSER"
```

然后可以在 [`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE) 配置中使用这个自定义中间件，替换 [`django.contrib.auth.middleware.RemoteUserMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.contrib.auth.middleware.RemoteUserMiddleware)：

```python
MIDDLEWARE = [
    "...",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "mysite.middleware.CustomHeaderRemoteUserMiddleware",
    "...",
]
```

> **警告**
>
> 不得在客户端能够提供该头部的配置中部署 `RemoteUserMiddleware`。必须确保你的 Web 服务器或反向代理始终根据恰当的认证检查设置或剥离该头部，绝不能允许最终用户提交伪造的（或“假冒的”）头部值。
>
> 由于 HTTP 头部 `X-Auth-User` 和 `X-Auth_User`（举例而言）在 `request.META` 中都会规范化为 `HTTP_X_AUTH_USER` 键，你还必须检查你的 Web 服务器不允许使用下划线代替连字符的伪造头部。
>
> 在 WSGI 下，本警告不适用于以 `header = "REMOTE_USER"` 为默认配置的 `RemoteUserMiddleware`，因为 `request.META` 中不以 `HTTP_` 开头的键只能由你的 WSGI 服务器设置，无法直接来自 HTTP 请求头部。
>
> 在 ASGI 下，本警告适用于所有配置，因为不存在与 WSGI 服务器在 environ 中放置可信值的能力等价的做法。使用该中间件时，ASGI 部署*必须*使用上述反向代理。

如果需要更多控制，你可以创建自己的认证后端，继承 [`RemoteUserBackend`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.backends.RemoteUserBackend) 并覆盖它的一个或多个属性和方法。

## 仅在登录页面使用 `REMOTE_USER`

`RemoteUserMiddleware` 认证中间件假定所有已认证请求都带有 HTTP 请求头部 `REMOTE_USER`。在使用 `htpasswd` 或类似机制的 Basic HTTP Auth 时，这可能是符合预期且实用的做法，但对于 Negotiate（GSSAPI/Kerberos）或其他资源密集型认证方法，前端 HTTP 服务器中的认证通常只为一个或少数几个登录 URL 设置，认证成功之后，应用应当自行维护已认证的会话。

[`PersistentRemoteUserMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.contrib.auth.middleware.PersistentRemoteUserMiddleware) 为这种用例提供支持。它会维持已认证的会话，直到用户显式注销。该类可以作为上述文档中 [`RemoteUserMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.contrib.auth.middleware.RemoteUserMiddleware) 的直接替代品使用。
