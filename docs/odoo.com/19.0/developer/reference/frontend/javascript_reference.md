---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/frontend/javascript_reference.html
source_hash: sha256:9c1de86c66e0fb686ce7d85c997c97dedcf44b00478cbd0cba034d92f03d699d
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# Javascript参考

本文档介绍Odoo Javascript框架。该框架就代码行数而言并不是大型应用，但它非常通用，因为它基本上是一台将声明式界面描述转变为实时应用的机器，能够与数据库中的每个模型和记录交互。甚至可以使用web客户端来修改web客户端的界面。

<a id="overview"></a>

## 概述

Javascript框架旨在适用于三种主要用例：

- *web客户端*：这是私有web应用，用户可以在其中查看和编辑业务数据。这是一个单页应用（页面从不重新加载，仅在需要时从服务器获取新数据）
- *网站*：这是Odoo的公开部分。它允许未识别身份的用户作为客户浏览某些内容、购物或执行许多动作。这是一个经典网站：包含各种路由与控制器以及一些使其工作的javascript。
- *销售点*：这是销售点的界面。它是一个专门的单页应用。

一些javascript代码为这三种用例所共有，并被捆绑在一起（参见下文资源部分）。本文档将主要关注web客户端的架构。

<a id="web-client"></a>

## Web客户端

### 单页应用

web客户端是一个单页应用：用户每次执行动作时，它不是从服务器请求完整页面，而仅加载作为该动作结果更新用户界面（UI）所需的内容。在此过程中，它还会负责更新URL中的信息，因此在大多数情况下，刷新页面或关闭浏览器后再次打开会显示相同的内容。

### web客户端JS代码概述

在这里，我们对`web`附加模块中的web客户端代码给出非常简要的概述。路径将相对于`web/static/src`进行描述。以下描述特意不求详尽；目标只是让读者对架构有一个鸟瞰。

- `module_loader.js`：该文件定义了Odoo javascript模块系统。它需要在任何其他JS模块之前加载。
- `core/`：该文件夹包含构成javascript框架最底层的代码，可用于web客户端以及网站、门户和销售点应用。
- `weblient/`：该文件夹包含特定于web客户端、不能用于网站或销售点的的文件，例如动作管理器和动作服务。
- `webclient/webclient.js`：这是webclient组件本身。它主要是动作容器和导航栏的包装器，并执行启动应用时所需的一些操作，例如加载网址的状态。
- `webclient/actions/`：该文件夹包含负责显示动作并在动作之间切换的代码。
- `views/`：该文件夹包含视图基础架构的代码以及大多数视图（某些类型的视图由其他附加模块添加）。
- `views/fields/`：包含各种字段组件的定义以及多个字段使用的一些实用工具。
- `search/`所有这些文件定义了搜索视图（从web客户端的角度看它不是视图，仅从服务器的角度看才是视图）

### 如果文件未加载／更新该怎么办

文件可能无法正确加载的原因有很多。以下是您可以尝试解决该问题的几件事：

- 确保您已保存文件；忘记保存这种事谁都会发生。
- 查看控制台（在开发者工具中，通常用F12打开）并检查错误。
- 尝试在文件开头添加`console.log()`，以便查看文件是否已被加载。如果未被加载，它可能不在正确的资源包中，或者资源包可能不是最新的。
- 根据您的设置，服务器可能在文件修改后不会重新生成资源包；有几个选项可以解决此问题：
  - 重启服务器将迫使其在下次请求时检查资源包是否为最新
  - 在调试模式下，调试菜单（导航栏中的**按钮）中有一个选项，可迫使服务器即时重新生成资源包而无需重启。
  - 使用`--dev=xml`选项启动服务器将迫使服务器在每次请求时检查资源包是否为最新。我们建议您在积极开发时使用此选项，但不要在生产中使用。
- 更改代码后确保刷新页面。Odoo目前没有任何热模块重载机制。

<a id="loading-javascript-code"></a>

## 加载Javascript代码

大型应用通常被拆分为较小的文件，这些文件需要连接在一起。某些文件可能需要使用另一个文件中定义的代码。在文件之间共享代码有两种方式：

- 使用全局作用域（*window*对象）来读写对某些对象或函数的引用，
- 使用模块系统，该系统将为每个模块提供导出或导入值的方式，并确保它们以正确的顺序加载。

虽然可以在全局作用域中工作，但这存在许多问题：

- 很难确保实现细节不被暴露：全局作用域中的函数声明可被所有其他代码访问。
- 只有一个命名空间，极有可能造成命名冲突。
- 依赖是隐式的：如果一段代码依赖于另一段代码，它们的加载顺序很重要，但难以保证。

使用模块系统有助于解决这些问题：因为模块指定了它们的依赖，模块系统可以按正确顺序加载它们，或者在缺少依赖或存在循环依赖时发出错误。模块还形成自己的命名空间，并可选择要导出的内容，从而防止实现细节暴露和命名冲突。

虽然我们可以直接使用ECMAScript（ES）模块，但该方法存在许多缺点：每个ES模块都需要一次网络往返，当您有数百个文件时会变得非常慢，并且Odoo中的许多文件尽管未被任何内容导入也需要存在，因为它们只是添加了框架将使用的代码，而不是相反。

因此，Odoo拥有资源包系统。在这些包中，JavaScript文件是顶部带有特殊注释的ES模块。这些模块将被捆绑在一起并转译，以便我们的模块加载器使用。虽然您可以编写不使用此模块系统的代码，但通常不建议这样做。

