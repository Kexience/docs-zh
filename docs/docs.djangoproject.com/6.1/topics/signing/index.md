---
source_url: https://docs.djangoproject.com/en/6.1/topics/signing/
source_hash: sha256:7bc48edd4e94f50eaa2da5cc74d52c2f455de24bdfc4754cdce8beb441681e92
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 密码学签名

Web 应用安全的一条黄金法则是：永远不要信任来自不可信来源的数据。有时，通过不可信的中转来传递数据却可能很有用。经过密码学签名的值可以安全地通过不可信渠道传递，并且可以确信任何篡改都会被检测出来。

Django 既提供了用于签名值的底层 API，也提供了用于设置和读取签名 cookie 的高层 API，后者是 Web 应用中签名最常见的用途之一。

你还会发现签名在以下场景中也很有用：

- 生成“恢复我的账户”URL，发送给忘记了自己密码的用户。
- 确保存储在隐藏表单字段中的数据未被篡改。
- 生成一次性秘密 URL，用于临时访问受保护的资源，例如用户已付费的可下载文件。

## 保护 `SECRET_KEY` 和 `SECRET_KEY_FALLBACKS`

当你使用 [`startproject`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-startproject) 创建一个新的 Django 项目时，`settings.py` 文件会被自动生成，并获得一个随机的 [`SECRET_KEY`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECRET_KEY) 值。这个值就是保护签名数据的关键 —— 你务必保证它的安全，否则攻击者可以用它生成自己的签名值。

[`SECRET_KEY_FALLBACKS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECRET_KEY_FALLBACKS) 可用于轮换密钥。这些值不会用来对数据签名，但如果指定了，它们会被用来验证签名数据，因此也必须妥善保管。

## 使用底层 API

Django 的签名方法位于 `django.core.signing` 模块中。要对值签名，首先实例化一个 `Signer` 实例：

```pycon
>>> from django.core.signing import Signer
>>> signer = Signer()
>>> value = signer.sign("My string")
>>> value
'My string:v9G-nxfz3iQGTXrePqYPlGvH79WTcIgj1QIQSUODTW0'
```

签名会以冒号分隔，追加到字符串末尾。你可以使用 `unsign` 方法取回原始值：

```pycon
>>> original = signer.unsign(value)
>>> original
'My string'
```

如果你向 `sign` 传入非字符串值，该值会在签名之前被强制转换为字符串，而 `unsign` 的结果会给你那个字符串值：

```pycon
>>> signed = signer.sign(2.5)
>>> original = signer.unsign(signed)
>>> original
'2.5'
```

如果你希望保护列表、元组或字典，可以使用 `sign_object()` 和 `unsign_object()` 方法：

```pycon
>>> signed_obj = signer.sign_object({"message": "Hello!"})
>>> signed_obj
'eyJtZXNzYWdlIjoiSGVsbG8hIn0:bzb48DBkB-bwLaCnUVB75r5VAPUEpzWJPrTb80JMIXM'
>>> obj = signer.unsign_object(signed_obj)
>>> obj
{'message': 'Hello!'}
```

参见 [保护复杂数据结构](#signing-complex-data) 了解更多细节。

如果签名或值以任何方式被改动，都会引发 `django.core.signing.BadSignature` 异常：

```pycon
>>> from django.core import signing
>>> value += "m"
>>> try:
...     original = signer.unsign(value)
... except signing.BadSignature:
...     print("Tampering detected!")
...
```

默认情况下，`Signer` 类使用 [`SECRET_KEY`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECRET_KEY) 配置来生成签名。你可以通过向 `Signer` 构造函数传入另一个密钥来使用它：

```pycon
>>> signer = Signer(key="my-other-secret")
>>> value = signer.sign("My string")
>>> value
'My string:o3DrrsT6JRB73t-HDymfDNbTSxfMlom2d8TiUlb1hWY'
```

**class Signer(***, *key=None*, *sep=':'*, *salt=None*, *algorithm=None*, *fallback_keys=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/signing.py#L217)**

返回一个签名器，它使用 `key` 生成签名，使用 `sep` 分隔值。`sep` 不能出现在 [**URL 安全的 base64 字母表**](https://datatracker.ietf.org/doc/html/rfc4648.html#section-5) 中。该字母表包含字母数字字符、连字符和下划线。`algorithm` 必须是 [`hashlib`](https://docs.python.org/3/library/hashlib.html#module-hashlib) 支持的算法，默认为 `'sha256'`。`fallback_keys` 是一个额外的值列表，用于验证签名数据，默认为 [`SECRET_KEY_FALLBACKS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECRET_KEY_FALLBACKS)。

### 使用 `salt` 参数

如果你不希望某个特定字符串的每次出现都拥有相同的签名哈希，可以使用 `Signer` 类可选的 `salt` 参数。使用 salt 会用 salt 和你的 [`SECRET_KEY`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECRET_KEY) 一起为签名哈希函数提供种子：

