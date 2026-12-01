---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/frontend/framework_overview.html
source_hash: sha256:0d7a5574b53d3fa4e4b5196f55df799e42fe85493a413a943ccf61d688193357
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 框架概述

<a id="introduction"></a>

## 简介

Odoo Javascript框架是由`web/`附加模块提供的一组功能／构建块，用于帮助构建在浏览器中运行的odoo应用。同时，Odoo Javascript框架是一个单页应用，通常称为*web客户端*（可通过网址`/web`访问）。

web客户端最初是使用自定义类和微件系统制作的应用，但它现在正在过渡为改用原生javascript类，并以Owl作为组件系统。这解释了为什么代码库中目前同时在使用这两种系统。

从高层视角来看，web客户端是一个单页应用：它不需要在用户每次执行动作时都从服务器请求完整页面。相反，它只请求所需内容，然后相应地替换／更新当前屏幕。此外，它管理网址以使其与当前状态保持同步。

javascript框架（全部或部分）也用于其他场景，例如Odoo网站或销售点。本参考主要聚焦于web客户端。

> **注意**
> 在Odoo生态系统中，经常可以看到*前端*和*后端*这两个词分别作为odoo网站（公开）和web客户端的同义词。这种术语不应与更常见的浏览器代码（前端）和服务器（后端）用法混淆。

> **注意**
> 在本文档中，*组件*一词始终指新的Owl组件，*微件*指旧的Odoo微件。

> **注意**
> 所有新开发都应尽可能在Owl中完成！

<a id="code-structure"></a>

## 代码结构

`web/static/src`文件夹包含`web/`的全部javascript（以及css和模板）代码库。以下是最重要文件夹的列表：

- `core/`大部分底层功能
- `fields/`所有字段组件
- `views/`所有javascript视图组件（`form`、`list`、……）
- `search/`控制面板、搜索栏、搜索面板、……
- `webclient/`web客户端特定代码：导航栏、用户菜单、动作服务、……

`web/static/src`是根文件夹。其中所有内容都可以通过使用`@web`前缀简单导入。例如，以下是如何导入位于`web/static/src/core/utils/functions`中的`memoize`函数：

```javascript
import { memoize } from "@web/core/utils/functions";
```

<a id="webclient-architecture"></a>

## Web客户端架构

如上所述，web客户端是一个owl应用。以下是其模板的略微简化版本：

```xml
<t t-name="web.WebClient">
    <body class="o_web_client">
        <NavBar/>
        <ActionContainer/>
        <MainComponentsContainer/>
    </body>
</t>
```

如我们所见，它基本上是导航栏、当前动作和一些附加组件的包装器。`ActionContainer`是一个高阶组件，它将显示当前动作控制器（因此，对于类型为`act_window`的动作，是客户端动作或特定视图）。管理动作是其工作的很大一部分：动作服务在内存中保留所有活动动作的堆栈（显示在面包屑中），并协调每次变更。

另一个值得注意的有趣之处是`MainComponentsContainer`：它只是一个显示在`main_components`注册表中注册的所有组件的组件。这就是系统的其他部分扩展web客户端的方式。

<a id="environment"></a>

## 环境

作为Owl应用，Odoo web客户端定义了自己的环境（组件可以使用`this.env`访问它）。以下是Odoo添加到共享`env`对象的内容说明：