（参见原生Javascript模块）

### 修补类

虽然我们尽力提供不需要此操作的扩展点，但有时仍有必要*就地*修改现有类的行为。目标是拥有一种机制来更改类及其所有未来／现有实例。这是通过使用`patch`实用函数完成的：

```javascript
import { Hamster } from "@web/core/hamster"
import { patch } from "@web/core/utils/patch";

patch(Hamster.prototype, {
    sleep() {
        super.sleep(...arguments);
        console.log("zzzz");
    },
});
```

修补方法时，您需要修补类的原型，但如果您想修补类的静态属性，则需要修补类本身。

修补是一项危险的操作，应谨慎进行，因为它将修改该类的所有实例，即使它们已经创建。为避免奇怪的问题，应尽早应用补丁，在模块的顶层。运行时修补类如果该类已被实例化，可能会导致极难调试的问题。

<a id="registries"></a>

## 注册表

在Odoo生态系统中，一个常见需求是从外部（通过安装应用，即不同的模块）扩展／更改基础系统的行为。例如，可能需要在某些视图中添加新的字段小部件。在这种以及许多其他情况下，通常的过程是创建所需的组件，然后将其添加到注册表（注册步骤），以使web客户端的其余部分知晓其存在。

系统中有几个可用的注册表。框架使用的注册表是主注册表上的类别，可以从@web/core/registry导入

`field registry`包含web客户端已知的所有字段小部件。每当视图（通常是表单或列表／看板）需要字段小部件时，它都会到这里查找。典型用例如下所示：

```javascript
import { registry } from "@web/core/registry";
class PadField extends Component { ... }

registry.category("fields").add("pad", {
  component: PadField,
  supportedTypes: ["char"],
  // ...
});
```

`view registry`该注册表包含web客户端已知的所有JS视图。

`action registry`我们在该注册表中跟踪所有客户端动作。每当动作管理器需要创建客户端动作时，它都会到这里查找。客户端动作可以是函数——当动作被调用时将调用该函数，返回值将在需要时作为后续动作执行——或者是执行该动作时将显示的Owl组件。

<a id="services"></a>

## 服务

在webclient中，有些问题无法由单个组件处理，因为该问题是横向的，涉及许多组件，或需要在应用存活期间维持某些状态。

服务是解决这些问题的方案：它们在应用启动期间创建，通过钩子`useService`提供给组件，并在应用的整个生命周期内存活。

例如，我们有*orm*服务，其工作是允许与服务器上的业务对象交互。

以下是orm服务如何实现的简化示例：

```javascript
import { registry } from "@web/core/registry";
export const OrmService = {
    start() {
        return {
            read(...) { ... },
            write(...) { ... },
            unlink(...) { ... },
            ...
        }
    },
};
registry.category("services").add("orm", OrmService);
```

### 使用服务

服务在环境中可用，但通常应通过`useService`钩子使用，该钩子可防止在组件被销毁后调用服务上的方法，并可防止在调用期间组件被销毁后方法调用后的进一步代码执行。

```javascript
class SomeComponent extends Component {
    setup() {
        this.orm = useService("orm");
    }
    // ...
    getActivityModelViewID(model) {
        return this.orm.call(model, "get_activity_view_id", this.params);
    }
}
```

### 与服务器通信

在Odoo上工作时通常有两种用例：可能需要在（python）模型上调用方法（这通过控制器`/web/dataset/call_kw`），或者可能需要直接调用控制器（在某些路由上可用）。

- 在python模型上调用方法是通过orm服务完成的：

  ```javascript
return this.orm.call("some.model", "some_method", [some, args]);
```

- 直接调用控制器是通过rpc服务完成的：

  ```javascript
return this.rpc("/some/route/", {
    some: param,
});
```

> **注意**
> rpc服务实际上并不执行通常理解的远程过程调用（RPC），但由于历史原因，在Odoo中我们通常将JavaScript中执行的任何网络请求称为RPC。如上一段所述，如果您想在模型上调用方法，应使用orm服务。

<a id="notifications"></a>

## 通知

Odoo框架有一种向用户传达各种信息的标准方式：通知，显示在用户界面的右上角。通知类型遵循bootstrap提示：

- *info*：有助于显示作为不会失败的动作的结果的一些信息反馈。
- *success*：用户执行了有时可能失败但并未失败的动作。
- *warning*：用户执行的动作只能部分完成。如果出现问题但不是由用户直接引起，或不是特别可操作的，也很有用。
- *success*：用户尝试执行动作但无法完成。

通知还可用于在不打扰用户工作流的情况下向用户提问：例如通过VOIP接到的电话：可以显示带有*Accept*或*Decline*两个按钮的粘性通知。

### 显示通知

在Odoo中有两种显示通知的方式：

- *notification*服务允许组件通过调用add方法从JS代码显示通知。
- *display_notification*客户端动作允许从python触发通知的显示（例如在用户点击对象类型按钮时调用的方法中）。此客户端动作使用通知服务。

通知有几个*选项*：

