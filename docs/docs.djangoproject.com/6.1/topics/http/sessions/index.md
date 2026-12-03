---
source_url: https://docs.djangoproject.com/en/6.1/topics/http/sessions/
source_hash: sha256:a8fbac05d4af4ff73fa0dfc8b38acbaeb65856fdb9ef19bff10e25e98a0b012d
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 如何使用会话

Django 完全支持匿名会话。会话框架让你可以按站点访客为单位存储和获取任意数据。它把数据存储在服务端，并抽象出 cookie 的发送与接收。cookie 中包含的是会话 ID——而不是数据本身（除非你使用的是[基于 cookie 的后端](#cookie-session-backend)）。

## 启用会话

会话是通过一段[中间件](https://docs.djangoproject.com/en/6.1/ref/middleware/)实现的。

要启用会话功能，请做以下事情：

- 编辑 [`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE) 配置，确保它包含 `'django.contrib.sessions.middleware.SessionMiddleware'`。由 `django-admin startproject` 创建的默认 `settings.py` 已启用 `SessionMiddleware`。

如果你不想使用会话，不妨把 `SessionMiddleware` 这一行从 [`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE) 中移除，并把 `'django.contrib.sessions'` 从 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 中移除。这会为你节省一点开销。

## 配置会话引擎

默认情况下，Django 把会话存储在你的数据库中（使用模型 `django.contrib.sessions.models.Session`）。虽然这很方便，但在某些部署环境下，把会话数据存储在别处会更快，因此 Django 可以配置为把会话数据存储在你的文件系统上或缓存中。

### 使用基于数据库的会话

如果你想使用基于数据库的会话，需要在 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 配置中添加 `'django.contrib.sessions'`。

配置好你的安装之后，运行 `manage.py migrate` 来安装存储会话数据的那张数据库表。

### 使用缓存会话

为了更好的性能，你可能想使用基于缓存的会话后端。

要使用 Django 的缓存系统存储会话数据，你首先需要确保已经配置好缓存；细节见[缓存文档](../../cache/index.md)。

> **警告**
>
> 只有在你使用 Memcached 或 Redis 缓存后端时才应当使用基于缓存的会话。本地内存缓存后端保留数据的时间不够长，不是好选择；而且直接使用文件或数据库会话，比把所有数据都经由文件缓存或数据库缓存后端传输更快。此外，本地内存缓存后端不是多进程安全的，因此很可能不适合生产环境。

如果你在 [`CACHES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES) 中定义了多个缓存，Django 会使用默认缓存。要使用另一个缓存，把 [`SESSION_CACHE_ALIAS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_CACHE_ALIAS) 设为那个缓存的名字。

缓存配置好之后，你需要在基于数据库的缓存与非持久化缓存之间做选择。

带缓存的数据库后端（`cached_db`）使用写穿式（write-through）缓存——会话写入会按顺序同时应用到数据库和缓存。如果写入缓存失败，异常会被处理并记录到[会话日志器](https://docs.djangoproject.com/en/6.1/ref/logging/#django-contrib-sessions-logger)，以免原本成功的写操作失败。

会话读取使用缓存，若数据已从缓存中被逐出则使用数据库。要使用这个后端，把 [`SESSION_ENGINE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_ENGINE) 设为 `"django.contrib.sessions.backends.cached_db"`，并按照[使用基于数据库的会话](#using-database-backed-sessions)的配置说明操作。

缓存后端（`cache`）只把会话数据存储在你的缓存中。这更快，因为它避免了数据库持久化，但你必须考虑缓存数据被逐出时会发生什么。如果缓存填满或缓存服务器重启，就可能发生逐出，这意味着会话数据会丢失，包括把用户登出。要使用这个后端，把 [`SESSION_ENGINE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_ENGINE) 设为 `"django.contrib.sessions.backends.cache"`。

通过使用持久化缓存（例如经过适当配置的 Redis），可以让缓存后端变得持久。但除非你确定缓存的持久化配置足够，否则还是选择带缓存的数据库后端。这可以避免生产环境中数据存储不可靠所导致的边界情况。

### 使用基于文件的会话

要使用基于文件的会话，把 [`SESSION_ENGINE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_ENGINE) 配置设为 `"django.contrib.sessions.backends.file"`。

你可能还想设置 [`SESSION_FILE_PATH`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_FILE_PATH) 配置（它默认取 `tempfile.gettempdir()` 的输出，很可能是 `/tmp`），以控制 Django 存储会话文件的位置。务必检查你的 web 服务器是否有权限读写该位置。

### 使用基于 cookie 的会话

要使用基于 cookie 的会话，把 [`SESSION_ENGINE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_ENGINE) 配置设为 `"django.contrib.sessions.backends.signed_cookies"`。会话数据将使用 Django 的[密码学签名](../../signing/index.md)工具和 [`SECRET_KEY`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECRET_KEY) 配置来存储。

> **注意**
>
> 建议让 [`SESSION_COOKIE_HTTPONLY`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_COOKIE_HTTPONLY) 配置保持为 `True`，以防 JavaScript 访问所存储的数据。

> **警告**
>
> **会话数据经过签名但未加密**
>
> 使用 cookie 后端时，会话数据可以被客户端读取。
>
> 使用 MAC（消息认证码）来保护数据不被客户端更改，因此会话数据在被篡改时会被判为无效。如果存储 cookie 的客户端（例如用户的浏览器）无法存下整个会话 cookie 而丢弃了数据，同样会导致失效。即使 Django 压缩了数据，仍然完全可能超出每个 cookie [**常见的 4096 字节上限**](https://datatracker.ietf.org/doc/html/rfc2965.html#section-5.3)。
>
> **没有新鲜性保证**
>
> 另请注意，虽然 MAC 可以保证数据的真实性（数据由你的站点生成，而不是别人），以及数据的完整性（数据全都在且正确），但它无法保证新鲜性，也就是说无法保证发回给你的确实是你最后一次发给客户端的内容。这意味着对于会话数据的某些用途，cookie 后端可能让你面临[重放攻击](https://en.wikipedia.org/wiki/Replay_attack)。与其他会话后端不同——它们在服务端记录每个会话，并在用户登出时使其失效——基于 cookie 的会话在用户登出时不会失效。因此，如果攻击者窃取了用户的 cookie，即使该用户登出，他们也能用那个 cookie 以该用户身份登录。只有当 cookie 比你设置的 [`SESSION_COOKIE_AGE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_COOKIE_AGE) 更旧时，它才会被视为“过期”。
>
> **性能**
>
> 最后，cookie 的大小会影响你站点的速度。

## 在视图中使用会话

当 `SessionMiddleware` 被启用时，每个 [`HttpRequest`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest) 对象——即任何 Django 视图函数的第一个参数——都会有一个 `session` 属性，它是一个类字典对象。

你可以在视图中的任何时刻读取 `request.session` 并写入其中。你可以多次修改它。

**class backends.base.SessionBase**

这是所有会话对象的基类。它具备以下标准字典方法：

**__getitem__(*key*)**

示例：`fav_color = request.session['fav_color']`

**__setitem__(*key*, *value*)**

示例：`request.session['fav_color'] = 'blue'`

**__delitem__(*key*)**

示例：`del request.session['fav_color']`。如果给定的 `key` 尚未存在于会话中，则抛出 `KeyError`。

**__contains__(*key*)**

示例：`'fav_color' in request.session`

**__bool__()**

Django 6.1 中的新功能。

返回 [`is_empty()`](#django.contrib.sessions.backends.base.SessionBase.is_empty) 的取反结果。这样可以检查会话是否有数据：

```python
if request.session:
    # Session has data or a key
    pass
```

**get(*key*, *default=None*)**

**aget(*key*, *default=None*)**

*异步版本*：`aget()`

示例：`fav_color = request.session.get('fav_color', 'red')`

**aset(*key*, *value*)**

示例：`await request.session.aset('fav_color', 'red')`

**update(*dict*)**

**aupdate(*dict*)**

*异步版本*：`aupdate()`

示例：`request.session.update({'fav_color': 'red'})`

**pop(*key*, *default=__not_given*)**

**apop(*key*, *default=__not_given*)**

*异步版本*：`apop()`

示例：`fav_color = request.session.pop('fav_color', 'blue')`

**keys()**

**akeys()**

*异步版本*：`akeys()`

**values()**

**avalues()**

*异步版本*：`avalues()`

**has_key(*key*)**

**ahas_key(*key*)**

*异步版本*：`ahas_key()`

**items()**

**aitems()**

*异步版本*：`aitems()`

**setdefault()**

**asetdefault()**

*异步版本*：`asetdefault()`

**clear()**

它还有以下方法：

**flush()**

**aflush()**

*异步版本*：`aflush()`

从会话中删除当前会话数据，并删除会话 cookie。如果你想确保之前的会话数据无法再从用户的浏览器中访问，就使用它（例如，[`django.contrib.auth.logout()`](../../auth/default/index.md#django.contrib.auth.logout) 函数就会调用它）。

**is_empty()**

如果会话没有任何键且为空，则返回 `True`。

**set_test_cookie()**

**aset_test_cookie()**

*异步版本*：`aset_test_cookie()`

设置一个测试 cookie，以判断用户的浏览器是否支持 cookie。由于 cookie 的工作方式，你必须等到用户的下一次页面请求才能测试这一点。更多信息请参见下文的[设置测试 cookie](#setting-test-cookies)。

**test_cookie_worked()**

**atest_cookie_worked()**

*异步版本*：`atest_cookie_worked()`

根据用户的浏览器是否接受了测试 cookie，返回 `True` 或 `False`。由于 cookie 的工作方式，你必须在之前另一次独立的页面请求中调用 `set_test_cookie()` 或 `aset_test_cookie()`。更多信息请参见下文的[设置测试 cookie](#setting-test-cookies)。

**delete_test_cookie()**

**adelete_test_cookie()**

*异步版本*：`adelete_test_cookie()`

删除测试 cookie。用它来清理你留下的痕迹。

**get_session_cookie_age()**

返回 [`SESSION_COOKIE_AGE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_COOKIE_AGE) 配置项的值。可以在自定义的会话后端中覆盖它。

**set_expiry(*value*)**

**aset_expiry(*value*)**

*异步版本*：`aset_expiry()`

设置会话的过期时间。你可以传入多种不同的值：

- 如果 `value` 是整数，会话将在这么多秒的不活动后过期。例如，调用 `request.session.set_expiry(300)` 会让会话在 5 分钟后过期。
- 如果 `value` 是 `datetime` 或 `timedelta` 对象，会话将在那个具体的日期/时间过期。
- 如果 `value` 是 `0`，用户关闭 Web 浏览器时会话 cookie 就会过期。
- 如果 `value` 是 `None`，会话将恢复使用全局的会话过期策略。

读取会话不算作过期意义上的活动。会话过期时间是根据会话最后一次被*修改*的时间计算的。

**get_expiry_age()**

**aget_expiry_age()**

*异步版本*：`aget_expiry_age()`

返回会话过期前的秒数。对于没有自定义过期时间的会话（或设置为浏览器关闭时过期的会话），该值等于 [`SESSION_COOKIE_AGE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_COOKIE_AGE)。

该函数接受两个可选的关键字参数：

- `modification`：会话的最后修改时间，为 [`datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime) 对象。默认为当前时间。
- `expiry`：会话的过期信息，为 [`datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime) 对象、[`int`](https://docs.python.org/3/builtins/functions.html#int)（以秒为单位）或 `None`。如果存在，则默认为由 [`set_expiry()`](#django.contrib.sessions.backends.base.SessionBase.set_expiry)/[`aset_expiry()`](#django.contrib.sessions.backends.base.SessionBase.aset_expiry) 存储在会话中的值，否则为 `None`。

> **注意**
>
> 会话后端在保存会话时会使用该方法来确定以秒为单位的会话过期时长。它实际上并不打算在该场景之外使用。
>
> 特别地，虽然**只有**当你拥有正确的 `modification` 值**并且** `expiry` 被设置为 `datetime` 对象时，**才**能确定会话的剩余寿命，但在你确实拥有 `modification` 值的情况下，手动计算过期时间更为直接：
>
> ```python
> expires_at = modification + timedelta(seconds=settings.SESSION_COOKIE_AGE)
> ```

**get_expiry_date()**

**aget_expiry_date()**

*异步版本*：`aget_expiry_date()`

返回该会话过期的日期。对于没有自定义过期时间的会话（或设置为浏览器关闭时过期的会话），该值等于从当前时刻起 [`SESSION_COOKIE_AGE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_COOKIE_AGE) 秒后的日期。

该函数接受与 [`get_expiry_age()`](#django.contrib.sessions.backends.base.SessionBase.get_expiry_age) 相同的关键字参数，并且关于用法的类似注意事项同样适用。

**get_expire_at_browser_close()**

**aget_expire_at_browser_close()**

*异步版本*：`aget_expire_at_browser_close()`

根据用户关闭 Web 浏览器时会话 cookie 是否会过期，返回 `True` 或 `False`。

**clear_expired()**

**aclear_expired()**

*异步版本*：`aclear_expired()`

从会话存储中删除已过期的会话。这个类方法由 [`clearsessions`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-clearsessions) 调用。

**cycle_key()**

**acycle_key()**

*异步版本*：`acycle_key()`

在保留当前会话数据的同时创建一个新的会话键。[`django.contrib.auth.login()`](../../auth/default/index.md#django.contrib.auth.login) 会调用该方法来缓解会话固定攻击。

### 会话序列化

默认情况下，Django 使用 JSON 序列化会话数据。你可以使用 [`SESSION_SERIALIZER`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_SERIALIZER) 配置项自定义会话序列化格式。即使存在[编写你自己的序列化器](#custom-serializers)中描述的注意事项，我们仍强烈建议坚持使用 JSON 序列化，*尤其是当你使用 cookie 后端时*。

例如，如果你使用 [`pickle`](https://docs.python.org/3/library/pickle.html#module-pickle) 序列化会话数据，下面是一个攻击场景。如果你使用[签名 cookie 会话后端](#cookie-session-backend)，并且攻击者知道 [`SECRET_KEY`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECRET_KEY)（或 [`SECRET_KEY_FALLBACKS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECRET_KEY_FALLBACKS) 中的任何密钥）（Django 中并不存在会导致它泄露的固有漏洞），那么攻击者就可以在自己的会话中插入一个字符串，该字符串在被反序列化时会在服务器上执行任意代码。这样做的技术很简单，而且可以轻易在互联网上找到。尽管 cookie 会话存储会对存储在 cookie 中的数据进行签名以防止篡改，但 [`SECRET_KEY`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECRET_KEY) 一旦泄露，就会立即升级为远程代码执行漏洞。

#### 内置序列化器

**class serializers.JSONSerializer**

对 [`django.core.signing`](../../signing/index.md#module-django.core.signing) 中 JSON 序列化器的封装。只能序列化基本数据类型。

此外，由于 JSON 只支持字符串键，请注意在 `request.session` 中使用非字符串键不会按预期工作：

```pycon
>>> # initial assignment
>>> request.session[0] = "bar"
>>> # subsequent requests following serialization & deserialization
>>> # of session data
>>> request.session[0]  # KeyError
>>> request.session["0"]
'bar'
```

同样，无法用 JSON 编码的数据（例如 `'\xd9'` 这样的非 UTF-8 字节，它会抛出 [`UnicodeDecodeError`](https://docs.python.org/3/builtins/exceptions.html#UnicodeDecodeError)）也无法存储。

关于 JSON 序列化局限性的更多细节，请参见[编写你自己的序列化器](#custom-serializers)一节。

#### 编写你自己的序列化器

请注意，[`JSONSerializer`](#django.contrib.sessions.serializers.JSONSerializer) 无法处理任意的 Python 数据类型。通常情况下，便利性与安全性之间需要权衡。如果你希望在以 JSON 为后端的会话中存储更高级的数据类型（包括 `datetime` 和 `Decimal`），你需要编写自定义序列化器（或者在把这类值存入 `request.session` 之前先将其转换为可 JSON 序列化的对象）。虽然序列化这些值通常很直接（[`DjangoJSONEncoder`](../../serialization/index.md#django.core.serializers.json.DjangoJSONEncoder) 可能会有帮助），但编写一个能可靠地取回你放进去的相同内容的解码器则更加脆弱。例如，你可能会返回一个 `datetime`，而它实际上只是一个恰好采用你为 `datetime` 选定格式的字符串。

你的序列化器类必须实现两个方法，`dumps(self, obj)` 和 `loads(self, data)`，分别用于序列化和反序列化会话数据字典。

### 会话对象使用准则

- 在 `request.session` 上使用普通的 Python 字符串作为字典键。这更多是一种约定，而不是严格的规则。
- 以下划线开头的会话字典键由 Django 保留供内部使用。
- 不要用新对象覆盖 `request.session`，也不要访问或设置它的属性。把它当作 Python 字典来使用。

### 示例

这个简单的视图在用户发表评论后把 `has_commented` 变量设为 `True`。它不允许用户发表超过一条评论：

```python
def post_comment(request, new_comment):
    if request.session.get("has_commented", False):
        return HttpResponse("You've already commented.")
    c = comments.Comment(comment=new_comment)
    c.save()
    request.session["has_commented"] = True
    return HttpResponse("Thanks for your comment!")
```

这个简单的视图登录站点的“成员”：

```python
def login(request):
    m = Member.objects.get(username=request.POST["username"])
    if m.check_password(request.POST["password"]):
        request.session["member_id"] = m.id
        return HttpResponse("You're logged in.")
    else:
        return HttpResponse("Your username and password didn't match.")
```

……而这一个则根据上面的 `login()` 让成员登出：

```python
def logout(request):
    try:
        del request.session["member_id"]
    except KeyError:
        pass
    return HttpResponse("You're logged out.")
```

标准的 [`django.contrib.auth.logout()`](../../auth/default/index.md#django.contrib.auth.logout) 函数实际上比这做得更多，以防止无意的数据泄露。它会调用 `request.session` 的 [`flush()`](#django.contrib.sessions.backends.base.SessionBase.flush) 方法。我们在这里使用这个示例是为了演示如何使用会话对象，而不是作为完整的 `logout()` 实现。

## 设置测试 cookie

为方便起见，Django 提供了一种方法来测试用户的浏览器是否接受 cookie。在某个视图中调用 `request.session` 的 [`set_test_cookie()`](#django.contrib.sessions.backends.base.SessionBase.set_test_cookie) 方法，并在随后的另一个视图中调用 [`test_cookie_worked()`](#django.contrib.sessions.backends.base.SessionBase.test_cookie_worked)——而不是在同一次视图调用中。

`set_test_cookie()` 与 `test_cookie_worked()` 之间这种别扭的拆分是 cookie 的工作方式所必需的。当你设置一个 cookie 时，在浏览器发出下一次请求之前，你实际上无法判断浏览器是否接受了它。

用 [`delete_test_cookie()`](#django.contrib.sessions.backends.base.SessionBase.delete_test_cookie) 清理你留下的痕迹是个好习惯。请在确认测试 cookie 生效之后再这么做。

以下是一个典型的用法示例：

```python
from django.http import HttpResponse
from django.shortcuts import render

def login(request):
    if request.method == "POST":
        if request.session.test_cookie_worked():
            request.session.delete_test_cookie()
            return HttpResponse("You're logged in.")
        else:
            return HttpResponse("Please enable cookies and try again.")
    request.session.set_test_cookie()
    return render(request, "foo/login_form.html")
```

## 在视图之外使用会话

> **注意**
>
> 本节中的示例直接从 `django.contrib.sessions.backends.db` 后端导入 `SessionStore` 对象。在你自己的代码中，你应该考虑如下所示，从 [`SESSION_ENGINE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_ENGINE) 指定的会话引擎中导入 `SessionStore`：
>
> ```pycon
> >>> from importlib import import_module
> >>> from django.conf import settings
> >>> SessionStore = import_module(settings.SESSION_ENGINE).SessionStore
> ```

有一套 API 可用于在视图之外操作会话数据：

```pycon
>>> from django.contrib.sessions.backends.db import SessionStore
>>> s = SessionStore()
>>> # stored as seconds since epoch since datetimes are not serializable in JSON.
>>> s["last_login"] = 1376587691
>>> s.create()
>>> s.session_key
'2b1189a188b44ad18c35e113ac6ceead'
>>> s = SessionStore(session_key="2b1189a188b44ad18c35e113ac6ceead")
>>> s["last_login"]
1376587691
```

`SessionStore.create()` 用于创建新会话（即不从会话存储中加载、且 `session_key=None` 的会话）。`save()` 用于保存已有会话（即从会话存储中加载的会话）。对一个新会话调用 `save()` 也可能奏效，但有小概率生成一个与现有键冲突的 `session_key`。`create()` 会调用 `save()` 并循环，直到生成一个未被使用的 `session_key`。

如果你使用 `django.contrib.sessions.backends.db` 后端，每个会话都是一个普通的 Django 模型。`Session` 模型定义在 [django/contrib/sessions/models.py](https://github.com/django/django/blob/main/django/contrib/sessions/models.py) 中。由于它是普通模型，你可以使用常规的 Django 数据库 API 访问会话：

```pycon
>>> from django.contrib.sessions.models import Session
>>> s = Session.objects.get(pk="2b1189a188b44ad18c35e113ac6ceead")
>>> s.expire_date
datetime.datetime(2005, 8, 20, 13, 35, 12)
```

请注意，你需要调用 [`get_decoded()`](#django.contrib.sessions.base_session.AbstractBaseSession.get_decoded) 来获取会话字典。这是必需的，因为该字典是以编码格式存储的：

```pycon
>>> s.session_data
'KGRwMQpTJ19hdXRoX3VzZXJfaWQnCnAyCkkxCnMuMTExY2ZjODI2Yj...'
>>> s.get_decoded()
{'user_id': 42}
```

## 会话何时被保存

默认情况下，Django 只有在会话被修改时（即它的任何字典值被赋值或删除时）才会保存到会话数据库：

```python
# Session is modified.
request.session["foo"] = "bar"

# Session is modified.
del request.session["foo"]

# Session is modified.
request.session["foo"] = {}

# Gotcha: Session is NOT modified, because this alters
# request.session['foo'] instead of request.session.
request.session["foo"]["bar"] = "baz"
```

在上例的最后一种情况下，我们可以通过设置会话对象上的 `modified` 属性，明确告诉会话对象它已被修改：

```python
request.session.modified = True
```

要改变这一默认行为，请将 [`SESSION_SAVE_EVERY_REQUEST`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_SAVE_EVERY_REQUEST) 配置项设为 `True`。当设为 `True` 时，Django 会在每一次请求时都把会话保存到数据库。

请注意，只有在会话被创建或修改时才会发送会话 cookie。如果 [`SESSION_SAVE_EVERY_REQUEST`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_SAVE_EVERY_REQUEST) 为 `True`，则每次请求都会发送会话 cookie。

同样，会话 cookie 的 `expires` 部分也会在每次发送会话 cookie 时更新。

如果响应的状态码是 500，则不会保存会话。

## 浏览器生命周期会话与持久会话

你可以用 [`SESSION_EXPIRE_AT_BROWSER_CLOSE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_EXPIRE_AT_BROWSER_CLOSE) 配置项控制会话框架使用浏览器生命周期会话还是持久会话。

默认情况下，[`SESSION_EXPIRE_AT_BROWSER_CLOSE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_EXPIRE_AT_BROWSER_CLOSE) 设置为 `False`，这意味着会话 cookie 会在用户的浏览器中存储 [`SESSION_COOKIE_AGE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_COOKIE_AGE) 那么长的时间。如果你不希望人们每次打开浏览器都要登录，就使用这个设置。

如果 [`SESSION_EXPIRE_AT_BROWSER_CLOSE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_EXPIRE_AT_BROWSER_CLOSE) 设为 `True`，Django 将使用浏览器生命周期 cookie——即用户一关闭浏览器就过期的 cookie。如果你希望人们每次打开浏览器都要登录，就使用这个设置。

该设置是一个全局默认值，可以按会话级别覆盖：如上文[在视图中使用会话](#using-sessions-in-views)所述，显式调用 `request.session` 的 [`set_expiry()`](#django.contrib.sessions.backends.base.SessionBase.set_expiry) 方法即可。

> **注意**
>
> 某些浏览器（例如 Chrome）提供的设置允许用户在关闭并重新打开浏览器后继续之前的浏览会话。在某些情况下，这会干扰 [`SESSION_EXPIRE_AT_BROWSER_CLOSE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_EXPIRE_AT_BROWSER_CLOSE) 设置，使会话在浏览器关闭时不会过期。在测试启用了 [`SESSION_EXPIRE_AT_BROWSER_CLOSE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_EXPIRE_AT_BROWSER_CLOSE) 设置的 Django 应用时，请留意这一点。

## 清理会话存储

随着用户在你的网站上创建新会话，会话数据会在会话存储中不断累积。如果你使用数据库后端，`django_session` 数据库表会不断增大。如果你使用文件后端，临时目录中的文件数量会不断增加。

要理解这个问题，可以想想数据库后端会发生什么。当用户登录时，Django 会向 `django_session` 数据库表中添加一行。每次会话数据变化时，Django 都会更新这一行。如果用户手动登出，Django 会删除这一行。但如果用户*没有*登出，这一行就永远不会被删除。文件后端也会发生类似的过程。

Django *不*提供过期会话的自动清理。因此，定期清理过期会话是你的职责。Django 为此提供了一个清理管理命令：[`clearsessions`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-clearsessions)。建议定期调用该命令，例如作为每日的 cron 任务。

请注意，缓存后端不存在这个问题，因为缓存会自动删除陈旧数据。cookie 后端也不存在，因为会话数据存储在用户的浏览器中。

## 配置

有几个 [Django 配置项](https://docs.djangoproject.com/en/6.1/ref/settings/#settings-sessions)可以让你控制会话行为：

- [`SESSION_CACHE_ALIAS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_CACHE_ALIAS)
- [`SESSION_COOKIE_AGE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_COOKIE_AGE)
- [`SESSION_COOKIE_DOMAIN`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_COOKIE_DOMAIN)
- [`SESSION_COOKIE_HTTPONLY`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_COOKIE_HTTPONLY)
- [`SESSION_COOKIE_NAME`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_COOKIE_NAME)
- [`SESSION_COOKIE_PATH`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_COOKIE_PATH)
- [`SESSION_COOKIE_SAMESITE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_COOKIE_SAMESITE)
- [`SESSION_COOKIE_SECURE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_COOKIE_SECURE)
- [`SESSION_ENGINE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_ENGINE)
- [`SESSION_EXPIRE_AT_BROWSER_CLOSE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_EXPIRE_AT_BROWSER_CLOSE)
- [`SESSION_FILE_PATH`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_FILE_PATH)
- [`SESSION_SAVE_EVERY_REQUEST`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_SAVE_EVERY_REQUEST)
- [`SESSION_SERIALIZER`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_SERIALIZER)

## 会话安全性

站点内的子域可以为整个域在客户端设置 cookie。如果允许不受信任用户控制的子域设置 cookie，就会使会话固定攻击成为可能。

例如，攻击者可以登录 `good.example.com` 并为其账户获得一个有效会话。如果攻击者控制着 `bad.example.com`，由于子域被允许在 `*.example.com` 上设置 cookie，他们就可以利用它把自己的会话键发送给你。当你访问 `good.example.com` 时，你会以攻击者的身份登录，并可能无意中把敏感的个人数据（例如信用卡信息）输入到攻击者的账户中。

另一种可能的攻击是：`good.example.com` 把它的 [`SESSION_COOKIE_DOMAIN`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_COOKIE_DOMAIN) 设置为 `"example.com"`，这会导致来自该站点的会话 cookie 被发送到 `bad.example.com`。

## 技术细节

- 在使用 [`JSONSerializer`](#django.contrib.sessions.serializers.JSONSerializer) 时，会话字典接受任何可被 [`json`](https://docs.python.org/3/library/json.html#module-json) 序列化的值。
- 会话数据存储在名为 `django_session` 的数据库表中。
- Django 只在需要时才发送 cookie。如果你没有设置任何会话数据，它就不会发送会话 cookie。

### `SessionStore` 对象

在内部处理会话时，Django 使用相应会话引擎中的会话存储对象。按照约定，会话存储对象类名为 `SessionStore`，位于 [`SESSION_ENGINE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_ENGINE) 指定的模块中。

Django 中所有可用的 `SessionStore` 子类都实现了以下数据操作方法：

- `exists()`
- `create()`
- `save()`
- `delete()`
- `load()`
- [`clear_expired()`](#django.contrib.sessions.backends.base.SessionBase.clear_expired)

这些方法的异步接口是通过用 `sync_to_async()` 包装它们来提供的。如果有原生异步实现可用，也可以直接实现它们：

- `aexists()`
- `acreate()`
- `asave()`
- `adelete()`
- `aload()`
- [`aclear_expired()`](#django.contrib.sessions.backends.base.SessionBase.aclear_expired)

为了构建自定义会话引擎或定制已有引擎，你可以创建一个新类，继承 [`SessionBase`](#django.contrib.sessions.backends.base.SessionBase) 或任何其他已有的 `SessionStore` 类。

你可以扩展会话引擎，但对基于数据库的会话引擎这样做通常需要额外的一些工作（细节见下一节）。

## 扩展基于数据库的会话引擎

要基于 Django 内置的数据库会话引擎（即 `db` 和 `cached_db`）创建自定义的基于数据库的会话引擎，可以继承 [`AbstractBaseSession`](#django.contrib.sessions.base_session.AbstractBaseSession) 以及两个 `SessionStore` 类中的任意一个。

`AbstractBaseSession` 和 `BaseSessionManager` 可以从 `django.contrib.sessions.base_session` 导入，因此不必把 `django.contrib.sessions` 加入 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 就能导入它们。

**class base_session.AbstractBaseSession**

抽象基础会话模型。

**session_key**

主键。该字段本身最多可包含 40 个字符。当前实现生成一个 32 字符的字符串（由数字和小写 ASCII 字母组成的随机序列）。

**session_data**

一个包含已编码并序列化的会话字典的字符串。

**expire_date**

指定会话何时过期的日期时间。

过期会话对用户不可用，但在运行 [`clearsessions`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-clearsessions) 管理命令之前，它们可能仍存储在数据库中。

**classmethod get_session_store_class()**

返回与该会话模型配套使用的会话存储类。

**get_decoded()**

返回解码后的会话数据。

解码由会话存储类执行。

你也可以通过继承 [`BaseSessionManager`](#django.contrib.sessions.base_session.BaseSessionManager) 来定制模型管理器：

**class base_session.BaseSessionManager**

**encode(*session_dict*)**

返回给定会话字典序列化并编码后的字符串。

编码由与模型类绑定的会话存储类执行。

**save(*session_key*, *session_dict*, *expire_date*)**

为给定的会话键保存会话数据；如果数据为空，则删除该会话。

`SessionStore` 类的定制通过覆盖下面描述的方法和属性来实现：

**class backends.db.SessionStore**

实现基于数据库的会话存储。

**classmethod get_model_class()**

如果你需要自定义会话模型，可以覆盖该方法来返回它。

**create_model_instance(*data*)**

返回会话模型对象的新实例，它表示当前会话状态。

覆盖该方法可以在会话模型数据保存到数据库之前对其进行修改。

**class backends.cached_db.SessionStore**

实现带缓存的基于数据库的会话存储。

**cache_key_prefix**

添加到会话键上以构建缓存键字符串的前缀。

### 示例

下面的示例展示了一个自定义的基于数据库的会话引擎，它增加了一个额外的数据库列来存储账户 ID（从而提供了一种为某个账户查询所有活动会话的能力）：

```python
from django.contrib.sessions.backends.db import SessionStore as DBStore
from django.contrib.sessions.base_session import AbstractBaseSession
from django.db import models

class CustomSession(AbstractBaseSession):
    account_id = models.IntegerField(null=True, db_index=True)

    @classmethod
    def get_session_store_class(cls):
        return SessionStore

class SessionStore(DBStore):
    @classmethod
    def get_model_class(cls):
        return CustomSession

    def create_model_instance(self, data):
        obj = super().create_model_instance(data)
        try:
            account_id = int(data.get("_auth_user_id"))
        except (ValueError, TypeError):
            account_id = None
        obj.account_id = account_id
        return obj
```

如果你正从 Django 内置的 `cached_db` 会话存储迁移到基于 `cached_db` 的自定义会话存储，你应该覆盖缓存键前缀，以避免命名空间冲突：

```python
class SessionStore(CachedDBStore):
    cache_key_prefix = "mysessions.custom_cached_db_backend"

    # ...
```

## URL 中的会话 ID

Django 会话框架完全且仅仅基于 cookie。它不会像 PHP 那样退而求其次把会话 ID 放进 URL。这是一个有意的设计决定。这种行为不仅会让 URL 变得丑陋，还会使你的站点容易通过 “Referer” 请求头遭受会话 ID 窃取。
