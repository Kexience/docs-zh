---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/backend/http.html
source_hash: sha256:acd57287fb7e4153db1b267d218f0d72cc6f06f74222de6f07d457a35649817d
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# Web控制器

<a id="controllers"></a>

## 控制器

控制器需要提供可扩展性，很像[`Model`](./orm.md#odoo.models.Model)，但无法使用相同的机制，因为先决条件（已加载模块的数据库）可能尚不可用（例如尚未创建数据库，或尚未选择数据库）。

控制器因此提供了自己的扩展机制，与模型的扩展机制相互独立：

控制器通过从`Controller`[继承](https://docs.python.org/3/tutorial/classes.html#tut-inheritance)来创建。路由通过经[`route()`](#odoo.http.route)装饰的方法来定义：

```
class MyController(odoo.http.Controller):
    @route('/some_url', auth='public')
    def handler(self):
        return stuff()
```

要*重写*控制器，请从其类[继承](https://docs.python.org/3/tutorial/classes.html#tut-inheritance)并重写相关方法，必要时重新公开它们：

```
class Extension(MyController):
    @route()
    def handler(self):
        do_before()
        return super(Extension, self).handler()
```

- 使用[`route()`](#odoo.http.route)进行装饰对于保持方法（和路由）可见是必要的：如果在未装饰的情况下重新定义方法，它将变为“未发布”
- 所有方法的装饰器会被合并，如果重写方法的装饰器没有参数，则将保留所有先前的参数，任何提供的参数都将重写先前定义的参数，例如：
  ```
class Restrict(MyController):
    @route(auth='user')
    def handler(self):
        return super(Restrict, self).handler()
```
  将把`/some_url`从公共认证更改为用户认证（需要登录）

<a id="api"></a>

## API

### 路由

`@odoo.http.route(route=None, **routing)`

装饰控制器方法，以便将与给定URL和选项匹配的传入请求路由到被装饰的方法。

> **警告**
> 在控制器扩展中重写任何方法时，必须重新装饰，但参数可以省略。有关更多详细信息，请参见`Controller`。

- **参数** — - **route** (*Union**[*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*,**Iterable**[*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*]**]*) – 被装饰方法所服务的路径。与此路由匹配的传入HTTP请求路径将被路由到此被装饰方法。有关路由表达式的格式，请参见[werkzeug路由文档](http://werkzeug.pocoo.org/docs/routing/)。 - **type** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 请求的类型，为`'jsonrpc'`或`'http'`。它描述了在哪里查找请求参数以及如何序列化响应。 - **auth** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 认证方法，为以下之一： - `'user'`：用户必须经过认证，当前请求将使用该用户的权限执行。 - `'bearer'`：用户使用“Authorization”请求头、采用Bearer方案与API令牌进行认证。请求将使用相应用户的权限执行。如果缺少该标头，则请求必须属于认证会话，如同“user”认证方法一样。 - `'public'`：用户可能经过认证，也可能未经认证。如果未经认证，当前请求将使用共享的Public用户执行。 - `'none'`：即使没有数据库，该方法也始终处于活动状态。主要由框架和认证模块使用。请求代码将没有任何工具来访问当前用户。 - **methods** (*Iterable**[*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*]*) – 此路由适用的http方法（动词）列表。如果未指定，则允许所有方法。 - **cors** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – Access-Control-Allow-Origin跨域指令值。 - **csrf** ([*bool*](https://docs.python.org/3/library/functions.html#bool)) – 是否应为该路由启用CSRF保护。对于`'http'`类型请求，默认启用；对于`'jsonrpc'`类型请求，默认禁用。 - **readonly** (*Union**[*[*bool*](https://docs.python.org/3/library/functions.html#bool)*,**Callable**[**[**registry**,**request**]**,*[*bool*](https://docs.python.org/3/library/functions.html#bool)*]**]*) – 此端点是否应在只读副本而非（默认）主读写数据库上打开游标。 - **handle_params_access_error** (*Callable**[**[*[*Exception*](https://docs.python.org/3/library/exceptions.html#Exception)*]**,**Response**]*) – 如果从URL参数检索记录时发生错误（访问错误或缺失错误），则实现自定义行为。 - **captcha** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 验证码的动作名称。设置后，将根据验证码实现验证请求。若验证失败，这些请求将返回UserError。 - **save_session** ([*bool*](https://docs.python.org/3/library/functions.html#bool)) – 是否应在http响应上设置session_id Cookie并将脏会话保存到磁盘。对于`auth='bearer'`，默认为`False`。其他情况下默认为`True`。

<a id="request"></a>

### 请求

请求对象会在请求开始时自动设置在`odoo.http.request`上。

`class odoo.http.Request(httprequest)`

传入HTTP请求的包装器，带有反序列化后的请求参数、会话实用工具和请求分发逻辑。

`update_env(user=None, context=None, su=None)`

更新当前请求的环境。

- **参数** — - **user** (int或`res.users record`) – 更改当前用户的可选用户／用户编号 - **context** ([*dict*](https://docs.python.org/3/library/stdtypes.html#dict)) – 更改当前上下文的可选上下文字典 - **su** ([*bool*](https://docs.python.org/3/library/functions.html#bool)) – 更改超级用户模式的可选布尔值

`update_context(**overrides)`

使用`overrides`的值重写当前请求的环境上下文。要替换整个上下文，请改用[`update_env()`](#odoo.http.Request.update_env)。

`csrf_token(time_limit=None)`

为当前会话生成并返回CSRF令牌

- **参数** — **time_limit** (*Optional**[*[*int*](https://docs.python.org/3/library/functions.html#int)*]*) – CSRF令牌应仅在指定持续时间（以秒为单位）内有效，默认为48小时，`None`表示令牌在当前用户会话有效期内一直有效。
- **返回** — ASCII令牌字符串
- **返回类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`validate_csrf(csrf)`

给定的csrf令牌是否有效？

- **参数** — **csrf** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 要验证的令牌。
- **返回** — 有效时为`True`，无效时为`False`。
- **返回类型** — [bool](https://docs.python.org/3/library/functions.html#bool)

`default_lang()`

根据请求规范返回默认用户语言

- **返回** — 如果指定了首选语言则返回该语言，否则返回‘en_US’
- **返回类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`get_http_params()`

从查询字符串和正文中存在的表单（包括application/x-www-form-urlencoded和multipart/form-data）中提取key=value对。

- **返回** — 合并后的键值对。
- **返回类型** — [dict](https://docs.python.org/3/library/stdtypes.html#dict)

`make_response(data, headers=None, cookies=None, status=200)`

非HTML响应或带有自定义响应头或Cookie的HTML响应的辅助函数。

虽然处理程序可以直接以字符串形式返回要发送页面的HTML标记，但如果返回非HTML数据，则需要创建完整的响应对象，否则客户端将无法正确解释返回的数据。

- **参数** — - **data** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 响应正文 - **status** ([*int*](https://docs.python.org/3/library/functions.html#int)) – http状态码 - **headers** (`[(name, value)]`) – 要在响应上设置的HTTP标头 - **cookies** ([*collections.abc.Mapping*](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)) – 要在客户端上设置的Cookie
- **返回** — 响应对象。
- **返回类型** — [`Response`](#odoo.http.Response)

`make_json_response(data, headers=None, cookies=None, status=200)`

JSON响应的辅助函数，它将`data`进行json序列化，并在未提供时相应地设置Content-Type标头。

- **参数** — - **data** – 将被json序列化到响应正文中的数据 - **status** ([*int*](https://docs.python.org/3/library/functions.html#int)) – http状态码 - **headers** (*List**[**(*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*,*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*)**]*) – 要在响应上设置的HTTP标头 - **cookies** ([*collections.abc.Mapping*](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)) – 要在客户端上设置的Cookie
- **返回类型** — [`Response`](#odoo.http.Response)

`not_found(description=None)`

[HTTP 404](http://tools.ietf.org/html/rfc7231#section-6.5.4)（未找到）响应的快捷方式

`render(template, qcontext=None, lazy=True, **kw)`

QWeb模板的延迟渲染。

给定模板的实际渲染将在分发结束时进行。同时，可以更改模板和／或qcontext，甚至可以将其替换为静态响应。

- **参数** — - **template** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 要渲染的模板 - **qcontext** ([*dict*](https://docs.python.org/3/library/stdtypes.html#dict)) – 要使用的渲染上下文 - **lazy** ([*bool*](https://docs.python.org/3/library/functions.html#bool)) – 是否应将模板渲染推迟到最后一刻 - **kw** ([*dict*](https://docs.python.org/3/library/stdtypes.html#dict)) – 转发给werkzeug的Response对象

`reroute(path, query_string=None)`

使用新路径和查询字符串重写当前请求URL。这相当于轻量重定向，它不会向浏览器返回3xx响应，但仍会更改当前URL。

`class odoo.http.JsonRPCDispatcher(request)`

`classmethod is_compatible_with(request)`

确定当前请求是否与此分发器兼容。

`dispatch(endpoint, args)`

基于HTTP的[JSON-RPC 2](http://www.jsonrpc.org/specification)。

我们的实现在两点上与规范不同：

1. JSON-RPC请求负载的`method`成员被忽略，因为HTTP路径已用于将请求路由到控制器。
2. 我们仅支持按名称的参数结构，即JSON-RPC请求负载的`params`成员必须是JSON对象，而不能是JSON数组。

此外，可以通过特殊的`context`参数传递替换会话上下文的上下文，该参数在调用端点之前会被移除。

成功的请求：

```
--> {"jsonrpc": "2.0", "method": "call", "params": {"arg1": "val1" }, "id": null}

<-- {"jsonrpc": "2.0", "result": { "res1": "val1" }, "id": null}
```

产生错误的请求：

```
--> {"jsonrpc": "2.0", "method": "call", "params": {"arg1": "val1" }, "id": null}

<-- {"jsonrpc": "2.0", "error": {"code": 1, "message": "End user error message.", "data": {"code": "codestring", "debug": "traceback" } }, "id": null}
```

`handle_error(exc: Exception) → collections.abc.Callable`

处理在向`type='jsonrpc'`路由分发请求期间发生的任何异常。同时处理在没有路由与请求路径匹配、无法提供回退页面且请求`Content-Type`为json时发生的异常。

- **参数** — **exc** – 发生的异常。
- **返回** — WSGI应用程序

`class odoo.http.HttpDispatcher(request)`

`classmethod is_compatible_with(request)`

确定当前请求是否与此分发器兼容。

`dispatch(endpoint, args)`

在向`type='http'`路由分发请求时，执行http相关操作，例如反序列化请求正文和查询字符串以及检查cors／csrf。

有关兼容的端点返回类型，请参见`load()`方法。

`handle_error(exc: Exception) → collections.abc.Callable`

处理在向`type='http'`路由分发请求期间发生的任何异常。同时处理在没有路由与请求路径匹配、无法提供回退页面且请求`Content-Type`不是json时发生的异常。

- **参数** — **exc** ([*Exception*](https://docs.python.org/3/library/exceptions.html#Exception)) – 发生的异常。
- **返回** — WSGI应用程序

<a id="response"></a>

### 响应

`odoo.http.Response`

`odoo.http._Response`的别名

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/backend/http.html