- *title*：字符串，可选。这将在顶部显示为标题。
- *message*：字符串，可选。通知的内容。可以是用于显示格式化文本的标记对象。
- *sticky*：布尔值，可选（默认为false）。如果为真，通知将保留直到用户将其关闭。否则，通知将在短暂延迟后自动关闭。
- *type*：字符串，可选（默认为“warning”）。决定通知的样式。可能的值：“info”、“success”、“warning”、“danger”
- *className*：字符串，可选。这是将自动添加到通知的css类名。这可能对样式有用，尽管不鼓励使用它。

以下是在JS中显示通知的一些示例：

```javascript
// note that we call _t on the text to make sure it is properly translated.
this.notification.add({
    title: _t("Success"),
    message: _t("Your signature request has been sent.")
});
this.notification.add({
    title: _t("Error"),
    message: _t("Filter name is required."),
    type: "danger",
});
```

在Python中：

```python
# note that we call _(string) on the text to make sure it is properly translated.
def show_notification(self):
    return {
        'type': 'ir.actions.client',
        'tag': 'display_notification',
        'params': {
            'title': _('Success'),
            'message': _('Your signature request has been sent.'),
            'sticky': False,
        }
    }
```

<a id="systray"></a>

## Systray

Systray是界面中导航栏的右侧部分，web客户端在其中显示一些小部件，例如消息菜单。

当导航栏创建systray时，它将查找所有已注册的systray项目并显示它们。

目前没有针对systray项目的特定API。它们是Owl组件，可以像其他组件一样与其环境通信，例如通过与服务交互。

### 添加新的Systray项目

可以通过将项目添加到“systray”注册表来将它们添加到systray：

```javascript
import { registry } from "@web/core/registry"
class MySystrayComponent extends Component {
    ...
}
registry.category("systray").add("MySystrayComponent", MySystrayComponent, { sequence: 1 });
```

这些项目在systray中按照它们在systray注册表中的顺序排序。

<a id="translation-management"></a>

## 翻译管理

一些翻译在服务器端完成（基本上所有由服务器渲染或处理的文本字符串），但静态文件中有些字符串需要翻译。目前的工作方式如下：

- 每个可翻译字符串都用特殊函数*_t*标记
- 服务器使用这些字符串生成相应的PO文件
- 每当加载web客户端时，它都会调用路由*/web/webclient/translations*，该路由返回所有可翻译术语的列表
- 在运行时，每当调用函数`_t`时，它都会在此列表中查找以找到译文，并返回译文，如果未找到则返回原始字符串。

请注意，翻译从服务器的角度在文档[翻译模块](../../howtos/translations.md)中有更详细的解释。

```javascript
import { _t } from "@web/core/l10n/translation";

class SomeComponent extends Component {
    static exampleString = _t("this should be translated");
    ...
    someMethod() {
        const str = _t("some text");
    }
}
```

请注意，使用翻译函数需要小心：作为参数给出的字符串不能是动态的，因为它是从代码中静态提取以生成PO文件，并用作要翻译术语的标识符。如果您需要在字符串中注入一些动态内容，`_t`支持占位符：

```javascript
import { _t } from "@web/core/l10n/translation";
const str = _t("Hello %s, you have %s unread messages.", user.name, unreadCount);
```

注意字符串本身是固定的。这使得翻译函数可以在将其用于插值*之前*检索已翻译的字符串。

<a id="session"></a>

## 会话

Web客户端需要来自Python的一些信息才能正常运行。为避免在JavaScript中发出网络请求而与服务器进行额外的往返，此信息会直接序列化在页面中，并可通过`@web/session`模块在JS中访问。

### 向会话中添加信息

当加载`/web`路由时，服务器会将此信息注入到脚本标签中。该信息是通过调用模型`ir.http`的方法`session_info`获得的。您可以重写此方法以向返回的字典中添加信息。

```python
from odoo import models
from odoo.http import request

class IrHttp(models.AbstractModel):
    _inherit = ['ir.http']

    def session_info(self):
        result = super(IrHttp, self).session_info()
        result['some_key'] = get_some_value_from_db()
        return result
```

现在，可以通过在会话中读取该值在JavaScript中获取该值：

```javascript
import { session } from "@web/session"
const myValue = session.some_key;
...
```

请注意，此机制旨在减少Web客户端就绪所需的通信量。它仅适用于计算成本低的数据（缓慢的session_info调用将延迟所有人的Web客户端加载），以及在初始化过程早期所需的数据。

<a id="views"></a>

## 视图

“视图”一词有多重含义。本节是关于视图的JavaScript代码的设计，而不是*arch*的结构或其他任何内容。

虽然视图只是Owl组件，但内置视图通常具有相同的结构：一个名为“SomethingController”的组件，它是视图的根组件。此组件会创建某个“模型”（负责管理数据的对象）的实例，并具有一个名为“渲染器”的子组件来处理显示逻辑。

<a id="fields"></a>

## 字段

Web客户端体验的很大一部分是关于编辑和创建数据。其中大部分工作都是在字段微件的帮助下完成的，字段微件了解字段类型以及应如何显示和编辑值的具体细节。

### 装饰

与列表视图一样，字段微件对装饰有简单的支持。装饰的目标是提供一种简单的方法，可根据记录当前状态指定文本颜色。例如：

```xml
<field name="state" decoration-danger="amount &lt; 10000"/>
```

有效的装饰名称如下：

- `decoration-bf`
- `decoration-it`
- `decoration-danger`
- `decoration-info`
- `decoration-muted`
- `decoration-primary`
- `decoration-success`
- `decoration-warning`

