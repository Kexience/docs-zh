---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/external_api.html
source_hash: sha256:e01ad98038cc39915bbf67ab5041538ab50cd1c25b1900e3dd38739191dceead
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 外部JSON-2 API

19.0版新增。

Odoo通常通过模块在内部进行扩展，但其许多功能及其所有数据也可从外部获得，用于分析或与各种其他软件集成。[模型](./backend/orm.md#reference-orm-model)API的一部分可通过`/json/2`端点轻松地经由HTTP获得。

可用的实际模型、字段和方法因每个数据库而异，可在其`/doc`页面上查阅。

> **注意**
> 通过外部API访问数据仅适用于*Custom* Odoo定价计划。*One App Free*或*Standard*计划不提供对外部API的访问。有关更多信息，请访问[Odoo定价页面](https://www.odoo.com/pricing-plan)或联系您的客户成功经理。

<a id="api"></a>

## API

<a id="request"></a>

### 请求

在`/json/2/<model>/<method>`URL处发布JSON对象。

**HTTP标头**

- **Host** —必需，服务器的主机名。
- **Authorization** —必需，后跟[API密钥](#reference-external-api-api-key)的`bearer`。
- **Content-Type** —必需，`application/json`，建议包含字符集。
- **X-Odoo-Database** —可选，要连接的数据库的名称。
- **User-Agent** —推荐，您的软件的名称。

**URL路径**

- **model** —必需，技术模型名称。
- **method** —必需，要执行的方法。

**正文JSON对象**

- **ids** —要在其上执行方法的记录ID数组。在调用经`@api.model`装饰的方法时为空或省略。
- **context** —可选，附加值的对象。例如`{"lang": "en_US"}`。
- ***param*** —根据需要多次出现，该方法的参数。

> **示例**
> ```http
POST /json/2/res.partner/search_read HTTP/1.1
Host: mycompany.example.com
X-Odoo-Database: mycompany
Authorization: bearer 6578616d706c65206a736f6e20617069206b6579
Content-Type: application/json; charset=utf-8
User-Agent: mysoftware python-requests/2.25.1

{
    "context": {
        "lang": "en_US"
    },
    "domain": [
        ["name", "ilike", "%deco%"],
        ["is_company", "=", true]
    ],
    "fields": ["name"]
}
```

<a id="response"></a>

### 响应

成功情况下，在正文中返回**200**状态以及经JSON序列化的被调用方法的返回值。

> **示例**
> ```http
HTTP/1.1 200 OK
Content-Type: application/json; charset=utf-8

[
   {"id": 25, "name": "Deco Addict"}
]
```

出错情况下，在正文中返回**4xx**/**5xx**状态以及经JSON序列化的错误对象。

- **name** —发生的Python异常的完全限定名称。
- **message** —异常消息，通常与`arguments[0]`相同。
- **arguments** —所有异常参数。
- **context** —请求使用的上下文。
- **debug** —异常回溯，用于调试目的。

> **示例**
> ```http
HTTP/1.1 401 Unauthorized
Content-Type: application/json; charset=utf-8

{
  "name": "werkzeug.exceptions.Unauthorized",
  "message": "Invalid apikey",
  "arguments": ["Invalid apikey", 401],
  "context": {},
  "debug": "Traceback (most recent call last):\n  File \"/opt/Odoo/community/odoo/http.py\", line 2212, in _transactioning\n    return service_model.retrying(func, env=self.env)\n  File \"/opt/Odoo/community/odoo/service/model.py\", line 176, in retrying\n    result = func()\n  File \"/opt/Odoo/community/odoo/http.py\", line 2177, in _serve_ir_http\n    self.registry['ir.http']._authenticate(rule.endpoint)\n  File \"/opt/Odoo/community/odoo/addons/base/models/ir_http.py\", line 274, in _authenticate\n    cls._authenticate_explicit(auth)\n  File \"/opt/Odoo/community/odoo/addons/base/models/ir_http.py\", line 283, in _authenticate_explicit\n    getattr(cls, f'_auth_method_{auth}')()\n  File \"/opt/Odoo/community/odoo/addons/base/models/ir_http.py\", line 240, in _auth_method_bearer\n    raise werkzeug.exceptions.Unauthorized(\nwerkzeug.exceptions.Unauthorized: 401 Unauthorized: Invalid apikey\n"
}
```
>
> ```
Traceback (most recent call last):
  File "/opt/Odoo/community/odoo/http.py", line 2212, in _transactioning
    return service_model.retrying(func, env=self.env)
  File "/opt/Odoo/community/odoo/service/model.py", line 176, in retrying
    result = func()
  File "/opt/Odoo/community/odoo/http.py", line 2177, in _serve_ir_http
    self.registry['ir.http']._authenticate(rule.endpoint)
  File "/opt/Odoo/community/odoo/addons/base/models/ir_http.py", line 274, in _authenticate
    cls._authenticate_explicit(auth)
  File "/opt/Odoo/community/odoo/addons/base/models/ir_http.py", line 283, in _authenticate_explicit
    getattr(cls, f'_auth_method_{auth}')()
  File "/opt/Odoo/community/odoo/addons/base/models/ir_http.py", line 240, in _auth_method_bearer
    raise werkzeug.exceptions.Unauthorized(
werkzeug.exceptions.Unauthorized: 401 Unauthorized: Invalid apikey
```

<a id="configuration"></a>

## 配置

<a id="api-keys"></a>

### API密钥

#### 手动生成密钥

必须在`Authorization`请求标头中将API密钥设置为持有者令牌。

通过偏好设置‣账户安全‣新建API密钥为用户创建新的API密钥。

| ![../../_images/preferences2.png](https://www.odoo.com/documentation/19.0/_images/preferences2.png) | ![../../_images/account-security2.png](https://www.odoo.com/documentation/19.0/_images/account-security2.png) | ![../../_images/new-api-key.png](https://www.odoo.com/documentation/19.0/_images/new-api-key.png) |
|---|---|---|

创建新的API密钥需要描述和有效期。描述使得识别该密钥成为可能，并可在以后确定该密钥是否仍在使用或应被删除。有效期决定该密钥的生命周期，在此之后该密钥将失效。建议为交互式使用设置较短的有效期（通常为一天）。出于安全原因，无法创建有效期超过三个月的密钥。这意味着长期密钥必须至少每三个月轮换一次。

Generate Key按钮会创建一个高强度的160位随机密钥。该密钥值仅在创建期间显示一次，以后无法检索。请立即复制该密钥并妥善保存。如果该密钥被泄露或丢失，请立即将其删除并生成新的密钥。

有关API密钥管理的进一步指导，请参阅[OWASP密钥管理速查表](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html#secrets-management-cheat-sheet)。

#### 编程式密钥管理

Odoo提供了以编程式生成和撤销API密钥的RPC方法。

##### 前提条件

默认情况下，编程式API密钥管理仅限于具有*Settings*管理访问权限的用户。

要允许其他用户以编程式管理API密钥，请导航至Settings‣Technical‣System Parameters，并将参数`base.enable_programmatic_api_keys`设置为`True`。

##### 密钥生成

可以使用`res.users.apikeys.generate()`生成API密钥。

该方法接受以下参数：

- `key` (string)：现有有效API密钥
- `scope` (string or `null`)：分配给新密钥的范围
- `name` (string)：人类可读的标签
- `expiration_date` (string)：格式为ISO 8601的到期日期（例如`"2026-05-19"`）

范围限制了API密钥可使用的位置。

`rpc`范围是通过带有`auth='bearer'`的控制器进行RPC访问所用的通用范围。

新密钥通常应使用与现有密钥相同的范围。但是，必要时可以从无范围的密钥创建有范围的密钥。无范围的密钥使用`null`作为其范围值（Python中的`None`）。

到期日期将根据分配给该用户的角色所允许的最大API密钥有效期进行验证。

对于高权限或对外公开的集成，请使用较短的有效期，仅对受到严格控制的内部系统使用较长的有效期。

> **示例**
> ```python
import requests

API_KEY = ...  # get it from a secure location

res_apikey = requests.post(
    f"https://mycompany.example.com/json/2/res.users.apikeys/generate",
    headers={"Authorization": f"bearer {API_KEY}"},
    json={
        "key": API_KEY,
        "scope": None,
        "name": "Some service",
        "expiration_date": "2026-05-19",
    },
)
res_apikey.raise_for_status()
new_apikey = res_apikey.json()

# store the new key securely
```
>
> ```javascript
(async () => {
    const API_KEY = ;  // get it from a secure location
    const headers = {
        "Content-Type": "application/json",
        "Authorization": "bearer " + API_KEY,
    }

    const reqSearch = {
        method: "POST",
        headers: headers,
        body: JSON.stringify({
            "key": API_KEY,
            "scope": null,
            "name": "Some service",
            "expiration_date": "2026-05-19",
        }),
    };
    const resSearch = await fetch("https://mycompany.example.com/json/2/res.users.apikeys/generate", reqSearch);
    if (!resSearch.ok) throw new Error(await resSearch.json());
    const new_apikey = await resSearch.json();

    // store the new key securely
})();
```
>
> ```bash
set -eu

API_KEY=

curl https://mycompany.example.com/json/2/res.users.apikeys/generate \
    -X POST \
    --oauth2-bearer $API_KEY \
    -H "Content-Type: application/json" \
    -d '{
        "key": "'"$API_KEY"'",
        "scope": null,
        "name": "Some service",
        "expiration_date": "2026-05-19"
    }' \
    --silent \
    --fail

# store the new key securely
```

该方法以字符串形式返回新生成的API密钥，该密钥无法以其他方式检索。

默认情况下，用户最多可以编程式生成10个API密钥。此限制可通过系统参数`base.programmatic_api_keys_limit`进行配置。

尝试超出所配置的限制将失败，并返回HTTP`422 Unprocessable Content`状态码。

##### 密钥撤销

可以使用`res.users.apikeys.revoke()`撤销API密钥。

该方法接受以下参数：

- `key` (string)：要撤销的API密钥

> **示例**
> ```python
import requests

API_KEY = ...  # get it from a secure location

res_apikey = requests.post(
    f"https://mycompany.example.com/json/2/res.users.apikeys/revoke",
    headers={"Authorization": f"bearer {API_KEY}"},
    json={
        "key": API_KEY,
    },
)
res_apikey.raise_for_status()
```
>
> ```javascript
(async () => {
    const API_KEY = ;  // get it from a secure location
    const headers = {
        "Content-Type": "application/json",
        "Authorization": "bearer " + API_KEY,
    }

    const reqSearch = {
        method: "POST",
        headers: headers,
        body: JSON.stringify({
            "key": API_KEY,
        }),
    };
    const resSearch = await fetch("https://mycompany.example.com/json/2/res.users.apikeys/revoke", reqSearch);
    if (!resSearch.ok) throw new Error(await resSearch.json());
})();
```
>
> ```bash
set -eu

API_KEY=

curl https://mycompany.example.com/json/2/res.users.apikeys/revoke \
    -X POST \
    --oauth2-bearer $API_KEY \
    -H "Content-Type: application/json" \
    -d "{\"key\": \"$API_KEY\"}" \
    --silent \
    --fail
```

如果该密钥有效，它将被立即撤销，并对后续请求不可用。否则，请求将失败，并返回HTTP`403 Forbidden`状态码。

请注意，被撤销的密钥与Authorization标头中给出的密钥不需要匹配。轮换期间的一个良好做法是使用新密钥进行身份验证以撤销旧密钥。

##### 密钥轮换最佳实践

定期轮换API密钥可降低密钥泄露时未经授权访问的风险。

轮换API密钥时：

1. 在撤销上一个密钥之前生成新的密钥。
2. 在部署之前妥善保存新的密钥。
3. 验证所有服务都在使用新的密钥。
4. 仅在转换完成后撤销上一个密钥。
5. 使用符合系统安全要求的到期日期。
6. 为每个服务或集成优先使用专用的API密钥，以简化审计和撤销。

<a id="access-rights"></a>

### 访问权限

JSON-2 API使用标准的[Odoo安全模型](./backend/security.md#reference-security)。所有操作都会根据该用户的访问权限、记录规则和字段访问进行验证。

对于**交互式使用**，例如发现API或运行一次性脚本，使用**个人账户**即可。

对于**长期自动化使用**，例如与另一软件的集成，建议创建并使用**专用机器人用户**。使用专用机器人用户有以下几个好处：

- 可以向机器人授予所需的最小权限，从而限制API密钥泄露时的影响。
- 可以将密码设为空以禁用登录名／密码身份验证，从而降低该账户被泄露的可能性。
- [访问日志字段](./backend/orm.md#reference-fields-automatic-log-access)使用机器人账户。不会假冒任何用户。

<a id="database"></a>

### 数据库

根据部署情况，可能需要`Host`和／或`X-Odoo-Database`请求标头。HTTP/1.1要求`Host`标头，在Odoo与其他Web应用一起安装的服务器上需要它，以便Web服务器／反向代理能够将请求路由到Odoo服务器。当单个Odoo服务器托管多个数据库，且[dbfilter](https://www.odoo.com/documentation/19.0/administration/on_premise/deploy.html#dbfilter)未配置为使用`Host`标头时，需要`X-Odoo-Database`标头。

大多数HTTP客户端库会使用连接URL自动设置`Host`标头。

<a id="transaction"></a>

## 事务

对JSON-2端点的所有调用都在其各自的SQL事务中运行。成功时提交该事务，出错时丢弃该事务。使用JSON-2 API时，无法在单个事务内链接多个调用。这意味着在进行多个连续调用时必须谨慎，因为数据库可能已被其他并发事务修改。在执行与预订、付款等相关的操作时，这尤其危险。

解决方案是始终调用在单个事务中执行所有相关操作的单个方法。这样，可以保证数据保持一致：要么全部完成（成功，提交），要么什么都不做（出错，回滚）。

在ORM中，`search_read`方法是在单个事务中执行多个操作（先`search`后`read`）的单个方法的示例。如果并发请求删除了`search`检索到的记录之一，则后续对`read`的调用有可能因缺失记录错误而失败。在`search_read`中不会出现此类问题，因为系统保证了事务之间的适当隔离。

在业务模型中，这些方法通常以`action_`为前缀，例如`sale.order`的`action_confirm`方法，该方法在确认销售订单之前验证其是否有效。

当一组相关操作不存在相应方法时，可以在专用模块中创建一个新方法。

> **另见**
> - [创建模块教程](../tutorials/server_framework_101.md)
> - PostgreSQL-事务隔离-[可重复读](https://www.postgresql.org/docs/current/transaction-iso.html#XACT-REPEATABLE-READ)

<a id="code-example"></a>

## 代码示例

以下示例展示了如何在托管于虚拟网站`https://mycompany.example.com`上的虚拟数据库`mycompany`上执行两种[常用ORM方法](./backend/orm.md#reference-orm-models-crud)。其[动态文档](#reference-external-api-dynamic-doc)可在[https://mycompany.example.com/doc](https://mycompany.example.com/doc)获取。

```python
import requests

BASE_URL = "https://mycompany.example.com/json/2"
API_KEY = ...  # get it from a secure location
headers = {
    "Authorization": f"bearer {API_KEY}",
    "X-Odoo-Database": "mycompany",
    "User-Agent": "mysoftware " + requests.utils.default_user_agent(),
}

res_search = requests.post(
    f"{BASE_URL}/res.partner/search",
    headers=headers,
    json={
        "context": {"lang": "en_US"},
        "domain": [
            ("name", "ilike", "%deco%"),
            ("is_company", "=", True),
        ],
    },
)
res_search.raise_for_status()
ids = res_search.json()

res_read = requests.post(
    f"{BASE_URL}/res.partner/read",
    headers=headers,
    json={
        "ids": ids,
        "context": {"lang": "en_US"},
        "fields": ["name"],
    }
)
res_read.raise_for_status()
names = res_read.json()
print(names)
```

```javascript
(async () => {
    const BASE_URL = "https://mycompany.example.com/json/2";
    const API_KEY = ;  // get it from a secure location
    const headers = {
        "Content-Type": "application/json",
        "Authorization": "bearer " + API_KEY,
        "X-Odoo-Database": DATABASE,
    }

    const reqSearch = {
        method: "POST",
        headers: headers,
        body: JSON.stringify({
            context: {lang: "en_US"},
            domain: [
                ["name", "ilike", "%deco%"],
                ["is_company", "=", true],
            ],
        }),
    };
    const resSearch = await fetch(BASE_URL + "/res.partner/search", reqSearch);
    if (!resSearch.ok) throw new Error(await resSearch.json());
    const ids = await resSearch.json();

    const reqRead = {
        method: "POST",
        headers: headers,
        body: JSON.stringify({
            ids: ids,
            context: {lang: "en_US"},
            fields: ["name"],
        }),
    };
    const resRead = await fetch(BASE_URL + "/res.partner/read", reqRead);
    if (!resRead.ok) throw new Error(await resRead.json());
    const names = await resRead.json();
    console.log(names);
})();
```

```bash
set -eu

DATABASE=mycompany
BASE_URL=https://$DATABASE.odoo.com/json/2
API_KEY=

ids=$(curl $BASE_URL/res.partner/search \
    -X POST \
    --oauth2-bearer $API_KEY \
    -H "X-Odoo-Database: $DATABASE" \
    -H "Content-Type: application/json" \
    -d '{"context": {"lang": "en_US"}, "domain": [["name", "ilike", "%deco%"], ["is_company", "=", true]]}' \
    --silent \
    --fail
)
curl $BASE_URL/res.partner/read \
    -X POST \
    --oauth2-bearer $API_KEY \
    -H "X-Odoo-Database: $DATABASE" \
    -H "Content-Type: application/json" \
    -d "{\"ids\": $ids, \"context\": {\"lang\": \"en_US\"}, \"fields\": [\"name\"]}" \
    --silent \
    --fail-with-body
```

上述示例等同于运行：

```
Model = self.env["res.partner"].with_context({"lang": "en_US"})
records = Model.search([("name", "ilike", "%deco%"), ("is_company", "=", True)])
return json.dumps(records.ids)
```

然后，在新事务中：

```
records = self.env["res.partner"].with_context({"lang": "en_US"}).browse(ids)
names = records.read(["name"])
return json.dumps(names)
```

<a id="dynamic-documentation"></a>

## 动态文档

正在建设中。

## 从XML-RPC／JSON-RPC迁移

位于端点`/xmlrpc`、`/xmlrpc/2`和`/jsonrpc`的XML-RPC和JSON-RPC API计划在Odoo 22（2028年秋季）／Odoo Online 21.1（2027年冬季）中移除。两种RPC API都公开了相同的三种服务：common、db（database）和object。所有这三种服务均已弃用。

> **注意**
> 其他控制器`@route(type='jsonrpc')`（在Odoo 18之前称为`type='json'`）不受此弃用通知的影响。

<a id="common-service"></a>

### Common服务

Common服务定义了3个函数：

1. `version()`
2. `login(db, login, password)`
3. `authenticate(db, login, password, user_agent_env)`

version函数已被`/web/version`端点取代。

```http
GET /web/version HTTP/1.1
```

```http
HTTP/1.1 200 OK
Content-Type: application/json

{"version_info": [19, 0, 0, "final", 0, ""], "version": "19.0"}
```

两个`login`和`authenticate`函数在成功登录后返回与该用户对应的用户ID。后续对*object*服务的RPC调用需要该用户ID和密码。JSON-2 API使用不同的身份验证方案，其中既不使用用户ID，也不使用密码。仍可通过向`res.users/context_get`发送不带ID的JSON-2请求来检索用户自己的ID（当前用户从API密钥中提取）。

<a id="database-service"></a>

### Database服务

> **另见**
> [数据库管理器安全](https://www.odoo.com/documentation/19.0/administration/on_premise/deploy.html#db-manager-security)

db服务定义了13个函数：

1. `create_database(master_pwd, db_name, demo, lang, user_password, login, country_code, phone)`
2. `duplicate_database(master_pwd, db_original_name, db_name, neutralize_database)`
3. `drop(master_pwd, db_name)`
4. `dump(master_pwd, db_name, format)`
5. `restore(master_pwd, db_name, data, copy)`
6. `change_admin_password(master_pwd, new_password)`
7. `rename(master_pwd, old_name, new_name)`
8. `migrate_databases(master_pwd, databases)`
9. `db_exist(db_name)`
10. `list()`
11. `list_lang()`
12. `list_countries(master_pwd)`
13. `server_version()`

其中许多函数可通过`/web/database`控制器访问。这些控制器与位于`/web/database/manager`的HTML表单协同工作，并可通过HTTP访问。

以下控制器使用动词`POST`和内容类型`application/x-www-form-urlencoded`。

1. `/web/database/create`接受输入`master_pwd`、`name`、`login`、`password`、`demo`、`lang`和`phone`。
2. `/web/database/duplicate`接受输入`master_pwd`、`name`、`new_name`和`neutralize_database`（默认不中和）。
3. `/web/database/drop`接受输入`master_pwd`和`name`。
4. `/web/database/backup`接受输入`master_pwd`、`name`和`backup_format`（默认为zip），并在HTTP响应中返回备份。
5. `/web/database/change_password`接受输入`master_pwd`和`master_pwd_new`。

以下控制器使用动词`POST`和内容类型`multipart/form-data`。

- `/web/database/restore`接受输入`master_pwd`、`name`、`copy`（默认不复制）和`neutralize`（默认不中和），它接受文件输入`backup_file`。

以下控制器使用动词`POST`和内容类型`application/json-rpc`。

- `/web/database/list`接受空JSON对象作为输入，并在JSON响应的`result`条目下返回数据库列表。

其余函数为：`server_version`，它存在于`/web/version`下；`list_lang`和`list_countries`，它们通过JSON-2在`res.lang`和`res.country`模型上存在；以及`migrate_databases`，它目前为非可编程API。

<a id="object-service"></a>

### Object服务

Object服务定义了2个函数：

1. `execute(db, uid, passwd, model, method, *args)`
2. `execute_kw(db, uid, passwd, model, method, args, kw={})`

它们都提供了对所有公共模型方法的访问，包括通用ORM方法。

两个函数都是无状态的。这意味着每次调用都必须提供数据库、用户ID和用户密码。还必须提供模型、方法和参数。`execute`函数接受任意多个额外的位置参数。`execute_kw`函数接受一个位置参数的`args`列表和一个可选的关键字参数的`kw`字典。

记录ID从第一个`args`中提取。当被调用的方法使用`@api.model`装饰时，不提取记录ID，`args`保持原样。只能通过`execute_kw`提供上下文，因为它是从名为`context`的关键字参数中提取的。

> **示例**
> 要运行以下内容：
>
> ```python
(env['res.partner']
    .with_user(2)  # admin
    .with_context(lang='en_US')
    .browse([1, 2, 3])
    .read(['name'], load=None)
)
```
>
> 使用XML-RPC（JSON-RPC类似）：
>
> ```python
from xmlrpc.client import ServerProxy
object = ServerProxy(..., allow_none=True)
ids = [1, 2, 3]
fields = ['name']

object.execute_kw("database", 2, "admin", "res.partner", "read", [
    ids,
    fields,
], {
    "context": {"lang": "en_US"},
    "load": None,
})
```

JSON-2 API用一些差异替换对象服务。仅在同一域有多个可用数据库的系统上，才必须提供数据库（通过`X-Odoo-Database` HTTP标头）。登录／密码验证方案被API密钥替换（通过`Authorization: bearer` HTTP标头）。`model`和`method`放置在URL中。请求正文是一个包含所有方法参数的JSON对象，外加`ids`和`context`。所有参数都是具名的；在JSON-2中无法使用位置参数调用函数。

> **示例**
> 使用JSON-2：
>
> ```python
import requests

DATABSE = ...
DOMAIN = ...
API_KEY = "6578616d706c65206a736f6e20617069206b6579"

requests.post(
    f"https://{DOMAIN}/json/2/res.partner/read",
    headers={
        # "X-Odoo-Database": DATABASE,  # only when DOMAIN isn't enough
        "Authorization": f"bearer {API_KEY}",
    },
    json={
        "ids": [1, 2, 3],
        "context": {"lang": "en_US"},
        "fields": ["name"],
        "load": None,
    },
).json()
```

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/external_api.html