```pycon
>>> signer = Signer()
>>> signer.sign("My string")
'My string:v9G-nxfz3iQGTXrePqYPlGvH79WTcIgj1QIQSUODTW0'
>>> signer.sign_object({"message": "Hello!"})
'eyJtZXNzYWdlIjoiSGVsbG8hIn0:bzb48DBkB-bwLaCnUVB75r5VAPUEpzWJPrTb80JMIXM'
>>> signer = Signer(salt="extra")
>>> signer.sign("My string")
'My string:YMD-FR6rof3heDkFRffdmG4pXbAZSOtb-aQxg3vmmfc'
>>> signer.unsign("My string:YMD-FR6rof3heDkFRffdmG4pXbAZSOtb-aQxg3vmmfc")
'My string'
>>> signer.sign_object({"message": "Hello!"})
'eyJtZXNzYWdlIjoiSGVsbG8hIn0:-UWSLCE-oUAHzhkHviYz3SOZYBjFKllEOyVZNuUtM-I'
>>> signer.unsign_object(
...     "eyJtZXNzYWdlIjoiSGVsbG8hIn0:-UWSLCE-oUAHzhkHviYz3SOZYBjFKllEOyVZNuUtM-I"
... )
{'message': 'Hello!'}
```

这样使用 salt 会把不同的签名放入不同的命名空间。来自某个命名空间（某个特定的 salt 值）的签名，不能用来在另一个使用不同 salt 配置的命名空间中验证相同的明文字符串。其结果就是防止攻击者把代码某一处生成的签名字符串，作为另一处使用不同 salt 生成（并验证）签名的代码的输入。

与你的 [`SECRET_KEY`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECRET_KEY) 不同，salt 参数不需要保密。

### 验证带时间戳的值

`TimestampSigner` 是 [`Signer`](#django.core.signing.Signer) 的子类，它会给值追加一个带签名的时间戳。这样你就可以确认某个签名值是在指定时间段内创建的：

```pycon
>>> from datetime import timedelta
>>> from django.core.signing import TimestampSigner
>>> signer = TimestampSigner()
>>> value = signer.sign("hello")
>>> value
'hello:1stLqR:_rvr4oXCgT4HyfwjXaU39QvTnuNuUthFRCzNOy4Hqt0'
>>> signer.unsign(value)
'hello'
>>> signer.unsign(value, max_age=10)
SignatureExpired: Signature age 15.5289158821 > 10 seconds
>>> signer.unsign(value, max_age=20)
'hello'
>>> signer.unsign(value, max_age=timedelta(seconds=20))
'hello'
```

**class TimestampSigner(***, *key=None*, *sep=':'*, *salt=None*, *algorithm='sha256'*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/signing.py#L294)**

**sign(*value*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/signing.py#L298)**

对 `value` 签名，并给它追加当前时间戳。

**unsign(*value*, *max_age=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/signing.py#L302)**

检查 `value` 是否是在 `max_age` 秒之内签名的，否则引发 `SignatureExpired`。`max_age` 参数可以接受整数或 [`datetime.timedelta`](https://docs.python.org/3/library/datetime.html#datetime.timedelta) 对象。

**sign_object(*obj*, *serializer=JSONSerializer*, *compress=False*)**

对复杂数据结构（例如列表、元组或字典）进行编码、可选的压缩、追加当前时间戳并签名。

**unsign_object(*signed_obj*, *serializer=JSONSerializer*, *max_age=None*)**

检查 `signed_obj` 是否是在 `max_age` 秒之内签名的，否则引发 `SignatureExpired`。`max_age` 参数可以接受整数或 [`datetime.timedelta`](https://docs.python.org/3/library/datetime.html#datetime.timedelta) 对象。

### 保护复杂数据结构

如果你希望保护列表、元组或字典，可以使用 `Signer.sign_object()` 和 `unsign_object()` 方法，或者签名模块的 `dumps()` 或 `loads()` 函数（它们是 `TimestampSigner(salt='django.core.signing').sign_object()/unsign_object()` 的快捷方式）。它们在底层使用 JSON 序列化。JSON 可以确保即使你的 [`SECRET_KEY`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECRET_KEY) 被盗，攻击者也无法利用 pickle 格式执行任意命令：

```pycon
>>> from django.core import signing
>>> signer = signing.TimestampSigner()
>>> value = signer.sign_object({"foo": "bar"})
>>> value
'eyJmb28iOiJiYXIifQ:1stLrZ:_QiOBHafwucBF9FyAr54qEs84ZO1UdsO1XiTJCvvdno'
>>> signer.unsign_object(value)
{'foo': 'bar'}
>>> value = signing.dumps({"foo": "bar"})
>>> value
'eyJmb28iOiJiYXIifQ:1stLsC:JItq2ZVjmAK6ivrWI-v1Gk1QVf2hOF52oaEqhZHca7I'
>>> signing.loads(value)
{'foo': 'bar'}
```

由于 JSON 的特性（列表和元组之间没有原生区分），如果你传入元组，从 `signing.loads(object)` 得到的会是列表：

```pycon
>>> from django.core import signing
>>> value = signing.dumps(("a", "b", "c"))
>>> signing.loads(value)
['a', 'b', 'c']
```

**dumps(*obj*, *key=None*, *salt='django.core.signing'*, *serializer=JSONSerializer*, *compress=False*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/signing.py#L171)**

返回 URL 安全的、带签名的 base64 压缩 JSON 字符串。序列化后的对象使用 [`TimestampSigner`](#django.core.signing.TimestampSigner) 签名。

**loads(*string*, *key=None*, *salt='django.core.signing'*, *serializer=JSONSerializer*, *max_age=None*, *fallback_keys=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/signing.py#L195)**

`dumps()` 的反向操作，如果签名验证失败则引发 `BadSignature`。如果给出了 `max_age`（以秒为单位），则会检查它。