每个装饰*decoration-X*都将映射到CSS类*text-X*，它是标准的Bootstrap CSS类（*text-it*和*text-bf*除外，它们由Odoo处理，分别对应斜体和粗体）。请注意，装饰属性的值应为有效的Python表达式，它将以记录作为求值上下文进行求值。

### 非关系字段

这里按无特定顺序记录了默认提供的所有非关系字段。

`Integer (integer)`

这是`integer`类型字段的默认字段类型。

- 支持的字段类型：`integer`

选项：

- `type`：设置输入类型（默认为`"text"`，可设置为`"number"`）
  > 在编辑模式下，该字段被渲染为HTML属性类型设置为`"number"`的输入（以便用户可以受益于原生支持，尤其是在移动设备上）。在这种情况下，将禁用默认格式设置以避免不兼容。
  >
  > ```xml
<field name="int_value" options="{'type': 'number'}" />
```
- `step`：设置当用户点击按钮时数值的上下步长（仅适用于数字类型的输入，默认为`1`）
  > ```xml
<field name="int_value" options="{'type': 'number', 'step': 100}" />
```
- `format`：是否应对数字进行格式化。（默认为`true`）
  > 默认情况下，数字会根据区域设置参数进行格式化。此选项将阻止字段的值被格式化。
  >
  > ```xml
<field name="int_value" options='{"format": false}' />
```

`Float (float)`

这是`float`类型字段的默认字段类型。

- 支持的字段类型：`float`

属性：

- `digits`：显示精度
  > ```xml
<field name="factor" digits="[42,5]" />
```

选项：

- `type`：设置输入类型（默认为`"text"`，可设置为`"number"`）
  > 在编辑模式下，该字段被渲染为HTML属性类型设置为`"number"`的输入（以便用户可以受益于原生支持，尤其是在移动设备上）。在这种情况下，将禁用默认格式设置以避免不兼容。
  >
  > ```xml
<field name="float_value" options="{'type': 'number'}" />
```
- `step`：设置当用户点击按钮时数值的上下步长（仅适用于数字类型的输入，默认为`1`）
  > ```xml
<field name="float_value" options="{'type': 'number', 'step': 0.1}" />
```
- `format`：是否应对数字进行格式化。（默认为`true`）
  > 默认情况下，数字会根据区域设置参数进行格式化。此选项将阻止字段的值被格式化。
  >
  > ```xml
<field name="float_value" options="{'format': false}" />
```
- `min_display_digits`：要显示的最少小数位数。
  例如，如果设置为3且未提供小数精度：`1.2`变为`"1.200"`，`1.123`变为`"1.123"`，而`1.1234`变为`"1.1234"`。
  > ```xml
<field name="float_value" options="{'min_display_digits': 3}" />
```
- `hide_trailing_zeros`：隐藏最后一个非零数字右侧的零，例如`1.20`变为`1.2`（默认为`false`）。
  > ```xml
<field name="float_value" options="{'hide_trailing_zeros': true}" />
```

`Time (float_time)`

此微件的目标是正确显示表示时间间隔（以小时为单位）的浮点值。因此，例如，`0.5`应格式化为`0:30`，或`4.75`对应于`4:45`。

- 支持的字段类型：`float`

`Float Factor (float_factor)`

此微件旨在使用其选项中给定的系数转换后正确显示浮点值。因此，例如，数据库中保存的值为`0.5`且系数为`3`，则微件值应格式化为`1.5`。

- 支持的字段类型：`float`

`Float Toggle (float_toggle)`

此微件的目标是用一个包含一系列可能值（在选项中给出）的按钮替换输入字段。每次点击允许用户在该范围内循环。这里的目的是将字段值限制为预定义的选项。此外，该微件支持与`float_factor`微件一样的系数转换（范围值应为转换后的结果）。

- 支持的字段类型：`float`

```xml
<field name="days_to_close" widget="float_toggle" options="{'factor': 2, 'range': [0, 4, 8]}" />
```

`Boolean (boolean)`

这是`boolean`类型字段的默认字段类型。

- 支持的字段类型：`boolean`

`Char (char)`

这是`char`类型字段的默认字段类型。

- 支持的字段类型：`char`

`Date (date)`

这是`date`类型字段的默认字段类型。它由一个文本框和一个日期选择器组成。该字段将以可读格式显示日期，如下所示：`Dec 19, 1997`。如果年份是当年，则年份将被隐藏。在编辑该字段时，将显示数字格式。此格式对应于当前语言中设置的格式。

- 支持的字段类型：`date`

选项：

- `min_date`／`max_date`：设置可接受值的限制日期。默认情况下，最早可接受的日期为**1000-01-01**，最晚为**9999-12-31**。可接受的值为SQL格式的日期（`yyyy-MM-dd HH:mm:ss`）或`"today"`。
  > ```xml
<field name="datefield" options="{'min_date': 'today', 'max_date': '2023-12-31'}" />
```
- `warn_future`：如果值为未来日期（基于今天），则显示警告。
  > ```xml
<field name="datefield" options="{'warn_future': true}" />
```
- `numeric`：当设置为真时，它以当前语言上设置的格式显示日期。（默认值：`false`）。
  > ```xml
<field name="datefield" options="{'numeric': true}" />
```

`Date & Time (datetime)`

