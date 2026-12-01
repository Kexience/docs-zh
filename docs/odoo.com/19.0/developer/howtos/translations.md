---
source_url: https://www.odoo.com/documentation/19.0/developer/howtos/translations.html
source_hash: sha256:515df7376f4630ac806d6364a7145aac65dbdb1bfa261aec08876615685f62df
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 翻译模块

本节介绍如何为您的模块提供翻译功能。

> **注意**
> 如果您想为Odoo本身的翻译做出贡献，请参阅[Odoo Wiki页面](https://github.com/odoo/odoo/wiki/Translations)。

<a id="exporting-translatable-term"></a>

## 导出可翻译术语

您的模块中有许多术语是隐式可翻译的。因此，即使您尚未为翻译做过任何专门工作，您也可以导出模块的可翻译术语，并可能找到可供处理的内容。

翻译导出通过管理界面执行，方法是登录后端界面并打开设置‣翻译‣导入／导出‣导出翻译

- 将语言保留为默认值（新语言／空模板）
- 选择[PO文件](https://en.wikipedia.org/wiki/Gettext#Translating)格式
- 选择您的模块
- 单击导出并下载文件

![../../_images/po-export.png](https://www.odoo.com/documentation/19.0/_images/po-export.png)

这将为您提供一个名为`yourmodule.pot`的文件，该文件应移动到`yourmodule/i18n/`目录。该文件是一个*PO模板*，它仅列出可翻译字符串，可据此创建实际翻译（PO文件）。PO文件可以使用[msginit](https://www.gnu.org/software/gettext/manual/gettext.html#Creating)创建，使用诸如[POEdit](https://poedit.net/)之类的专用翻译工具创建，或只需将模板复制到名为`language.po`的新文件即可创建。翻译文件应放在`yourmodule/i18n/`中，与`yourmodule.pot`相邻，当安装相应语言时（通过设置‣翻译‣语言），Odoo将自动加载它们。

> **注意**
> 在安装或更新模块时，所有已加载语言的翻译也会被安装或更新。

<a id="implicit-exports"></a>

## 隐式导出

Odoo会自动从“data”类型的内容中导出可翻译字符串：

- 在非QWeb视图中，所有文本节点都会被导出，`string`、`help`、`sum`、`confirm`和`placeholder`属性的内容也会被导出
- QWeb模板（服务器端和客户端），除`t-translation="off"`块内部外，所有文本节点都会被导出，`title`、`alt`、`label`和`placeholder`属性的内容也会被导出
- 对于[`Field`](../reference/backend/orm.md#odoo.fields.Field)，除非其模型标有`_translate = False`：
  - 其`string`和`help`属性会被导出
  - 如果存在`selection`且为列表（或元组），则会被导出
  - 如果其`translate`属性设置为`True`，则其所有现有值（跨所有记录）都会被导出

## 显式导出

当涉及Python代码或Javascript代码中更多“命令式”情形时，Odoo无法自动导出可翻译术语，因此必须显式标记它们以供导出。这通过将字面字符串包装在函数调用中来完成。

在Python中，包装函数为`odoo.api.Environment._()`和`odoo.tools.translate._()`：

```python
title = self.env._("Bank Accounts")

# old API for backward-compatibility
from odoo.tools import _
title = _("Bank Accounts")
```

在JavaScript中，包装函数通常为`odoo.web._t()`：

```javascript
title = _t("Bank Accounts");
```

> **警告**
> 只有字面字符串才能被标记以供导出，表达式或变量则不行。对于字符串被格式化的情形，这意味着必须标记格式字符串，而不是格式化后的字符串。

`_`和`_t`的惰性版本是Python中的`odoo.tools.translate.LazyTranslate`工厂和JavaScript中的`odoo.web._lt()`。翻译查找仅在渲染时执行，可用于在全局变量的类方法中声明可翻译属性。

```python
from odoo.tools import LazyTranslate
_lt = LazyTranslate(__name__)
LAZY_TEXT = _lt("some text")
```

> **注意**
> 模块的翻译默认**不会**暴露给前端，因此无法从JavaScript访问。为了实现这一点，模块名称必须以`website`为前缀（就像`website_sale`、`website_event`等）或通过为`ir.http`模型实现`_get_translation_frontend_modules_name()`来显式注册。
>
> 这可能如下所示：
>
> ```
from odoo import models

class IrHttp(models.AbstractModel):
    _inherit = ['ir.http']

    @classmethod
    def _get_translation_frontend_modules_name(cls):
        modules = super()._get_translation_frontend_modules_name()
        return modules + ['your_module']
```

<a id="context"></a>

### 上下文

要进行翻译，翻译函数需要知道*语言*和*模块*名称。当使用`Environment._`时，语言是已知的，您可以将模块名称作为参数传递，否则它会从调用者中提取。

对于`odoo.tools.translate._`，语言和模块是从上下文中提取的。为此，我们会检查调用者的局部变量。这种方法的缺点是容易出错：我们尝试查找上下文变量或`self.env`，但如果您在模型方法之外使用翻译，这些可能不存在；即它在常规函数或Python推导式内部不起作用。

惰性翻译在创建期间绑定到模块，语言在用`str()`求值时解析。请注意，您也可以将惰性翻译传递给`Environment._`，以便在没有任何神奇语言解析的情况下对其进行翻译。

<a id="variables"></a>

### 变量

**不要**这样做，提取可能有效，但无法正确翻译文本：

```
_("Scheduled meeting with %s" % invitee.name)
```

**要**将动态变量设置为翻译查找的参数（如果翻译中缺少占位符，这将回退到源文）：

```
_("Scheduled meeting with %s", invitee.name)
```

<a id="blocks"></a>

### 块

**不要**将您的翻译拆分为多个块或多行：

```
# bad, trailing spaces, blocks out of context
_("You have ") + len(invoices) + _(" invoices waiting")
_t("You have ") + invoices.length + _t(" invoices waiting");

# bad, multiple small translations
_("Reference of the document that generated ") + \
_("this sales order request.")
```

**要**保留在一个块中，为译者提供完整上下文：

```
# good, allow to change position of the number in the translation
_("You have %s invoices waiting") % len(invoices)
_.str.sprintf(_t("You have %s invoices waiting"), invoices.length);

# good, full sentence is understandable
_("Reference of the document that generated " + \
  "this sales order request.")
```

<a id="plural"></a>

### 复数

**不要**以英语方式使术语复数化：

```
msg = _("You have %(count)s invoice", count=invoice_count)
if invoice_count > 1:
  msg += _("s")
```

**要**记住每种语言都有不同的复数形式：

```
if invoice_count > 1:
  msg = _("You have %(count)s invoices", count=invoice_count)
else:
  msg = _("You have one invoice")
```

<a id="read-vs-run-time"></a>

### 读取时与运行时

**不要**在服务器启动时调用翻译查找：

```
ERROR_MESSAGE = {
  # bad, evaluated at server launch with no user language
  'access_error': _('Access Error'),
  'missing_error': _('Missing Record'),
}

class Record(models.Model):

  def _raise_error(self, code):
    raise UserError(ERROR_MESSAGE[code])
```

**不要**在JavaScript文件被读取时调用翻译查找：

```
# bad, js _t is evaluated too early
var core = require('web.core');
var _t = core._t;
var map_title = {
    access_error: _t('Access Error'),
    missing_error: _t('Missing Record'),
};
```

**要**使用惰性翻译查找方法：

```
ERROR_MESSAGE = {
  'access_error': _lt('Access Error'),
  'missing_error': _lt('Missing Record'),
}

class Record(models.Model):

  def _raise_error(self, code):
    # translation lookup executed at error rendering
    raise UserError(ERROR_MESSAGE[code])
```

或**要**动态求值可翻译内容：

```
# good, evaluated at run time
def _get_error_message(self):
  return {
    access_error: _('Access Error'),
    missing_error: _('Missing Record'),
  }
```

**要**在JS文件被*读取*时完成翻译查找的情况下，使用`_lt`而非`_t`，以便在术语被*使用*时翻译它：

```
# good, js _lt is evaluated lazily
var core = require('web.core');
var _lt = core._lt;
var map_title = {
    access_error: _lt('Access Error'),
    missing_error: _lt('Missing Record'),
};
```

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/howtos/translations.html
