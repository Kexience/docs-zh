---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/external_rpc_api.html
source_hash: sha256:cd73c3ed328f0df1c0f1b157219268289f8c2742f664a5f25228c841d23aad1c
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 外部RPC API

> **危险**
> 自19.0版本起已弃用。
>
> 位于端点`/xmlrpc`、`/xmlrpc/2`和`/jsonrpc`的XML-RPC和JSON-RPC API计划在Odoo 22（2028年秋季）和Online 21.1（2027年冬季）中移除。[外部JSON-2 API](./external_api.md)将作为替代方案。
>
> 其他控制器`@route(type='jsonrpc')`（在Odoo 18之前称为`type='json'`）不受此弃用通知的影响。

Odoo通常通过模块在内部进行扩展，但其许多功能及其所有数据也可从外部获取，以用于外部分析或与各种工具集成。[模型](./backend/orm.md#reference-orm-model) API的一部分可通过[XML-RPC](https://en.wikipedia.org/wiki/XML-RPC)轻松获取，并可从多种语言访问。

从PHP8开始，XML-RPC扩展可能默认不可用。请查看[手册](https://www.php.net/manual/en/xmlrpc.installation.php)了解安装步骤。

通过外部API访问数据仅适用于*Custom* Odoo定价计划。*One App Free*或*Standard*计划无法访问外部API。有关更多信息，请访问[Odoo定价页面](https://www.odoo.com/pricing-plan)或联系您的客户成功经理。

## 连接

<a id="configuration"></a>

### 配置

如果您已安装Odoo服务器，只需使用其参数即可。

> **重要**
> 对于Odoo Online实例（<domain>.odoo.com），用户在创建时没有*本地*密码（您作为个人通过Odoo Online验证系统登录，而非由实例本身登录）。要在Odoo Online实例上使用XML-RPC，您需要在要使用的用户帐户上设置密码：
>
> - 使用管理员帐户登录您的实例。
> - 转到设置‣用户与公司‣用户。
> - 点击您要用于XML-RPC访问的用户。
> - 点击动作并选择更改密码。
> - 设置新密码值，然后点击更改密码。
>
> *服务器网址*是实例的域（例如*https://mycompany.odoo.com*），*数据库名称*是实例的名称（例如*mycompany*）。*用户名*是*更改密码*屏幕上显示的已配置用户的登录名。

```python
url = <insert server URL>
db = <insert database name>
username = 'admin'
password = <insert password for your admin user (default: admin)>
```

```ruby
url = <insert server URL>
db = <insert database name>
username = "admin"
password = <insert password for your admin user (default: admin)>
```

```php
$url = <insert server URL>;
$db = <insert database name>;
$username = "admin";
$password = <insert password for your admin user (default: admin)>;
```

```java
final String url = <insert server URL>,
              db = <insert database name>,
        username = "admin",
        password = <insert password for your admin user (default: admin)>;
```

```go
var (
    url = <insert server URL>
    db = <insert database name>
    username = "admin"
    password = <insert password for your admin user (default: admin)>
)
```

<a id="api-keys"></a>

#### API密钥

14.0版本新增。

Odoo支持**API密钥**，并且（取决于模块或设置）可能**要求**使用这些密钥来执行网络服务操作。

在脚本中使用API密钥的方法很简单，只需用密钥替换您的**密码**即可。登录名保持不变。您应像保管密码一样妥善保管API密钥，因为它们实质上提供对您用户帐户的相同访问权限（尽管它们不能用于通过界面登录）。

要向您的帐户添加密钥，只需转到您的偏好设置（或我的个人资料）：

![../../_images/preferences.png](https://www.odoo.com/documentation/19.0/_images/preferences.png)

然后打开帐户安全选项卡，并点击新建API密钥：

![../../_images/account-security1.png](https://www.odoo.com/documentation/19.0/_images/account-security1.png)

为密钥输入描述，**此描述应尽可能清晰完整**：这是您日后识别密钥并判断应删除还是保留它们的唯一方式。

点击生成密钥，然后复制所提供的密钥。**请妥善保管此密钥**：它等同于您的密码，与密码一样，系统日后将无法检索或再次显示该密钥。如果您丢失此密钥，则必须创建一个新密钥（并可能删除丢失的密钥）。

在您的帐户上配置密钥后，它们将显示在新建API密钥按钮上方，您可以将其删除：

![../../_images/delete-key.png](https://www.odoo.com/documentation/19.0/_images/delete-key.png)

**已删除的API密钥无法恢复或重新设置**。您必须生成新密钥，并更新所有使用旧密钥的位置。

#### 测试数据库

为简化探索，您还可以向[https://demo.odoo.com](https://demo.odoo.com)申请测试数据库：

```python
import xmlrpc.client
info = xmlrpc.client.ServerProxy('https://demo.odoo.com/start').start()
url, db, username, password = info['host'], info['database'], info['user'], info['password']
```

```ruby
require "xmlrpc/client"
info = XMLRPC::Client.new2('https://demo.odoo.com/start').call('start')
url, db, username, password = info['host'], info['database'], info['user'], info['password']
```

```php
require_once('ripcord.php');
$info = ripcord::client('https://demo.odoo.com/start')->start();
list($url, $db, $username, $password) = array($info['host'], $info['database'], $info['user'], $info['password']);
```

> **注意**
> 这些示例使用[Ripcord](https://code.google.com/p/ripcord/)库，该库提供简单的XML-RPC API。Ripcord要求在您的PHP安装中[启用XML-RPC支持](https://php.net/manual/en/xmlrpc.installation.php)。
>
> 由于调用通过[HTTPS](https://en.wikipedia.org/wiki/HTTP_Secure)执行，因此还要求启用[OpenSSL扩展](https://php.net/manual/en/openssl.installation.php)。

```java
final XmlRpcClient client = new XmlRpcClient();

final XmlRpcClientConfigImpl start_config = new XmlRpcClientConfigImpl();
start_config.setServerURL(new URL("https://demo.odoo.com/start"));
final Map<String, String> info = (Map<String, String>)client.execute(
    start_config, "start", emptyList());

final String url = info.get("host"),
              db = info.get("database"),
        username = info.get("user"),
        password = info.get("password");
```

> **注意**
> 这些示例使用[Apache XML-RPC库](https://ws.apache.org/xmlrpc/)。
>
> 示例不包含导入，因为这些导入无法粘贴到代码中。

```go
client, err := xmlrpc.NewClient("https://demo.odoo.com/start", nil)
if err != nil {
    log.Fatal(err)
}
info := map[string]string{}
client.Call("start", nil, &info)
url = info["host"].(string)
db = info["database"].(string)
username = info["user"].(string)
password = info["password"].(string)
```

> **注意**
> 这些示例使用[github.com/kolo/xmlrpc库](https://github.com/kolo/xmlrpc)。
>
> 示例不包含导入，因为这些导入无法粘贴到代码中。

<a id="logging-in"></a>

### 登录

Odoo要求API用户在查询大多数数据之前先进行身份验证。

`xmlrpc/2/common`端点提供不需要身份验证的元调用，例如身份验证本身或获取版本信息。要在尝试身份验证之前验证连接信息是否正确，最简单的调用是询问服务器版本。身份验证本身通过`authenticate`函数完成，并返回用户标识符（`uid`），用于在已验证调用中代替登录名。

```python
common = xmlrpc.client.ServerProxy('{}/xmlrpc/2/common'.format(url))
common.version()
```

```ruby
common = XMLRPC::Client.new2("#{url}/xmlrpc/2/common")
common.call('version')
```

```php
$common = ripcord::client("$url/xmlrpc/2/common");
$common->version();
```

```java
final XmlRpcClientConfigImpl common_config = new XmlRpcClientConfigImpl();
common_config.setServerURL(new URL(String.format("%s/xmlrpc/2/common", url)));
client.execute(common_config, "version", emptyList());
```

```go
client, err := xmlrpc.NewClient(fmt.Sprintf("%s/xmlrpc/2/common", url), nil)
if err != nil {
    log.Fatal(err)
}
common := map[string]any{}
if err := client.Call("version", nil, &common); err != nil {
    log.Fatal(err)
}
```

结果：

```json
{
    "server_version": "13.0",
    "server_version_info": [13, 0, 0, "final", 0],
    "server_serie": "13.0",
    "protocol_version": 1,
}
```

```python
uid = common.authenticate(db, username, password, {})
```

```ruby
uid = common.call('authenticate', db, username, password, {})
```

```php
$uid = $common->authenticate($db, $username, $password, array());
```

```java
int uid = (int)client.execute(common_config, "authenticate", asList(db, username, password, emptyMap()));
```

```go
var uid int64
if err := client.Call("authenticate", []any{
    db, username, password,
    map[string]any{},
}, &uid); err != nil {
    log.Fatal(err)
}
```

## 调用方法

第二个端点是`xmlrpc/2/object`。它用于通过`execute_kw` RPC函数调用odoo模型的方法。

每次调用`execute_kw`都采用以下参数：

- 要使用的数据库，字符串
- 用户编号（通过`authenticate`获取），整数
- 用户密码，字符串
- 模型名称，字符串
- 方法名称，字符串
- 按位置传递的参数数组／列表
- 按关键字传递的参数映射／字典（可选）

> **示例**
> 例如，要在`res.partner`模型中搜索记录，我们可以调用`name_search`，按位置传递`name`，按关键字传递`limit`（以便最多获取10个结果）：
>
> ```python
models = xmlrpc.client.ServerProxy('{}/xmlrpc/2/object'.format(url))
models.execute_kw(db, uid, password, 'res.partner', 'name_search', ['foo'], {'limit': 10})
```
>
> ```ruby
models = XMLRPC::Client.new2("#{url}/xmlrpc/2/object").proxy
models.execute_kw(db, uid, password, 'res.partner', 'name_search', ['foo'], {limit: 10})
```
>
> ```php
$models = ripcord::client("$url/xmlrpc/2/object");
$models->execute_kw($db, $uid, $password, 'res.partner', 'name_search', array('foo'), array('limit' => 10));
```
>
> ```java
final XmlRpcClient models = new XmlRpcClient() {{
    setConfig(new XmlRpcClientConfigImpl() {{
        setServerURL(new URL(String.format("%s/xmlrpc/2/object", url)));
    }});
}};
models.execute("execute_kw", asList(
    db, uid, password,
    "res.partner", "name_search",
    asList("foo"),
    new HashMap() {{ put("limit", 10); }}
));
```
>
> ```go
models, err := xmlrpc.NewClient(fmt.Sprintf("%s/xmlrpc/2/object", url), nil)
if err != nil {
    log.Fatal(err)
}
var result bool
if err := models.Call("execute_kw", []any{
    db, uid, password,
    "res.partner", "name_search",
    []string{"foo"},
    map[string]bool{"limit": 10},
}, &result); err != nil {
    log.Fatal(err)
}
```
>
> 结果：
>
> ```json
true
```

<a id="list-records"></a>

### 列出记录

记录可通过[`search()`](./backend/orm.md#odoo.models.Model.search)列出和过滤。

[`search()`](./backend/orm.md#odoo.models.Model.search)采用强制性的[域](./backend/orm.md#reference-orm-domains)过滤器（可能为空），并返回所有符合过滤器的记录的数据库标识符。

> **示例**
> 例如，要列出客户公司：
>
> ```python
models.execute_kw(db, uid, password, 'res.partner', 'search', [[['is_company', '=', True]]])
```
>
> ```ruby
models.execute_kw(db, uid, password, 'res.partner', 'search', [[['is_company', '=', true]]])
```
>
> ```php
$models->execute_kw($db, $uid, $password, 'res.partner', 'search', array(array(array('is_company', '=', true))));
```
>
> ```java
asList((Object[])models.execute("execute_kw", asList(
    db, uid, password,
    "res.partner", "search",
    asList(asList(
        asList("is_company", "=", true)))
)));
```
>
> ```go
var records []int64
if err := models.Call("execute_kw", []any{
    db, uid, password,
    "res.partner", "search",
    []any{[]any{
        []any{"is_company", "=", true},
    }},
}, &records); err != nil {
    log.Fatal(err)
}
```
>
> 结果：
>
> ```json
[7, 18, 12, 14, 17, 19, 8, 31, 26, 16, 13, 20, 30, 22, 29, 15, 23, 28, 74]
```

#### 分页

默认情况下，搜索将返回所有符合条件的记录的编号，这可能是巨大的数字。可以使用`offset`和`limit`参数仅检索所有匹配记录的子集。

> **示例**
> ```python
models.execute_kw(db, uid, password, 'res.partner', 'search', [[['is_company', '=', True]]], {'offset': 10, 'limit': 5})
```
>
> ```ruby
models.execute_kw(db, uid, password, 'res.partner', 'search', [[['is_company', '=', true]]], {offset: 10, limit: 5})
```
>
> ```php
$models->execute_kw($db, $uid, $password, 'res.partner', 'search', array(array(array('is_company', '=', true))), array('offset'=>10, 'limit'=>5));
```
>
> ```java
asList((Object[])models.execute("execute_kw", asList(
    db, uid, password,
    "res.partner", "search",
    asList(asList(
        asList("is_company", "=", true))),
    new HashMap() {{ put("offset", 10); put("limit", 5); }}
)));
```
>
> ```go
var records []int64
if err := models.Call("execute_kw", []any{
    db, uid, password,
    "res.partner", "search",
    []any{[]any{
        []any{"is_company", "=", true},
    }},
    map[string]int64{"offset": 10, "limit":  5},
}, &records); err != nil {
    log.Fatal(err)
}
```
>
> 结果：
>
> ```json
[13, 20, 30, 22, 29]
```

<a id="count-records"></a>

### 计数记录

无需检索可能非常庞大的记录列表再计数，可以使用[`search_count()`](./backend/orm.md#odoo.models.Model.search_count)仅检索符合查询的记录数量。它采用与[`search()`](./backend/orm.md#odoo.models.Model.search)相同的[域](./backend/orm.md#reference-orm-domains)过滤器，没有其他参数。

> **示例**
> ```python
models.execute_kw(db, uid, password, 'res.partner', 'search_count', [[['is_company', '=', True]]])
```
>
> ```ruby
models.execute_kw(db, uid, password, 'res.partner', 'search_count', [[['is_company', '=', true]]])
```
>
> ```php
$models->execute_kw($db, $uid, $password, 'res.partner', 'search_count', array(array(array('is_company', '=', true))));
```
>
> ```java
(Integer)models.execute("execute_kw", asList(
    db, uid, password,
    "res.partner", "search_count",
    asList(asList(
        asList("is_company", "=", true)))
));
```
>
> ```go
var counter int64
if err := models.Call("execute_kw", []any{
    db, uid, password,
    "res.partner", "search_count",
    []any{[]any{
        []any{"is_company", "=", true},
    }},
}, &counter); err != nil {
    log.Fatal(err)
}
```
>
> 结果：
>
> ```json
19
```

> **注意**
> 如果其他用户正在使用服务器，先调用`search`再调用`search_count`（或反之）可能不会产生一致的结果：存储的数据可能在两次调用之间发生了变化。

<a id="read-records"></a>

### 读取记录

记录数据可通过[`read()`](./backend/orm.md#odoo.models.Model.read)方法访问，该方法采用编号列表（如[`search()`](./backend/orm.md#odoo.models.Model.search)返回的编号），以及可选的要获取的字段列表。默认情况下，它会获取当前用户可读取的所有字段，这往往数量庞大。

> **示例**
> ```python
ids = models.execute_kw(db, uid, password, 'res.partner', 'search', [[['is_company', '=', True]]], {'limit': 1})
[record] = models.execute_kw(db, uid, password, 'res.partner', 'read', [ids])
# count the number of fields fetched by default
len(record)
```
>
> ```ruby
ids = models.execute_kw(db, uid, password, 'res.partner', 'search', [[['is_company', '=', true]]], {limit: 1})
record = models.execute_kw(db, uid, password, 'res.partner', 'read', [ids]).first
# count the number of fields fetched by default
record.length
```
>
> ```php
$ids = $models->execute_kw($db, $uid, $password, 'res.partner', 'search', array(array(array('is_company', '=', true))), array('limit'=>1));
$records = $models->execute_kw($db, $uid, $password, 'res.partner', 'read', array($ids));
// count the number of fields fetched by default
count($records[0]);
```
>
> ```java
final List ids = asList((Object[])models.execute(
    "execute_kw", asList(
        db, uid, password,
        "res.partner", "search",
        asList(asList(
            asList("is_company", "=", true))),
        new HashMap() {{ put("limit", 1); }})));
final Map record = (Map)((Object[])models.execute(
    "execute_kw", asList(
        db, uid, password,
        "res.partner", "read",
        asList(ids)
    )
))[0];
// count the number of fields fetched by default
record.size();
```
>
> ```go
var ids []int64
if err := models.Call("execute_kw", []any{
    db, uid, password,
    "res.partner", "search",
    []any{[]any{
        []any{"is_company", "=", true},
    }},
    map[string]int64{"limit": 1},
}, &ids); err != nil {
    log.Fatal(err)
}
var records []any
if err := models.Call("execute_kw", []any{
    db, uid, password,
    "res.partner", "read",
    ids,
}, &records); err != nil {
    log.Fatal(err)
}
// count the number of fields fetched by default
count := len(records)
```
>
> 结果：
>
> ```json
121
```
>
> 反之，仅选取三个被认为有意义的字段。
>
> ```python
models.execute_kw(db, uid, password, 'res.partner', 'read', [ids], {'fields': ['name', 'country_id', 'comment']})
```
>
> ```ruby
models.execute_kw(db, uid, password, 'res.partner', 'read', [ids], {fields: %w(name country_id comment)})
```
>
> ```php
$models->execute_kw($db, $uid, $password, 'res.partner', 'read', array($ids), array('fields'=>array('name', 'country_id', 'comment')));
```
>
> ```java
asList((Object[])models.execute("execute_kw", asList(
    db, uid, password,
    "res.partner", "read",
    asList(ids),
    new HashMap() {{
        put("fields", asList("name", "country_id", "comment"));
    }}
)));
```
>
> ```go
var recordFields []map[string]any
if err := models.Call("execute_kw", []any{
    db, uid, password,
    "res.partner", "read",
    ids,
    map[string][]string{
        "fields": {"name", "country_id", "comment"},
    },
}, &recordFields); err != nil {
    log.Fatal(err)
}
```
>
> 结果：
>
> ```json
[{"comment": false, "country_id": [21, "Belgium"], "id": 7, "name": "Agrolait"}]
```

> **注意**
> 即使未请求`id`字段，也始终会返回该字段。

<a id="list-record-fields"></a>

### 列出记录字段

[`fields_get()`](./backend/orm.md#odoo.models.Model.fields_get)可用于检查模型的字段，并查看哪些字段似乎有意义。

由于它返回大量元信息（客户端程序也使用它），因此应在打印前进行过滤，对人类用户最有意义的项是`string`（字段标签）、`help`（如有可用帮助文本）和`type`（以了解期望哪些值，或在更新记录时发送哪些值）。

> **示例**
> ```python
models.execute_kw(db, uid, password, 'res.partner', 'fields_get', [], {'attributes': ['string', 'help', 'type']})
```
>
> ```ruby
models.execute_kw(db, uid, password, 'res.partner', 'fields_get', [], {attributes: %w(string help type)})
```
>
> ```php
$models->execute_kw($db, $uid, $password, 'res.partner', 'fields_get', array(), array('attributes' => array('string', 'help', 'type')));
```
>
> ```java
(Map<String, Map<String, Object>>)models.execute("execute_kw", asList(
    db, uid, password,
    "res.partner", "fields_get",
    emptyList(),
    new HashMap() {{
        put("attributes", asList("string", "help", "type"));
    }}
));
```
>
> ```go
recordFields := map[string]string{}
if err := models.Call("execute_kw", []any{
    db, uid, password,
    "res.partner", "fields_get",
    []any{},
    map[string][]string{
        "attributes": {"string", "help", "type"},
    },
}, &recordFields); err != nil {
    log.Fatal(err)
}
```
>
> 结果：
>
> ```json
{
    "ean13": {
        "type": "char",
        "help": "BarCode",
        "string": "EAN13"
    },
    "property_account_position_id": {
        "type": "many2one",
        "help": "The fiscal position will determine taxes and accounts used for the partner.",
        "string": "Fiscal Position"
    },
    "signup_valid": {
        "type": "boolean",
        "help": "",
        "string": "Signup Token is Valid"
    },
    "date_localization": {
        "type": "date",
        "help": "",
        "string": "Geo Localization Date"
    },
    "ref_company_ids": {
        "type": "one2many",
        "help": "",
        "string": "Companies that refers to partner"
    },
    "sale_order_count": {
        "type": "integer",
        "help": "",
        "string": "# of Sales Order"
    },
    "purchase_order_count": {
        "type": "integer",
        "help": "",
        "string": "# of Purchase Order"
    },
```

<a id="search-and-read"></a>

### 搜索并读取

由于这是非常常见的任务，Odoo提供了`search_read()`快捷方式，顾名思义，它相当于先执行[`search()`](./backend/orm.md#odoo.models.Model.search)再执行[`read()`](./backend/orm.md#odoo.models.Model.read)，但避免了执行两次请求和保留编号的麻烦。

其参数与[`search()`](./backend/orm.md#odoo.models.Model.search)的参数类似，但它还可以采用`fields`列表（如[`read()`](./backend/orm.md#odoo.models.Model.read)，如果未提供该列表，将获取匹配记录的所有字段）。

> **示例**
> ```python
models.execute_kw(db, uid, password, 'res.partner', 'search_read', [[['is_company', '=', True]]], {'fields': ['name', 'country_id', 'comment'], 'limit': 5})
```
>
> ```ruby
models.execute_kw(db, uid, password, 'res.partner', 'search_read', [[['is_company', '=', true]]], {fields: %w(name country_id comment), limit: 5})
```
>
> ```php
$models->execute_kw($db, $uid, $password, 'res.partner', 'search_read', array(array(array('is_company', '=', true))), array('fields'=>array('name', 'country_id', 'comment'), 'limit'=>5));
```
>
> ```java
asList((Object[])models.execute("execute_kw", asList(
    db, uid, password,
    "res.partner", "search_read",
    asList(asList(
        asList("is_company", "=", true))),
    new HashMap() {{
        put("fields", asList("name", "country_id", "comment"));
        put("limit", 5);
    }}
)));
```
>
> ```go
var recordFields []map[string]any
if err := models.Call("execute_kw", []any{
    db, uid, password,
    "res.partner", "search_read",
    []any{[]any{
        []any{"is_company", "=", true},
    }},
    map[string]any{
        "fields": []string{"name", "country_id", "comment"},
        "limit":  5,
    },
}, &recordFields); err != nil {
    log.Fatal(err)
}
```
>
> 结果：
>
> ```json
[
    {
        "comment": false,
        "country_id": [ 21, "Belgium" ],
        "id": 7,
        "name": "Agrolait"
    },
    {
        "comment": false,
        "country_id": [ 76, "France" ],
        "id": 18,
        "name": "Axelor"
    },
    {
        "comment": false,
        "country_id": [ 233, "United Kingdom" ],
        "id": 12,
        "name": "Bank Wealthy and sons"
    },
    {
        "comment": false,
        "country_id": [ 105, "India" ],
        "id": 14,
        "name": "Best Designers"
    },
    {
        "comment": false,
        "country_id": [ 76, "France" ],
        "id": 17,
        "name": "Camptocamp"
    }
]
```

<a id="create-records"></a>

### 创建记录

使用[`create()`](./backend/orm.md#odoo.models.Model.create)创建模型的记录。该方法创建单条记录并返回其数据库标识符。

[`create()`](./backend/orm.md#odoo.models.Model.create)采用字段到值的映射，用于初始化记录。对于任何具有默认值且未通过映射参数设置的字段，将使用默认值。

> **示例**
> ```python
id = models.execute_kw(db, uid, password, 'res.partner', 'create', [{'name': "New Partner"}])
```
>
> ```ruby
id = models.execute_kw(db, uid, password, 'res.partner', 'create', [{name: "New Partner"}])
```
>
> ```php
$id = $models->execute_kw($db, $uid, $password, 'res.partner', 'create', array(array('name'=>"New Partner")));
```
>
> ```java
final Integer id = (Integer)models.execute("execute_kw", asList(
    db, uid, password,
    "res.partner", "create",
    asList(new HashMap() {{ put("name", "New Partner"); }})
));
```
>
> ```go
var id int64
if err := models.Call("execute_kw", []any{
    db, uid, password,
    "res.partner", "create",
    []map[string]string{
        {"name": "New Partner"},
    },
}, &id); err != nil {
    log.Fatal(err)
}
```
>
> 结果：
>
> ```json
78
```

> **警告**
> 尽管大多数值类型都符合预期（[`Integer`](./backend/orm.md#odoo.fields.Integer)为整数，[`Char`](./backend/orm.md#odoo.fields.Char)或[`Text`](./backend/orm.md#odoo.fields.Text)为字符串），
>
> - [`Date`](./backend/orm.md#odoo.fields.Date)、[`Datetime`](./backend/orm.md#odoo.fields.Datetime)和[`Binary`](./backend/orm.md#odoo.fields.Binary)字段使用字符串值
> - [`One2many`](./backend/orm.md#odoo.fields.One2many)和[`Many2many`](./backend/orm.md#odoo.fields.Many2many)使用[`write方法文档`](./backend/orm.md#odoo.models.Model.write)中详述的特殊命令协议。

<a id="update-records"></a>

### 更新记录

记录可使用[`write()`](./backend/orm.md#odoo.models.Model.write)更新。它采用要更新的记录列表，以及与[`create()`](./backend/orm.md#odoo.models.Model.create)类似的更新字段到值的映射。

可以同时更新多条记录，但它们在被设置的字段上都将获得相同的值。无法执行“计算”更新（其中设置的值取决于记录的现有值）。

> **示例**
> ```python
models.execute_kw(db, uid, password, 'res.partner', 'write', [[id], {'name': "Newer partner"}])
# get record name after having changed it
models.execute_kw(db, uid, password, 'res.partner', 'read', [[id], ['display_name']])
```
>
> ```ruby
models.execute_kw(db, uid, password, 'res.partner', 'write', [[id], {name: "Newer partner"}])
# get record name after having changed it
models.execute_kw(db, uid, password, 'res.partner', 'read', [[id], ['display_name']])
```
>
> ```php
$models->execute_kw($db, $uid, $password, 'res.partner', 'write', array(array($id), array('name'=>"Newer partner")));
// get record name after having changed it
$models->execute_kw($db, $uid, $password,
    'res.partner', 'read', array(array($id), array('display_name')));
```
>
> ```java
models.execute("execute_kw", asList(
    db, uid, password,
    "res.partner", "write",
    asList(
        asList(id),
        new HashMap() {{ put("name", "Newer Partner"); }}
    )
));
// get record name after having changed it
asList((Object[])models.execute("execute_kw", asList(
    db, uid, password,
    "res.partner", "read",
    asList(asList(id), asList("display_name"))
)));
```
>
> ```go
var result bool
if err := models.Call("execute_kw", []any{
    db, uid, password,
    "res.partner", "write",
    []any{
        []int64{id},
        map[string]string{"name": "Newer partner"},
    },
}, &result); err != nil {
    log.Fatal(err)
}
// get record name after having changed it
var record []any
if err := models.Call("execute_kw", []any{
    db, uid, password,
    "res.partner", "name_get",
    []any{
        []int64{id},
    },
}, &record); err != nil {
    log.Fatal(err)
}
```
>
> 结果：
>
> ```json
[[78, "Newer partner"]]
```

<a id="delete-records"></a>

### 删除记录

通过向[`unlink()`](./backend/orm.md#odoo.models.Model.unlink)提供记录编号，可以批量删除记录。

> **示例**
> ```python
models.execute_kw(db, uid, password, 'res.partner', 'unlink', [[id]])
# check if the deleted record is still in the database
models.execute_kw(db, uid, password, 'res.partner', 'search', [[['id', '=', id]]])
```
>
> ```ruby
models.execute_kw(db, uid, password, 'res.partner', 'unlink', [[id]])
# check if the deleted record is still in the database
models.execute_kw(db, uid, password, 'res.partner', 'search', [[['id', '=', id]]])
```
>
> ```php
$models->execute_kw($db, $uid, $password, 'res.partner', 'unlink', array(array($id)));
// check if the deleted record is still in the database
$models->execute_kw(
    $db, $uid, $password, 'res.partner', 'search', array(array(array('id', '=', $id)))
);
```
>
> ```java
models.execute("execute_kw", asList(
    db, uid, password,
    "res.partner", "unlink",
    asList(asList(id))));
// check if the deleted record is still in the database
asList((Object[])models.execute("execute_kw", asList(
    db, uid, password,
    "res.partner", "search",
    asList(asList(asList("id", "=", 78)))
)));
```
>
> ```go
var result bool
if err := models.Call("execute_kw", []any{
    db, uid, password,
    "res.partner", "unlink",
    []any{
        []int64{id},
    },
}, &result); err != nil {
    log.Fatal(err)
}
// check if the deleted record is still in the database
var record []any
if err := models.Call("execute_kw", []any{
    db, uid, password,
    "res.partner", "search",
    []any{[]any{
        []any{"id", "=", id},
    }},
}, &record); err != nil {
    log.Fatal(err)
}
```
>
> 结果：
>
> ```json
[]
```

<a id="inspection-and-introspection"></a>

### 检查与内省

虽然我们之前使用[`fields_get()`](./backend/orm.md#odoo.models.Model.fields_get)查询模型，并且从一开始就一直使用任意模型，但Odoo将大多数模型元数据存储在几个元模型中，这些元模型允许通过XML-RPC即时查询系统以及更改模型和字段（有一些限制）。

#### `ir.model`

通过其各种字段提供有关Odoo模型的信息。

`name`

模型的人类可读描述

`model`

系统中每个模型的名称

`state`

模型是通过Python代码生成的（`base`）还是通过创建`ir.model`记录生成的（`manual`）

`field_id`

通过到[ir.model.fields](#reference-webservice-inspection-fields)的[`One2many`](./backend/orm.md#odoo.fields.One2many)列出模型的字段

`view_ids`

到为该模型定义的[视图架构](./user_interface/view_architectures.md)的[`One2many`](./backend/orm.md#odoo.fields.One2many)

`access_ids`

到在该模型上设置的[访问权限](./backend/security.md#reference-security-acl)的[`One2many`](./backend/orm.md#odoo.fields.One2many)关系

`ir.model`可用于

- 查询系统以获取已安装的模型（作为对模型执行操作或探索系统内容的前提）。
- 获取有关特定模型的信息（通常通过列出与其关联的字段）。
- 通过RPC动态创建新模型。

> **重要**
> - 自定义模型名称必须以`x_`开头。
> - 必须提供`state`并将其设置为`manual`，否则将不会加载该模型。
> - 无法向自定义模型添加新*方法*，只能添加字段。

> **示例**
> 自定义模型最初将仅包含所有模型上可用的“内置”字段：
>
> ```python
models.execute_kw(db, uid, password, 'ir.model', 'create', [{
    'name': "Custom Model",
    'model': "x_custom_model",
    'state': 'manual',
}])
models.execute_kw(db, uid, password, 'x_custom_model', 'fields_get', [], {'attributes': ['string', 'help', 'type']})
```
>
> ```php
$models->execute_kw($db, $uid, $password, 'ir.model', 'create', array(array(
    'name' => "Custom Model",
    'model' => 'x_custom_model',
    'state' => 'manual'
)));
$models->execute_kw($db, $uid, $password, 'x_custom_model', 'fields_get', array(), array('attributes' => array('string', 'help', 'type')));
```
>
> ```ruby
models.execute_kw(db, uid, password, 'ir.model', 'create', [{
    name: "Custom Model",
    model: 'x_custom_model',
    state: 'manual'
}])
fields = models.execute_kw(db, uid, password, 'x_custom_model', 'fields_get', [], {attributes: %w(string help type)})
```
>
> ```java
models.execute(
    "execute_kw", asList(
        db, uid, password,
        "ir.model", "create",
        asList(new HashMap<String, Object>() {{
            put("name", "Custom Model");
            put("model", "x_custom_model");
            put("state", "manual");
        }})
));
final Object fields = models.execute(
    "execute_kw", asList(
        db, uid, password,
        "x_custom_model", "fields_get",
        emptyList(),
        new HashMap<String, Object> () {{
            put("attributes", asList(
                    "string",
                    "help",
                    "type"));
        }}
));
```
>
> ```go
var id int64
if err := models.Call("execute_kw", []any{
    db, uid, password,
    "ir.model", "create",
    []map[string]string{
        {
            "name":  "Custom Model",
            "model": "x_custom_model",
            "state": "manual",
        },
    },
}, &id); err != nil {
    log.Fatal(err)
}
recordFields := map[string]string{}
if err := models.Call("execute_kw", []any{
    db, uid, password,
    "x_custom_model", "fields_get",
    []any{},
    map[string][]string{
        "attributes": {"string", "help", "type"},
    },
}, &recordFields); err != nil {
    log.Fatal(err)
}
```
>
> 结果：
>
> ```json
{
    "create_uid": {
        "type": "many2one",
        "string": "Created by"
    },
    "create_date": {
        "type": "datetime",
        "string": "Created on"
    },
    "__last_update": {
        "type": "datetime",
        "string": "Last Modified on"
    },
    "write_uid": {
        "type": "many2one",
        "string": "Last Updated by"
    },
    "write_date": {
        "type": "datetime",
        "string": "Last Updated on"
    },
    "display_name": {
        "type": "char",
        "string": "Display Name"
    },
    "id": {
        "type": "integer",
        "string": "Id"
    }
}
```

#### `ir.model.fields`

提供有关Odoo模型字段的信息，并允许在不使用Python代码的情况下添加自定义字段。

`model_id`

字段所属的到[ir.model](#reference-webservice-inspection-models)的[`Many2one`](./backend/orm.md#odoo.fields.Many2one)

`name`

字段的技术名称（用于`read`或`write`）

`field_description`

字段的用户可读标签（例如`fields_get`中的`string`）

`ttype`

要创建的字段[类型](./backend/orm.md#reference-orm-fields)

`state`

字段是通过Python代码（`base`）还是通过`ir.model.fields`（`manual`）创建的

`required, readonly, translate`

启用该字段上相应的标志。

`groups`

[字段级访问控制](./backend/security.md#reference-security-fields)，一个到`res.groups`的[`Many2many`](./backend/orm.md#odoo.fields.Many2many)

`selection, size, on_delete, relation, relation_field, domain`

特定类型的属性和自定义设置，详情请参阅[字段文档](./backend/orm.md#reference-orm-fields)。

> **重要**
> - 与自定义模型一样，只有使用`state="manual"`创建的新字段才会被激活为模型上的实际字段。
> - 计算字段无法通过`ir.model.fields`添加，也无法设置某些字段元信息（默认值、onchange）。

> **示例**
> ```python
id = models.execute_kw(db, uid, password, 'ir.model', 'create', [{
    'name': "Custom Model",
    'model': "x_custom",
    'state': 'manual',
}])
models.execute_kw(db, uid, password, 'ir.model.fields', 'create', [{
    'model_id': id,
    'name': 'x_name',
    'ttype': 'char',
    'state': 'manual',
    'required': True,
}])
record_id = models.execute_kw(db, uid, password, 'x_custom', 'create', [{'x_name': "test record"}])
models.execute_kw(db, uid, password, 'x_custom', 'read', [[record_id]])
```
>
> ```php
$id = $models->execute_kw($db, $uid, $password, 'ir.model', 'create', array(array(
    'name' => "Custom Model",
    'model' => 'x_custom',
    'state' => 'manual'
)));
$models->execute_kw($db, $uid, $password, 'ir.model.fields', 'create', array(array(
    'model_id' => $id,
    'name' => 'x_name',
    'ttype' => 'char',
    'state' => 'manual',
    'required' => true
)));
$record_id = $models->execute_kw($db, $uid, $password, 'x_custom', 'create', array(array('x_name' => "test record")));
$models->execute_kw($db, $uid, $password, 'x_custom', 'read', array(array($record_id)));
```
>
> ```ruby
id = models.execute_kw(db, uid, password, 'ir.model', 'create', [{
    name: "Custom Model",
    model: "x_custom",
    state: 'manual'
}])
models.execute_kw(db, uid, password, 'ir.model.fields', 'create', [{
    model_id: id,
    name: "x_name",
    ttype: "char",
    state: "manual",
    required: true
}])
record_id = models.execute_kw(db, uid, password, 'x_custom', 'create', [{x_name: "test record"}])
models.execute_kw(db, uid, password, 'x_custom', 'read', [[record_id]])
```
>
> ```java
final Integer id = (Integer)models.execute(
    "execute_kw", asList(
        db, uid, password,
        "ir.model", "create",
        asList(new HashMap<String, Object>() {{
            put("name", "Custom Model");
            put("model", "x_custom");
            put("state", "manual");
        }})
));
models.execute(
    "execute_kw", asList(
        db, uid, password,
        "ir.model.fields", "create",
        asList(new HashMap<String, Object>() {{
            put("model_id", id);
            put("name", "x_name");
            put("ttype", "char");
            put("state", "manual");
            put("required", true);
        }})
));
final Integer record_id = (Integer)models.execute(
    "execute_kw", asList(
        db, uid, password,
        "x_custom", "create",
        asList(new HashMap<String, Object>() {{
            put("x_name", "test record");
        }})
));

client.execute(
    "execute_kw", asList(
        db, uid, password,
        "x_custom", "read",
        asList(asList(record_id))
));
```
>
> ```go
var id int64
if err := models.Call("execute_kw", []any{
    db, uid, password,
    "ir.model", "create",
    []map[string]string{
        {
            "name":  "Custom Model",
            "model": "x_custom",
            "state": "manual",
        },
    },
}, &id); err != nil {
    log.Fatal(err)
}
var fieldId int64
if err := models.Call("execute_kw", []any{
    db, uid, password,
    "ir.model.fields", "create",
    []map[string]any{
        {
            "model_id": id,
            "name":     "x_name",
            "ttype":    "char",
            "state":    "manual",
            "required": true,
        },
    },
}, &fieldId); err != nil {
    log.Fatal(err)
}
var recordId int64
if err := models.Call("execute_kw", []any{
    db, uid, password,
    "x_custom", "create",
    []map[string]string{
        {"x_name": "test record"},
    },
}, &recordId); err != nil {
    log.Fatal(err)
}
var recordFields []map[string]any
if err := models.Call("execute_kw", []any{
    db, uid, password,
    "x_custom", "read",
    [][]int64{{recordId}},
}, recordFields); err != nil {
    log.Fatal(err)
}
```
>
> 结果：
>
> ```json
[
    {
        "create_uid": [1, "Administrator"],
        "x_name": "test record",
        "__last_update": "2014-11-12 16:32:13",
        "write_uid": [1, "Administrator"],
        "write_date": "2014-11-12 16:32:13",
        "create_date": "2014-11-12 16:32:13",
        "id": 1,
        "display_name": "test record"
    }
]
```

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/external_rpc_api.html