这是`datetime`类型字段的默认字段类型。值始终采用客户端时区。显示格式与日期字段具有相同的行为，请参阅[日期字段](#reference-javascript-reference-date-field)说明。可读格式如下所示：`Dec 19, 1997, 10:45 AM`。

- 支持的字段类型：`datetime`

选项：

- 请参阅[日期字段](#reference-javascript-reference-date-field)选项
- `rounding`：用于在时间选择器中生成可用分钟的增量。这不会影响实际值，只会影响下拉选择中可用选项的数量（默认值：`5`）。
  > ```xml
<field name="datetimefield" options="{'rounding': 10}" />
```
- `show_seconds`：当设置为真时，它会显示日期时间字段中的秒。字段仍将接受日期时间值，但秒将显示在界面中（默认值：`false`）。
  > ```xml
<field name="datetimefield" widget="datetime" options="{'show_seconds': true}" />
```
- `show_time`：当设置为假时，它会隐藏日期时间字段中的时间部分。字段仍将接受日期时间值，但时间部分将隐藏在界面中（默认值：`true`）。
  > ```xml
<field name="datetimefield" widget="datetime" options="{'show_time': false}" />
```
- `show_date`：当设置为假时，它会隐藏日期时间字段中的日期部分。字段仍将接受日期时间值，但日期部分将隐藏在界面中（默认值：`true`）。
  > ```xml
<field name="datetimefield" widget="datetime" options="{'show_date': false}" />
```

`Date Range (daterange)`

此微件允许用户从单个选择器中选择开始日期和结束日期。

- 支持的字段类型：`date`、`datetime`

选项：

- 请参阅[日期字段](#reference-javascript-reference-date-field)或[日期与时间字段](#reference-javascript-reference-datetime-field)选项
- `start_date_field`：用于获取／设置日期范围开始值的字段（不能与`end_date_field`一起使用）。
  > ```xml
<field name="end_date" widget="daterange" options="{'start_date_field': 'start_date'}" />
```
- `end_date_field`：用于获取／设置日期范围结束值的字段（不能与`start_date_field`一起使用）。
  > ```xml
<field name="start_date" widget="daterange" options="{'end_date_field': 'end_date'}" />
```

`Remaining Days (remaining_days)`

此微件可用于日期和日期时间字段。在只读模式下，它显示字段值与今天之间的差值（以天为单位）。该微件在编辑模式下会变为常规的日期或日期时间字段。

- 支持的字段类型：`date`、`datetime`

`Monetary (monetary)`

这是`monetary`类型字段的默认字段类型。它用于显示货币。如果在选项中给出了货币字段，它将使用该货币，否则将回退到默认货币（在会话中）

- 支持的字段类型：`monetary`、`float`

选项：

- `currency_field`：另一个字段名称，应为货币上的多对一字段。
  > ```xml
<field name="value" widget="monetary" options="{'currency_field': 'currency_id'}" />
```
- `hide_trailing_zeros`：隐藏最后一个非零数字右侧的零，例如`1.20`变为`1.2`（默认为`false`）。
  > ```xml
<field name="int_value" options="{'hide_trailing_zeros': true}" />
```

`Text (text)`

这是`text`类型字段的默认字段类型。

- 支持的字段类型：`text`

`Password (password)`

此微件将字段值渲染在`type="password"`的输入中，隐藏真实值。输入旁的眼形按钮允许用户显示或隐藏该值。当字段必须存储敏感数据（例如API密钥、令牌）且默认不应可见时，此微件很有用。

- 支持的字段类型：`char`、`text`

选项：

- `placeholder`：当字段为空时在输入中显示的占位文本。
  > ```xml
<field name="api_key" widget="password" placeholder="Enter your API key"/>
```

`Handle (handle)`

此字段的作用是显示为`handle`，并允许通过拖放对各条记录重新排序。

> **警告**
> 必须在对记录进行排序所依据的字段上指定它。

> **警告**
> 在同一列表中有多个带有拖柄微件的字段是不受支持的。

- 支持的字段类型：`integer`

`Email (email)`

此字段显示电子邮件地址。使用它的主要原因是，在只读模式下，它被渲染为带有适当href的锚标签。

- 支持的字段类型：`char`

`Phone (phone)`

此字段显示电话号码。使用它的主要原因是，在只读模式下，它被渲染为带有适当href的锚标签，但仅在某些情况下：仅当设备可以拨打此特定号码时，我们才希望使其可点击。

- 支持的字段类型：`char`

`URL (url)`

此字段显示网址（在只读模式下）。使用它的主要原因是，它被渲染为带有适当的CSS类和href的锚标签。

此外，锚标签的文本可以使用*text*属性自定义（它不会更改href值）。

- 支持的字段类型：`char`

```xml
<field name="foo" widget="url" text="Some URL" />
```

选项：

- `website_path`：（默认值：`false`）默认情况下，该微件会强制href值以`"http://"`开头（如果尚未如此），除非此选项设置为`true`，从而允许重定向到数据库自身的网站。

`Domain (domain)`

> `domain`字段允许用户通过树形界面构建技术前缀域，并实时查看所选记录。在调试模式下，还有一个输入框可以直接输入前缀字符域（或构建树形界面不允许的高级域）。
>
> 请注意，这仅限于**静态**域（无动态表达式，或无法访问上下文字段）。
>
> - 支持的字段类型：`char`

选项：

> - `model`：对应用域所基于的`res_model`进行编码的字符字段的名称。
> - `foldable`（默认值：`false`）：如果为真，则域字段会被紧凑渲染，并在用户交互时展开。
> - `in_dialog`（默认值：`false`）：如果为真，则当用户想要编辑域时，该微件会打开一个对话框，而默认情况下，域编辑器会渲染在值正下方。
> - `count_limit`（默认值：`10000`）：域微件会执行search_count请求以验证域，并指示匹配它的记录数。此请求在大型表上可能成本高昂，因此默认情况下，search_count限制为10000。

`Link button (link_button)`

`LinkButton`微件实际上只是显示一个带有图标和文本值作为内容的跨度。该链接可点击，并将以其值作为网址打开新的浏览器窗口。

- 支持的字段类型：`char`

`Image File (image)`

此微件用于将二进制值表示为图像。在某些情况下，服务器返回的是`bin_size`而不是真实图像（`bin_size`是表示文件大小的字符串，例如`"6.5kb"`）。在这种情况下，该微件将生成一个图像，其源属性对应于服务器上的图像。

- 支持的字段类型：`binary`

选项：

- `preview_image`：如果图像仅作为`bin_size`加载，则此选项可用于告知Web客户端默认字段名称不是当前字段的名称，而是另一个字段的名称。
  > ```xml
<field name="image" widget="image" options="{'preview_image': 'image_128'}" />
```
- `accepted_file_extensions`：用户可从文件输入对话框中选择的文件扩展名（默认值为`"image/*"`）
  > （参见`<input type="file" />`上的`accept`属性）

`Binary File (binary)`

用于允许保存／下载二进制文件的通用微件。

- 支持的字段类型：`binary`

属性：

- `filename`：保存二进制文件会丢失其文件名，因为它仅保存二进制值。文件名可以保存在另一个字段中。为此，应将`filename`属性设置为视图中存在的字段。
  > ```xml
<field name="datas" filename="datas_fname" />
```

选项：

- `accepted_file_extensions`：用户可从文件输入对话框中选择的文件扩展名
  > （参见`<input type="file" />`上的`accept`属性）

`Priority (priority)`

此微件被渲染为一组星形，允许用户点击它以选择值或不选。例如，这对于将任务标记为高优先级很有用。

请注意，此微件在`readonly`模式下也能工作，这是不寻常的。

- 支持的字段类型：`selection`

`Image Attachment (attachment_image)`

针对`many2one`字段的图片微件。如果设置了该字段，此微件将渲染为带有正确src网址的图片。此微件在编辑模式或只读模式下没有不同的行为，仅用于查看图片。

- 支持的字段类型：`many2one`

```xml
<field name="displayed_image_id" widget="attachment_image" />
```

`Label Selection (label_selection)`

此微件渲染一个简单的不可编辑标签。这仅用于显示某些信息，而不用于编辑它。

- 支持的字段类型：`selection`

选项：

- `classes`：从选项值到CSS类名的映射
  > ```xml
<field
    name="state"
    widget="label_selection"
    options="{
        'classes': {
            'draft': 'default',
            'cancel': 'default',
            'none': 'danger',
        },
    }"
/>
```

`State Selection (state_selection)`

这是一个专门的选择微件。它假定记录具有一些硬编码字段，存在于视图中：`stage_id`、`legend_normal`、`legend_blocked`、`legend_done`。这主要用于显示和更改项目中任务的状态，并在下拉列表中显示附加信息。

- 支持的字段类型：`selection`

```xml
<field name="kanban_state" widget="state_selection" />
```

`State Selection - List View (list.state_selection)`

在列表视图中，`state_selection`字段默认在图标旁边显示标签。

- 支持的字段类型：`selection`

选项：

- `hide_label`：隐藏图标旁边的标签
  > ```xml
<field name="kanban_state" widget="state_selection" options="{'hide_label': true}" />
```

`Favorite (boolean_favorite)`

此微件根据布尔值显示为空（或非空）星形。请注意，它在只读模式下也可以编辑。

- 支持的字段类型：`boolean`

`Toggle (boolean_toggle)`

显示一个切换开关以表示布尔值。这是`boolean`字段的子字段，主要用于呈现不同的外观。

- 支持的字段类型：`boolean`

`Stat Info (statinfo)`

此微件旨在表示`stat button`中的统计信息。它基本上只是一个带有数字的标签。

- 支持的字段类型：`integer`、`float`

选项：

- `label_field`：如果给出，微件将使用`label_field`的值作为文本。
  > ```xml
<button
    name="%(act_payslip_lines)d"
    icon="fa-money"
    type="action"
>
    <field
        name="payslip_count"
        widget="statinfo"
        string="Payslip"
        options="{'label_field': 'label_tasks'}"
    />
</button>
```

`Percent Pie (percentpie)`

此微件旨在表示`stat button`中的统计信息。这类似于统计信息微件，但信息以**饼图**（从空到满）表示。请注意，该值被解释为百分比（介于`0`和`100`之间的数字）。

- 支持的字段类型：`integer`、`float`

```xml
<field name="replied_ratio" string="Replied" widget="percentpie" />
```

`Progress Bar (progressbar)`

将值表示为进度条（从`0`到某个值）

- 支持的字段类型：`integer`、`float`

选项：

- `editable`：决定`value`是否可编辑的布尔值
- `current_value`：从必须存在于视图中的字段获取当前值
- `max_value`：从必须存在于视图中的字段获取最大值
- `edit_max_value`：决定`max_value`是否可编辑的布尔值
- `title`：进度条的标题，显示在进度条顶部
  > ->未翻译，如果必须翻译该术语，请改用`title`属性（而非选项）

```xml
<field
    name="absence_of_today"
    widget="progressbar"
    options="{
        'current_value': 'absence_of_today',
        'max_value': 'total_employee',
        'editable': false,
    }"
/>
```

`Journal Dashboard Graph (dashboard_graph)`

这是一个更加专门的微件，用于显示表示一组数据的图表。例如，它用于会计仪表板看板视图中。

它假定该字段是一组数据的JSON序列化。

- 支持的字段类型：`char`

属性：

- `graph_type`：字符串，可以是`"line"`或`"bar"`
  > ```xml
<field name="dashboard_graph_data" widget="dashboard_graph" graph_type="line" />
```

`Ace Editor (ace)`

此微件旨在用于文本字段。它提供Ace编辑器，用于编辑XML和Python。

- 支持的字段类型：`char`、`text`

`Badge (badge)`

将值显示在bootstrap徽章药丸内。

- 支持的字段类型：`char`、`selection`、`many2one`

默认情况下，徽章具有浅灰色背景，但可以通过使用[装饰](#reference-javascript-reference-field-decoration)机制对其进行自定义。例如，要在给定条件下显示红色徽章：

```xml
<field name="foo" widget="badge" decoration-danger="state == 'cancel'" />
```

<a id="relational-fields"></a>

### 关系字段

选择（`selection`）

> - 支持的字段类型：`selection`
>
> 属性：
>
> - `placeholder`：当未选择任何值时用于显示某些信息的字符串
>   > ```xml
<field name="tax_id" widget="selection" placeholder="Select a tax" />
```

`Radio (radio)`

这是`FielSelection`的子字段，但专门用于将所有有效选项显示为单选按钮。

请注意，如果用于many2one记录，则将执行更多远程过程调用以获取相关记录的name_gets。

- 支持的字段类型：`selection`、`many2one`

选项：

- `horizontal`：如果为`true`，单选按钮将水平显示。
  > ```xml
<field name="recommended_activity_type_id" widget="radio" options="{'horizontal': true}"/>
```

`Badge Selection (selection_badge)`

这是`selection`字段的子字段，但专门用于将所有有效选项显示为矩形徽章。

- 支持的字段类型：`selection`、`many2one`

```xml
<field name="recommended_activity_type_id" widget="selection_badge" />
```

`Many2one (many2one)`

many2one字段的默认微件。

- 支持的字段类型：`many2one`

属性：

- `can_create`：允许创建相关记录（优先于`no_create`选项）
- `can_write`：允许编辑相关记录（默认为`true`）

选项：

- `quick_create`：允许快速创建相关记录（默认为`true`）
- `no_create`：阻止创建相关记录——隐藏**创建“xxx”**和**创建并编辑**下拉菜单项（默认为`false`）
- `no_quick_create`：阻止快速创建相关记录——隐藏**创建“xxx”**下拉菜单项（默认为`false`）
- `no_create_edit`：隐藏**创建并编辑**下拉菜单项（默认为`false`）
- `create_name_field`：创建相关记录时，如果设置了此选项，`create_name_field`的值将填充输入的值（默认为`name`）
- `always_reload`：布尔值，默认为`false`。如果为`true`，微件将始终执行额外的`name_get`以获取其名称值。这用于`name_get`方法被重写的情况（请不要这样做）
- `no_open`：布尔值，默认为`false`。如果设置为`true`，在点击时many2one将不会重定向到该记录（在只读模式下）

```xml
<field name="currency_id" options="{'no_create': true, 'no_open': true}" />
```

`Many2one Barcode (many2one_barcode)`

用于`many2one`字段的微件允许从移动设备（Android/iOS）打开相机以扫描条形码。

`many2one`字段的专门化，允许用户使用原生相机扫描条形码。然后它使用`name_search`搜索此值。

如果设置了此微件而用户未使用移动应用，它将回退到常规`many2one`（`Many2OneField`）

- 支持的字段类型：`many2one`

`Many2one Avatar (many2one_avatar)`

此微件仅支持指向继承自`image.mixin`的模型的`many2one`字段。在只读模式下，它在相关记录的`display_name`旁边显示其图片。请注意，在这种情况下`display_name`不是可点击的链接。在编辑模式下，它的行为与常规`many2one`完全相同。

- 支持的字段类型：`many2one`

`Many2one Avatar User (many2one_avatar_user)`

此微件是`Many2OneAvatar`的专门化。当点击头像时，我们会打开与相应用户的聊天窗口。此微件只能设置在指向`res.users`模型的`many2one`字段上。

- 支持的字段类型：`many2one`（指向`res.users`）

`Many2one Avatar Employee (many2one_avatar_employee)`

与`many2one_avatar_user`相同，但用于指向`hr.employee`的`many2one`字段。

- 支持的字段类型：`many2one`（指向`hr.employee`）

`Many2many (many2many)`

`many2many`字段的默认微件。

- 支持的字段类型：`many2many`

属性：

- `mode`：字符串，要显示的默认视图
- `domain`：将数据限制为特定域

选项：

- `create_text`：允许自定义添加新记录时显示的文本
- `link`：决定是否可以将记录添加到关联的域（默认为`true`）。
- `unlink`：决定是否可以从关联中移除记录的域（默认为`true`）。

`Many2many Binary File (many2many_binary)`

此微件帮助用户同时上传或删除一个或多个文件。

请注意，此微件特定于`ir.attachment`模型。

- 支持的字段类型：`many2many`

选项：

- `accepted_file_extensions`：用户可以从文件输入对话框中选择的文件扩展名
  > （参见`<input type="file" />`上的`accept`属性）

`Many2many Tags (many2many_tags)`

将`many2many`字段显示为标签列表。

- 支持的字段类型：`many2many`

选项：

- `create`：决定是否可以创建新标签的域（默认为`true`）。
  > ```xml
<field name="category_id" widget="many2many_tags" options="{'create': [['some_other_field', '>', 24]]}" />
```
- `color_field`：数字字段的名称，该字段应存在于视图中。将根据其值选择颜色。
  > ```xml
<field name="category_id" widget="many2many_tags" options="{'color_field': 'color'}" />
```
- `no_edit_color`：设置为`true`以移除更改标签颜色的可能性（默认为`false`）。
  > ```xml
<field name="category_id" widget="many2many_tags" options="{'color_field': 'color', 'no_edit_color': true}" />
```
- `edit_tags`：设置为`true`以增加通过点击标签更新标签相关记录的可能性（默认为`false`）。
  > ```xml
<field name="category_id" widget="many2many_tags" options="{'edit_tags': true}" />
```

`Many2many Tags - Form View (form.many2many_tags)`

`many2many_tags`微件针对表单视图的专门化。它有一些额外的代码，允许编辑标签的颜色。

- 支持的字段类型：`many2many`

`Many2many Tags - Kanban View (kanban.many2many_tags)`

`many2many_tags`微件针对看板视图的专门化。

- 支持的字段类型：`many2many`

`Many2many Checkboxes (many2many_checkboxes)`

此字段显示复选框列表，并允许用户选择选项的子集。请注意，显示值的数量限制为`100`。此限制不可自定义。它仅用于处理此微件被错误地设置在具有巨大关联模型字段上的极端情况。在这些情况下，列表视图更合适，因为它允许分页和筛选。

- 支持的字段类型：`many2many`

`One2many (one2many)`

`one2many`字段的默认微件。它通常在子列表视图或子看板视图中显示数据。

- 支持的字段类型：`one2many`

选项：

- `create`：决定是否可以创建相关记录的域（默认为`true`）。
- `delete`：决定是否可以删除相关记录的域（默认为`true`）。
  > ```xml
<field name="turtles" options="{'create': [['some_other_field', '>', 24]]}" />
```
- `create_text`：用于自定义“添加”标签／文本的字符串。
  > ```xml
<field name="turtles" options="{'create_text': 'Add turtle'}" />
```

`Status Bar (statusbar)`

这是特定于表单视图的字段。它是许多表单顶部的栏，表示流程，并允许选择特定状态。

- 支持的字段类型：`selection`、`many2one`

`Reference (reference)`

`reference`字段是选择（用于模型）和`many2one`字段（用于其值）的组合。它允许在任意模型上选择记录。

- 支持的字段类型：`char`、`reference`

选项：

- `model_field`：包含可选择记录模型的`ir.model`的名称。设置此选项后，不显示`reference`字段的选择部分。

<a id="widgets"></a>

### 微件

`Ribbon (web_ribbon)`

此微件在看板卡片或表单视图表单的右上角显示功能区，例如，用于指示已归档的记录。

```xml
<widget name="web_ribbon" title="Archived" bg_color="text-bg-danger"/>
```

属性：

- `title`：在功能区中显示的文本。
- `tooltip`：在功能区工具提示中显示的文本。
- `bg-class`：要在功能区上设置的类名，通常用于定义功能区的颜色。

`Week Days (week_days)`

此微件显示工作日复选框列表，每天一个复选框，并允许用户选择选项的子集。

```xml
<widget name="week_days" />
```

<a id="client-actions"></a>

## 客户端动作

客户端动作是可以显示为网络客户端中主要元素的组件，占据导航栏下方的所有空间，就像`act_window_action`一样。当您需要一个与现有视图或特定模型没有紧密关联的组件时，这很有用。例如，Discuss应用就是一个客户端动作。

客户端动作是一个术语，根据上下文具有不同的含义：

- 从服务器的角度来看，它是模型*ir_action*的记录，带有类型为char的字段*tag*
- 从网络客户端的角度来看，它是在动作注册表中以与其标签相同的键注册的Owl组件

每当菜单项与客户端动作关联时，打开它将仅从服务器获取动作定义，然后在其动作注册表中查找其标签以获取组件定义。然后，此组件将由动作容器渲染。

### 添加客户端动作

客户端动作是将控制导航栏下方屏幕部分的组件。定义客户端动作就像创建一个Owl组件并将其添加到动作注册表一样简单。

```javascript
import { registry } from "@web/core/registry";
class MyClientAction extends Component { ... }
registry.category("actions").add("my-custom-action", ClientAction);
```

然后，要在网络客户端中使用客户端动作，我们需要创建一个带有正确`tag`属性的客户端动作记录（模型`ir.actions.client`的记录）：

```xml
<record id="my_client_action" model="ir.actions.client">
    <field name="name">Some Name</field>
    <field name="tag">my-custom-action</field>
</record>
```

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/frontend/javascript_reference.html