| 键 | 值 |
|---|---|
| `qweb` | Owl所需（包含所有模板） |
| `bus` | [主总线](#frontend-framework-bus)，用于协调一些通用事件 |
| `services` | 所有已部署的[服务](./services.md#frontend-services)（通常应使用`useService`钩子访问） |
| `debug` | 字符串。如果非空，web客户端处于[调试模式](#frontend-framework-debug-mode) |
| `_t` | 翻译函数 |
| `isSmall` | 布尔值。如果为真，web客户端当前处于移动模式（屏幕宽度＜＝767px） |

因此，例如，要在组件中翻译字符串（注意：模板会自动翻译，因此在这种情况下不需要特定动作），可以这样做：

```javascript
const someString = this.env._t('some text');
```

> **注意**
> 拥有对环境的引用非常强大，因为它提供对所有服务的访问。这在许多情况下很有用：例如，用户菜单项大多定义为字符串，以及以`env`为唯一参数的函数。这足以表达所有用户菜单需求。

<a id="building-blocks"></a>

## 构建块

web客户端的大部分是使用几种抽象类型构建的：注册表、服务、组件和钩子。

<a id="registries"></a>

### 注册表

[注册表](./registries.md#frontend-registries)基本上是存储某种特定对象的简单键／值映射。它们是用户界面可扩展性的重要部分：一旦注册了某个对象，web客户端的其余部分就可以使用它。例如，字段注册表包含可在视图中使用的所有字段组件（或微件）。

```javascript
import { Component } from "@odoo/owl";
import { registry } from "./core/registry";

class MyFieldChar extends Component {
    // some code
}

registry.category("fields").add("my_field_char", MyFieldChar);
```

注意，我们从`@web/core/registry`导入主注册表，然后打开子注册表`fields`。

<a id="services"></a>

### 服务

[服务](./services.md#frontend-services)是提供某项功能的长期存活代码。它们可以被组件（使用`useService`）或其他服务导入。此外，它们可以声明一组依赖。从这个意义上说，服务基本上是一个DI（依赖注入）系统。例如，`notification`服务提供显示通知的方式，或`rpc`服务是向Odoo服务器执行请求的正确方式。

以下示例注册了一个每5秒显示一次通知的简单服务：

```javascript
import { registry } from "./core/registry";

const serviceRegistry = registry.category("services");

const myService = {
    dependencies: ["notification"],
    start(env, { notification }) {
        let counter = 1;
        setInterval(() => {
            notification.add(`Tick Tock ${counter++}`);
        }, 5000);
    }
};

serviceRegistry.add("myService", myService);
```

### 组件和钩子

[组件](./owl_components.md#frontend-components)和[钩子](./hooks.md#frontend-hooks)是来自[Owl组件系统](https://github.com/odoo/owl/blob/master/doc/v2/readme.md)的概念。Odoo组件只是属于web客户端的owl组件。

[钩子](https://github.com/odoo/owl/blob/master/doc/v2/reference/hooks.md)是一种分解代码的方式，即使它依赖于生命周期。这是一种在组件中注入功能的可组合／函数式方式。它们可以被视为一种混合。

```javascript
function useCurrentTime() {
    const state = useState({ now: new Date() });
    const update = () => state.now = new Date();
    let timer;
    onWillStart(() => timer = setInterval(update, 1000));
    onWillUnmount(() => clearInterval(timer));
    return state;
}
```

<a id="context"></a>

## 上下文

Odoo javascript中的一个重要概念是*上下文*：它为代码提供了一种向函数调用或rpc提供更多上下文的方式，以便系统的其他部分能对该信息做出正确反应。在某种程度上，它就像一个被传播到各处的信息包。它在某些情况下很有用，例如让Odoo服务器知道模型rpc来自特定表单视图，或在组件中启用／禁用某些功能。

Odoo web客户端中有两种不同的上下文：*用户上下文*和*动作上下文*（因此，在使用*上下文*一词时应小心：根据情况它可能意味着不同的事物）。

> **注意**
> `context`对象在许多情况下可能有用，但应小心不要过度使用！许多问题可以用标准方式解决，而无需修改上下文。

### 用户上下文

*用户上下文*是一个包含与当前用户相关的各种信息的小对象。它可通过`user`服务获得：

```javascript
class MyComponent extends Component {
    setup() {
        const user = useService("user");
        console.log(user.context);
    }
}
```

它包含以下信息：

| 名称 | 类型 | 描述 |
|---|---|---|
| `allowed_company_ids` | `number[]` | 用户的活动公司编号列表 |
| `lang` | `string` | 用户语言代码（例如“en_us”） |
| `tz` | `string` | 用户当前时区（例如“Europe/Brussels”） |

实际上，`orm`服务会自动将用户上下文添加到其每个请求中。这就是为什么在大多数情况下通常没有必要直接导入它。

> **注意**
> `allowed_company_ids`的第一个元素是用户的主公司。

### 动作上下文

[ir.actions.act_window](../backend/actions.md#reference-actions-window)和[ir.actions.client](../backend/actions.md#reference-actions-client)支持可选的`context`字段。该字段是表示对象的`char`。每当在web客户端中加载相应动作时，该上下文字段将被求值为对象，并提供给与该动作对应的组件。

```xml
<field name="context">{'search_default_customer': 1}</field>
```

它可以以许多不同方式使用。例如，视图会将动作上下文添加到向服务器发出的每个请求中。另一个重要用途是默认启用某些搜索筛选器（见上例）。

有时，当我们手动（即以编程方式，在javascript中）执行新动作时，能够扩展动作上下文很有用。这可以通过`additional_context`参数完成。

```javascript
// in setup
let actionService = useService("action");

// in some event handler
actionService.doAction("addon_name.something", {
    additional_context:{
        default_period_id: defaultPeriodId
    }
});
```

在本例中，将加载xml编号为`addon_name.something`的动作，其上下文将使用`default_period_id`值进行扩展。这是一个非常重要的用例，它让开发者可以通过向下一个动作提供一些信息来将动作组合在一起。

<a id="python-interpreter"></a>

## Python解释器

Odoo框架内置了一个小型python解释器。其目的是求值小型python表达式。这很重要，因为Odoo中的视图具有用python编写的修饰符，但它们需要由浏览器求值。

示例：

```javascript
import { evaluateExpr } from "@web/core/py_js/py";

evaluateExpr("1 + 2*{'a': 1}.get('b', 54) + v", { v: 33 }); // returns 142
```

`py`javascript代码导出5个函数：

`tokenize(expr)`

- **参数** — - **expr**（`string()`）–要分词的表达式
- **返回** — Token[]分词列表

`parse(tokens)`

- **参数** — - **tokens**（`Token[]()`）–分词列表
- **返回** — AST表示表达式的抽象语法树结构

`parseExpr(expr)`

- **参数** — - **expr**（`string()`）–表示有效python表达式的字符串
- **返回** — AST表示表达式的抽象语法树结构

`evaluate(ast[, context])`

- **参数** — - **ast**（`AST()`）–表示表达式的AST结构 - **context**（`Object()`）–提供附加求值上下文的对象
- **返回** — any相对于上下文的表达式结果值

`evaluateExpr(expr[, context])`

- **参数** — - **expr**（`string()`）–表示有效python表达式的字符串 - **context**（`Object()`）–提供附加求值上下文的对象
- **返回** — any相对于上下文的表达式结果值

<a id="domains"></a>

## 域

广义而言，Odoo中的域表示与某些指定条件匹配的一组记录。在javascript中，它们通常表示为条件列表（或前缀表示法中的运算符：`|`、`&`或`!`），或表示为字符串表达式。它们不必是规范化的（如有必要，`&`运算符是隐含的）。例如：

```javascript
// list of conditions
[]
[["a", "=", 3]]
[["a", "=", 1], ["b", "=", 2], ["c", "=", 3]]
["&", "&", ["a", "=", 1], ["b", "=", 2], ["c", "=", 3]]
["&", "!", ["a", "=", 1], "|", ["a", "=", 2], ["a", "=", 3]]

// string expressions
"[('some_file', '>', a)]"
"[('date','>=', (context_today() - datetime.timedelta(days=30)).strftime('%Y-%m-%d'))]"
"[('date', '!=', False)]"
```

字符串表达式比列表表达式更强大：它们可以包含python表达式和未求值的值，这些值取决于某些求值上下文。然而，操作字符串表达式更加困难。

由于域在web客户端中非常重要，Odoo提供了一个`Domain`类：

```javascript
new Domain([["a", "=", 3]]).contains({ a: 3 }) // true

const domain = new Domain(["&", "&", ["a", "=", 1], ["b", "=", 2], ["c", "=", 3]]);
domain.contains({ a: 1, b: 2, c: 3 }); // true
domain.contains({ a: -1, b: 2, c: 3 }); // false

// next expression returns ["|", ("a", "=", 1), ("b", "<=", 3)]
Domain.or([[["a", "=", 1]], "[('b', '<=', 3)]"]).toString();
```

以下是`Domain`类说明：

`class Domain([descr])`

- **参数** — - **descr**（`string | any[] | Domain()`）–域描述

`Domain.contains(record)`

- **参数** — - **record**（`Object()`）–记录对象
- **返回** — boolean

如果记录与域指定的所有条件匹配，则返回真

`Domain.toString()`

- **返回** — string

返回域的字符串描述

`Domain.toList([context])`

- **参数** — - **context**（`Object()`）–求值上下文
- **返回** — any[]

返回域的列表描述。注意，此方法接受可选的`context`对象，该对象将用于替换所有自由变量。

```javascript
new Domain(`[('a', '>', b)]`).toList({ b:3 }); // [['a', '>', 3]]
```

`Domain`类还提供4个用于组合域的有用静态方法：

```javascript
// ["&", ("a", "=", 1), ("uid", "<=", uid)]
Domain.and([[["a", "=", 1]], "[('uid', '<=', uid)]"]).toString();

// ["|", ("a", "=", 1), ("uid", "<=", uid)]
Domain.or([[["a", "=", 1]], "[('uid', '<=', uid)]"]).toString();

// ["!", ("a", "=", 1)]
Domain.not([["a", "=", 1]]).toString();

// ["&", ("a", "=", 1), ("uid", "<=", uid)]
Domain.combine([[["a", "=", 1]], "[('uid', '<=', uid)]"], "AND").toString();
```

`static Domain.and(domains)`

- **参数** — **domains**（*string**[**]**|**any**[**]**[**]**|**Domain**[**]*）–域表示列表
- **返回** — Domain

返回表示所有域交集的域。

`static Domain.or(domains)`

- **参数** — **domains**（*string**[**]**|**any**[**]**[**]**|**Domain**[**]*）–域表示列表
- **返回** — Domain

返回表示所有域并集的域。

`static Domain.not(domain)`

- **参数** — **domain**（*string**|**any**[**]**|**Domain*）–域表示
- **返回** — Domain

返回表示域参数否定的域

`static Domain.combine(domains, operator)`

- **参数** — - **domains**（*string**[**]**|**any**[**]**[**]**|**Domain**[**]*）–域表示列表 - **operator**（*'AND'**or**'OR'*）–运算符
- **返回** — Domain

根据运算符参数的值，返回表示所有域交集或并集的域。

<a id="bus"></a>

## 总线

web客户端[环境](#frontend-framework-environment)对象包含一个事件总线，名为`bus`。其目的是让系统的各个部分能够正确协调自身，而无需耦合它们。`env.bus`是一个owl [EventBus](https://github.com/odoo/owl/blob/master/doc/v2/reference/event_bus.md)，应用于感兴趣的全局事件。

```javascript
// for example, in some service code:
env.bus.on("WEB_CLIENT_READY", null, doSomething);
```

以下是可在该总线上触发的事件列表：

| 消息 | 负载 | 触发时机 |
|---|---|---|
| `ACTION_MANAGER:UI-UPDATED` | 指示用户界面哪部分已更新的模式（‘current’、‘new’或‘fullscreen’） | 向动作管理器请求的动作渲染完成 |
| `ACTION_MANAGER:UPDATE` | 下一次渲染信息 | 动作管理器已完成下一个界面的计算 |
| `MENUS:APP-CHANGED` | 无 | 菜单服务的当前应用已更改 |
| `ROUTE_CHANGE` | 无 | 网址哈希已更改 |
| `RPC:REQUEST` | rpc编号 | rpc请求刚刚开始 |
| `RPC:RESPONSE` | rpc编号 | rpc请求已完成 |
| `WEB_CLIENT_READY` | 无 | web客户端已挂载 |
| `FOCUS-VIEW` | 无 | 主视图应聚焦自身 |
| `CLEAR-CACHES` | 无 | 应清除所有内部缓存 |
| `CLEAR-UNCOMMITTED-CHANGES` | 函数列表 | 所有有未提交更改的视图应清除它们，并在列表中推送回调 |

<a id="browser-object"></a>

## 浏览器对象

javascript框架还提供了一个特殊对象`browser`，它提供对许多浏览器API的访问，如`location`、`localStorage`或`setTimeout`。例如，以下是如何使用`browser.setTimeout`函数：

```javascript
import { browser } from "@web/core/browser/browser";

// somewhere in code
browser.setTimeout(someFunction, 1000);
```

它主要对测试目的有意义：所有使用浏览器对象的代码都可以通过在测试期间模拟相关函数轻松测试。

它包含以下内容：

| `addEventListener` | `cancelAnimationFrame` | `clearInterval` |
|---|---|---|
| `clearTimeout` | `console` | `Date` |
| `fetch` | `history` | `localStorage` |
| `location` | `navigator` | `open` |
| `random` | `removeEventListener` | `requestAnimationFrame` |
| `sessionStorage` | `setInterval` | `setTimeout` |
| `XMLHttpRequest` |  |  |

<a id="debug-mode"></a>

## 调试模式

Odoo有时可以在一种称为`debug`模式的特殊模式下运行。它主要用于两个目的：

- 显示某些特定屏幕的附加信息／字段，
- 提供一些附加工具，以帮助开发者调试Odoo界面。

`debug`模式由一个字符串描述。空字符串表示`debug`模式未激活。否则，即为激活状态。如果该字符串包含`assets`或`tests`，则相应的特定子模式会被激活（见下文）。两种模式可以同时处于激活状态，例如使用字符串`assets,tests`。

`debug`模式的当前值可以在[环境](#frontend-framework-environment)中读取：`env.debug`。

若要仅在调试模式下显示菜单、字段或视图元素，应以组`base.group_no_one`为目标：

```xml
<field name="fname" groups="base.group_no_one"/>
```

> **另见**
> - [激活调试模式](https://www.odoo.com/documentation/19.0/applications/general/developer_mode.html#developer-mode)

### 资源模式

`debug=assets`子模式有助于调试javascript代码：一旦激活，[资源](./assets.md#reference-assets)包将不再被压缩，同时还会生成source-maps。这使其有助于调试各种javascript代码。

### 测试模式

还有另一个名为`tests`的子模式：如果启用，服务器会将包`web.assets_tests`注入页面。该包主要包含测试导览（指目的为测试功能，而非向用户展示有趣内容的导览）。因此，`tests`模式有助于能够运行这些导览。

> **另见**
> - [Owl仓库](https://github.com/odoo/owl)

<a id="tooltips"></a>

## 工具提示

由于Web客户端在浏览器中运行，可以使用常规的`title`属性显示工具提示。然而，这种方法存在以下缺点：这些工具提示无法设置样式，必须为纯文本，并且无法以任何方式进行自定义（例如，添加显示和关闭的延迟，或调整其位置）。

为了解决这些问题，Odoo Web框架提供了一种使用一些特殊数据属性显示工具提示的标准方法：

```xml
<button data-tooltip="This is a tooltip">Do something</button>
```

可以借助属性`data-tooltip-position`指定工具提示的理想位置。它应为以下字符串之一：`top`、`bottom`、`left`或`right`。可以使用`data-tooltip-delay`属性修改打开延迟（以毫秒为单位）（默认值：`400`）。

```xml
<button data-tooltip="This is a tooltip" data-tooltip-position="left" data-tooltip-delay="0">
  Do something
</button>
```

对于包含动态和／或HTML内容的高级工具提示，可以使用`data-tooltip-template`和`data-tooltip-info`属性。例如，假设我们有以下qweb模板：

```xml
<t t-name="some_template">
  <ul>
    <li>info.x</li>
    <li>info.y</li>
  </ul>
</t>
```

然后，可以按如下方式在工具提示中使用该模板：

```xml
<button data-tooltip-template="some_template" data-tooltip-info="info">
  Do something
</button>
```

其中`info`是一个包含两个键`x`和`y`的字符串化对象。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/frontend/framework_overview.html
