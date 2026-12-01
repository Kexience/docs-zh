---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/backend/security.html
source_hash: sha256:a2cc6a03fab600645676bab091907b381c68b206ddfca7026a2866605bb3bc39
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# Odoo中的安全性

除了使用自定义代码手动管理访问之外，Odoo提供了两种主要的数据驱动机制来管理或限制对数据的访问。

这两种机制都通过*组*与特定用户关联：一个用户属于任意数量的组，而安全机制与组相关联，从而将安全机制应用于用户。

`class res.groups`

`name`

用作该组的用户可读标识（说明该组的角色／用途）

`category_id`

*模块类别*，用于将组与Odoo应用（～一组相关的业务模型）关联，并在用户表单中将其转换为互斥选项。

`implied_ids`

与此组一起在用户上设置的其他组。这是一种便捷的伪继承关系：可以从用户中显式移除被隐含的组，而不移除隐含者。

`comment`

关于该组的附加说明，例如。

<a id="access-rights"></a>

## 访问权限

*授予*对整个模型的一组给定操作的访问权限。如果对于用户（通过其组）在模型上的操作没有匹配的访问权限，则该用户没有访问权限。

访问权限是累加的，用户的访问权限是其通过所有组获得的访问权限的并集，例如，给定一个属于组A（授予读取和创建访问权限）和组B（授予更新访问权限）的用户，该用户将同时拥有创建、读取和更新这三种权限。

`class ir.model.access`

`name`

该组的目的或角色。

`model_id`

ACL控制其访问权限的模型。

`group_id`

