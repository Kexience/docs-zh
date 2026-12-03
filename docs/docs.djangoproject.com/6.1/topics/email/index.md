---
source_url: https://docs.djangoproject.com/en/6.1/topics/email/
source_hash: sha256:f01e73bb8d1358419e3f7cb6fce62a910fe6b8aa4ca4155c34c7d2fe23c147cd
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# 发送邮件

Django 为 Python 的 [`email`](https://docs.python.org/3/library/email.html#module-email) 和 [`smtplib`](https://docs.python.org/3/library/smtplib.html#module-smtplib) 模块提供了封装，以简化邮件的撰写与发送。Django 的邮件框架还支持替换不同的投递机制：你可以在开发期间把邮件定向到控制台或文件，在生产环境中则使用 SMTP 服务器或邮件服务提供商。

相关代码位于 `django.core.mail` 模块中。

## 快速示例

对于简单的邮件发送，请使用 [`send_mail()`](#django.core.mail.send_mail)。例如，发送一封纯文本邮件：

```python
from django.core.mail import send_mail

send_mail(
    "Subject here",
    "Here is the message.",
    "from@example.com",
    ["to@example.com"],
)
```

当需要额外的邮件发送功能时，请使用 [EmailMessage](#topic-email-message) 或 [`EmailMultiAlternatives`](#django.core.mail.EmailMultiAlternatives) 类。例如，要发送一封同时包含 HTML 和纯文本版本、并使用特定模板和自定义头部的多部分邮件，可以采用下面的做法：

```python
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string

# First, render the plain text content.
text_content = render_to_string(
    "templates/emails/my_email.txt",
    context={"my_variable": 42},
)

# Secondly, render the HTML content.
html_content = render_to_string(
    "templates/emails/my_email.html",
    context={"my_variable": 42},
)

# Then, create a multipart email instance.
msg = EmailMultiAlternatives(
    subject="Subject here",
    body=text_content,
    from_email="from@example.com",
    to=["to@example.com"],
    headers={"List-Unsubscribe": "<mailto:unsub@example.com>"},
)

# Lastly, attach the HTML content to the email instance and send.
msg.attach_alternative(html_content, "text/html")
msg.send()
```

## 配置邮件

新的 Django 项目默认没有配置发送邮件。相反，作为开发辅助，邮件会被打印到控制台（对于用 [`startproject`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-startproject) 创建的项目），或者导致 `MailerDoesNotExist` 错误（当未定义 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 配置时）。

使用 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 配置来告诉 Django 如何发送邮件。例如，通过运行在本机上的 SMTP 服务器发送：

```python
MAILERS = {
    "default": {
        "BACKEND": "django.core.mail.backends.smtp.EmailBackend",
        "OPTIONS": {
            "host": "localhost",
        },
    },
}
```

Django 把邮件发送过程抽象为一个“邮件后端”（email backend）类。[邮件后端](#topic-email-backends)列出了 Django 自带的邮件后端。

上面的例子使用了 Django 的 [SMTP 邮件后端](#topic-email-smtp-backend)，它使用标准的 [SMTP](https://en.wikipedia.org/wiki/Simple_Mail_Transfer_Protocol) 协议发送邮件。这个后端适用于许多生产配置，包括你自己基础设施中的 SMTP 服务器以及大多数商业邮件服务提供商（ESP）。此外还有[第三方邮件后端](#topic-third-party-email-backends)可用，它们直接与 ESP 的 API 集成，或添加其他发送功能。

在开发或测试期间，你往往根本不想真正发送邮件。Django 的测试运行器会[自动覆盖](../testing/tools/index.md#topics-testing-email) [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 配置，替换为 Django 的[内存邮件后端](#topic-email-memory-backend)。这可防止测试用例发送真实邮件，并让它们能够访问本应被发送的邮件。[为开发配置邮件](#configuring-email-for-development)讨论了其他一些做法。

Django 6.1 中的变更：

在更早的版本中，Django 默认通过运行在 localhost 上的 SMTP 服务器发送邮件，使用现已弃用的 [`EMAIL_BACKEND`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_BACKEND) 及相关配置。

自 6.1 版起弃用：在 Django 2028 之前，如果未定义 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 配置，则仍适用早先的行为：Django 会默认使用 localhost 上的 SMTP 服务器（但会发出弃用警告）。从 Django 2028 起，在未定义 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 的情况下尝试发送邮件将导致 `MailerDoesNotExist` 错误。

现有项目可以通过把 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 加入 `settings.py` 来提前选用新行为。参见[把邮件迁移到 mailers](https://docs.djangoproject.com/en/6.1/howto/mailers-migration/#migrating-to-mailers)。

### 多个邮件发送配置

有时不同类型的邮件需要用不同方式发送：例如内部邮件与外部邮件、为不同地区的用户使用不同的 SMTP 服务器、为事务性通知和批量营销邮件使用不同的服务等等。

[`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 配置可以定义多个邮件发送配置。例如：

```python
import os

MAILERS = {
    "default": {
        "BACKEND": "django.core.mail.backends.smtp.EmailBackend",
        "OPTIONS": {
            "host": "smtp.example.net",
            "use_tls": True,
            "username": os.environ["EMAIL_ACCOUNT_ID"],
            "password": os.environ["EMAIL_API_KEY"],
        },
    },
    "notifications": {
        "BACKEND": "example.third.party.EmailBackend",
        "OPTIONS": {
            "api_key": os.environ["THIRD_PARTY_API_KEY"],
            "region": "eu",
        },
    },
    "admin": {
        "BACKEND": "django.core.mail.backends.smtp.EmailBackend",
        "OPTIONS": {
            "host": "localhost",
        },
    },
}
```

这定义了三个邮件发送配置：

- `"default"` 通过 `smtp.example.net` 上的 SMTP 服务器发送，使用 TLS 安全连接。它从环境变量读取账号 ID 与 API 密钥，并把它们分别用作 SMTP 认证用户名和 password。（许多 SMTP 服务都使用这种认证方案的某种变体。）
- `"notifications"` 通过一个假想的商业邮件服务发送，使用第三方 EmailBackend 直接连接它们的 API。（关于如何找到真实的、由社区维护的邮件后端包，请参见[第三方后端](#topic-third-party-email-backends)。）
- `"admin"` 通过运行在 `localhost` 上的 SMTP 服务器发送，不需要其他选项。

有了这个配置，你就可以向 Django 的[邮件发送函数](#topic-email-sending)提供 `using` 参数，以指定某个特定的邮件发送配置：

```python
from django.core.mail import send_mail

send_mail(
    "Account activated",
    "Congratulations, you're all ready to use our Django app!",
    "from@example.com",
    ["user@example.com"],
    using="notifications",
)
```

如果没有指定 `using`，Django 会使用为 `"default"` 配置定义的邮件发送配置。

对于可复用的应用或替你做邮件发送的 Django 功能，可能会有使用特定邮件发送配置的选项。例如，Django 日志的 [`AdminEmailHandler`](https://docs.djangoproject.com/en/6.1/ref/logging/#django.utils.log.AdminEmailHandler) 允许在其 `using` 选项中指定邮件发送配置。

## 发送邮件

`django.core.mail` 提供了便捷地发送电子邮件的函数，也提供了用于构建并发送带有附件、包含多种内容类型的更复杂邮件消息的类。

> **注意**
>
> 通过 `django.core.mail` 发送的邮件，其字符集会被设置为 [`DEFAULT_CHARSET`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEFAULT_CHARSET) 配置的值。

### `send_mail()`

**send_mail(*subject*, *message*, *from_email*, *recipient_list*, ***, *fail_silently=False*, *auth_user=None*, *auth_password=None*, *connection=None*, *html_message=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/mail/__init__.py#L113)**

`django.core.mail.send_mail()` 发送单封电子邮件消息。

`subject`、`message`、`from_email` 和 `recipient_list` 参数是必需的。

- `subject`：一个字符串。
- `message`：一个字符串。
- `from_email`：一个字符串。若为 `None`，Django 将使用 [`DEFAULT_FROM_EMAIL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEFAULT_FROM_EMAIL) 配置的值。
- `recipient_list`：一个字符串列表，每个元素都是一个电子邮件地址。`recipient_list` 中的每个成员都会在邮件消息的“To:”字段中看到其他收件人。

以下参数是可选的，若使用则必须以关键字参数的形式给出。

- `fail_silently`：一个布尔值，默认为 `False`。若设为 `True`，`send_mail()` 会在发送过程中抑制某些错误。（具体忽略哪些异常取决于所使用的邮件后端。）
- `auth_user`：可选，用于向 SMTP 服务器认证的用户名。若未提供，Django 将使用 [`EMAIL_HOST_USER`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_HOST_USER) 配置的值。
- `auth_password`：可选，用于向 SMTP 服务器认证的 password。若未提供，Django 将使用 [`EMAIL_HOST_PASSWORD`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_HOST_PASSWORD) 配置的值。
- `connection`：可选，用于发送邮件的邮件后端。若未指定，将使用默认后端的一个实例。更多细节参见[邮件后端](#topic-email-backends)的文档。
- `html_message`：若提供了 `html_message`，生成的邮件将是一封 *multipart/alternative* 邮件，其中 `message` 为 *text/plain* 内容类型，`html_message` 为 *text/html* 内容类型。
- `using`：可选，用于发送邮件的 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 别名。若未指定，将使用默认的邮件发送器配置。

`fail_silently`、`auth_user`、`auth_password` 和 `connection` 不允许与 `using` 参数一起使用。

返回值将是成功投递的邮件数量（可以是 `0` 或 `1`，因为它只能发送一封邮件）。

自 6.0 版起弃用：将 `fail_silently` 及其后的参数作为位置参数传递的做法已弃用。

自 6.1 版起弃用：`fail_silently`、`auth_user`、`auth_password` 和 `connection` 参数已弃用。在大多数情况下，可以用 `using` 配合适当的 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 配置来替代它们。参见[替代 fail_silently](https://docs.djangoproject.com/en/6.1/howto/mailers-migration/#migrating-to-mailers-fail-silently)、[替代 auth_user 和 auth_password](https://docs.djangoproject.com/en/6.1/howto/mailers-migration/#migrating-to-mailers-auth) 以及[替代 get_connection() 和 connection 参数](https://docs.djangoproject.com/en/6.1/howto/mailers-migration/#migrating-to-mailers-get-connection)。

Django 6.1 中的变更：

新增了 `using` 参数。

旧版本在同时提供了 `connection` 时会忽略 `fail_silently=True`、`auth_user` 和 `auth_password`。现在这种情况会抛出 `TypeError`。

### `send_mass_mail()`

**send_mass_mail(*datatuple*, ***, *fail_silently=False*, *auth_user=None*, *auth_password=None*, *connection=None*, *using=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/mail/__init__.py#L195)**

`django.core.mail.send_mass_mail()` 用于处理批量邮件发送。

`datatuple` 是一个元组，其中每个元素的格式如下：

```python
(subject, message, from_email, recipient_list)
```

`fail_silently`、`auth_user`、`auth_password` 和 `connection` 的作用与 [`send_mail()`](#django.core.mail.send_mail) 中相同。若使用它们，必须以关键字参数的形式给出，并且不允许与 `using` 参数一起使用。

关键字参数 `using` 是一个可选的 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 别名，用于发送邮件。若未指定，将使用默认的邮件发送器配置。

`datatuple` 的每个独立元素都会生成一封独立的邮件消息。与 [`send_mail()`](#django.core.mail.send_mail) 一样，同一个 `recipient_list` 中的收件人都会在邮件消息的“To:”字段中看到其他地址。

例如，以下代码会向两组不同的收件人发送两封不同的消息；不过，只会向邮件服务器打开一个连接：

```python
message1 = (
    "Subject here",
    "Here is the message",
    "from@example.com",
    ["first@example.com", "other@example.com"],
)
message2 = (
    "Another Subject",
    "Here is another message",
    "from@example.com",
    ["second@test.com"],
)
send_mass_mail((message1, message2))
```

返回值将是成功投递的邮件数量。

自 6.0 版起弃用：将 `fail_silently` 及其后的参数作为位置参数传递的做法已弃用。

自 6.1 版起弃用：`fail_silently`、`auth_user`、`auth_password` 和 `connection` 参数已弃用。在大多数情况下，可以用 `using` 配合适当的 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 配置来替代它们。参见[替代 fail_silently](https://docs.djangoproject.com/en/6.1/howto/mailers-migration/#migrating-to-mailers-fail-silently)、[替代 auth_user 和 auth_password](https://docs.djangoproject.com/en/6.1/howto/mailers-migration/#migrating-to-mailers-auth) 以及[替代 get_connection() 和 connection 参数](https://docs.djangoproject.com/en/6.1/howto/mailers-migration/#migrating-to-mailers-get-connection)。

Django 6.1 中的变更：

新增了 `using` 参数。

旧版本在同时提供了 `connection` 时会忽略 `fail_silently=True`、`auth_user` 和 `auth_password`。现在这种情况会抛出 `TypeError`。

#### `send_mass_mail()` 与 `send_mail()` 的对比

[`send_mass_mail()`](#django.core.mail.send_mass_mail) 与反复调用 [`send_mail()`](#django.core.mail.send_mail) 的主要区别在于：每次执行 [`send_mail()`](#django.core.mail.send_mail) 都会向邮件服务器打开一个连接，而 [`send_mass_mail()`](#django.core.mail.send_mass_mail) 对其所有消息使用单个连接。这使得 [`send_mass_mail()`](#django.core.mail.send_mass_mail) 效率略高一些。

使用多个 `to` 地址的 [`send_mail()`](#django.core.mail.send_mail) 会发送单封邮件消息，`john@example.com` 和 `jane@example.com` 会同时出现在“To:”字段中：

```python
send_mail(
    "Subject",
    "Message.",
    "from@example.com",
    ["john@example.com", "jane@example.com"],
)
```

[`send_mass_mail()`](#django.core.mail.send_mass_mail) 会针对 `datatuple` 的每个元素发送一封独立的消息，因此 `john@example.com` 和 `jane@example.com` 会各自收到属于自己的邮件：

```python
datatuple = (
    ("Subject", "Message.", "from@example.com", ["john@example.com"]),
    ("Subject", "Message.", "from@example.com", ["jane@example.com"]),
)
send_mass_mail(datatuple)
```

### `mail_admins()`

**mail_admins(*subject*, *message*, ***, *fail_silently=False*, *connection=None*, *html_message=None*, *using=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/mail/__init__.py#L329)**

`django.core.mail.mail_admins()` 是向站点管理员发送邮件的快捷方式，管理员由 [`ADMINS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-ADMINS) 配置定义。

`mail_admins()` 会在主题前加上 [`EMAIL_SUBJECT_PREFIX`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_SUBJECT_PREFIX) 配置的值，该值默认为 `"[Django] "`。

邮件的“From:”头将是 [`SERVER_EMAIL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SERVER_EMAIL) 配置的值。

此方法的存在是为了便利和可读性。

若提供了 `html_message`，生成的邮件将是一封 *multipart/alternative* 邮件，其中 `message` 为 *text/plain* 内容类型，`html_message` 为 *text/html* 内容类型。

关键字参数 `using` 是一个可选的 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 别名，用于发送邮件。若未指定，将使用默认的邮件发送器配置。

自 6.0 版起弃用：将 `fail_silently` 及其后的参数作为位置参数传递的做法已弃用。

自 6.1 版起弃用：`fail_silently` 和 `connection` 参数已弃用。在大多数情况下，可以用 `using` 配合适当的 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 配置来替代它们。参见[替代 fail_silently](https://docs.djangoproject.com/en/6.1/howto/mailers-migration/#migrating-to-mailers-fail-silently) 以及[替代 get_connection() 和 connection 参数](https://docs.djangoproject.com/en/6.1/howto/mailers-migration/#migrating-to-mailers-get-connection)。

Django 6.1 中的变更：

新增了 `using` 参数。

旧版本在同时提供了 `connection` 时会忽略 `fail_silently=True`。现在这种情况会抛出 `TypeError`。

### `mail_managers()`

**mail_managers(*subject*, *message*, ***, *fail_silently=False*, *connection=None*, *html_message=None*, *using=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/mail/__init__.py#L354)**

`django.core.mail.mail_managers()` 与 `mail_admins()` 类似，区别在于它向站点管理者发送邮件，管理者由 [`MANAGERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MANAGERS) 配置定义。

关键字参数 `using` 是一个可选的 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 别名，用于发送邮件。若未指定，将使用默认的邮件发送器配置。

自 6.0 版起弃用：将 `fail_silently` 及其后的参数作为位置参数传递的做法已弃用。

自 6.1 版起弃用：`fail_silently` 和 `connection` 参数已弃用。在大多数情况下，可以用 `using` 配合适当的 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 配置来替代它们。参见[替代 fail_silently](https://docs.djangoproject.com/en/6.1/howto/mailers-migration/#migrating-to-mailers-fail-silently) 以及[替代 get_connection() 和 connection 参数](https://docs.djangoproject.com/en/6.1/howto/mailers-migration/#migrating-to-mailers-get-connection)。

Django 6.1 中的变更：

新增了 `using` 参数。

旧版本在同时提供了 `connection` 时会忽略 `fail_silently=True`。现在这种情况会抛出 `TypeError`。

### `EmailMessage` 类

Django 的 [`send_mail()`](#django.core.mail.send_mail) 和 [`send_mass_mail()`](#django.core.mail.send_mass_mail) 函数实际上只是利用了 [`EmailMessage`](#django.core.mail.EmailMessage) 类的轻量包装。

[`EmailMessage`](#django.core.mail.EmailMessage) 类并非所有功能都能通过 [`send_mail()`](#django.core.mail.send_mail) 及相关的包装函数使用。如果你想使用高级功能，例如密送收件人（BCC）、文件附件或多部分邮件，你需要直接创建 [`EmailMessage`](#django.core.mail.EmailMessage) 实例。

> **注意**
>
> 这是一个设计上的特性。[`send_mail()`](#django.core.mail.send_mail) 及相关函数最初是 Django 提供的唯一接口。然而，它们接受的参数列表随时间慢慢增多。转向更面向对象的邮件消息设计，同时只为了向后兼容而保留原有函数，是合理的。

[`EmailMessage`](#django.core.mail.EmailMessage) 负责创建邮件消息本身，随后由[邮件后端](#topic-email-backends)负责发送该邮件。

为方便起见，[`EmailMessage`](#django.core.mail.EmailMessage) 提供了用于发送单封邮件的 [`send()`](#django.core.mail.EmailMessage.send) 方法。如果你需要发送多封消息，邮件后端 API [提供了另一种方式](#topics-sending-multiple-emails)。

**class EmailMessage[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/mail/message.py#L240)**

`EmailMessage` 类使用以下参数进行初始化。所有参数都是可选的，并且可以在调用 [`send()`](#django.core.mail.EmailMessage.send) 方法之前的任何时候设置。

前四个参数可以作为位置参数或关键字参数传递，但如果使用位置参数，必须按给定的顺序传递：

- `subject`：邮件的主题行。
- `body`：正文文本。这应该是一条纯文本消息。
- `from_email`：发件人地址。同时支持 `fred@example.com` 和 `"Fred" <fred@example.com>` 两种形式（参见[格式化电子邮件地址](#formatting-addresses)）。若省略，则使用 [`DEFAULT_FROM_EMAIL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEFAULT_FROM_EMAIL) 配置。
- `to`：收件人地址的列表或元组。

以下参数若使用则必须以关键字参数的形式给出：

- `cc`：收件人地址的列表或元组，发送邮件时用于“Cc”头。
- `bcc`：地址的列表或元组，发送邮件时用于密送。
- `reply_to`：收件人地址的列表或元组，发送邮件时用于“Reply-To”头。
- `attachments`：要附加到消息上的附件列表。每个元素可以是 [`MIMEPart`](https://docs.python.org/3/library/email.message.html#email.message.MIMEPart) 或 [`EmailAttachment`](#django.core.mail.EmailAttachment) 的实例，也可以是包含 `(filename, content, mimetype)` 属性的元组。

  Django 6.0 中的变更：

  新增了对 `attachments` 列表中 [`MIMEPart`](https://docs.python.org/3/library/email.message.html#email.message.MIMEPart) 对象的支持。

  自 6.0 版起弃用：`attachments` 中对 Python 传统 [`MIMEBase`](https://docs.python.org/3/library/email.mime.html#email.mime.base.MIMEBase) 对象的支持已弃用。请改用 [`MIMEPart`](https://docs.python.org/3/library/email.message.html#email.message.MIMEPart)。
- `headers`：要附加到消息上的额外头的字典。键是头名称，值是头的值。由调用方负责确保头名称和值符合邮件消息的正确格式。对应的属性是 `extra_headers`。
- `connection`：一个[邮件后端](#topic-email-backends)实例。在使用 [send_messages()](#topics-sending-multiple-emails) 时忽略此参数。

  自 6.1 版起弃用：`connection` 参数已弃用。请改为定义带有所需连接选项的 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 配置，然后使用该配置的别名调用 [`EmailMessage.send(using="...")`](#django.core.mail.EmailMessage.send)。参见[将邮件迁移到 mailers](https://docs.djangoproject.com/en/6.1/howto/mailers-migration/#migrating-to-mailers)。

自 6.0 版起弃用：除前四个参数以外的所有参数作为位置参数传递的做法已弃用。

例如：

```python
from django.core.mail import EmailMessage

email = EmailMessage(
    subject="Hello",
    body="Body goes here",
    from_email="from@example.com",
    to=["to1@example.com", "to2@example.com"],
    bcc=["bcc@example.com"],
    reply_to=["another@example.com"],
    headers={"Message-ID": "foo"},
)
```

该类具有以下方法：

**send(*fail_silently=False*, ***, *using=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/mail/message.py#L382)**

发送消息。若消息发送成功则返回 `1`，否则返回 `0`。（收件人列表为空时返回 `0`——它不会抛出异常。）

可选的 `using` 关键字参数指定一个 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 别名，用于发送邮件。若未给出，将使用默认的邮件发送器配置。

如果在构建邮件时指定了一个已弃用的连接，将使用该连接。同时提供连接和 `using` 会引发错误。

如果已弃用的关键字参数 `fail_silently` 为 `True`，发送消息时某些依赖后端的异常将被忽略。同时提供 `fail_silently` 和 `using` 会引发错误。

Django 6.1 中的变更：

新增了 `using` 参数。

旧版本在同时提供了 `connection` 时会忽略 `fail_silently=True`。现在这种情况会抛出 `TypeError`。

自 6.1 版起弃用：`fail_silently` 参数已弃用。替代方案见[替代 fail_silently](https://docs.djangoproject.com/en/6.1/howto/mailers-migration/#migrating-to-mailers-fail-silently)。

**message(***, *policy=email.policy.default*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/mail/message.py#L339)**

构造并返回一个 Python [`email.message.EmailMessage`](https://docs.python.org/3/library/email.message.html#email.message.EmailMessage) 对象，表示要发送的消息。

关键字参数 `policy` 允许指定用于更新和序列化消息表示形式的一组规则。它必须是 [`email.policy.Policy`](https://docs.python.org/3/library/email.policy.html#module-email.policy) 对象，默认为 [`email.policy.default`](https://docs.python.org/3/library/email.policy.html#email.policy.default)。在某些情况下，你可能想使用 [`SMTP`](https://docs.python.org/3/library/email.policy.html#email.policy.SMTP)、[`SMTPUTF8`](https://docs.python.org/3/library/email.policy.html#email.policy.SMTPUTF8) 或自定义策略。例如，[SMTP 邮件后端](#topic-email-smtp-backend)使用 [`SMTP`](https://docs.python.org/3/library/email.policy.html#email.policy.SMTP) 策略，以确保符合 SMTP 协议要求的 `\r\n` 行结尾。

如果你需要扩展 Django 的 [`EmailMessage`](#django.core.mail.EmailMessage) 类，你很可能想重写此方法，把想要的内容放入 Python 的 EmailMessage 对象中。

Django 6.0 中的变更：

新增了 `policy` 关键字参数，返回类型更新为 [`EmailMessage`](https://docs.python.org/3/library/email.message.html#email.message.EmailMessage) 的实例。

**recipients()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/mail/message.py#L375)**

返回消息所有收件人的列表，无论它们记录在 `to`、`cc` 还是 `bcc` 属性中。这是子类化时你可能需要重写的另一个方法，因为发送消息时必须把完整的收件人列表告知 SMTP 服务器。如果你在类中增加了指定收件人的其他方式，它们也需要由此方法返回。

**attach(*filename*, *content*, *mimetype*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/mail/message.py#L422)**

**attach(*mimepart*)**

创建一个新附件并将其添加到消息中。有两种调用 `attach()` 的方式：

- 可以传三个参数：`filename`、`content` 和 `mimetype`。`filename` 是附件在邮件中显示的文件名，`content` 是附件内部包含的数据，`mimetype` 是附件的可选 MIME 类型。若省略 `mimetype`，将根据附件的文件名推测 MIME 内容类型。

  例如：

  ```python
  message.attach("design.png", img_data, "image/png")
  ```

  若指定 `mimetype` 为 *message/rfc822*，`content` 可以是 [`django.core.mail.EmailMessage`](#django.core.mail.EmailMessage)，也可以是 Python 的 [`email.message.EmailMessage`](https://docs.python.org/3/library/email.message.html#email.message.EmailMessage) 或 [`email.message.Message`](https://docs.python.org/3/library/email.compat32-message.html#email.message.Message)。

  对于以 *text/* 开头的 `mimetype`，内容应为字符串。二进制数据将按 UTF-8 解码，若解码失败，MIME 类型会改为 *application/octet-stream*，数据将原样附加。
- 对于需要额外头或参数的附件，可以向 `attach()` 传入单个 Python [`MIMEPart`](https://docs.python.org/3/library/email.message.html#email.message.MIMEPart) 对象。该对象会直接附加到最终生成的消息中。例如，要附加一个带有 *Content-ID* 的内嵌图片：

  ```python
  import email.utils
  from email.message import MIMEPart
  from django.core.mail import EmailMultiAlternatives

  message = EmailMultiAlternatives(...)
  image_data_bytes = ...  # Load image as bytes

  # Create a random Content-ID, including angle brackets
  cid = email.utils.make_msgid()
  inline_image = email.message.MIMEPart()
  inline_image.set_content(
      image_data_bytes,
      maintype="image",
      subtype="png",  # or "jpeg", etc. depending on the image type
      disposition="inline",
      cid=cid,
  )
  message.attach(inline_image)
  # Refer to Content-ID in HTML without angle brackets
  message.attach_alternative(f'… <img src="cid:{cid[1:-1]}"> …', "text/html")
  ```

  Python 的 [`email.contentmanager.set_content()`](https://docs.python.org/3/library/email.contentmanager.html#email.contentmanager.set_content) 文档介绍了 `MIMEPart.set_content()` 支持的参数。

  Django 6.0 中的变更：

  新增了对 [`MIMEPart`](https://docs.python.org/3/library/email.message.html#email.message.MIMEPart) 附件的支持。

  自 6.0 版起弃用：[`email.mime.base.MIMEBase`](https://docs.python.org/3/library/email.mime.html#email.mime.base.MIMEBase) 附件的支持已弃用。请改用 [`MIMEPart`](https://docs.python.org/3/library/email.message.html#email.message.MIMEPart)。

**attach_file(*path*, *mimetype=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/mail/message.py#L474)**

使用文件系统中的一个文件创建新附件。调用时传入要附加的文件的路径，以及可选的附件 MIME 类型。若省略 MIME 类型，将根据文件名推测。可以这样使用：

```python
message.attach_file("/images/weather_map.png")
```

对于以 *text/* 开头的 MIME 类型，二进制数据的处理方式与 [`attach()`](#django.core.mail.EmailMessage.attach) 相同。

**class EmailAttachment**

用于存储邮件附件的命名元组。

该命名元组具有以下索引：

- `filename`
- `content`
- `mimetype`

#### 发送替代内容类型

##### 发送多个内容版本

在邮件中包含多个版本的内容可能很有用；经典例子是同时发送消息的文本版本和 HTML 版本。使用 Django 的邮件库，你可以通过 [`EmailMultiAlternatives`](#django.core.mail.EmailMultiAlternatives) 类做到这一点。

**class EmailMultiAlternatives[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/mail/message.py#L603)**

[`EmailMessage`](#django.core.mail.EmailMessage) 的子类，允许通过 [`attach_alternative()`](#django.core.mail.EmailMultiAlternatives.attach_alternative) 方法在邮件中加入额外的消息正文版本。它直接继承了 [`EmailMessage`](#django.core.mail.EmailMessage) 的所有方法（包括类的初始化）。

**alternatives**

一个由 [`EmailAlternative`](#django.core.mail.EmailAlternative) 命名元组组成的列表。这在测试中特别有用：

```python
self.assertEqual(len(msg.alternatives), 1)
self.assertEqual(msg.alternatives[0].content, html_content)
self.assertEqual(msg.alternatives[0].mimetype, "text/html")
```

只应使用 [`attach_alternative()`](#django.core.mail.EmailMultiAlternatives.attach_alternative) 方法添加替代内容，或将其传给构造函数。

**attach_alternative(*content*, *mimetype*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/mail/message.py#L657)**

在邮件中附加消息正文的替代表示形式。

例如，要发送文本与 HTML 的组合，可以这样写：

```python
from django.core.mail import EmailMultiAlternatives

subject = "hello"
from_email = "from@example.com"
to = "to@example.com"
text_content = "This is an important message."
html_content = "<p>This is an <strong>important</strong> message.</p>"
msg = EmailMultiAlternatives(subject, text_content, from_email, [to])
msg.attach_alternative(html_content, "text/html")
msg.send()
```

**body_contains(*text*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/mail/message.py#L687)**

返回一个布尔值，表示所提供的 `text` 是否包含在邮件 `body` 以及所有附加的 MIME 类型为 `text/*` 的替代内容中。

这在测试邮件时很有用。例如：

```python
def test_contains_email_content(self):
    subject = "Hello World"
    from_email = "from@example.com"
    to = "to@example.com"
    msg = EmailMultiAlternatives(subject, "I am content.", from_email, [to])
    msg.attach_alternative("<p>I am content.</p>", "text/html")

    self.assertIs(msg.body_contains("I am content"), True)
    self.assertIs(msg.body_contains("<p>I am content.</p>"), False)
```

**class EmailAlternative**

用于存储邮件内容替代版本的命名元组。

该命名元组具有以下索引：

- `content`
- `mimetype`

##### 更新默认内容类型

默认情况下，[`EmailMessage`](#django.core.mail.EmailMessage) 中 `body` 参数的 MIME 类型是 `"text/plain"`。最好不要去改动它，因为这样可以保证无论收件人使用什么邮件客户端，都能阅读该邮件。然而，如果你确信收件人能够处理替代内容类型，可以使用 [`EmailMessage`](#django.core.mail.EmailMessage) 类上的 `content_subtype` 属性来更改主内容类型。主类型将始终是 `"text"`，但你可以更改子类型。例如：

```python
msg = EmailMessage(subject, html_content, from_email, [to])
msg.content_subtype = "html"  # Main content is now text/html
msg.send()
```

### 安全地发送邮件

任何可以发送邮件的公开网站，最终都会成为被滥用于垃圾邮件、网络钓鱼或其他恶意内容的攻击目标。虽然全面讨论发送邮件中的漏洞超出了 Django 文档的范围，但网上有许多可用的参考资料。两个不错的起点是：

- 普林斯顿大学关于[在 Web 表单中防止电子邮件滥用](https://sitebuilder.princeton.edu/site-administration/spam)的指南。尽管这是面向普林斯顿 Drupal Site Builder 用户的内部参考资料，但其中几乎所有的建议同样适用于用 Django（或任何 Web 框架）构建的站点。
- OWASP 的[身份系统中的电子邮件验证与核实速查表](https://cheatsheetseries.owasp.org/cheatsheets/Email_Validation_and_Verification_Cheat_Sheet.html)。它主要涉及在认证场景中使用电子邮件。虽然其中的许多建议由 [`django.contrib.auth`](../auth/index.md#module-django.contrib.auth) 和其他 Django 功能负责处理，但速率限制和保障邮件更改流程安全等事项仍需开发者自己负责。

如果你的站点能够向未经验证的地址发送邮件，那么仔细思考邮件可能如何被滥用（并采取措施加以缓解）就尤为重要。新闻简报订阅、会抄送或自动回复发件人的联系表单，以及“分享此页”之类的功能，都可能是极具吸引力的攻击目标。

#### 格式化电子邮件地址

电子邮件地址允许在 `user@domain` 地址旁边附带一个“友好”的显示名。例如，你可以在 [`DEFAULT_FROM_EMAIL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEFAULT_FROM_EMAIL) 配置中包含公司名称：

```python
DEFAULT_FROM_EMAIL = '"Example, Inc." <contact@example.com>'
```

`"Example, Inc."` 两侧的双引号是必需的，这样逗号就不会被理解为分隔两个不同的地址。像上面示例中那样手工写出的固定地址是安全的，但用可变部分（尤其是不可信的输入）拼装地址则需要更加小心。

> **警告**
>
> 绝不要使用字符串格式化从可变部分构建电子邮件地址。例如，`f'"{name}" <{email}>'` 是**不安全**的。

电子邮件地址头有复杂的语法规则（很像 HTML 或 SQL），因此通过组合字符串来构造它们会产生注入漏洞。即使你已经[验证](https://docs.djangoproject.com/en/6.1/ref/validators/#django.core.validators.EmailValidator)了 `email` 的格式，攻击者仍可能利用 `name` 部分注入额外的地址。

为避免这种情况，请始终使用专门用于格式化电子邮件地址且经过充分测试的库，例如 Python 的 [`email.headerregistry.Address`](https://docs.python.org/3/library/email.headerregistry.html#email.headerregistry.Address) 类（它是传统 [`formataddr()`](https://docs.python.org/3/library/email.utils.html#email.utils.formataddr) 函数的替代品，后者不支持国际化域名）。

例如，在向用户发送邮件时包含其全名（其中 `user` 是默认 [`User`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User) 模型的一个实例）：

```python
from django.core.mail import send_mail
from email.headerregistry import Address

def send_mail_to_user(user, subject, body, from_email=None):
    # Safely create an email address with the user's name.
    # (addr_spec is the technical term for the user@domain address.)
    address = Address(
        display_name=user.get_full_name(),
        addr_spec=user.email,
    )
    send_mail(subject, body, from_email, [address])
```

Django 内置的邮件后端支持在任何地址字段中直接使用 [`Address`](https://docs.python.org/3/library/email.headerregistry.html#email.headerregistry.Address) 对象，如此处所示。许多自定义和第三方邮件后端也是如此。但如果某个特定后端因此出现 `TypeError` 或其他问题，请使用 `str(address)` 将该对象转换为安全且格式正确的字符串。

#### 防止头注入

[邮件头注入](https://en.wikipedia.org/wiki/Email_injection)是一种安全漏洞利用方式，攻击者通过操纵邮件头来改变预期的发件人或收件人、主题，甚至可能是整个可见的邮件正文。

一类头注入利用的是地址头语法。如前所述，在从用户提供的输入构建电子邮件地址时，你有责任防止这类攻击。

另一种（也许更为人熟知的）攻击是 CRLF 注入，它使用回车和换行字符向邮件中插入额外的头。Django 通过在尝试发送消息时，若任何头字段中出现这些字符便抛出 [`ValueError`](https://docs.python.org/3/builtins/exceptions.html#ValueError) 来防止这种情况。

Django 6.0 中的变更：

旧版本对某些无效头会抛出 `django.core.mail.BadHeaderError`。现已替换为 `ValueError`。

Django 的 CRLF 防护依赖于在 Django 的 [`EmailMessage.message()`](#django.core.mail.EmailMessage.message) 中使用 Python 现代的 [`EmailPolicy`](https://docs.python.org/3/library/email.policy.html#email.policy.EmailPolicy)。不调用该函数，或使用传统 [`compat32`](https://docs.python.org/3/library/email.policy.html#email.policy.compat32) 策略调用它的自定义邮件后端，需要自行实现 CRLF 注入防护。

### 高效地发送大量消息

建立和关闭 SMTP 连接（或就此而言的任何其他网络连接）是一个昂贵的过程。如果你有大量邮件要发送，复用 SMTP 连接是合理的，而不是每次想发送邮件时都创建并销毁一个连接。

有两种方式可以告诉邮件后端复用连接。两者都涉及从 [`mail.mailers`](#django.core.mail.mailers) 获取邮件后端实例，并使用[后端的 API](#topic-email-backend-api)。

第一种方式是使用后端的 `send_messages()` 方法。该方法接受一个由 [`EmailMessage`](#django.core.mail.EmailMessage)（或子类）实例组成的列表，并使用那个单一连接将它们全部发送。

例如，如果你有一个名为 `get_notification_emails()` 的函数，它返回一组代表你想定期发送的邮件的 [`EmailMessage`](#django.core.mail.EmailMessage) 对象，那么你可以通过一次 `send_messages()` 调用来发送这些邮件：

```python
from django.core import mail

email_list = get_notification_emails()
# Use the default mailer. You could substitute
# mail.mailers["alias"] for a specific mailer.
backend = mail.mailers.default
backend.send_messages(email_list)
```

在此例中，调用 `send_messages()` 会在后端上打开一个连接，发送消息列表，然后再次关闭该连接。（[`send_mass_mail()`](#django.core.mail.send_mass_mail) 就是这样实现的。）

第二种方式是使用邮件后端上的 `open()` 和 `close()` 方法手动控制连接。如果连接已经打开，`send_messages()` 不会打开或关闭它，因此如果你手动打开连接，就可以控制何时关闭它。例如：

```python
from django.core import mail

# Use the "notifications" mailer configuration.
backend = mail.mailers["notifications"]

# Manually open the connection.
backend.open()

# Construct an email message. (Passing None as the third argument
# uses settings.DEFAULT_FROM_EMAIL as the "From:" address.)
email1 = mail.EmailMessage("Hi", "Message", None, ["to1@example.com"])
# Send the email. The connection was already open, so send_messages()
# leaves it open after sending.
backend.send_messages([email1])

# Construct and send two more messages. The connection is still open.
email2 = mail.EmailMessage("Hi", "Message", None, ["to2@example.com"])
email3 = mail.EmailMessage("Hi", "Message", None, ["to3@example.com"])
backend.send_messages([email2, email3])

# Because we opened it, we need to manually close the connection.
backend.close()
```

当你手动打开后端的连接时，你有责任确保它会被关闭。上面的示例实际上有一个缺陷：如果在发送消息时发生异常，连接将不会被关闭。这可以用 `try`-`finally` 语句修正，但更好的做法是把后端实例用作上下文管理器，因为它会在需要时自动调用 `open()` 和 `close()`。

下面的写法与前一个示例等价，但把后端用作[上下文管理器](https://docs.python.org/3/reference/datamodel.html#context-managers)，以避免在出错时让连接保持打开：

```python
from django.core import mail

# Use mail.mailers[...] as a context manager.
with mail.mailers["notifications"] as backend:
    # The backend connection is automatically opened inside the context.
    email1 = mail.EmailMessage("Hi", "Message", None, ["to1@example.com"])
    backend.send_messages([email1])

    # The connection is still open, and is reused for the second send.
    email2 = mail.EmailMessage("Hi", "Message", None, ["to2@example.com"])
    email3 = mail.EmailMessage("Hi", "Message", None, ["to3@example.com"])
    backend.send_messages([email2, email3])

# After exiting the context (either normally or because of an error),
# the backend connection is automatically closed.
```

## 邮件后端

邮件的实际发送由邮件后端负责处理。

Django 自带多个邮件后端。除 SMTP 后端外，这些后端主要用于测试和开发期间。如果内置后端不能满足你的需求，还有一些[第三方包](#topic-third-party-email-backends)可用。你也可以子类化某个内置后端来改变其行为，甚至[编写自己的邮件后端](#topic-custom-email-backend)。

### SMTP 后端

SMTP 邮件后端连接 SMTP 服务器来发送邮件。要使用它，请将 [`BACKEND`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS-BACKEND) 设置为 `"django.core.mail.backends.smtp.EmailBackend"`。

SMTP 后端支持以下 [`OPTIONS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS-OPTIONS)：

- `"host"`（必需）：SMTP 服务器的主机名或 IP 地址。
- `"port"`：要在 SMTP 主机上连接的端口号。若省略，则根据 `"use_tls"` 和 `"use_ssl"` 选项使用连接协议的标准端口：TLS 为 `587`，SSL 为 `465`，非安全连接为 `25`。
- `"username"` 和 `"password"`：如果你的服务器要求 SMTP 认证（“SMTP AUTH”凭据，有时称为 SMTP 登录），请设置这两个选项。

  虽然用户名通常是一个电子邮件地址，但它不应与默认的“From:”地址混淆。后者由 [`DEFAULT_FROM_EMAIL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEFAULT_FROM_EMAIL) 和 [`SERVER_EMAIL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SERVER_EMAIL) 配置定义。
- `"use_tls"` 或 `"use_ssl"`：将其中一个选项设为 `True`，以使用安全协议连接 SMTP 服务器——`"use_tls"` 表示显式 TLS，`"use_ssl"` 表示 SSL（隐式 TLS）。
- `"ssl_certfile"` 和 `"ssl_keyfile"`：如果 SMTP 服务器的 SSL/TLS 连接需要客户端证书认证，请使用这些选项指定 PEM 格式的证书链文件和私钥文件的路径。（如果证书文件包含私钥，则可以省略密钥文件。）

  这些选项不适用于私有证书颁发机构或自签名的 SMTP 服务器证书。参见下面的[私有和自签名 SMTP 服务器证书](#topic-email-smtp-private-ca)。

  注意，这些选项不会导致检查证书的有效性。它们会被传递给底层的 SSL 连接。关于证书链文件和私钥文件如何处理，请参阅 Python [`ssl.SSLContext.wrap_socket()`](https://docs.python.org/3/library/ssl.html#ssl.SSLContext.wrap_socket) 方法的文档。
- `"timeout"`：连接 SMTP 服务器及执行其他阻塞操作的超时时间（以秒为单位）。若未指定，该值取自 [`socket.getdefaulttimeout()`](https://docs.python.org/3/library/socket.html#socket.getdefaulttimeout)，其默认值为无超时（`None`），这意味着 SMTP 操作可能无限期阻塞。
- `"fail_silently"`：设为 `True` 可忽略发送消息时的某些错误。在打开 SMTP 连接期间会忽略所有 [`OSError`](https://docs.python.org/3/builtins/exceptions.html#OSError)，在与服务器通信期间会忽略 [`smtplib.SMTPException`](https://docs.python.org/3/library/smtplib.html#smtplib.SMTPException) 错误。这会同时抑制短暂的网络故障和严重的配置问题。不过，它并不会忽略*所有*错误，序列化消息时的问题不会静默失败。（此选项是为向后兼容而提供的，不建议在典型场景中使用。）

示例：

```python
MAILERS = {
    "default": {
        "BACKEND": "django.core.mail.backends.smtp.EmailBackend",
        "OPTIONS": {
            "host": "smtp.example.net",
            "use_tls": True,
            "username": "my-app",
            "password": os.environ["MY_APP_SMTP_PASSWORD"],
            "timeout": 10,
        },
    },
}
```

自 6.1 版起弃用：当未定义 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 配置时，Django 使用 SMTP 后端作为默认邮件发送器（即默认的 [`EMAIL_BACKEND`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_BACKEND)），连接到 localhost 的 25 端口。此行为将在 Django 7.0 中移除，届时将不再有默认的邮件发送器配置。

当使用 SMTP 后端而未定义 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 时，上述选项分别取自已弃用的 [`EMAIL_HOST`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_HOST)、[`EMAIL_PORT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_PORT)、[`EMAIL_HOST_USER`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_HOST_USER)、[`EMAIL_HOST_PASSWORD`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_HOST_PASSWORD)、[`EMAIL_USE_TLS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_USE_TLS)、[`EMAIL_USE_SSL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_USE_SSL)、[`EMAIL_SSL_KEYFILE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_SSL_KEYFILE)、[`EMAIL_SSL_CERTFILE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_SSL_CERTFILE) 和 [`EMAIL_TIMEOUT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_TIMEOUT) 配置。（没有与 `"fail_silently"` 选项对应的配置。）

**class backends.smtp.EmailBackend**

不建议直接实例化 `EmailBackend` 类。请使用 [`mailers`](#django.core.mail.mailers) 获取后端实例。

当直接构造（不经过 [`mailers`](#django.core.mail.mailers)）时，SMTP 的 `EmailBackend` 类接受上述选项作为关键字参数。默认值来自相应的、已弃用的 `EMAIL_*` 配置。`host` 不是必需的，默认为 `"localhost"`；即使 `use_tls` 或 `use_ssl` 为 True，`port` 也默认为 `25`。

当定义了 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 配置时，尝试直接创建 SMTP `EmailBackend` 将抛出 `AttributeError`。

自 6.1 版起弃用：直接构造 `EmailBackend` 类的实例将在 Django 2028 中不再受支持。未记录在案的使用方式将导致默认参数处理与更早的版本不同。

#### 私有和自签名 SMTP 服务器证书

如果 SMTP 服务器使用来自私有证书颁发机构（CA）的 SSL 证书，应将 CA 的根证书添加到客户端（即运行 Django 的机器）的系统 CA 包中。同样，如果服务器使用自签名证书，也应将其添加到客户端的系统 CA 包中，以便被信任。（SMTP 后端的 `"ssl_certfile"` 选项不能用于 CA 根证书或自签名证书。）

请按各平台的说明将证书添加到系统 CA 包中。如果无法或不想修改系统 CA 包，另一种做法是使用 OpenSSL 的 `SSL_CERT_FILE` 或 `SSL_CERT_DIR` 环境变量来指定自定义的证书包。

对于更复杂的场景，可以子类化 SMTP 后端，使用 [`ssl.SSLContext.load_verify_locations()`](https://docs.python.org/3/library/ssl.html#ssl.SSLContext.load_verify_locations) 向其 `ssl_context` 添加根证书。

### 控制台后端

控制台后端不发送真实邮件，而是把将要发送的邮件写入标准输出。要使用它，请将 [`BACKEND`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS-BACKEND) 设置为 `"django.core.mail.backends.console.EmailBackend"`。

控制台后端支持以下 [`OPTIONS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS-OPTIONS)：

- `"stream"`：用于写入的类流对象。默认为 `stdout`。
- `"fail_silently"`：设为 `True` 可忽略将消息写入流时的*所有*错误，包括序列化消息时的错误。（此选项是为向后兼容而提供的，不建议使用。）

此后端不适用于生产环境——它是作为开发期间可使用的便利工具提供的。

Django 6.1 中的变更：

由 [`startproject`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-startproject) 创建的配置文件现在会定义 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS)，并以控制台后端作为默认配置。

### 文件后端

文件后端把邮件写入文件。在此后端上每打开一个新会话，就会创建一个新文件。要使用它，请将 [`BACKEND`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS-BACKEND) 设置为 `"django.core.mail.backends.filebased.EmailBackend"`。

文件后端支持以下 [`OPTIONS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS-OPTIONS)：

- `"file_path"`（必需）：文件写入的目录。可以是字符串或 [`pathlib.Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path) 对象。如果目录不存在，文件后端会尝试创建它。
- `"fail_silently"`：设为 `True` 可忽略将消息写入文件时的*所有*错误——包括序列化消息时的错误——但*不*包括确保文件路径目录存在相关的错误。（此选项是为向后兼容而提供的，不建议使用。）

此后端不适用于生产环境——它是作为开发期间可使用的便利工具提供的。

自 6.1 版起弃用：当使用文件后端而未定义 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 配置时，它将从 [`EMAIL_FILE_PATH`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_FILE_PATH) 配置获取其 `file_path` 选项。

### 内存后端

`'locmem'` 后端把消息存储在 `django.core.mail` 模块的一个特殊属性中。`outbox` 属性在发送第一封消息时创建。它是一个列表，对于每封将要发送的消息，其中都有一个 [`EmailMessage`](#django.core.mail.EmailMessage) 实例。outbox 中的消息带有一个 `sent_using` 属性注释，用于标明发送该消息所使用的 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 别名。

要使用内存后端，请将 [`BACKEND`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS-BACKEND) 设置为 `"django.core.mail.backends.locmem.EmailBackend"`。它不支持任何 [`OPTIONS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS-OPTIONS)。

Django 的测试运行器[在测试时会自动切换到此后端](../testing/tools/index.md#topics-testing-email)。

此后端不适用于生产环境——它是作为开发和测试期间可使用的便利工具提供的。

Django 6.1 中的变更：

为 outbox 中的消息新增了 `sent_using` 属性。

### 空后端

顾名思义，空后端不对你的消息做任何处理。要使用它，请将 [`BACKEND`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS-BACKEND) 设置为 `"django.core.mail.backends.dummy.EmailBackend"`。它不支持任何 [`OPTIONS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS-OPTIONS)。

此后端不适用于生产环境——它是作为开发期间可使用的便利工具提供的。

### 第三方后端

> **有社区维护的解决方案！**
>
> Django 拥有活跃的生态系统。[社区生态](https://www.djangoproject.com/community/ecosystem/#email-notifications)页面重点介绍了一些邮件后端。Django Packages 的[邮件网格](https://djangopackages.org/grids/g/email/)为你提供了更多选择！

可用的第三方邮件后端可以：

- 直接与商业邮件服务提供商的 API 集成（这些 API 通常具有 SMTP 无法提供的额外功能）。
- 把邮件发送工作卸载到异步任务队列。
- 为其他邮件后端增加功能，例如强制执行不发送名单或记录已发送的消息。
- 提供开发和调试工具，例如沙箱捕获和浏览器内邮件预览。

### 定义自定义邮件后端

如果你需要改变邮件的发送方式，可以编写自己的邮件后端。要使用自定义后端，请将 [`BACKEND`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS-BACKEND) 设置为你的后端类的 Python 导入路径，并将 [`OPTIONS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS-OPTIONS) 设置为你的后端所支持的任何 `__init__()` 关键字参数。

自定义邮件后端应子类化位于 `django.core.mail.backends.base` 模块中的 `BaseEmailBackend`。自定义邮件后端必须实现 `send_messages(email_messages)` 方法。该方法接收一个由 [`EmailMessage`](#django.core.mail.EmailMessage) 实例组成的列表，并返回成功投递的邮件数量。如果你的后端有持久会话或连接的概念，还应实现 `open()` 和 `close()` 方法。可参考 `smtp.EmailBackend` 的实现。

### 获取邮件后端实例

`django.core.mail` 中的 `mailers` 工厂返回邮件后端的实例。

**mailers**

Django 6.1 中的新增功能。

你可以通过一个类似字典的对象访问 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 配置中配置的邮件发送器：`django.core.mail.mailers`：

```pycon
>>> from django.core.mail import mailers
>>> mailers["notifications"]
```

如果指定的键未定义，将抛出 `MailerDoesNotExist` 错误。其他配置问题将抛出 `InvalidMailer` 错误。

**mailers.default**

Django 6.1 中的新增功能。

作为快捷方式，可以通过 `django.core.mail.mailers.default` 访问默认邮件发送器：

```pycon
>>> from django.core.mail import mailers
>>> mailers.default
```

这等价于 `mailers["default"]`。如果未配置默认邮件发送器，将抛出 `MailerDoesNotExist` 错误。

自 6.1 版起弃用：如果未定义 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 配置，`mailers.default` 将根据已弃用的 [`EMAIL_BACKEND`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_BACKEND) 及相关配置创建一个邮件后端实例。这为 Django 6.0 及更早版本提供了向后兼容支持。

此行为（以及这些配置）将在 Django 2028 中移除。

**get_connection(*backend=None*, ***, *fail_silently=False*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/mail/__init__.py#L73)**

已弃用的 `django.core.mail.get_connection()` 函数创建并返回邮件后端的实例。其行为取决于 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 配置以及函数的调用方式。

如果*已*定义 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 配置：

- 不带参数调用 `get_connection()` 将返回 [`mailers.default`](#django.core.mail.mailers.default)。
- 仅使用 `fail_silently` 或其他关键字参数调用 `get_connection(...)`，将创建 `MAILERS["default"]` 的实例，并把所有关键字添加到默认邮件发送器的 [`OPTIONS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS-OPTIONS) 中。
- 使用后端导入路径调用 `get_connection(backend, ...)` 将引发错误。

如果*未*定义 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 配置：

- 不带参数调用 `get_connection()` 将返回 [`EMAIL_BACKEND`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-EMAIL_BACKEND) 中指定的邮件后端实例。
- 如果指定了 `backend` 参数，将实例化该后端的一个实例。
- 如果关键字参数 `fail_silently` 为 True，邮件发送过程中某些依赖后端的异常将被静默忽略。
- 所有其他关键字参数都直接传递给邮件后端的构造函数。

自 6.0 版起弃用：将 `fail_silently` 作为位置参数传递的做法已弃用。

自 6.1 版起弃用：`get_connection()` 已弃用，并将在 Django 7.0 中移除。请改用 [`mailers[alias]`](#django.core.mail.mailers)。迁移建议见[替代 get_connection() 和 connection 参数](https://docs.djangoproject.com/en/6.1/howto/mailers-migration/#migrating-to-mailers-get-connection)。

### 邮件后端 API

邮件后端类的实例具有以下方法：

- `open()` 实例化一个长生命周期的邮件发送连接。
- `close()` 关闭当前的邮件发送连接。
- `send_messages(email_messages)` 发送一个由 [`EmailMessage`](#django.core.mail.EmailMessage) 对象组成的列表。如果连接尚未打开，此调用会隐式打开连接，并在之后再关闭连接。如果连接已经打开，则在邮件发送完成后保持打开状态。

后端实例也可以用作上下文管理器，它会在需要时自动调用 `open()` 和 `close()`。示例见[高效地发送大量消息](#topics-sending-multiple-emails)。

## 为开发配置电子邮件

有些时候你根本不想让 Django 发送邮件。例如，在开发网站时，你大概不想发出成千上万封邮件——但你可能想验证邮件会在正确的条件下发送给正确的人，以及这些邮件会包含正确的内容。

为本地开发配置邮件最简单的方式是使用[控制台](#topic-email-console-backend)邮件后端。此后端把所有邮件重定向到 `stdout`，让你可以检查邮件的内容。

[文件](#topic-email-file-backend)邮件后端在开发期间也很有用——此后端把每个 SMTP 连接的内容转储到一个文件中，你可以随时查看。

另一种做法是使用一个模拟的 SMTP 服务器，它在本地接收邮件并显示在终端上，但实际上不发送任何内容。[aiosmtpd](https://pypi.org/project/aiosmtpd/) 包提供了实现这一目的的方式：

```bash
python -m pip install "aiosmtpd >= 1.4.5"

python -m aiosmtpd -n -l localhost:8025
```

此命令会启动一个最小的 SMTP 服务器，监听 localhost 的 8025 端口。该服务器会把所有邮件头和邮件正文打印到标准输出。你只需相应地设置 SMTP 后端的 `"host"` 和 `"port"` 两项 [`OPTIONS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS-OPTIONS)。关于 SMTP 服务器选项更详细的讨论，参见 [aiosmtpd](https://aiosmtpd.readthedocs.io/en/latest/) 模块的文档。

关于在应用程序中对发送邮件进行单元测试的信息，参见测试文档中的[电子邮件服务](../testing/tools/index.md#topics-testing-email)一节。
