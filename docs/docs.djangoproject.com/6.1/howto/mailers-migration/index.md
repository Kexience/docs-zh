---
source_url: https://docs.djangoproject.com/en/6.1/howto/mailers-migration/
source_hash: sha256:ead146dbb349b8eab7b1a36fc7a673329da7d363e0e6f95403906afd61fe679d
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 将电子邮件迁移到 mailers

Django 6.1 引入了 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 配置项，用它取代 [`EMAIL_BACKEND`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_BACKEND) 以及若干其他 `EMAIL_*` 配置项。它还引入了 [`mail.mailers`](../../topics/email/index.md#django.core.mail.mailers)，用于获取已配置的电子邮件后端实例，取代 [`mail.get_connection()`](../../topics/email/index.md#django.core.mail.get_connection)。在 Django 中发送电子邮件的各个函数里，新的 `using` 参数取代了先前的 `connection` 参数。

本指南详细介绍了如何把现有项目迁移到新的 mailers 功能。

所有会发送电子邮件的 Django 项目都应当：

- 如果使用了任何会发送电子邮件的第三方包，请先[验证它们的兼容性](#migrating-to-mailers-third-party)，确认它们能与 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 配合工作，然后再做其他改动。
- [更新与电子邮件相关的配置](#migrating-to-mailers-settings)。
- 在启用弃用警告的情况下运行（参见[处理弃用警告](../upgrade-version/index.md#resolving-deprecation-warnings)），以找出其他需要更新的代码。

  > **注意**
  >
  > 运行测试可能无法发现所有相关的弃用。测试套件常常使用不真正发信的电子邮件后端（例如 Django [在测试期间替换](../../topics/testing/tools/index.md#topics-testing-email) 的内存后端），因此可能漏掉只由生产环境电子邮件配置触发的弃用警告。
  >
  > 可以考虑在生产环境中启用弃用警告来运行，以捕获这些弃用。或者仔细检查你的代码（包括第三方包），看是否用到了任何已弃用的电子邮件功能。

其他更新只对使用以下特定功能的项目或可复用的 Django 库才是必需的：

- [替代 get_connection() 和 connection 参数](#migrating-to-mailers-get-connection)
- [替代 fail_silently](#migrating-to-mailers-fail-silently)
- [迁移自定义电子邮件后端](#migrating-to-mailers-email-backends)
- [替代 auth_user 和 auth_password](#migrating-to-mailers-auth)
- [更新 AdminEmailHandler 的 email_backend](#migrating-to-mailers-adminemailhandler)
- [在错误报告中忽略暂时性故障](#migrating-to-mailers-error-reporting)

自 6.1 版起弃用：以下配置和函数将在 Django 2028 中移除：

- [`EMAIL_BACKEND`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_BACKEND)、[`EMAIL_FILE_PATH`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_FILE_PATH)、[`EMAIL_HOST`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_HOST)、[`EMAIL_HOST_PASSWORD`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_HOST_PASSWORD)、[`EMAIL_HOST_USER`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_HOST_USER)、[`EMAIL_PORT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_PORT)、[`EMAIL_SSL_CERTFILE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_SSL_CERTFILE)、[`EMAIL_SSL_KEYFILE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_SSL_KEYFILE)、[`EMAIL_TIMEOUT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_TIMEOUT)、[`EMAIL_USE_SSL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_USE_SSL)、[`EMAIL_USE_TLS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_USE_TLS)
- [`mail.get_connection()`](../../topics/email/index.md#django.core.mail.get_connection) 以及各邮件函数的 `connection` 参数
- [`send_mail()`](../../topics/email/index.md#django.core.mail.send_mail)、[`send_mass_mail()`](../../topics/email/index.md#django.core.mail.send_mass_mail)、[`mail_admins()`](../../topics/email/index.md#django.core.mail.mail_admins)、[`mail_managers()`](../../topics/email/index.md#django.core.mail.mail_managers) 和 [`EmailMessage.send()`](../../topics/email/index.md#django.core.mail.EmailMessage.send) 的 `fail_silently` 参数
- [`send_mail()`](../../topics/email/index.md#django.core.mail.send_mail) 和 [`send_mass_mail()`](../../topics/email/index.md#django.core.mail.send_mass_mail) 的 `auth_user` 和 `auth_password` 参数
- [`AdminEmailHandler`](https://docs.djangoproject.com/en/6.1/ref/logging/#django.utils.log.AdminEmailHandler) 的 `email_backend` 参数

## 迁移配置

通常，迁移到 mailers 唯一需要做的改动就是更新与电子邮件相关的配置。在项目的配置中定义一个 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 字典，其中有一个 `"default"` 条目，与早先的 `EMAIL_*` 配置相对应：

```python
MAILERS = {
    "default": {
        "BACKEND": ...,  # value of EMAIL_BACKEND setting
        "OPTIONS": {
            # values from other deprecated EMAIL_* settings
            ...,
        },
    },
}
```

例如，要更新这些配置：

```python
EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"
EMAIL_HOST = "mail.example.net"
EMAIL_USE_TLS = True
EMAIL_PORT = 587
EMAIL_HOST_USER = "user@example.net"
EMAIL_HOST_PASSWORD = "password"
```

改用：

```python
MAILERS = {
    "default": {
        "BACKEND": "django.core.mail.backends.smtp.EmailBackend",
        "OPTIONS": {
            "host": "mail.example.net",
            "use_tls": True,
            # port is not needed: it defaults to 587 with use_tls True.
            "username": "user@example.net",
            "password": "password",
        },
    },
}
```

已弃用的 `EMAIL_*` 配置的完整列表，以及它们在 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 配置中应当移动到的位置，如下：

- [`EMAIL_BACKEND`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_BACKEND) 变为 `"BACKEND"`。如果你的配置没有定义 `EMAIL_BACKEND`，其默认值是 `"django.core.mail.backends.smtp.EmailBackend"`（这同样是 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 配置未指定 `"BACKEND"` 时的默认值）。
- [`EMAIL_FILE_PATH`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_FILE_PATH) 变为 `"OPTIONS"` 中的 `"file_path"`（同时 `"BACKEND"` 要设为 `"django.core.mail.backends.filebased.EmailBackend"`）。
- [`EMAIL_HOST`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_HOST) 变为 `"OPTIONS"` 中的 `"host"`。SMTP 电子邮件后端要求提供 `"host"`。如果你的配置没有定义 `EMAIL_HOST`，请把 `"host"` 设为 `"localhost"`（即已弃用配置的默认值）。
- [`EMAIL_HOST_PASSWORD`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_HOST_PASSWORD) 变为 `"OPTIONS"` 中的 `"password"`。
- [`EMAIL_HOST_USER`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_HOST_USER) 变为 `"OPTIONS"` 中的 `"username"`。（注意 `"username"` 并不完全遵循其他已弃用配置的命名规律。）
- [`EMAIL_PORT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_PORT) 变为 `"OPTIONS"` 中的 `"port"`。如果连接使用其安全方式对应的默认端口（SSL 为 465，TLS 为 587，不加密的 SMTP 连接为 25），则可以省略。
- [`EMAIL_SSL_CERTFILE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_SSL_CERTFILE) 变为 `"OPTIONS"` 中的 `"ssl_certfile"`。
- [`EMAIL_SSL_KEYFILE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_SSL_KEYFILE) 变为 `"OPTIONS"` 中的 `"ssl_keyfile"`。
- [`EMAIL_TIMEOUT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_TIMEOUT) 变为 `"OPTIONS"` 中的 `"timeout"`。
- [`EMAIL_USE_SSL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_USE_SSL) 变为 `"OPTIONS"` 中的 `"use_ssl"`。
- [`EMAIL_USE_TLS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_USE_TLS) 变为 `"OPTIONS"` 中的 `"use_tls"`。

对于第三方或自定义的电子邮件后端，可用的 `"OPTIONS"` 取决于该后端。请参阅对应的第三方文档；如果是自定义后端，参见下文[迁移自定义电子邮件后端](#migrating-to-mailers-email-backends)。

[配置电子邮件](../../topics/email/index.md#topic-email-configuration) 主题文档中关于 `MAILERS` 配置有更多信息，还提供了其他配置示例。

## 可复用库的就绪情况

多数情况下，通过 Django 发送电子邮件的第三方包，在配置已升级为使用 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 的项目中仍会继续工作。（当然，如果它们使用了任何已弃用的邮件功能，就会产生弃用警告。）

在项目配置中定义了 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 时，有两种已弃用的功能*不*受支持：

- 尝试在 `django.conf.settings` 上访问任何已弃用的 `EMAIL_*` 配置（例如检查 `settings.EMAIL_BACKEND`，或使用 `settings.EMAIL_HOST_USER`）。
- 带具体后端路径调用 [`mail.get_connection("path.to.EmailBackend")`](../../topics/email/index.md#django.core.mail.get_connection)。（`get_connection()` 的其他参数仍受支持，只是在定义了 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 时会发出弃用警告。）

如果某个第三方包做了上述任一行为，那么使用该包的项目在该包更新之前，都无法改用 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 配置。

### 解决“定义 MAILERS 时不可用”的错误

如果这些错误之一是在某个第三方包内抛出的，就说明该包与 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 配置不兼容：

- `AttributeError: "The name setting is not available when MAILERS is
  defined"`，其中 *name* 是 [`EMAIL_BACKEND`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_BACKEND)、[`EMAIL_HOST`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_HOST) 或其他某个已弃用的配置项。
- `RuntimeError: get_connection(backend, ...) is not supported with MAILERS.`

如果你看到这些错误，请检查该依赖是否有更新的版本可用。如果没有（而且该包也没有替代品），你就需要从配置中移除 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS)，改用与之等效的[已弃用的电子邮件配置](#deprecated-email-settings)，直到该包完成更新。

如果这些错误来自你自己的代码，请参阅本迁移指南的其他小节以获取推荐的更新方式。

## 替代 `get_connection()` 和 `connection` 参数

对已弃用的 [`mail.get_connection()`](../../topics/email/index.md#django.core.mail.get_connection) 函数以及其他邮件函数的 `connection` 参数的替代方式，取决于这些连接是如何、以及为何被创建的：

- `get_connection()` 不带参数调用

  改用 [`mailers.default`](../../topics/email/index.md#django.core.mail.mailers.default)。例如，把这段代码：

  ```python
  connection = mail.get_connection()
  connection.send_messages([email1, email2])
  ```

  改为：

  ```python
  connection = mail.mailers.default
  connection.send_messages([email1, email2])
  ```

  注意，`mailers.default` *就是* Django 各邮件发送函数的默认值。像下面这样的代码：

  ```python
  mail.send_mail(..., connection=mail.get_connection())
  ```

  可以改成：

  ```python
  mail.send_mail(...)  # No connection arg needed.
  ```
- `get_connection(fail_silently=True)`

  参见[替代 fail_silently](#migrating-to-mailers-fail-silently)。
- `get_connection(...)` 带其他参数调用

  定义一个自定义的 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 配置，指定所需的后端和选项。然后在发送邮件时通过 `using` 参数引用它，或者用该配置名从 [`mail.mailers`](../../topics/email/index.md#django.core.mail.mailers) 获取一个电子邮件后端实例。

  例如，要升级这段代码：

  ```python
  connection = mail.get_connection(
      "path.to.custom.EmailBackend", option1=True, option2="value"
  )
  mail.send_mail(..., connection=connection)
  connection.send_messages([email1, email2])
  ```

  在配置中定义一个自定义的 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 配置：

  ```python
  MAILERS = {
      "default": {...},
      "custom": {
          "BACKEND": "path.to.custom.EmailBackend",
          "OPTIONS": {
              "option1": True,
              "option2": "value",
          },
      },
  }
  ```

  然后这样使用：

  ```python
  mail.send_mail(..., using="custom")
  mail.mailers["custom"].send_messages([email1, email2])
  ```

## 替代 `fail_silently`

[`send_mail()`](../../topics/email/index.md#django.core.mail.send_mail)、[`send_mass_mail()`](../../topics/email/index.md#django.core.mail.send_mass_mail)、[`mail_admins()`](../../topics/email/index.md#django.core.mail.mail_admins)、[`mail_managers()`](../../topics/email/index.md#django.core.mail.mail_managers) 和 [`EmailMessage.send()`](../../topics/email/index.md#django.core.mail.EmailMessage.send) 上已弃用的 `fail_silently` 参数可以用多种方式替代。现有的用法似乎对这一行为有若干不同的预期，其中许多与实际实现（以及取决于电子邮件后端的实现）并不相符。如果没有特定需要，考虑完全去掉 `fail_silently`。

带 `fail_silently=True` 的调用应当根据调用方的意图，改用以下选项之一：

- 如果希望在已配置电子邮件的情况下发送邮件，而在未配置时避免抛出错误（例如在可复用的库中），请把发送调用包在 `try:` / `except mail.MailerDoesNotExist: pass` 中。
- 如果要忽略*所有*异常（例如为了避免在发送邮件的错误处理器中发生连锁失败），请把发送调用包在 `try:` / `except
  Exception: pass` 中。
- 如果只忽略与 SMTP 相关的错误，请把发送调用包在 `try` / `except OSError: pass` 中。注意这会同时忽略暂时的网络故障*和* SMTP 配置问题（与现有 SMTP 电子邮件后端的 `fail_silently` 实现完全一样）。
- 如果要忽略最终用户在 `to` 地址中的拼写错误以及其他投递问题，请去掉 `fail_silently` 参数。收件人错误通常不会在发送时被发现，因此为此目的使用 `fail_silently` 毫无作用，反而可能掩盖配置错误之类的问题。

  （在*本地投递*配置中，SMTP 服务器可能会在发送时报出某些收件人错误。如果你使用 `fail_silently` 正是为了忽略这些错误，可以考虑改为拦截 [`SMTPRecipientsRefused`](https://docs.python.org/3/library/smtplib.html#smtplib.SMTPRecipientsRefused) 和/或带有特定 `smtp_code` 值的 [`SMTPResponseException`](https://docs.python.org/3/library/smtplib.html#smtplib.SMTPResponseException) 异常，作为更精确的过滤手段。）
- 如果要创建一个忽略某些依赖后端的错误、并把它复用于多次发送操作的电子邮件配置，请在 [`"OPTIONS"`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS-OPTIONS) 中创建一个带 `"fail_silently": True` 的自定义 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 配置，然后在发送调用中用 `using` 引用该配置。

带 `fail_silently=False` 的调用应当去掉 `fail_silently` 参数，因为那本来就是默认值。

如果你使用了 [`AdminEmailHandler`](https://docs.djangoproject.com/en/6.1/ref/logging/#django.utils.log.AdminEmailHandler) 或 [`BrokenLinkEmailsMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.middleware.common.BrokenLinkEmailsMiddleware) 并依赖它们以往静默失败的行为，参见[在错误报告中忽略暂时性故障](#migrating-to-mailers-error-reporting)。

## 迁移自定义电子邮件后端

自定义的 `EmailBackend` 实现可能需要更新，以兼容 mailers。

- 在后端的 `__init__()` 方法中，为所有可能来自 [`"OPTIONS"`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS-OPTIONS) 的配置选项接受显式的关键字参数。使用自定义配置项来配置的后端可以继续这样做（也可以不这样做，由它们自行选择），但关键字参数应当优先于配置项。
- 接受可变参数 `**kwargs` 并把它们传给父类的初始化。（其中会包含一个新的 `alias` 参数，必须传给父类。）确保后端自己使用的任何 `**kwargs` *不*被传给父类初始化，否则会因为未知的 OPTIONS 而产生 `InvalidMailer` 错误。
- 如果后端想要支持 `fail_silently`，现在必须自行处理它。并不要求支持 `fail_silently`，不提供该功能的后端应当去掉这个关键字参数。（不要向父类初始化传显式的 `fail_silently` 参数。）
- 不要接受可变的定位参数 `*args`，也不要把它传给父类初始化。

`BaseEmailBackend` 父类现在会初始化一个 `alias` 属性。这对错误消息很有用（例如 `raise InvalidMailer(f"Bad host
{host}", alias=self.alias)`），但不应当用它来直接访问 `settings.MAILERS`。某个 mailer 配置的所有 OPTIONS 都会以关键字参数的形式传给后端初始化。

对于希望兼容已弃用的邮件函数和配置、或希望支持较老 Django 版本的可复用库：

- 后端可以通过检查 `self.alias is None` 来判断自己是在没有 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 的情况下被初始化的。（Django 的内置后端就是据此决定是否应当使用已弃用的配置项。）支持较老 Django 版本的库需要使用 `getattr(self, "alias", None)`。
- 像 [`EMAIL_HOST`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_HOST) 这样借用 Django SMTP 电子邮件配置的后端，在使用了 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS)（`self.alias
  is not None`）时*不*得尝试访问这些配置，否则会触发“定义 MAILERS 时不可用”的 `AttributeError`。
- 支持多个 Django 版本的库可以用 `hasattr(django.core.mail, "mailers")` 或 `django.VERSION >= (6, 1)` 来判断是否支持 mailers。

## 替代 `auth_user` 和 `auth_password`

已弃用的 `auth_user` 和 `auth_password` 参数（用于 [`send_mail()`](../../topics/email/index.md#django.core.mail.send_mail) 和 [`send_mass_mail()`](../../topics/email/index.md#django.core.mail.send_mass_mail)）可以这样替代：定义一个自定义的 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 配置，在其中通过 [`"OPTIONS"`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS-OPTIONS) 设置 `"username"` 和 `"password"`，然后在发送邮件时用 `using` 参数引用该配置。

例如，要升级：

```python
mail.send_mail(..., auth_user="admin", auth_password="admin-password")
```

在配置中定义一个自定义的 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 配置：

```python
MAILERS = {
    # Existing default configuration.
    "default": {
        "OPTIONS": {
            "host": "smtp.example.com",
            "username": "default-user",
            "password": "default-password",
        },
    },
    # Duplicate the default configuration, changing the auth.
    "admin-config": {
        "OPTIONS": {
            "host": "smtp.example.com",
            "username": "admin",
            "password": "admin-password",
        },
    },
}
```

然后在发送时引用它：

```python
mail.send_mail(..., using="admin-config")
```

## 更新 AdminEmailHandler 的 `email_backend`

日志 [`AdminEmailHandler`](https://docs.djangoproject.com/en/6.1/ref/logging/#django.utils.log.AdminEmailHandler) 上已弃用的 `email_backend` 参数可以改用自定义的 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 配置来替代，并用 `using` 参数引用该配置。

例如，如果你的配置中包含：

```python
LOGGING = {
    # ...
    "handlers": {
        "mail_admins": {
            "class": "django.utils.log.AdminEmailHandler",
            "email_backend": "third.party.EmailBackend",
        },
    },
    # ...
}
```

请把它替换为：

```python
LOGGING = {
    # ...
    "handlers": {
        "mail_admins": {
            "class": "django.utils.log.AdminEmailHandler",
            "using": "admin-logging",  # defined in MAILERS
        },
    },
    # ...
}

MAILERS = {
    "default": {...},
    "admin-logging": {
        "BACKEND": "third.party.EmailBackend",
    },
}
```

## 在错误报告中忽略暂时性故障

Django 包含两个通过电子邮件报告错误的功能：[`AdminEmailHandler`](https://docs.djangoproject.com/en/6.1/ref/logging/#django.utils.log.AdminEmailHandler) 和 [`BrokenLinkEmailsMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.middleware.common.BrokenLinkEmailsMiddleware)。在更早的版本中，这两个功能使用了已弃用的 [fail_silently](#migrating-to-mailers-fail-silently) 参数。从 Django 2028 起——或者一旦定义了 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 配置就立即生效——这些功能不再使用 `fail_silently`，因此不再忽略某些特定于后端的错误。

这可能会影响那些在不稳定的 SMTP 连接下使用这些功能、并依赖静默忽略暂时性网络故障（以及某些 SMTP 配置错误）的项目。如果你希望继续丢弃无法发送的错误通知邮件，可以定义一个启用了 `"fail_silently"` 选项的 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 配置，供这些错误处理器使用：

```python
MAILERS = {
    "default": {...},
    "admin-logging": {
        "BACKEND": "django.core.mail.backends.smtp.EmailBackend",
        "OPTIONS": {
            # ... other SMTP options ...
            "fail_silently": True,
        },
    },
}
```

要在 [`AdminEmailHandler`](https://docs.djangoproject.com/en/6.1/ref/logging/#django.utils.log.AdminEmailHandler) 中使用它，请按上一节所示，在 [`LOGGING`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LOGGING) 配置中设置 `"using"` 选项。

要在 [`BrokenLinkEmailsMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.middleware.common.BrokenLinkEmailsMiddleware) 中使用它，请创建一个定义了 `using` 的子类，然后在 [`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE) 配置中指定该子类的路径：

```python
from django.middleware.common import BrokenLinkEmailsMiddleware

class CustomBrokenLinkEmailsMiddleware(BrokenLinkEmailsMiddleware):
    using = "admin-logging"
```