访问权限被授予的[`res.groups`](#res.groups)，空的[`group_id`](#ir.model.access.group_id)意味着ACL被授予*每个用户*（非雇员，例如门户或公共用户）。

`perm_{method}`属性在设置时授予相应的CRUD访问权限，默认情况下它们均未设置。

`perm_create`

`perm_read`

`perm_write`

`perm_unlink`

<a id="record-rules"></a>

## 记录规则

记录规则是为允许操作而必须满足的*条件*。记录规则在访问权限之后逐条记录进行评估。

记录规则默认为允许：如果访问权限授予访问权限，且没有适用于该用户在此模型上进行此操作的规则，则授予访问权限。

`class ir.rule`

`name`

该规则的描述。

`model_id`

该规则适用的模型。

`groups`

被授予（或未被授予）访问权限的[`res.groups`](#res.groups)。可以指定多个组。如果未指定组，则该规则为*全局*规则，其处理方式与“组”规则不同（见下文）。

`global`

基于[`groups`](#ir.rule.groups)计算，便于访问该规则是否为全局状态（或不是）。

`domain_force`

指定为[域](./orm.md#reference-orm-domains)的谓词，如果域与记录匹配，则该规则允许所选操作，否则禁止。

该域是一个*python表达式*，可以使用以下变量：

`time`

Python的[`time`](https://docs.python.org/3/library/time.html#module-time)模块。

`user`

当前用户，作为单例记录集。

`company_id`

当前用户当前所选的公司，作为单个公司编号（不是记录集）。

`company_ids`

当前用户有权访问的所有公司，作为公司编号列表（不是记录集），更多详细信息请参见[安全规则](../../howtos/company.md#howto-company-security)。

`perm_{method}`与[`ir.model.access`](#ir.model.access)具有完全不同的语义：对于规则，它们指定规则*针对*哪个操作。如果未选择某个操作，则不会针对该操作检查该规则，就如同该规则不存在一样。

默认情况下选择所有操作。

`perm_create`

`perm_read`

`perm_write`

`perm_unlink`

### 全局规则与组规则

全局规则和组规则在组合方式上有很大差异：

- 全局规则*取交集*，如果两个全局规则适用，则*两者*都必须满足才能授予访问权限，这意味着添加全局规则总是会进一步限制访问权限。
- 组规则*取并集*，如果两个组规则适用，则满足*其中任一*即可授予访问权限。这意味着添加组规则可以扩大访问权限，但不能超出全局规则定义的界限。
- 全局规则集和组规则集*取交集*，这意味着向给定的全局规则集添加第一条组规则将限制访问权限。

> **危险**
> 创建多个全局规则是有风险的，因为可能会创建互不重叠的规则集，这将移除所有访问权限。

<a id="field-access"></a>

## 字段访问

ORM[`Field`](./orm.md#odoo.fields.Field)可以具有`groups`属性，提供组列表（作为[外部标识符](../../glossary.md#term-external-identifiers)的逗号分隔字符串）。

如果当前用户不在所列组之一中，他将无权访问该字段：

- 受限字段会自动从请求的视图中移除
- 受限字段会从[`fields_get()`](./orm.md#odoo.models.Model.fields_get)响应中移除
- 尝试（显式）读取或写入受限字段会导致访问错误

<a id="security-pitfalls"></a>

## 安全陷阱

作为开发者，了解安全机制并避免导致不安全代码的常见错误非常重要。

### 不安全的公共方法

任何公共方法都可以通过[RPC调用](../external_rpc_api.md#api-external-api-calling-methods)使用所选参数执行。以`_`开头的方法无法从动作按钮或外部API调用。

在公共方法上，执行方法的记录和参数不可信，ACL仅在CRUD操作期间验证。

```python
# this method is public and its arguments can not be trusted
def action_done(self):
    if self.state == "draft" and self.env.user.has_group('base.manager'):
        self._set_state("done")

# this method is private and can only be called from other python methods
def _set_state(self, new_state):
    self.sudo().write({"state": new_state})
```

显然，仅将方法设为私有是不够的，必须注意正确使用它。

### 绕过ORM

当ORM可以做同样的事情时，绝不应直接使用数据库游标！这样做会绕过所有ORM功能，可能是自动化行为，如翻译、字段失效、`active`、访问权限等。

而且很可能还会使代码更难阅读，也可能更不安全。

```python
# very very wrong
self.env.cr.execute('SELECT id FROM auction_lots WHERE auction_id in (' + ','.join(map(str, ids))+') AND state=%s AND obj_price > 0', ('draft',))
auction_lots_ids = [x[0] for x in self.env.cr.fetchall()]

# no injection, but still wrong
self.env.cr.execute('SELECT id FROM auction_lots WHERE auction_id in %s '\
           'AND state=%s AND obj_price > 0', (tuple(ids), 'draft',))
auction_lots_ids = [x[0] for x in self.env.cr.fetchall()]

# nearly there
auction_lots_ids = [x[x] for x in self.env.execute_query(SQL("""
    SELECT id FROM auction_lots
    WHERE auction_id IN %s AND state = %s AND obj_price > 0
""", tuple(ids), 'draft'))

# better
auction_lots_ids = self.search([('auction_id','in',ids), ('state','=','draft'), ('obj_price','>',0)])
```

#### SQL注入

使用手动SQL查询时，必须注意不要引入SQL注入漏洞。当用户输入过滤不正确或引用不当，就会出现该漏洞，允许攻击者向SQL查询引入不需要的子句（例如规避过滤器或执行`UPDATE`或`DELETE`命令）。

确保安全的最佳方法是绝不、绝不使用Python字符串拼接（+）或字符串参数插值（%）将变量传递给SQL查询字符串。

第二个原因几乎同样重要，即决定如何格式化查询参数是数据库抽象层（psycopg2）的工作，而不是你的工作！例如，psycopg2知道当你传递值列表时，需要将其格式化为逗号分隔的列表，并用括号括起来！

更进一步，存在一个[`SQL`](./orm.md#odoo.tools.SQL)包装器，可使用模板构建查询并处理输入的格式化。有关详细用法，请查看[SQL执行](./orm.md#reference-orm-sql)。

```python
# the following is very bad:
#   - it's a SQL injection vulnerability
#   - it's unreadable
#   - it's not your job to format the list of ids
self.env.cr.execute('SELECT distinct child_id FROM account_account_consol_rel ' +
           'WHERE parent_id IN ('+','.join(map(str, ids))+')')

# better
self.env.cr.execute('SELECT DISTINCT child_id '\
           'FROM account_account_consol_rel '\
           'WHERE parent_id IN %s',
           (tuple(ids),))

# more readable
self.env.cr.execute(SQL("""
    SELECT DISTINCT child_id
    FROM account_account_consol_rel
    WHERE parent_id IN %s
""", tuple(ids)))
```

这一点非常重要，因此在重构时也请小心，最重要的是不要复制这些模式！

这里有一个令人难忘的示例，可帮助你记住问题所在（但不要复制其中的代码）。在继续之前，请务必阅读pyscopg2的在线文档以学习如何正确使用它：

- [查询参数的问题](http://initd.org/psycopg/docs/usage.html#the-problem-with-the-query-parameters)
- [如何使用psycopg2传递参数](http://initd.org/psycopg/docs/usage.html#passing-parameters-to-sql-queries)
- [高级参数类型](http://initd.org/psycopg/docs/usage.html#adaptation-of-python-values-to-sql-types)
- [Psycopg文档](https://www.psycopg.org/docs/sql.html)

### 构建域

域表示为列表并且可序列化。你可能会想要直接操作这些列表，然而如果输入未规范化，可能会引入微妙的问题，使用户可以注入域。使用`Domain`来安全地处理域的操作。

```python
# bad
# the user can just pass ['|', ('id', '>', 0)] to access all
domain = ...  # passed by the user
security_domain = [('user_id', '=', self.env.uid)]
domain += security_domain  # can have a side-effect if this is a function argument
self.search(domain)

# better
domain = Domain(...)
domain &= Domain('user_id', '=', self.env.uid)
self.search(domain)
```

### 未转义的字段内容

使用JavaScript和XML渲染内容时，可能会想要使用`t-raw`来显示富文本内容。应避免这样做，因为它是常见的[XSS](https://en.wikipedia.org/wiki/Cross-site_scripting)向量。

从计算到浏览器DOM中最终集成，很难控制数据的完整性。在引入时正确转义的`t-raw`在下一次错误修复或重构时可能不再安全。

```javascript
QWeb.render('insecure_template', {
    info_message: "You have an <strong>important</strong> notification",
})
```

```xml
<div t-name="insecure_template">
    <div id="information-bar"><t t-raw="info_message" /></div>
</div>
```

上述代码可能感觉是安全的，因为消息内容是受控的，但这是一种不良做法，一旦此代码在未来演变，可能会导致意外的安全漏洞。

```javascript
// XSS possible with unescaped user provided content !
QWeb.render('insecure_template', {
    info_message: "You have an <strong>important</strong> notification on " \
        + "the product <strong>" + product.name + "</strong>",
})
```

而以不同方式格式化模板则可以防止此类漏洞。

```javascript
QWeb.render('secure_template', {
    message: "You have an important notification on the product:",
    subject: product.name
})
```

```xml
<div t-name="secure_template">
    <div id="information-bar">
        <div class="info"><t t-esc="message" /></div>
        <div class="subject"><t t-esc="subject" /></div>
    </div>
</div>
```

```css
.subject {
    font-weight: bold;
}
```

#### 使用`Markup`创建安全内容

有关说明，请参见[官方文档](https://markupsafe.palletsprojects.com/)，但`Markup`的最大优势在于它是一种非常丰富的类型，重写[`str`](https://docs.python.org/3/library/stdtypes.html#str)操作以*自动转义参数*。

这意味着通过在字符串字面量上使用`Markup`并将用户提供（因此可能是潜在不安全的）内容“格式化输入”，可以轻松创建*安全*的html片段：

```pycon
>>> Markup('<em>Hello</em> ') + '<foo>'
Markup('<em>Hello</em> &lt;foo&gt;')
>>> Markup('<em>Hello</em> %s') % '<foo>'
Markup('<em>Hello</em> &lt;foo&gt;')
```

尽管这是一件非常好的事情，但请注意其效果有时可能很奇怪：

```pycon
>>> Markup('<a>').replace('>', 'x')
Markup('<a>')
>>> Markup('<a>').replace(Markup('>'), 'x')
Markup('<ax')
>>> Markup('<a&gt;').replace('>', 'x')
Markup('<ax')
>>> Markup('<a&gt;').replace('>', '&')
Markup('<a&amp;')
```

大多数内容安全的API实际上返回一个`Markup`，及其所蕴含的一切。

`escape`方法（及其别名`html_escape`）将`str`转换为`Markup`并转义其内容。它不会转义`Markup`对象的内容。

```python
def get_name(self, to_html=False):
    if to_html:
        return Markup("<strong>%s</strong>") % self.name  # escape the name
    else:
        return self.name

>>> record.name = "<R&D>"
>>> escape(record.get_name())
Markup("&lt;R&amp;D&gt;")
>>> escape(record.get_name(True))
Markup("<strong>&lt;R&amp;D&gt;</strong>")  # HTML is kept
```

生成HTML代码时，重要的是将结构（标签）与内容（文本）分开。

```pycon
>>> Markup("<p>") + "Hello <R&D>" + Markup("</p>")
Markup('<p>Hello &lt;R&amp;D&gt;</p>')
>>> Markup("%s <br/> %s") % ("<R&D>", Markup("<p>Hello</p>"))
Markup('&lt;R&amp;D&gt; <br/> <p>Hello</p>')
>>> escape("<R&D>")
Markup('&lt;R&amp;D&gt;')
>>> _("List of Tasks on project %s: %s",
...     project.name,
...     Markup("<ul>%s</ul>") % Markup().join(Markup("<li>%s</li>") % t.name for t in project.task_ids)
... )
Markup('Liste de tâches pour le projet &lt;R&amp;D&gt;: <ul><li>First &lt;R&amp;D&gt; task</li></ul>')

>>> Markup("<p>Foo %</p>" % bar)  # bad, bar is not escaped
>>> Markup("<p>Foo %</p>") % bar  # good, bar is escaped if text and kept if markup

>>> link = Markup("<a>%s</a>") % self.name
>>> message = "Click %s" % link  # bad, message is text and Markup did nothing
>>> message = escape("Click %s") % link  # good, format two markup objects together

>>> Markup(f"<p>Foo {self.bar}</p>")  # bad, bar is inserted before escaping
>>> Markup("<p>Foo {bar}</p>").format(bar=self.bar)  # good, sorry no fstring
```

处理翻译时，将HTML与文本分开尤为重要。翻译方法接受`Markup`参数，如果它至少收到一个，则会转义译文。

```pycon
>>> Markup("<p>%s</p>") % _("Hello <R&D>")
Markup('<p>Bonjour &lt;R&amp;D&gt;</p>')
>>> _("Order %s has been confirmed", Markup("<a>%s</a>") % order.name)
Markup('Order <a>SO42</a> has been confirmed')
>>> _("Message received from %(name)s <%(email)s>",
...   name=self.name,
...   email=Markup("<a href='mailto:%s'>%s</a>") % (self.email, self.email)
Markup('Message received from Georges &lt;<a href=mailto:george@abitbol.example>george@abitbol.example</a>&gt;')
```

### 转义与消毒

> **重要**
> 当混合数据和代码时，无论数据多么安全，转义始终是100%强制性的

**转义**将*文本*转换为*代码*。每次将*数据／文本*与*代码*混合时（例如生成HTML或要在`safe_eval`中求值的python代码），都绝对必须进行转义，因为*代码*总是要求对*文本*进行编码。这对安全性至关重要，但也是正确性问题。即使没有安全风险（因为文本100%保证安全或可信），仍然需要转义（例如避免破坏生成的HTML中的布局）。

只要开发者识别出哪个变量包含*文本*、哪个包含*代码*，转义永远不会破坏任何功能。

```python
>>> from odoo.tools import html_escape, html_sanitize
>>> data = "<R&D>" # `data` is some TEXT coming from somewhere

# Escaping turns it into CODE, good!
>>> code = html_escape(data)
>>> code
Markup('&lt;R&amp;D&gt;')

# Now you can mix it with other code...
>>> self.website_description = Markup("<strong>%s</strong>") % code
```

**消毒**将*代码*转换为*更安全的代码*（但不一定是*安全的*代码）。它不作用于*文本*。仅当*代码*不可信时才需要消毒，因为它全部或部分来自某些用户提供的数据。如果用户提供的数据是*文本*形式（例如用户填写表单的内容），并且该数据在放入*代码*之前已正确转义，则消毒是无用的（但仍可进行）。然而，如果用户提供的数据**未转义**，则消毒将**无法**按预期工作。

```python
# Sanitizing without escaping is BROKEN: data is corrupted!
>>> html_sanitize(data)
Markup('')

# Sanitizing *after* escaping is OK!
>>> html_sanitize(code)
Markup('<p>&lt;R&amp;D&gt;</p>')
```

消毒可能会破坏功能，具体取决于*代码*是否预期包含不安全的模式。这就是为什么`fields.Html`和`tools.html_sanitize()`具有微调样式等消毒级别的选项。必须根据数据来源和所需功能仔细考虑这些选项。消毒的安全性与消毒破坏之间需要权衡：消毒越安全，越有可能破坏功能。

```python
>>> code = "<p class='text-warning'>Important Information</p>"
# this will remove the style, which may break features
# but is necessary if the source is untrusted
>>> html_sanitize(code, strip_classes=True)
Markup('<p>Important Information</p>')
```

### 求值内容

有些人可能想使用`eval`来解析用户提供的内容。应不惜一切代价避免使用`eval`。可以改用更安全的沙盒方法`safe_eval`，但它仍赋予运行它的用户巨大的能力，必须仅保留给受信任的特权用户，因为它打破了代码与数据之间的屏障。

```python
# very bad
domain = eval(self.filter_domain)
return self.search(domain)

# better but still not recommended
from odoo.tools import safe_eval
domain = safe_eval(self.filter_domain)
return self.search(domain)

# good
from ast import literal_eval
domain = literal_eval(self.filter_domain)
return self.search(domain)
```

解析内容不需要`eval`

| 语言 | 数据类型 | 合适的解析器 |
|---|---|---|
| Python | int, float, etc. | int(), float() |
| Javascript | int, float, etc. | parseInt(), parseFloat() |
| Python | dict | json.loads(), ast.literal_eval() |
| Javascript | object, list, etc. | JSON.parse() |

### 访问对象属性

如果需要动态检索或修改记录的值，可能想要使用`getattr`和`setattr`方法。

```python
# unsafe retrieval of a field value
def _get_state_value(self, res_id, state_field):
    record = self.sudo().browse(res_id)
    return getattr(record, state_field, False)
```

然而，此代码并不安全，因为它允许访问记录的任何属性，包括私有属性或方法。

已定义记录集的`__getitem__`，可以轻松安全地访问动态字段值：

```python
# better retrieval of a field value
def _get_state_value(self, res_id, state_field):
    record = self.sudo().browse(res_id)
    return record[state_field]
```

上述方法显然仍然过于乐观，必须对记录编号和字段值进行额外验证。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/backend/security.html
