---
source_url: https://docs.djangoproject.com/en/6.1/topics/testing/tools/
source_hash: sha256:b8e7a9710affd9fb5d0d6e602991cf27a899f043b29f35fb43de58458b3e1812
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# 测试工具

Django 提供了一小组在编写测试时非常有用的工具。

> **还有社区维护的解决方案！**
>
> Django 拥有充满活力的生态系统。[社区生态](https://www.djangoproject.com/community/ecosystem/#testing-fixtures)页面重点介绍了一些测试与 fixtures 解决方案。Django Packages 的[测试工具一览](https://djangopackages.org/grids/g/testing/)还提供了更多选择！

## 测试客户端

测试客户端是一个 Python 类，它充当一个假的 Web 浏览器，让你可以测试视图，并以编程方式与由 Django 驱动的应用交互。

使用测试客户端可以做的事情包括：

- 在某个 URL 上模拟 GET 和 POST 请求并观察响应——从底层 HTTP 内容（结果头与状态码）到页面内容。
- 查看重定向链（如果有）并检查每一步的 URL 与状态码。
- 测试给定请求是否由给定的 Django 模板渲染，且模板上下文包含特定的值。

请注意，测试客户端并不打算替代 [Selenium](https://www.selenium.dev/) 或其他“浏览器内”框架。Django 测试客户端的侧重点不同。简而言之：

- 用 Django 测试客户端来确认渲染的是正确的模板，并且模板收到了正确的上下文数据。
- 用 [`RequestFactory`](../advanced/index.md#django.test.RequestFactory) 直接测试视图函数，绕过路由和中间件层。
- 用 [Selenium](https://www.selenium.dev/) 之类的浏览器内框架来测试*渲染后*的 HTML 以及网页的*行为*，也就是 JavaScript 功能。Django 也为这些框架提供了专门支持；详情参见 [`LiveServerTestCase`](#django.test.LiveServerTestCase) 一节。

一个全面的测试套件应当组合使用上述所有类型的测试。

### 概述与一个简单示例

要使用测试客户端，请实例化 `django.test.Client` 并获取网页：

```pycon
>>> from django.test import Client
>>> c = Client()
>>> response = c.post("/login/", {"username": "john", "password": "smith"})
>>> response.status_code
200
>>> response = c.get("/customer/details/")
>>> response.content
b'<!DOCTYPE html...'
```

如这个示例所示，你可以在 Python 交互式解释器的会话中实例化 `Client`。

关于测试客户端的工作方式，有几点重要之处需要注意：

- 测试客户端*不*要求 Web 服务器处于运行状态。事实上，即使完全没有 Web 服务器在运行，它也能正常工作！这是因为它避免了 HTTP 的开销，直接与 Django 框架打交道。这有助于让单元测试运行得很快。
- 获取页面时，记住要指定 URL 的*路径*，而不是整个域名。例如，下面是正确的：

  ```pycon
  >>> c.get("/login/")
  ```

  下面是错误的：

  ```pycon
  >>> c.get("https://www.example.com/login/")
  ```

  测试客户端无法获取不由你的 Django 项目提供支持的网页。如果你需要获取其他网页，请使用 Python 标准库模块，例如 [`urllib`](https://docs.python.org/3/library/urllib.html#module-urllib)。
- 为解析 URL，测试客户端使用由 [`ROOT_URLCONF`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-ROOT_URLCONF) 设置所指向的那个 URLconf。
- 尽管上面的示例在 Python 交互式解释器中可以运行，但测试客户端的某些功能，尤其是与模板相关的功能，只在*测试运行期间*可用。

  原因在于 Django 的测试运行器会施展一点黑魔法，以确定某个视图加载了哪个模板。这种黑魔法（本质上是在内存中对 Django 的模板系统打补丁）只在测试运行期间发生。
- 默认情况下，测试客户端会禁用你的站点执行的所有 CSRF 检查。

  如果出于某种原因你*希望*测试客户端执行 CSRF 检查，可以创建一个强制进行 CSRF 检查的测试客户端实例。为此，在构造客户端时传入 `enforce_csrf_checks` 参数：

  ```pycon
  >>> from django.test import Client
  >>> csrf_client = Client(enforce_csrf_checks=True)
  ```

### 发起请求

使用 `django.test.Client` 类来发起请求。

**class Client(*enforce_csrf_checks=False*, *raise_request_exception=True*, *json_encoder=DjangoJSONEncoder*, ***, *headers=None*, *query_params=None*, ***defaults*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/client.py#L1032)**

一个用于测试的 HTTP 客户端。接受若干可定制行为的参数。

`headers` 允许你指定随每个请求发送的默认头。例如，要设置 `User-Agent` 头：

```python
client = Client(headers={"user-agent": "curl/7.79.1"})
```

`query_params` 允许你指定在每个请求上设置的默认查询字符串。

`**defaults` 中的任意关键字参数用于设置 WSGI 的[**environ 变量**](https://peps.python.org/pep-3333/#environ-variables)。例如，要设置 script name：

```python
client = Client(SCRIPT_NAME="/app/")
```

> **注意**
>
> 以 `HTTP_` 前缀开头的关键字参数会被设置为头，但为了可读性，应优先使用 `headers` 参数。

传给 [`get()`](#django.test.Client.get)、[`post()`](#django.test.Client.post) 等的 `headers`、`query_params` 和 `extra` 关键字参数中的值，其优先级高于传给类构造函数的默认值。

`enforce_csrf_checks` 参数可用于测试 CSRF 防护（见上文）。

`raise_request_exception` 参数用于控制请求期间抛出的异常是否也应在测试中抛出。默认为 `True`。

`json_encoder` 参数用于为 [`post()`](#django.test.Client.post) 中所述的 JSON 序列化设置自定义的 JSON 编码器。

有了 `Client` 实例之后，你可以调用以下任何方法：

**get(*path*, *data=None*, *follow=False*, *secure=False*, ***, *headers=None*, *query_params=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/client.py#L1114)**

在给定的 `path` 上发起 GET 请求并返回一个 `Response` 对象，该对象将在下文说明。

`query_params` 字典中的键值对用于设置查询字符串。例如：

```pycon
>>> c = Client()
>>> c.get("/customers/details/", query_params={"name": "fred", "age": 7})
```

……将导致执行一个等价于下面的 GET 请求：

```text
/customers/details/?name=fred&age=7
```

也可以把这些参数传给 `data` 参数。不过更推荐 `query_params`，因为它对任何 HTTP 方法都适用。

`headers` 参数可用于指定随请求发送的头。例如：

```pycon
>>> c = Client()
>>> c.get(
...     "/customers/details/",
...     query_params={"name": "fred", "age": 7},
...     headers={"accept": "application/json"},
... )
```

……将向详情视图发送 HTTP 头 `HTTP_ACCEPT`，这是测试使用 [`django.http.HttpRequest.accepts()`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest.accepts) 方法的代码路径的好办法。

任意关键字参数用于设置 WSGI 的[**environ 变量**](https://peps.python.org/pep-3333/#environ-variables)。例如，用于设置 script name 的头：

```pycon
>>> c = Client()
>>> c.get("/", SCRIPT_NAME="/app/")
```

如果你已经有 URL 编码形式的 GET 参数，可以直接使用该编码，而不使用 data 参数。例如，前面的 GET 请求也可以写成：

```pycon
>>> c = Client()
>>> c.get("/customers/details/?name=fred&age=7")
```

如果你提供的 URL 中既有编码的 GET 数据，又提供了 query_params 或 data 参数，那么这些参数将具有更高优先级。

如果你把 `follow` 设为 `True`，客户端会跟随任何重定向，并在响应对象上设置 `redirect_chain` 属性，其中包含由中间 URL 和状态码组成的元组。

如果你有一个 URL `/redirect_me/`，它重定向到 `/next/`，后者又重定向到 `/final/`，你会看到这样的结果：

```pycon
>>> response = c.get("/redirect_me/", follow=True)
>>> response.redirect_chain
[('http://testserver/next/', 302), ('http://testserver/final/', 302)]
```

如果你把 `secure` 设为 `True`，客户端会模拟一个 HTTPS 请求。

**post(*path*, *data=None*, *content_type=MULTIPART_CONTENT*, *follow=False*, *secure=False*, ***, *headers=None*, *query_params=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/client.py#L1142)**

在给定的 `path` 上发起 POST 请求并返回一个 `Response` 对象，该对象将在下文说明。

`data` 字典中的键值对用于提交 POST 数据。例如：

```pycon
>>> c = Client()
>>> c.post("/login/", {"name": "fred", "passwd": "secret"})
```

……将导致向这个 URL 执行一个 POST 请求：

```text
/login/
```

……并带上这样的 POST 数据：

```text
name=fred&passwd=secret
```

如果你把 `content_type` 设为 *application/json*，那么当 `data` 是字典、列表或元组时，它会被 [`json.dumps()`](https://docs.python.org/3/library/json.html#json.dumps) 序列化。默认使用 [`DjangoJSONEncoder`](../../serialization/index.md#django.core.serializers.json.DjangoJSONEncoder) 进行序列化，也可以通过给 [`Client`](#django.test.Client) 传入 `json_encoder` 参数来覆盖。这种序列化对 [`put()`](#django.test.Client.put)、[`patch()`](#django.test.Client.patch) 和 [`delete()`](#django.test.Client.delete) 请求同样会进行。

如果你提供其他任何 `content_type`（例如为 XML 负载使用 *text/xml*），`data` 的内容会原样放在 POST 请求中发送，并在 HTTP `Content-Type` 头中使用该 `content_type`。

如果你不为 `content_type` 提供值，`data` 中的值将以 *multipart/form-data* 的内容类型传输。在这种情况下，`data` 中的键值对会被编码为 multipart 消息，并用它来构造 POST 数据负载。

要为同一个键提交多个值——例如指定 `<select multiple>` 的选中项——请为所需的键提供列表或元组形式的值。例如，下面的 `data` 值将为名为 `choices` 的字段提交三个选中值：

```python
{"choices": ["a", "b", "d"]}
```

提交文件是一种特殊情况。要 POST 一个文件，你只需把文件字段名作为键，把要上传的文件的文件句柄作为值。例如，如果你的表单有 `name` 和 `attachment` 两个字段，后者是一个 [`FileField`](https://docs.djangoproject.com/en/6.1/ref/forms/fields/#django.forms.FileField)：

```pycon
>>> c = Client()
>>> with open("wishlist.doc", "rb") as fp:
...     c.post("/customers/wishes/", {"name": "fred", "attachment": fp})
...
```

你也可以提供任何类文件对象（例如 [`StringIO`](https://docs.python.org/3/library/io.html#io.StringIO) 或 [`BytesIO`](https://docs.python.org/3/library/io.html#io.BytesIO)）作为文件句柄。如果你要上传到 [`ImageField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ImageField)，该对象需要有一个能通过 [`validate_image_file_extension`](https://docs.djangoproject.com/en/6.1/ref/validators/#django.core.validators.validate_image_file_extension) 校验器的 `name` 属性。例如：

```pycon
>>> from io import BytesIO
>>> img = BytesIO(
...     b"GIF89a\x01\x00\x01\x00\x00\x00\x00!\xf9\x04\x01\x00\x00\x00"
...     b"\x00,\x00\x00\x00\x00\x01\x00\x01\x00\x00\x02\x01\x00\x00"
... )
>>> img.name = "myimage.gif"
```

注意，如果你希望在多次 `post()` 调用中使用同一个文件句柄，就需要在两次 post 之间手动重置文件指针。最简单的做法是在把文件提供给 `post()` 之后手动关闭它，如上所示。

你还应确保文件的打开方式允许读取数据。如果你的文件包含二进制数据（例如图片），这意味着你需要以 `rb`（读取二进制）模式打开文件。

`headers`、`query_params` 和 `extra` 参数的行为与 [`Client.get()`](#django.test.Client.get) 相同。

如果你用 POST 请求的 URL 中含有编码参数，这些参数会在 request.GET 数据中可用。例如，如果你发起请求：

```pycon
>>> c.post(
...     "/login/", {"name": "fred", "passwd": "secret"}, query_params={"visitor": "true"}
... )
```

……处理该请求的视图可以查询 request.POST 以取得用户名和 password，也可以查询 request.GET 以判断该用户是否是访客。

如果你把 `follow` 设为 `True`，客户端会跟随任何重定向，并在响应对象上设置 `redirect_chain` 属性，其中包含由中间 URL 和状态码组成的元组。

如果你把 `secure` 设为 `True`，客户端会模拟一个 HTTPS 请求。

**head(*path*, *data=None*, *follow=False*, *secure=False*, ***, *headers=None*, *query_params=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/client.py#L1177)**

在给定的 `path` 上发起 HEAD 请求并返回一个 `Response` 对象。该方法的工作方式与 [`Client.get()`](#django.test.Client.get) 完全相同，包括 `follow`、`secure`、`headers`、`query_params` 和 `extra` 参数，只是它不返回消息体。

**options(*path*, *data=''*, *content_type='application/octet-stream'*, *follow=False*, *secure=False*, ***, *headers=None*, *query_params=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/client.py#L1205)**

在给定的 `path` 上发起 OPTIONS 请求并返回一个 `Response` 对象。适用于测试 RESTful 接口。

当提供了 `data` 时，它被用作请求体，并把 `Content-Type` 头设为 `content_type`。

`follow`、`secure`、`headers`、`query_params` 和 `extra` 参数的行为与 [`Client.get()`](#django.test.Client.get) 相同。

**put(*path*, *data=''*, *content_type='application/octet-stream'*, *follow=False*, *secure=False*, ***, *headers=None*, *query_params=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/client.py#L1240)**

在给定的 `path` 上发起 PUT 请求并返回一个 `Response` 对象。适用于测试 RESTful 接口。

当提供了 `data` 时，它被用作请求体，并把 `Content-Type` 头设为 `content_type`。

`follow`、`secure`、`headers`、`query_params` 和 `extra` 参数的行为与 [`Client.get()`](#django.test.Client.get) 相同。

**patch(*path*, *data=''*, *content_type='application/octet-stream'*, *follow=False*, *secure=False*, ***, *headers=None*, *query_params=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/client.py#L1275)**

在给定的 `path` 上发起 PATCH 请求并返回一个 `Response` 对象。适用于测试 RESTful 接口。

`follow`、`secure`、`headers`、`query_params` 和 `extra` 参数的行为与 [`Client.get()`](#django.test.Client.get) 相同。

**delete(*path*, *data=''*, *content_type='application/octet-stream'*, *follow=False*, *secure=False*, ***, *headers=None*, *query_params=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/client.py#L1310)**

在给定的 `path` 上发起 DELETE 请求并返回一个 `Response` 对象。适用于测试 RESTful 接口。

当提供了 `data` 时，它被用作请求体，并把 `Content-Type` 头设为 `content_type`。

`follow`、`secure`、`headers`、`query_params` 和 `extra` 参数的行为与 [`Client.get()`](#django.test.Client.get) 相同。

**trace(*path*, *follow=False*, *secure=False*, ***, *headers=None*, *query_params=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/client.py#L1345)**

在给定的 `path` 上发起 TRACE 请求并返回一个 `Response` 对象。适用于模拟诊断探测。

与其他请求方法不同，为了遵循[**RFC 9110 第 9.3.8 节**](https://datatracker.ietf.org/doc/html/rfc9110.html#section-9.3.8)，`data` 不作为关键字参数提供，该规范要求 TRACE 请求不得带有请求体。

`follow`、`secure`、`headers`、`query_params` 和 `extra` 参数的行为与 [`Client.get()`](#django.test.Client.get) 相同。

**login(***credentials*)**

**alogin(***credentials*)**

*异步版本*：`alogin()`

如果你的站点使用 Django 的[认证系统](../../auth/index.md)且需要处理用户登录，可以用测试客户端的 `login()` 方法模拟用户登录站点的效果。

调用该方法后，测试客户端将拥有通过任何基于登录的测试所需的全部 cookie 和会话数据，这些测试可能是某个视图的一部分。

`credentials` 参数的格式取决于你使用的[认证后端](../../auth/customizing/index.md#authentication-backends)（由 [`AUTHENTICATION_BACKENDS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-AUTHENTICATION_BACKENDS) 设置配置）。如果你使用 Django 提供的标准认证后端（`ModelBackend`），`credentials` 应当是用户的用户名和 password，以关键字参数形式提供：

```pycon
>>> c = Client()
>>> c.login(username="fred", password="secret")

# Now you can access a view that's only available to logged-in users.
```

如果你使用不同的认证后端，该方法可能需要不同的凭据。它需要你的后端 `authenticate()` 方法所要求的任何凭据。

如果凭据被接受且登录成功，`login()` 返回 `True`。

最后，你需要记住在使用此方法之前先创建用户账户。如我们上文所述，测试运行器使用测试数据库执行，而该数据库默认不包含任何用户。因此，在你生产站点上有效的用户账户在测试条件下无法使用。你需要作为测试套件的一部分创建用户——可以手动创建（使用 Django 模型 API），也可以使用测试 fixture。记住，如果你希望测试用户拥有 password，你不能通过直接设置 password 属性来设置用户的 password——你必须使用 [`set_password()`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.set_password) 函数来存储正确哈希后的 password。或者，你可以使用 [`create_user()`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.UserManager.create_user) 辅助方法来创建一个带有正确哈希 password 的新用户。

**force_login(*user*, *backend=None*)**

**aforce_login(*user*, *backend=None*)**

*异步版本*：`aforce_login()`

如果你的站点使用 Django 的[认证系统](../../auth/index.md)，可以用 `force_login()` 方法模拟用户登录站点的效果。当测试要求某个用户处于登录状态、而用户如何登录的细节并不重要时，请使用此方法代替 [`login()`](#django.test.Client.login)。

与 `login()` 不同，该方法跳过身份验证和校验步骤：非活跃用户（[`is_active=False`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.is_active)）也允许登录，也不需要提供用户的凭据。

用户的 `backend` 属性会被设为 `backend` 参数的值（应当是一个 Python 点分路径字符串），如果未提供值则设为 `settings.AUTHENTICATION_BACKENDS[0]`。由 [`login()`](#django.test.Client.login) 调用的 [`authenticate()`](../../auth/default/index.md#django.contrib.auth.authenticate) 函数通常就是这样标注用户的。

由于绕过了昂贵的 password 哈希算法，该方法比 `login()` 更快。另外，你也可以在测试时[使用较弱的哈希器](../overview/index.md#speeding-up-tests-auth-hashers)来加快 `login()`。

**logout()**

**alogout()**

*异步版本*：`alogout()`

如果你的站点使用 Django 的[认证系统](../../auth/index.md)，可以用 `logout()` 方法模拟用户退出站点的效果。

调用该方法后，测试客户端的所有 cookie 和会话数据都会被清空为默认值。后续请求看起来会来自一个 [`AnonymousUser`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.AnonymousUser)。

### 测试响应

`get()` 和 `post()` 方法都返回一个 `Response` 对象。这个 `Response` 对象与 Django 视图返回的 `HttpResponse` 对象*不*相同；测试响应对象带有一些额外数据，便于测试代码进行校验。

具体来说，`Response` 对象有以下属性：

**class Response**

**client**

用于发起生成该响应的请求的那个测试客户端。

**content**

响应的正文，为字节串。这是视图渲染出的最终页面内容，或任何错误消息。

**context**

用于渲染产生响应内容的模板的那个模板 `Context` 实例。

如果渲染的页面使用了多个模板，那么 `context` 将是一个 `Context` 对象列表，按它们被渲染的顺序排列。

无论渲染期间使用了多少个模板，你都可以用 `[]` 运算符取得上下文中的值。例如，可以用下面的方式取得上下文变量 `name`：

```pycon
>>> response = client.get("/foo/")
>>> response.context["name"]
'Arthur'
```

> **没有使用 Django 模板？**
>
> 该属性只在使用 [`DjangoTemplates`](../../templates/index.md#django.template.backends.django.DjangoTemplates) 后端时才有值。如果你使用其他模板引擎，在带有相应属性的响应上，[`context_data`](https://docs.djangoproject.com/en/6.1/ref/template-response/#django.template.response.SimpleTemplateResponse.context_data) 可能是一个合适的替代。

**exc_info**

一个由三个值组成的元组，提供关于视图期间发生的未处理异常（如果有）的信息。

这些值是 (type, value, traceback)，与 Python [`sys.exc_info()`](https://docs.python.org/3/library/sys.html#sys.exc_info) 返回的相同。它们的含义是：

- *type*：异常的类型。
- *value*：异常实例。
- *traceback*：一个 traceback 对象，封装了异常最初发生时的调用栈。

如果没有发生异常，那么 `exc_info` 为 `None`。

**json(***kwargs*)**

响应的正文，按 JSON 解析。额外的关键字参数会传给 [`json.loads()`](https://docs.python.org/3/library/json.html#json.loads)。例如：

```pycon
>>> response = client.get("/foo/")
>>> response.json()["name"]
'Arthur'
```

如果 `Content-Type` 头不是 `"application/json"`，那么在尝试解析响应时会抛出 [`ValueError`](https://docs.python.org/3/builtins/exceptions.html#ValueError)。

**request**

激起该响应的请求数据。

**wsgi_request**

由生成该响应的测试处理器所生成的 `WSGIRequest` 实例。

**status_code**

响应的 HTTP 状态，为整数。已定义状态码的完整列表请参见 [IANA 状态码注册表](https://www.iana.org/assignments/http-status-codes/http-status-codes.xhtml)。

**templates**

用于渲染最终内容的 `Template` 实例列表，按它们被渲染的顺序排列。对于列表中的每个模板，如果该模板是从文件加载的，可以用 `template.name` 取得模板的文件名。（名称是一个字符串，例如 `'admin/index.html'`。）

> **没有使用 Django 模板？**
>
> 该属性只在使用 [`DjangoTemplates`](../../templates/index.md#django.template.backends.django.DjangoTemplates) 后端时才有值。如果你使用其他模板引擎，而你只需要用于渲染的模板名称，[`template_name`](https://docs.djangoproject.com/en/6.1/ref/template-response/#django.template.response.SimpleTemplateResponse.template_name) 可能是一个合适的替代。

**resolver_match**

该响应对应的 [`ResolverMatch`](https://docs.djangoproject.com/en/6.1/ref/urlresolvers/#django.urls.ResolverMatch) 实例。例如，你可以使用 [`func`](https://docs.djangoproject.com/en/6.1/ref/urlresolvers/#django.urls.ResolverMatch.func) 属性来验证提供该响应的视图：

```python
# my_view here is a function based view.
self.assertEqual(response.resolver_match.func, my_view)

# Class-based views need to compare the view_class, as the
# functions generated by as_view() won't be equal.
self.assertIs(response.resolver_match.func.view_class, MyView)
```

如果找不到给定的 URL，访问该属性会抛出 [`Resolver404`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.urls.Resolver404) 异常。

与普通响应一样，你也可以通过 [`HttpResponse.headers`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse.headers) 访问头。例如，你可以用 `response.headers['Content-Type']` 确定响应的内容类型。

### 异常

如果你让测试客户端访问一个会抛出异常的视图，且 `Client.raise_request_exception` 为 `True`，那么该异常在测试用例中可见。你随后可以使用标准的 `try ... except` 块或 [`assertRaises()`](https://docs.python.org/3/library/unittest.html#unittest.TestCase.assertRaises) 来测试异常。

测试客户端唯一看不到的异常是 [`Http404`](../../http/views/index.md#django.http.Http404)、[`PermissionDenied`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.core.exceptions.PermissionDenied)、[`SystemExit`](https://docs.python.org/3/builtins/exceptions.html#SystemExit) 和 [`SuspiciousOperation`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.core.exceptions.SuspiciousOperation)。Django 会在内部捕获这些异常并把它们转换为相应的 HTTP 响应码。在这些情况下，你可以在测试中检查 `response.status_code`。

如果 `Client.raise_request_exception` 为 `False`，测试客户端会返回一个 500 响应，就像返回给浏览器的那样。该响应带有 [`exc_info`](#django.test.Response.exc_info) 属性，用于提供关于未处理异常的信息。

### 持久状态

测试客户端是有状态的。如果某个响应返回了 cookie，该 cookie 会被存储在测试客户端中，并随之后所有的 `get()` 和 `post()` 请求发送。

这些 cookie 的过期策略不会被遵循。如果你希望某个 cookie 过期，可以手动删除它，或创建一个新的 `Client` 实例（这将有效地删除所有 cookie）。

测试客户端有一些用于存储持久状态信息的属性。你可以在测试条件中访问这些属性。

**Client.cookies**

一个 Python [`SimpleCookie`](https://docs.python.org/3/library/http.cookies.html#http.cookies.SimpleCookie) 对象，包含客户端所有 cookie 的当前值。更多内容请参见 [`http.cookies`](https://docs.python.org/3/library/http.cookies.html#module-http.cookies) 模块的文档。

**Client.session**

一个包含会话信息的类字典对象。完整细节请参见[会话文档](../../http/sessions/index.md)。

要修改会话再保存，必须先把它存到一个变量中（因为每次访问该属性都会创建一个新的 `SessionStore`）：

```python
def test_something(self):
    session = self.client.session
    session["somekey"] = "test"
    session.save()
```

**Client.asession()**

这类似于 [`session`](#django.test.Client.session) 属性，但它在异步上下文中可用。

### 设置语言

在测试支持国际化和本地化的应用时，你可能想为测试客户端请求设置语言。具体方法取决于是否启用了 [`LocaleMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.middleware.locale.LocaleMiddleware)。

如果启用了该中间件，可以通过创建一个名称为 [`LANGUAGE_COOKIE_NAME`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LANGUAGE_COOKIE_NAME)、值为语言代码的 cookie 来设置语言：

```python
from django.conf import settings

def test_language_using_cookie(self):
    self.client.cookies.load({settings.LANGUAGE_COOKIE_NAME: "fr"})
    response = self.client.get("/")
    self.assertEqual(response.content, b"Bienvenue sur mon site.")
```

或者在请求中包含 `Accept-Language` HTTP 头：

```python
def test_language_using_header(self):
    response = self.client.get("/", headers={"accept-language": "fr"})
    self.assertEqual(response.content, b"Bienvenue sur mon site.")
```

> **注意**
>
> 使用这些方法时，务必在每个测试结束时重置活动语言：
>
> ```python
> def tearDown(self):
>     translation.activate(settings.LANGUAGE_CODE)
> ```

更多细节参见[ Django 如何发现语言偏好](../../i18n/translation/index.md#how-django-discovers-language-preference)。

如果没有启用该中间件，可以使用 [`translation.override()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.translation.override) 设置活动语言：

```python
from django.utils import translation

def test_language_using_override(self):
    with translation.override("fr"):
        response = self.client.get("/")
    self.assertEqual(response.content, b"Bienvenue sur mon site.")
```

更多细节参见[显式设置活动语言](../../i18n/translation/index.md#explicitly-setting-the-active-language)。

### 示例

下面是一个使用测试客户端的单元测试：

```python
import unittest
from django.test import Client

class SimpleTest(unittest.TestCase):
    def setUp(self):
        # Every test needs a client.
        self.client = Client()

    def test_details(self):
        # Issue a GET request.
        response = self.client.get("/customer/details/")

        # Check that the response is 200 OK.
        self.assertEqual(response.status_code, 200)

        # Check that the rendered context contains 5 customers.
        self.assertEqual(len(response.context["customers"]), 5)
```

> **另见**
>
> [`django.test.RequestFactory`](../advanced/index.md#django.test.RequestFactory)

## 提供的测试用例类

普通的 Python 单元测试类继承自 [`unittest.TestCase`](https://docs.python.org/3/library/unittest.html#unittest.TestCase) 基类。Django 提供了这个基类的若干扩展：

![Django 单元测试类的层级（TestCase 子类）](https://docs.djangoproject.com/en/6.1/_images/django_unittest_classes_hierarchy.svg)

Django 单元测试类的层级

你可以把普通的 [`unittest.TestCase`](https://docs.python.org/3/library/unittest.html#unittest.TestCase) 转换为上述任何子类：把测试的基类从 `unittest.TestCase` 改为该子类即可。所有标准的 Python 单元测试功能都可使用，并且还会按下文各节所述补充一些有用的附加功能。

### `SimpleTestCase`

**class SimpleTestCase[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/testcases.py#L196)**

[`unittest.TestCase`](https://docs.python.org/3/library/unittest.html#unittest.TestCase) 的子类，增加了以下功能：

- 一些有用的断言，例如：

  | 断言 | 检查内容 |
  |---|---|
  | [`assertRaisesMessage()`](#django.test.SimpleTestCase.assertRaisesMessage) | 可调用对象是否抛出特定异常 |
  | [`assertWarnsMessage()`](#django.test.SimpleTestCase.assertWarnsMessage) | 可调用对象是否触发特定警告 |
  | [`assertFieldOutput()`](#django.test.SimpleTestCase.assertFieldOutput) | 表单字段的渲染与错误输出 |
  | [`assertContains()`](#django.test.SimpleTestCase.assertContains) | HTML 片段的存在或缺失 |
  | [`assertTemplateUsed()`](#django.test.SimpleTestCase.assertTemplateUsed) | 响应中模板的使用情况 |
  | [`assertURLEqual()`](#django.test.SimpleTestCase.assertURLEqual) | 两个 URL 是否相等 |
  | [`assertRedirects()`](#django.test.SimpleTestCase.assertRedirects) | 是否发生了 HTTP 重定向 |
  | [`assertHTMLEqual()`](#django.test.SimpleTestCase.assertHTMLEqual) | HTML 片段是否相等 |
  | [`assertInHTML()`](#django.test.SimpleTestCase.assertInHTML) | HTML 片段是否包含 |
  | [`assertXMLEqual()`](#django.test.SimpleTestCase.assertXMLEqual) | XML 片段相等或不相等 |
  | [`assertJSONEqual()`](#django.test.SimpleTestCase.assertJSONEqual) | JSON 片段是否相等 |
- 能够以[修改后的设置](#overriding-settings)运行测试。
- 通过 [`client`](#django.test.SimpleTestCase.client) 和 [`async_client`](#django.test.SimpleTestCase.async_client) 属性访问同步与异步测试客户端。

如果你的测试会执行任何数据库查询，请使用子类 [`TransactionTestCase`](#django.test.TransactionTestCase) 或 [`TestCase`](#django.test.TestCase)。

**SimpleTestCase.databases**

[`SimpleTestCase`](#django.test.SimpleTestCase) 默认禁止数据库查询。由于每个 `SimpleTestCase` 测试都不在事务中运行，这有助于避免执行会影响其他测试的写查询。如果你不担心这个问题，可以在测试类上把 `databases` 类属性设为 `'__all__'` 来禁用此行为。

> **警告**
>
> `SimpleTestCase` 及其子类（例如 `TestCase` 等）依赖 `setUpClass()` 和 `tearDownClass()` 来执行某些类级别的初始化（例如覆盖设置）。如果你需要覆盖这些方法，别忘了调用 `super` 的实现：
>
> ```python
> class MyTestCase(TestCase):
>     @classmethod
>     def setUpClass(cls):
>         super().setUpClass()
>         ...
>
>     @classmethod
>     def tearDownClass(cls):
>         ...
>         super().tearDownClass()
> ```
>
> 务必考虑在 `setUpClass()` 期间抛出异常时 Python 的行为。如果发生这种情况，类中的测试和 `tearDownClass()` 都不会运行。对于 [`django.test.TestCase`](#django.test.TestCase)，这会泄漏在 `super()` 中创建的事务，从而导致各种症状，包括在某些平台上出现段错误（在 macOS 上有报告）。如果你希望故意在 `setUpClass()` 中抛出诸如 [`unittest.SkipTest`](https://docs.python.org/3/library/unittest.html#unittest.SkipTest) 之类的异常，务必在调用 `super()` 之前就做，以避免此问题。

### `TransactionTestCase`

**class TransactionTestCase[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/testcases.py#L1106)**

`TransactionTestCase` 继承自 [`SimpleTestCase`](#django.test.SimpleTestCase)，增加了一些数据库相关的特性：

- 在每个测试结束时把数据库重置到已知状态，以便于测试和使用 ORM。
- 数据库 [`fixtures`](#django.test.TransactionTestCase.fixtures)。
- 基于数据库后端特性[跳过测试](#skipping-tests)。
- 其余专门的 [`assert*`](#django.test.TransactionTestCase.assertQuerySetEqual) 方法。

Django 的 [`TestCase`](#django.test.TestCase) 类是 `TransactionTestCase` 更常用的子类，它利用数据库事务机制来加速在每个测试结束时把数据库重置到已知状态的过程。然而这样带来的一个后果是：某些数据库行为无法在 Django `TestCase` 类中测试。例如，你无法测试某段代码是否在事务中执行，而在使用 [`select_for_update()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.select_for_update) 时这正是必需的。在这些情况下，你应当使用 `TransactionTestCase`。

`TransactionTestCase` 与 `TestCase` 除了在把数据库重置到已知状态的方式上、以及测试代码能否测试提交和回滚的效果上不同之外，其余完全相同：

- `TransactionTestCase` 在测试运行后通过截断所有表来重置数据库。`TransactionTestCase` 可以调用提交和回滚，并观察这些调用对数据库的影响。
- 另一方面，`TestCase` 在测试后不截断表。它改为把测试代码包裹在一个数据库事务中，并在测试结束时回滚。这保证了测试结束时的回滚会把数据库恢复到其初始状态。

> **警告**
>
> 在不支持回滚的数据库上运行 `TestCase`（例如使用 MyISAM 存储引擎的 MySQL）时，以及所有 `TransactionTestCase` 实例，都会在测试结束时通过从测试数据库中删除所有数据来回滚。
>
> 应用[不会看到其数据被重新加载](../overview/index.md#test-case-serialized-rollback)；如果你需要这一功能（例如第三方应用应启用它），可以在 `TestCase` 类体中设置 `serialized_rollback = True`。

### `TestCase`

**class TestCase[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/testcases.py#L1378)**

这是在 Django 中编写测试时最常用的类。它继承自 [`TransactionTestCase`](#django.test.TransactionTestCase)（并由此继承 [`SimpleTestCase`](#django.test.SimpleTestCase)）。如果你的 Django 应用不使用数据库，请使用 [`SimpleTestCase`](#django.test.SimpleTestCase)。

该类：

- 把测试包裹在两个嵌套的 [`atomic()`](../../db/transactions/index.md#django.db.transaction.atomic) 块中：一个作用于整个类，一个作用于每个测试。因此，如果你想测试某些特定的数据库事务行为，请使用 [`TransactionTestCase`](#django.test.TransactionTestCase)。
- 在每个测试结束时检查可延迟的数据库约束。

它还提供了额外的一个方法：

**classmethod TestCase.setUpTestData()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/testcases.py#L1462)**

上文描述的类级别 `atomic` 块允许在类级别创建初始数据，对整个 `TestCase` 只创建一次。与使用 `setUp()` 相比，这种技巧可以让测试更快。

例如：

```python
from django.test import TestCase

class MyTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        # Set up data for the whole TestCase
        cls.foo = Foo.objects.create(bar="Test")
        ...

    def test1(self):
        # Some test using self.foo
        ...

    def test2(self):
        # Some other test using self.foo
        ...
```

注意，如果测试在不支持事务的数据库上运行（例如使用 MyISAM 引擎的 MySQL），`setUpTestData()` 会在每个测试之前被调用，从而抵消了速度上的优势。

在 `setUpTestData()` 中赋给类属性的对象必须支持用 [`copy.deepcopy()`](https://docs.python.org/3/library/copy.html#copy.deepcopy) 创建深拷贝，以便把它们与各测试方法所做的修改隔离开来。

**classmethod TestCase.captureOnCommitCallbacks(*using=DEFAULT_DB_ALIAS*, *execute=False*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/testcases.py#L1511)**

返回一个上下文管理器，用于捕获给定数据库连接上的 [`transaction.on_commit()`](../../db/transactions/index.md#django.db.transaction.on_commit) 回调。它返回一个列表，在退出上下文时，列表中包含所捕获的回调函数。你可以基于这个列表对回调进行断言，或调用它们以触发其副作用，从而模拟一次提交。

`using` 是要捕获回调的数据库连接的别名。

如果 `execute` 为 `True`，那么在上下文管理器退出时会调用所有回调（前提是没有发生异常）。这会模拟在被包裹的代码块之后进行一次提交。

例如：

```python
from django.core import mail
from django.test import TestCase

class ContactTests(TestCase):
    def test_post(self):
        with self.captureOnCommitCallbacks(execute=True) as callbacks:
            response = self.client.post(
                "/contact/",
                {"message": "I like your site"},
            )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(callbacks), 1)
        self.assertEqual(len(mail.outbox), 1)
        self.assertEqual(mail.outbox[0].subject, "Contact Form")
        self.assertEqual(mail.outbox[0].body, "I like your site")
```

### `LiveServerTestCase`

**class LiveServerTestCase[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/testcases.py#L1794)**

`LiveServerTestCase` 做的事情基本上与 [`TransactionTestCase`](#django.test.TransactionTestCase) 相同，只多了一个特性：它在 setup 时于后台启动一个实时的 Django 服务器，并在 teardown 时关闭它。这使得除了 [Django 假客户端](#test-client)之外的自动化测试客户端（例如 [Selenium](https://www.selenium.dev/) 客户端）也能在浏览器中执行一系列功能测试并模拟真实用户的操作。

实时服务器监听 `localhost` 并绑定到端口 0，也就是使用由操作系统分配的一个空闲端口。在测试期间，可以通过 `self.live_server_url` 访问该服务器的 URL。

为了演示如何使用 `LiveServerTestCase`，我们来写一个 Selenium 测试。首先，你需要安装 [selenium](https://pypi.org/project/selenium/) 包：

**Linux/macOS**

```console
$ python -m pip install "selenium >= 4.23.0"
```

**Windows**

```text
...\> py -m pip install "selenium >= 4.23.0"
```

然后，在应用 tests 模块（例如 `myapp/tests.py`）中添加一个基于 `LiveServerTestCase` 的测试。在这个示例中，我们假设你使用了 [`staticfiles`](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/#module-django.contrib.staticfiles) 应用，并且希望在你测试执行期间提供静态文件，就像开发时在 `DEBUG=True` 下得到的效果那样，也就是不必先用 [`collectstatic`](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/#django-admin-collectstatic) 收集它们。我们将使用提供该功能的 [`StaticLiveServerTestCase`](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/#django.contrib.staticfiles.testing.StaticLiveServerTestCase) 子类。如果你不需要该功能，请把它换成 `django.test.LiveServerTestCase`。

这个测试的代码可能如下所示：

```python
from django.contrib.staticfiles.testing import StaticLiveServerTestCase
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.webdriver import WebDriver

class MySeleniumTests(StaticLiveServerTestCase):
    fixtures = ["user-data.json"]

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.selenium = WebDriver()
        cls.selenium.implicitly_wait(10)

    @classmethod
    def tearDownClass(cls):
        cls.selenium.quit()
        super().tearDownClass()

    def test_login(self):
        self.selenium.get(f"{self.live_server_url}/login/")
        username_input = self.selenium.find_element(By.NAME, "username")
        username_input.send_keys("myuser")
        password_input = self.selenium.find_element(By.NAME, "password")
        password_input.send_keys("secret")
        self.selenium.find_element(By.XPATH, '//input[@value="Log in"]').click()
```

最后，你可以按下面的方式运行测试：

**Linux/macOS**

```console
$ ./manage.py test myapp.tests.MySeleniumTests.test_login
```

**Windows**

```text
...\> manage.py test myapp.tests.MySeleniumTests.test_login
```

这个示例会自动打开 Firefox，然后前往登录页，输入凭据并按下“Log in”按钮。如果你没有安装 Firefox，或希望使用其他浏览器，Selenium 也提供了其他驱动。上面的示例只是 Selenium 客户端所能做的一小部分；更多细节请查阅[完整参考](https://selenium-python.readthedocs.io/api.html)。

> **注意**
>
> 使用内存 SQLite 数据库运行测试时，同一个数据库连接会被两个线程并行共享：运行实时服务器的线程和运行测试用例的线程。防止这两个线程通过这个共享连接同时进行数据库查询很重要，因为那有时会随机导致测试失败。因此你需要确保这两个线程不会同时访问数据库。特别地，这意味着在某些情况下（例如刚刚点击了链接或提交了表单之后），你可能需要先确认 Selenium 收到了响应且下一页已经加载，再继续执行后续测试。例如，可以让 Selenium 等待直到在响应中找到 `<body>` HTML 标签（需要 Selenium > 2.13）：
>
> ```python
> def test_login(self):
>     from selenium.webdriver.support.wait import WebDriverWait
>
>     timeout = 2
>     ...
>     self.selenium.find_element(By.XPATH, '//input[@value="Log in"]').click()
>     # Wait until the response is received
>     WebDriverWait(self.selenium, timeout).until(
>         lambda driver: driver.find_element(By.TAG_NAME, "body")
>     )
> ```
>
> 这里棘手的地方在于，其实并不存在所谓“页面加载”这种东西，尤其是在现代 Web 应用中，它们在服务器生成初始文档之后还会动态生成 HTML。因此，检查响应中是否存在 `<body>` 未必适用于所有用例。更多信息请参阅 [Selenium 常见问题](https://web.archive.org/web/20160129132110/http://code.google.com/p/selenium/wiki/FrequentlyAskedQuestions#Q:_WebDriver_fails_to_find_elements_/_Does_not_block_on_page_loa)和 [Selenium 文档](https://www.selenium.dev/documentation/webdriver/waits/#explicit-waits)。

## 测试用例特性

### 默认测试客户端

**SimpleTestCase.client**

**SimpleTestCase.async_client**

每个 `django.test.*TestCase` 实例都可以通过 `self.client` 和 `self.async_client` 分别访问 Django 的同步与异步测试客户端。两个客户端都会在每个测试前重新创建，因此你不必担心状态（例如 cookie）从一次测试带到另一次测试。

例如，与其在每个测试中实例化一个 `Client`：

```python
import unittest
from django.test import Client

class SimpleTest(unittest.TestCase):
    def test_details(self):
        client = Client()
        response = client.get("/customer/details/")
        self.assertEqual(response.status_code, 200)

    def test_index(self):
        client = Client()
        response = client.get("/customer/index/")
        self.assertEqual(response.status_code, 200)
```

……你可以直接引用 `self.client`，像这样：

```python
from django.test import TestCase

class SimpleTest(TestCase):
    def test_details(self):
        response = self.client.get("/customer/details/")
        self.assertEqual(response.status_code, 200)

    def test_index(self):
        response = self.client.get("/customer/index/")
        self.assertEqual(response.status_code, 200)
```

### 定制测试客户端

**SimpleTestCase.client_class**

**SimpleTestCase.async_client_class**

如果你想使用不同的 [`Client`](#django.test.Client) 或 [`AsyncClient`](#django.test.AsyncClient) 类（例如某个定制了行为的子类），请使用 [`client_class`](#django.test.SimpleTestCase.client_class) 或 [`async_client_class`](#django.test.SimpleTestCase.async_client_class) 类属性。

例如，要定制同步测试客户端：

```python
from django.test import Client, TestCase

class MyTestClient(Client):
    # Specialized methods for your environment
    ...

class MyTest(TestCase):
    client_class = MyTestClient

    def test_my_stuff(self):
        # Here self.client is an instance of MyTestClient...
        call_some_test_code()
```

同样的模式也适用于异步测试客户端：继承 [`AsyncClient`](#django.test.AsyncClient) 并设置 [`async_client_class`](#django.test.SimpleTestCase.async_client_class)。

### 加载 fixture

**TransactionTestCase.fixtures**

对于一个以数据库为后端的网站，如果数据库里没有任何数据，测试用例类的用处就不大。使用 ORM 创建对象会让测试更易读、也更易维护，例如在 [`TestCase.setUpTestData()`](#django.test.TestCase.setUpTestData) 中；不过你也可以使用 [fixture](../../db/fixtures/index.md#fixtures-explanation)。

fixture 是一组 Django 知道如何导入数据库的数据的集合。例如，如果你的站点有用户账户，你可以准备一份假用户账户的 fixture，以便在测试期间填充数据库。

创建 fixture 最直接的方式是使用 [`manage.py dumpdata`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-dumpdata) 命令。这假定你的数据库中已有一些数据。更多细节请参见 [`dumpdata
文档`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-dumpdata)。

创建好 fixture 并把它放到某个 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 应用的 `fixtures` 目录中之后，你就可以通过在 [`django.test.TestCase`](#django.test.TestCase) 子类上指定 `fixtures` 类属性来在单元测试中使用它：

```python
from django.test import TestCase
from myapp.models import Animal

class AnimalTestCase(TestCase):
    fixtures = ["mammals.json", "birds"]

    def setUp(self):
        # Test definitions as before.
        call_setup_methods()

    def test_fluffy_animals(self):
        # A test that uses the fixtures.
        call_some_test_code()
```

具体会发生以下事情：

- 在 `setUpClass()` 期间，所有指定的 fixture 都会被装载。在这个示例中，Django 会先装载名为 `mammals` 的任何 JSON fixture，然后装载名为 `birds` 的任何 fixture。关于定义和装载 fixture 的更多细节，请参见 [Fixtures](../../db/fixtures/index.md#fixtures-explanation) 主题。

对于大多数使用 [`TestCase`](#django.test.TestCase) 的单元测试，Django 不需要做其他事情，因为出于性能考虑，事务被用来在每个测试之后清理数据库。但对于 [`TransactionTestCase`](#django.test.TransactionTestCase)，会发生以下动作：

- 在每个测试结束时，Django 会清空数据库，把数据库恢复到刚调用完 [`migrate`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-migrate) 之后的状态。
- 对于之后的每个测试，fixture 会在 `setUp()` 运行之前被重新装载。

无论如何，你都可以确信某个测试的结果不会受另一个测试或测试执行顺序的影响。

默认情况下，fixture 只会装载到 `default` 数据库。如果你使用多个数据库并设置了 [`TransactionTestCase.databases`](#django.test.TransactionTestCase.databases)，fixture 会被装载到所有指定的数据库中。

### URLconf 配置

如果你的应用提供视图，你可能想编写一些使用测试客户端来检验这些视图的测试。然而，最终用户可以在他们选择的任何 URL 上部署你应用中的视图。这意味着你的测试不能依赖“视图将在某个特定 URL 上可用”这一事实。请用 `@override_settings(ROOT_URLCONF=...)` 装饰测试类或测试方法，以配置 URLconf。

### 多数据库支持

**TransactionTestCase.databases**

Django 会为在设置中 [`DATABASES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATABASES) 定义里定义的、且被至少一个测试通过 `databases` 引用的每个数据库，建立一个对应的测试数据库。

然而，运行 Django `TestCase` 所花时间的一大部分都消耗在调用 `flush` 上，该调用确保你在每次测试运行结束时拥有一个干净的数据库。如果你有多个数据库，就需要多次 flush（每个数据库一次），这可能是一件很耗时的活动——尤其是在你的测试并不需要测试多数据库活动的情况下。

作为一项优化，Django 在每次测试运行结束时只清空 `default` 数据库。如果你的环境包含多个数据库，而你有某个测试要求每个数据库都是干净的，可以在测试套件上使用 `databases` 属性来请求额外需要清空的数据库。

例如：

```python
class TestMyViews(TransactionTestCase):
    databases = {"default", "other"}

    def test_index_page_view(self):
        call_some_test_code()
```

这个测试用例类会在运行 `test_index_page_view` 之后清空 `default` 和 `other` 测试数据库。你也可以使用 `'__all__'` 来指定必须清空所有测试数据库。

`databases` 标志还控制 [`TransactionTestCase.fixtures`](#django.test.TransactionTestCase.fixtures) 会被装载到哪些数据库。默认情况下，fixture 只装载到 `default` 数据库。

对不在 `databases` 中的数据库进行查询会产生断言错误，以防止状态在测试之间泄漏。

**TestCase.databases**

默认情况下，在 `TestCase` 执行期间只有 `default` 数据库会被包裹在事务中，尝试查询其他数据库会导致断言错误，以防止状态在测试之间泄漏。

在测试类上使用 `databases` 类属性来请求对非 `default` 数据库进行事务包裹。

例如：

```python
class OtherDBTests(TestCase):
    databases = {"other"}

    def test_other_db_query(self): ...
```

这个测试只允许查询 `other` 数据库。与 [`SimpleTestCase.databases`](#django.test.SimpleTestCase.databases) 和 [`TransactionTestCase.databases`](#django.test.TransactionTestCase.databases) 一样，可以使用 `'__all__'` 常量来指定该测试应允许查询所有数据库。

### 覆盖设置

> **警告**
>
> 在测试中临时修改设置的值时，请使用下面的函数。不要直接操作 `django.conf.settings`，因为 Django 不会在这样的操作之后恢复原始值。

**SimpleTestCase.settings()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/testcases.py#L394)**

出于测试目的，临时修改某个设置并在运行测试代码之后恢复原值往往很有用。针对这种用例，Django 提供了一个标准的[上下文管理器](https://docs.python.org/3/reference/datamodel.html#context-managers)，名为 [`settings()`](#django.test.SimpleTestCase.settings)，可以这样使用：

```python
from django.test import TestCase

class LoginTestCase(TestCase):
    def test_login(self):
        # First check for the default behavior
        response = self.client.get("/sekrit/")
        self.assertRedirects(response, "/accounts/login/?next=/sekrit/")

        # Then override the LOGIN_URL setting
        with self.settings(LOGIN_URL="/other/login/"):
            response = self.client.get("/sekrit/")
            self.assertRedirects(response, "/other/login/?next=/sekrit/")
```

这个示例会为 `with` 块中的代码覆盖 [`LOGIN_URL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LOGIN_URL) 设置，并在之后把它的值重置为之前的状态。

**SimpleTestCase.modify_settings()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/testcases.py#L401)**

重新定义包含一组值的设置可能会变得很笨拙。在实践中，添加或删除值往往已经足够。Django 提供了 [`modify_settings()`](#django.test.SimpleTestCase.modify_settings) 上下文管理器来更方便地修改设置：

```python
from django.test import TestCase

class MiddlewareTestCase(TestCase):
    def test_cache_middleware(self):
        with self.modify_settings(
            MIDDLEWARE={
                "append": "django.middleware.cache.FetchFromCacheMiddleware",
                "prepend": "django.middleware.cache.UpdateCacheMiddleware",
                "remove": [
                    "django.contrib.sessions.middleware.SessionMiddleware",
                    "django.contrib.auth.middleware.AuthenticationMiddleware",
                    "django.contrib.messages.middleware.MessageMiddleware",
                ],
            }
        ):
            response = self.client.get("/")
            # ...
```

对于每个动作，你可以提供一组值或一个字符串。当该值已存在于列表中时，`append` 和 `prepend` 不会产生效果；当该值不存在时，`remove` 也不会产生效果。

**override_settings(***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/utils.py#L483)**

如果你想为某个测试方法覆盖设置，Django 提供了 [`override_settings()`](#django.test.override_settings) [装饰器](https://docs.python.org/3/glossary.html#term-decorator)：

```python
from django.test import TestCase, override_settings

class LoginTestCase(TestCase):
    @override_settings(LOGIN_URL="/other/login/")
    def test_login(self):
        response = self.client.get("/sekrit/")
        self.assertRedirects(response, "/other/login/?next=/sekrit/")
```

该装饰器也可以应用到 [`TestCase`](#django.test.TestCase) 类上：

```python
from django.test import TestCase, override_settings

@override_settings(LOGIN_URL="/other/login/")
class LoginTestCase(TestCase):
    def test_login(self):
        response = self.client.get("/sekrit/")
        self.assertRedirects(response, "/other/login/?next=/sekrit/")
```

**modify_settings(**args*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/utils.py#L568)**

同样地，Django 提供了 [`modify_settings()`](#django.test.modify_settings) 装饰器：

```python
from django.test import TestCase, modify_settings

class MiddlewareTestCase(TestCase):
    @modify_settings(
        MIDDLEWARE={
            "append": "django.middleware.cache.FetchFromCacheMiddleware",
            "prepend": "django.middleware.cache.UpdateCacheMiddleware",
        }
    )
    def test_cache_middleware(self):
        response = self.client.get("/")
        # ...
```

该装饰器也可以应用到测试用例类上：

```python
from django.test import TestCase, modify_settings

@modify_settings(
    MIDDLEWARE={
        "append": "django.middleware.cache.FetchFromCacheMiddleware",
        "prepend": "django.middleware.cache.UpdateCacheMiddleware",
    }
)
class MiddlewareTestCase(TestCase):
    def test_cache_middleware(self):
        response = self.client.get("/")
        # ...
```

> **注意**
>
> 给定一个类时，这些装饰器会直接修改该类并返回它；它们不会创建并返回该类的修改副本。因此，如果你试图调整上面的示例，把返回值赋给 `LoginTestCase` 或 `MiddlewareTestCase` 之外的其他名称，你可能会惊讶地发现原来的测试用例类同样受到了该装饰器的影响。对于给定的类，[`modify_settings()`](#django.test.modify_settings) 总是在 [`override_settings()`](#django.test.override_settings) 之后应用。

> **警告**
>
> 设置文件中包含一些只在 Django 内部初始化期间才会被读取的设置。如果你用 `override_settings` 修改它们，当你通过 `django.conf.settings` 模块访问时该设置确实被修改了，然而 Django 内部是以另一种方式访问它的。实际上，对这类设置使用 [`override_settings()`](#django.test.override_settings) 或 [`modify_settings()`](#django.test.modify_settings) 大概不会达到你期望的效果。
>
> 我们不建议修改 [`DATABASES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATABASES) 设置。修改 [`CACHES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES) 设置是可行的，但如果你使用的是利用缓存的内部实现（例如 [`django.contrib.sessions`](../../http/sessions/index.md#module-django.contrib.sessions)），那会有点棘手。例如，在使用缓存会话并覆盖 [`CACHES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES) 的测试中，你将不得不重新初始化会话后端。
>
> 最后，避免把你的设置别名成模块级常量，因为 `override_settings()` 对这样的值不起作用，它们只在模块第一次被导入时求值一次。

你也可以在覆盖设置之后通过删除某个设置来模拟它不存在，像这样：

```python
@override_settings()
def test_something(self):
    del settings.LOGIN_URL
    ...
```

覆盖设置时，务必处理这样一种情况：应用代码使用了缓存或类似特性，即使设置被修改也仍然保留着状态。Django 提供了 [`django.test.signals.setting_changed`](https://docs.djangoproject.com/en/6.1/ref/signals/#django.test.signals.setting_changed) 信号，让你可以注册回调，在设置变更时清理或重置状态。

Django 自身就使用这个信号来重置各种数据：

| 被覆盖的设置 | 被重置的数据 |
|---|---|
| USE_TZ, TIME_ZONE | 数据库时区 |
| TEMPLATES | 模板引擎 |
| FORM_RENDERER | 默认渲染器 |
| SERIALIZATION_MODULES | 序列化器缓存 |
| LOCALE_PATHS, LANGUAGE_CODE | 默认翻译和已加载的翻译 |
| STATIC_ROOT, STATIC_URL, STORAGES | 存储配置 |

### 隔离应用

**utils.isolate_apps(**app_labels*, *attr_name=None*, *kwarg_name=None*)**

把被包裹的上下文中定义的模型注册到它们自己独立的 [`apps`](https://docs.djangoproject.com/en/6.1/ref/applications/#django.apps.apps) 注册表。在为测试创建模型类时这个功能很有用，因为这些类之后会被干净地删除，也不存在名称冲突的风险。

隔离注册表应包含的应用标签必须作为单独的参数传入。你可以把 `isolate_apps()` 用作装饰器或上下文管理器。例如：

```python
from django.db import models
from django.test import SimpleTestCase
from django.test.utils import isolate_apps

class MyModelTests(SimpleTestCase):
    @isolate_apps("app_label")
    def test_model_definition(self):
        class TestModel(models.Model):
            pass

        ...
```

……或者：

```python
with isolate_apps("app_label"):

    class TestModel(models.Model):
        pass

    ...
```

装饰器形式也可以应用到类上。

可以指定两个可选的关键字参数：

- `attr_name`：当用作类装饰器时，被赋予隔离注册表的属性。
- `kwarg_name`：当用作函数装饰器时，用于传递隔离注册表的关键字参数。

当用作类装饰器时，可以通过 `attr_name` 参数，把用于隔离模型注册的临时 `Apps` 实例作为属性取回：

```python
@isolate_apps("app_label", attr_name="apps")
class TestModelDefinition(SimpleTestCase):
    def test_model_definition(self):
        class TestModel(models.Model):
            pass

        self.assertIs(self.apps.get_model("app_label", "TestModel"), TestModel)
```

……或者，当用作方法装饰器时，通过 `kwarg_name` 参数把它作为测试方法的一个参数取回：

```python
class TestModelDefinition(SimpleTestCase):
    @isolate_apps("app_label", kwarg_name="apps")
    def test_model_definition(self, apps):
        class TestModel(models.Model):
            pass

        self.assertIs(apps.get_model("app_label", "TestModel"), TestModel)
```

### 清空测试发件箱

如果你使用 Django 的任何自定义 `TestCase` 类，测试运行器会在每个测试用例开始时清空测试邮件发件箱的内容。

关于测试期间邮件服务的更多细节，请参见下面的[邮件服务](#email-services)。

### 断言

正如 Python 普通的 [`unittest.TestCase`](https://docs.python.org/3/library/unittest.html#unittest.TestCase) 类实现了 [`assertTrue()`](https://docs.python.org/3/library/unittest.html#unittest.TestCase.assertTrue) 和 [`assertEqual()`](https://docs.python.org/3/library/unittest.html#unittest.TestCase.assertEqual) 之类的断言方法，Django 自定义的 [`TestCase`](#django.test.TestCase) 类也提供了许多对测试 Web 应用很有用的自定义断言方法：

这些断言方法中大多数给出的失败消息都可以用 `msg_prefix` 参数定制。该字符串会被添加到断言生成的任何失败消息之前。这让你可以提供额外的细节，帮助你定位测试套件中失败的位置和原因。

**SimpleTestCase.assertRaisesMessage(*expected_exception*, *expected_message*, *callable*, **args*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/testcases.py#L866)**

**SimpleTestCase.assertRaisesMessage(*expected_exception*, *expected_message*)**

断言执行 `callable` 会抛出 `expected_exception`，并且 `expected_message` 出现在异常消息中。任何其他结果都会被报告为失败。它是 [`unittest.TestCase.assertRaisesRegex()`](https://docs.python.org/3/library/unittest.html#unittest.TestCase.assertRaisesRegex) 的简化版本，区别在于 `expected_message` 不会被当作正则表达式处理。

如果只给出 `expected_exception` 和 `expected_message` 两个参数，则返回一个上下文管理器，以便被测试的代码可以内联书写，而不是写成函数：

```python
with self.assertRaisesMessage(ValueError, "invalid literal for int()"):
    int("a")
```

**SimpleTestCase.assertWarnsMessage(*expected_warning*, *expected_message*, *callable*, **args*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/testcases.py#L888)**

**SimpleTestCase.assertWarnsMessage(*expected_warning*, *expected_message*)**

与 [`SimpleTestCase.assertRaisesMessage()`](#django.test.SimpleTestCase.assertRaisesMessage) 类似，但对应的是 [`assertWarnsRegex()`](https://docs.python.org/3/library/unittest.html#unittest.TestCase.assertWarnsRegex) 而不是 [`assertRaisesRegex()`](https://docs.python.org/3/library/unittest.html#unittest.TestCase.assertRaisesRegex)。

**SimpleTestCase.assertFieldOutput(*fieldclass*, *valid*, *invalid*, *field_args=None*, *field_kwargs=None*, *empty_value=''*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/testcases.py#L902)**

断言表单字段在各种输入下的行为是正确的。

**参数：**

- **fieldclass** —— 要测试的字段的类。
- **valid** —— 一个字典，把合法输入映射到其期望的清理后的值。
- **invalid** —— 一个字典，把非法输入映射到一条或多条抛出的错误消息。
- **field_args** —— 用于实例化该字段的 args。
- **field_kwargs** —— 用于实例化该字段的 kwargs。
- **empty_value** —— `empty_values` 中各输入的期望清理输出。

例如，下面的代码测试 `EmailField` 接受 `a@a.com` 作为合法的电子邮件地址，但会以合理的错误消息拒绝 `aaa`：

```python
self.assertFieldOutput(
    EmailField, {"a@a.com": "a@a.com"}, {"aaa": ["Enter a valid email address."]}
)
```

**SimpleTestCase.assertFormError(*form*, *field*, *errors*, *msg_prefix=''*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/testcases.py#L698)**

断言表单上的某个字段会抛出提供的错误列表。

`form` 是一个 `Form` 实例。该表单必须是[已绑定的](https://docs.djangoproject.com/en/6.1/ref/forms/api/#ref-forms-api-bound-unbound)，但不一定已校验（`assertFormError()` 会自动对表单调用 `full_clean()`）。

`field` 是要检查的表单字段名。要检查表单的[`非字段错误`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.Form.non_field_errors)，请使用 `field=None`。

`errors` 是该字段预期具有的所有错误字符串组成的列表。如果你只期望一个错误，也可以传入单个错误字符串，这意味着 `errors='error message'` 与 `errors=['error message']` 相同。

**SimpleTestCase.assertFormSetError(*formset*, *form_index*, *field*, *errors*, *msg_prefix=''*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/testcases.py#L713)**

断言 `formset` 在渲染时会抛出提供的错误列表。

`formset` 是一个 `FormSet` 实例。该 formset 必须是已绑定的，但不一定已校验（`assertFormSetError()` 会自动对 formset 调用 `full_clean()`）。

`form_index` 是 `FormSet` 中该表单的编号（从 0 开始）。使用 `form_index=None` 来检查 formset 的非表单错误，即调用 `formset.non_form_errors()` 时得到的错误。在这种情况下你也必须使用 `field=None`。

`field` 和 `errors` 的含义与 `assertFormError()` 的参数相同。

**SimpleTestCase.assertContains(*response*, *text*, *count=None*, *status_code=200*, *msg_prefix=''*, *html=False*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/testcases.py#L596)**

断言某个 [`HttpResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse) 产生了给定的 [`status_code`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse.status_code)，并且 `text` 出现在它的 [`content`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse.content) 中。如果提供了 `count`，则 `text` 必须在响应中恰好出现 `count` 次。

把 `html` 设为 `True` 以把 `text` 当作 HTML 处理。与响应内容的比较将基于 HTML 语义而不是逐字符相等。大多数情况下空白会被忽略，属性的顺序也不重要。更多细节参见 [`assertHTMLEqual()`](#django.test.SimpleTestCase.assertHTMLEqual)。

**SimpleTestCase.assertNotContains(*response*, *text*, *status_code=200*, *msg_prefix=''*, *html=False*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/testcases.py#L630)**

断言某个 [`HttpResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse) 产生了给定的 [`status_code`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse.status_code)，并且 `text` *不*出现在它的 [`content`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse.content) 中。

把 `html` 设为 `True` 以把 `text` 当作 HTML 处理。与响应内容的比较将基于 HTML 语义而不是逐字符相等。大多数情况下空白会被忽略，属性的顺序也不重要。更多细节参见 [`assertHTMLEqual()`](#django.test.SimpleTestCase.assertHTMLEqual)。

**SimpleTestCase.assertTemplateUsed(*response*, *template_name*, *msg_prefix=''*, *count=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/testcases.py#L799)**

断言在渲染该响应时使用了给定名称的模板。

`response` 必须是由测试客户端返回的 [`Response`](#django.test.Response) 实例。

`template_name` 应当是一个字符串，例如 `'admin/index.html'`。

`count` 参数是一个整数，表示该模板应被渲染的次数。默认是 `None`，意味着该模板应被渲染一次或多次。

你可以把它用作上下文管理器，像这样：

```python
with self.assertTemplateUsed("index.html"):
    render_to_string("index.html")
with self.assertTemplateUsed(template_name="index.html"):
    render_to_string("index.html")
```

**SimpleTestCase.assertTemplateNotUsed(*response*, *template_name*, *msg_prefix=''*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/testcases.py#L820)**

断言在渲染该响应时*没有*使用给定名称的模板。

你可以用与 [`assertTemplateUsed()`](#django.test.SimpleTestCase.assertTemplateUsed) 相同的方式把它用作上下文管理器。

**SimpleTestCase.assertURLEqual(*url1*, *url2*, *msg_prefix=''*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/testcases.py#L527)**

断言两个 URL 相同，忽略查询字符串参数之间的顺序（同名参数除外）。例如 `/path/?x=1&y=2` 等于 `/path/?y=2&x=1`，但 `/path/?a=1&a=2` 不等于 `/path/?a=2&a=1`。

**SimpleTestCase.assertRedirects(*response*, *expected_url*, *status_code=302*, *target_status_code=200*, *msg_prefix=''*, *fetch_redirect_response=True*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/testcases.py#L408)**

断言 [`HttpResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse) 返回了一个带重定向状态的响应（依据其 [`status_code`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse.status_code)），重定向到 `expected_url`（包括任何 `GET` 数据），并且最终响应是以 `target_status_code` 收到的。

如果你的请求使用了 `follow` 参数，`expected_url` 和 `target_status_code` 将是重定向链终点的 url 和状态码。

如果 `fetch_redirect_response` 为 `False`，则不会加载最终页面。由于测试客户端无法获取外部 URL，当 `expected_url` 不属于你的 Django 应用时，这会特别有用。

在两个 URL 之间进行比较时，scheme 会被正确处理。如果被重定向到的位置中没有指定任何 scheme，则使用原始请求的 scheme。如果存在，则使用 `expected_url` 中的 scheme 来进行比较。

**SimpleTestCase.assertHTMLEqual(*html1*, *html2*, *msg=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/testcases.py#L955)**

断言字符串 `html1` 和 `html2` 相等。比较基于 HTML 语义。比较会考虑以下几点：

- HTML 标签前后的空白被忽略。
- 所有类型的空白都被视为等价。
- 所有未闭合的标签都会被隐式闭合，例如当外围标签被闭合或 HTML 文档结束时。
- 空标签与其自闭合形式等价。
- HTML 元素属性的顺序不重要。
- 不带参数的布尔属性（例如 `checked`）与名称和值都等于该名称的属性等价（参见示例）。
- 指向同一字符的文本、字符引用和实体引用是等价的。

下面的示例都是合法的测试，不会抛出任何 `AssertionError`：

```python
self.assertHTMLEqual(
    "<p>Hello <b>&#x27;world&#x27;!</p>",
    """<p>
        Hello   <b>&#39;world&#39;! </b>
    </p>""",
)
self.assertHTMLEqual(
    '<input type="checkbox" checked="checked" id="id_accept_terms" />',
    '<input id="id_accept_terms" type="checkbox" checked>',
)
```

`html1` 和 `html2` 必须包含 HTML。如果其中之一无法解析，将抛出 `AssertionError`。

出错时的输出可以用 `msg` 参数定制。

**SimpleTestCase.assertHTMLNotEqual(*html1*, *html2*, *msg=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/testcases.py#L979)**

断言字符串 `html1` 和 `html2` *不*相等。比较基于 HTML 语义。详情参见 [`assertHTMLEqual()`](#django.test.SimpleTestCase.assertHTMLEqual)。

`html1` 和 `html2` 必须包含 HTML。如果其中之一无法解析，将抛出 `AssertionError`。

出错时的输出可以用 `msg` 参数定制。

**SimpleTestCase.assertXMLEqual(*xml1*, *xml2*, *msg=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/testcases.py#L1063)**

断言字符串 `xml1` 和 `xml2` 相等。比较基于 XML 语义。与 [`assertHTMLEqual()`](#django.test.SimpleTestCase.assertHTMLEqual) 类似，比较是在解析后的内容上进行的，因此只考虑语义差异，而不考虑语法差异。当任何参数中传入的是无效 XML 时，总是会抛出 `AssertionError`，即使两个字符串完全相同也是如此。

XML 声明、文档类型、处理指令和注释都会被忽略。只比较根元素及其子元素。

出错时的输出可以用 `msg` 参数定制。

**SimpleTestCase.assertXMLNotEqual(*xml1*, *xml2*, *msg=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/testcases.py#L1086)**

断言字符串 `xml1` 和 `xml2` *不*相等。比较基于 XML 语义。详情参见 [`assertXMLEqual()`](#django.test.SimpleTestCase.assertXMLEqual)。

出错时的输出可以用 `msg` 参数定制。

**SimpleTestCase.assertInHTML(*needle*, *haystack*, *count=None*, *msg_prefix=''*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/testcases.py#L992)**

断言 HTML 片段 `needle` 在 `haystack` 中出现一次。

如果指定了整数参数 `count`，那么还会严格校验 `needle` 的occurrences次数。

大多数情况下空白会被忽略，属性的顺序也不重要。更多细节参见 [`assertHTMLEqual()`](#django.test.SimpleTestCase.assertHTMLEqual)。

**SimpleTestCase.assertNotInHTML(*needle*, *haystack*, *msg_prefix=''*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/testcases.py#L1026)**

断言 HTML 片段 `needle` *未*包含在 `haystack` 中。

大多数情况下空白会被忽略，属性的顺序也不重要。更多细节参见 [`assertHTMLEqual()`](#django.test.SimpleTestCase.assertHTMLEqual)。

**SimpleTestCase.assertJSONEqual(*raw*, *expected_data*, *msg=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/testcases.py#L1029)**

断言 JSON 片段 `raw` 和 `expected_data` 相等。适用常用的 JSON 无关空白规则，因为繁重的工作交由 [`json`](https://docs.python.org/3/library/json.html#module-json) 库完成。

出错时的输出可以用 `msg` 参数定制。

**SimpleTestCase.assertJSONNotEqual(*raw*, *expected_data*, *msg=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/testcases.py#L1046)**

断言 JSON 片段 `raw` 和 `expected_data` *不*相等。更多细节参见 [`assertJSONEqual()`](#django.test.SimpleTestCase.assertJSONEqual)。

出错时的输出可以用 `msg` 参数定制。

**TransactionTestCase.assertQuerySetEqual(*qs*, *values*, *transform=None*, *ordered=True*, *msg=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/testcases.py#L1288)**

断言查询集 `qs` 与一个特定的值可迭代对象 `values` 匹配。

如果提供了 `transform`，`values` 会与对 `qs` 的每个成员应用 `transform` 后产生的列表进行比较。

默认情况下，比较还依赖于顺序。如果 `qs` 没有提供隐式排序，你可以把 `ordered` 参数设为 `False`，这样比较会变成 `collections.Counter` 比较。如果顺序未定义（即给定的 `qs` 未排序，而比较对象多于一个有序值），会抛出 `ValueError`。

出错时的输出可以用 `msg` 参数定制。

**TransactionTestCase.assertNumQueries(*num*, *func*, **args*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/testcases.py#L1304)**

断言当以 `*args` 和 `**kwargs` 调用 `func` 时，会执行 `num` 次数据库查询。

如果 `kwargs` 中存在 `"using"` 键，它会被用作要检查查询次数的数据库别名：

```python
self.assertNumQueries(7, my_function, using="non_default_db")
```

如果你希望用 `using` 参数调用某个函数，可以用 `lambda` 包裹该调用以添加一个额外参数：

```python
self.assertNumQueries(7, lambda: my_function(using=7))
```

你也可以把它用作上下文管理器：

```python
with self.assertNumQueries(2):
    Person.objects.create(name="Aaron")
    Person.objects.create(name="Daniel")
```

### 为测试打标签

你可以给测试打标签，以便轻松运行某个特定的子集。例如，你可能会标记快速测试和慢速测试：

```python
from django.test import tag

class SampleTestCase(TestCase):
    @tag("fast")
    def test_fast(self): ...

    @tag("slow")
    def test_slow(self): ...

    @tag("slow", "core")
    def test_slow_but_core(self): ...
```

你也可以给测试用例类打标签：

```python
@tag("slow", "core")
class SampleTestCase(TestCase): ...
```

子类会继承超类的标签，方法会继承其类的标签。给定：

```python
@tag("foo")
class SampleTestCaseChild(SampleTestCase):
    @tag("bar")
    def test(self): ...
```

`SampleTestCaseChild.test` 会被标记为 `'slow'`、`'core'`、`'bar'` 和 `'foo'`。

然后你可以选择要运行哪些测试。例如，只运行快速测试：

**Linux/macOS**

```console
$ ./manage.py test --tag=fast
```

**Windows**

```text
...\> manage.py test --tag=fast
```

或者运行快速测试和核心测试（尽管它很慢）：

**Linux/macOS**

```console
$ ./manage.py test --tag=fast --tag=core
```

**Windows**

```text
...\> manage.py test --tag=fast --tag=core
```

你也可以按标签排除测试。要运行核心测试但排除慢速的：

**Linux/macOS**

```console
$ ./manage.py test --tag=core --exclude-tag=slow
```

**Windows**

```text
...\> manage.py test --tag=core --exclude-tag=slow
```

[`test --exclude-tag`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#cmdoption-test-exclude-tag) 的优先级高于 [`test --tag`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#cmdoption-test-tag)，因此如果一个测试有两个标签，你选择了其中一个而排除了另一个，该测试就不会运行。

## 测试异步代码

如果你只是想测试异步视图的输出，标准测试客户端会在它们各自的异步循环中运行它们，你无需额外做任何工作。

不过，如果你想为 Django 项目编写完全异步的测试，就需要考虑几件事。

首先，你的测试必须是测试类上的 `async def` 方法（以便为它们提供异步上下文）。Django 会自动检测任何 `async def` 测试并包裹它们，使其在自己的事件循环中运行。

如果你在异步函数中进行测试，还必须使用异步测试客户端。它可以通过 `django.test.AsyncClient` 使用，或在任何测试中通过 `self.async_client` 使用。

**class AsyncClient(*enforce_csrf_checks=False*, *raise_request_exception=True*, ***, *headers=None*, *query_params=None*, ***defaults*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/client.py#L1401)**

`AsyncClient` 的方法和签名与同步（普通）测试客户端相同，但有以下例外：

- 在初始化时，`defaults` 中的任意关键字参数会被直接加入 ASGI scope。
- 作为 `extra` 关键字参数传入的头不应带有同步客户端所要求的 `HTTP_` 前缀（参见 [`Client.get()`](#django.test.Client.get)）。例如，下面是设置 HTTP `Accept` 头的方式：

  ```pycon
  >>> c = AsyncClient()
  >>> c.get("/customers/details/", {"name": "fred", "age": 7}, ACCEPT="application/json")
  ```

使用 `AsyncClient` 时，任何发起请求的方法都必须被 await：

```python
async def test_my_thing(self):
    response = await self.async_client.get("/some-url/")
    self.assertEqual(response.status_code, 200)
```

异步客户端也可以调用同步视图；它会走 Django 的[异步请求路径](../../async/index.md)，该路径两者都支持。通过 `AsyncClient` 调用的任何视图，其 `request` 都会是 `ASGIRequest` 对象，而不是普通客户端创建的 `WSGIRequest`。

> **警告**
>
> 如果你使用测试装饰器，它们必须与异步兼容才能确保正确工作。Django 内置的装饰器行为是正确的，但第三方装饰器可能看起来没有执行（它们会“包裹”执行流程中错误的部分，而不是你的测试）。
>
> 如果你需要使用这些装饰器，那么你应该改为在测试方法*内部*用 [`async_to_sync()`](../../async/index.md#asgiref.sync.async_to_sync) 装饰你的测试方法：
>
> ```python
> from asgiref.sync import async_to_sync
> from django.test import TestCase
>
>
> class MyTests(TestCase):
>     @mock.patch(...)
>     @async_to_sync
>     async def test_my_thing(self): ...
> ```

## 邮件服务

如果你的任何代码使用 [Django 的邮件功能](../../email/index.md)发送邮件，你大概不希望每次运行检验该代码的测试时都真的发送邮件。为此，Django 的测试运行器会自动把所有由 Django 发送的邮件重定向到一个内存发件箱。这让你可以测试发送邮件的方方面面——从发送的消息数量到每条消息的内容——而无需真的发送消息。

测试运行器实现这一点的方式是：把每个已配置的 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 别名的 [`BACKEND`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS-BACKEND) 透明地替换为 `'locmem'` [内存邮件后端](../../email/index.md#topic-email-memory-backend)。（不用担心——这对 Django 之外的其他任何邮件发送者（例如你机器上运行的邮件服务器）没有任何影响。）

**django.core.mail.outbox**

在测试运行期间，每封外发邮件都会被保存在 `django.core.mail.outbox` 中。这是一个包含所有已发送的 [`EmailMessage`](../../email/index.md#django.core.mail.EmailMessage) 实例的列表。`outbox` 属性是一个特殊属性，*只*在使用 `locmem` 邮件后端时才会被创建。它通常并不作为 [`django.core.mail`](../../email/index.md#module-django.core.mail) 模块的一部分存在，你也不能直接导入它。下面的代码展示了如何正确地访问该属性。

下面是一个检查 `django.core.mail.outbox` 的长度和内容的示例测试：

```python
from django.core import mail
from django.test import TestCase

class EmailTest(TestCase):
    def test_send_email(self):
        # Send message.
        mail.send_mail(
            "Subject here",
            "Here is the message.",
            "from@example.com",
            ["to@example.com"],
        )

        # Test that one message has been sent.
        self.assertEqual(len(mail.outbox), 1)

        # Verify that the subject of the first message is correct.
        self.assertEqual(mail.outbox[0].subject, "Subject here")

        # Verify the message was sent with the "default" mailer.
        self.assertEqual(mail.outbox[0].sent_using, "default")
```

Django 6.1 中的变更：

发件箱中的消息新增了 `sent_using` 属性。

如[前文](#emptying-test-outbox)所述，在 Django `*TestCase` 的每个测试开始时，测试发件箱都会被清空。要手动清空发件箱，把一个空列表赋给 `mail.outbox`：

```python
from django.core import mail

# Empty the test outbox
mail.outbox = []
```

## 管理命令

管理命令可以用 [`call_command()`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django.core.management.call_command) 函数来测试。输出可以被重定向到一个 `StringIO` 实例中：

```python
from io import StringIO
from django.core.management import call_command
from django.test import TestCase

class ClosepollTest(TestCase):
    def test_command_output(self):
        out = StringIO()
        call_command("closepoll", poll_ids=[1], stdout=out)
        self.assertIn('Successfully closed poll "1"', out.getvalue())
```

## 跳过测试

unittest 库提供了 [`@skipIf`](https://docs.python.org/3/library/unittest.html#unittest.skipIf) 和 [`@skipUnless`](https://docs.python.org/3/library/unittest.html#unittest.skipUnless) 装饰器，让你在事先知道某些测试在特定条件下会失败时跳过这些测试。

例如，如果你的测试需要某个特定的可选库才能成功，你可以用 [`@skipIf`](https://docs.python.org/3/library/unittest.html#unittest.skipIf) 装饰该测试用例。之后，测试运行器会报告该测试未被运行以及原因，而不是让测试失败或完全省略该测试。

作为对这些跳过测试行为的补充，Django 提供了两个额外的跳过装饰器。这些装饰器不是检查一个通用的布尔值，而是检查数据库的能力，并在数据库不支持某个特定名称的特性时跳过测试。

这些装饰器使用字符串标识符来描述数据库特性。该字符串对应于数据库连接特性类的属性。可用作跳过测试依据的数据库特性的完整列表，请参见 [django.db.backends.base.features.BaseDatabaseFeatures 类](https://github.com/django/django/blob/main/django/db/backends/base/features.py)。

**skipIfDBFeature(**feature_name_strings*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/testcases.py#L1623)**

如果所有指定的数据库特性都受支持，则跳过被装饰的测试或 `TestCase`。

例如，如果数据库支持事务，下面的测试将不会执行（也就是说，它*不会*在 PostgreSQL 下运行，但会在使用 MyISAM 表的 MySQL 下运行）：

```python
class MyTests(TestCase):
    @skipIfDBFeature("supports_transactions")
    def test_transaction_behavior(self):
        # ... conditional test code
        pass
```

**skipUnlessDBFeature(**feature_name_strings*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/test/testcases.py#L1632)**

如果任何指定的数据库特性*不*受支持，则跳过被装饰的测试或 `TestCase`。

例如，下面的测试只有在数据库支持事务时才会执行（也就是说，它会在 PostgreSQL 下运行，但*不会*在使用 MyISAM 表的 MySQL 下运行）：

```python
class MyTests(TestCase):
    @skipUnlessDBFeature("supports_transactions")
    def test_transaction_behavior(self):
        # ... conditional test code
        pass
```
