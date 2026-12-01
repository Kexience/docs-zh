---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/frontend/registries.html
source_hash: sha256:518f081c43c67a2c5fb3ae183537f3c3226c287b0f1d29cebda4f9be78933dc9
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

<a id="registries"></a>

# 注册表

注册表是有序的键／值映射。它们是网页客户端的主要扩展点：Odoo javascript框架提供的许多功能，只需在需要某些对象（如字段、视图、客户端动作或服务）的定义时查找注册表即可。因此，自定义网页客户端只需在正确的注册表中添加特定值即可完成。

```javascript
import { Registry } from "@web/core/registry";

const myRegistry = new Registry();

myRegistry.add("hello", "odoo");

console.log(myRegistry.get("hello"));
```

注册表的一个有用特性是，它们维护一组子注册表，通过`category`方法获取。如果子注册表尚不存在，则会即时创建。网页客户端使用的所有注册表都是以这种方式从一个根注册表获取的，该根注册表在`@web/core/registry`中导出。

```javascript
import { registry } from "@web/core/registry";

const fieldRegistry = registry.category("fields");
const serviceRegistry = registry.category("services");
const viewRegistry = registry.category("views");
```

<a id="registry-api"></a>

## 注册表API

`class Registry()`

创建新的注册表。请注意，注册表是一个事件总线，因此如有必要，可以监听`UPDATE`事件。注册表是有序的：[`getAll`](#Registry.getAll)方法返回按序号排序的值列表。

`Registry.add(key, value[, options])`

- **参数** — - **key** (`string()`) – 新条目的键 - **value** (`any()`) – 新条目的值 - **options** (`Object()`) – 选项 - **[options.force]** (`boolean()`) – 如果键已存在则不抛出错误 - **[options.sequence]** (`number()`) – 序号（用于对条目排序）
- **返回** — 注册表

在特定键处插入值。如果该键已被使用，此方法会抛出错误（除非选项`force`被设为真）。选项`sequence`有助于将值插入特定位置。此方法还会触发`UPDATE`事件。

返回同一注册表，因此`add`方法调用可以链式调用。

`Registry.get(key[, defaultValue])`

- **参数** — - **key** (`string()`) – 条目的键 - **any** (`defaultValue()`) – 如果不存在该键的条目则返回该值

返回与`key`参数对应的值。如果注册表不包含该键，则此方法在给定`defaultValue`时返回该值，否则抛出错误。

`Registry.contains(key)`

- **参数** — - **key** (`string()`) – 条目的键
- **返回** — boolean

如果`key`存在于注册表中，则返回`true`。

`Registry.getAll()`

- **返回** — any[]

返回注册表中所有元素的列表。它按序号排序。

`Registry.remove(key)`

- **参数** — - **key** (`string()`) – 应删除条目的键

从注册表中删除键／值对。此操作会触发`UPDATE`事件。

`Registry.category(subcategory)`

- **参数** — - **subcategory** (`string()`) – 子类别的名称
- **返回** — 注册表

返回与`subcategory`关联的子注册表。如果其尚不存在，则会即时创建子注册表。

<a id="reference-list"></a>

## 参考列表

| 类别 | 内容 |
|---|---|
| [effects](#frontend-registries-effects) | 所有可用效果的实现 |
| [formatters](#frontend-registries-formatters) | 用于格式化值的实用函数（主要用于字段值） |
| [main_components](#frontend-registries-main-components) | 顶层组件 |
| [parsers](#frontend-registries-parsers) | 用于解析值的实用函数（主要用于字段值） |
| [services](#frontend-registries-services) | 应激活的所有服务 |
| [systray](#frontend-registries-systray) | 显示在导航栏系统托盘区域中的组件 |
| [user_menuitems](#frontend-registries-usermenu) | 显示在用户菜单中的菜单项（导航栏右上角） |

### 效果注册表

`effects`注册表包含所有可用效果的实现。有关更多详细信息，请参见[效果服务](./services.md#frontend-services-effect-registry)一节。

### 格式化器注册表

`formatters`注册表包含用于格式化值的函数。每个格式化器具有以下API：

`format(value[, options])`

- **参数** — - **value** (`T | false()`) – 特定类型的值，如果未给定值则为`false` - **options** (`Object()`) – 各种选项
- **返回** — string

格式化值并返回字符串。

> **另见**
> - [解析器注册表](#frontend-registries-parsers)

### 主组件注册表

主组件注册表（`main_components`）有助于在网页客户端中添加顶层组件。网页客户端有一个作为直接子级的`MainComponentsContainer`组件。该组件基本上是在主组件注册表中注册的组件有序列表的实时表示。

`API`

```text
interface {
    Component: Owl Component class
    props?: any
}
```

例如，可以像这样在注册表中添加`LoadingIndicator`组件：

```javascript
registry.category("main_components").add("LoadingIndicator", {
  Component: LoadingIndicator,
});
```

### 解析器注册表

`parsers`注册表包含用于解析值的函数。每个解析器具有以下API：

`parse(value[, options])`

- **参数** — - **value** (`string()`) – 表示值的字符串 - **options** (`Object()`) – 各种选项（解析器特定）
- **返回** — T有效值

解析字符串并返回值。如果该字符串不表示有效值，解析器可能会失败并抛出错误。

> **另见**
> - [格式化器注册表](#frontend-registries-formatters)

### 服务注册表

服务注册表（类别：`services`）包含Odoo框架应激活的所有[服务](./services.md#frontend-services)。

```javascript
import { registry } from "@web/core/registry";

const myService = {
    dependencies: [...],
    start(env, deps) {
        // some code here
    }
};

registry.category("services").add("myService", myService);
```

### 系统托盘注册表

系统托盘是导航栏右侧的区域，其中包含各种小组件，这些组件通常显示某种信息（如未读消息数）、通知，和／或允许用户与其交互。

`systray`注册表包含这些系统托盘项的描述，作为具有以下三个键的对象：

- `Component`：表示该项的组件类。其根元素应为`<li>`标签，否则其样式可能不正确。
- `props (optional)`：应提供给组件的属性
- `isDisplayed (optional)`：接受[环境](./framework_overview.md#frontend-framework-environment)并返回布尔值的函数。如果为真，则显示系统托盘项。否则将其删除。

例如：

```javascript
import { registry } from "@web/core/registry";

class MySystrayItem extends Component {
    // some component ...
}

registry.category("systray").add("myAddon.myItem", {
    Component: MySystrayItem,
});
```

系统托盘注册表是有序注册表（带有`sequence`编号）：

```javascript
const item = {
    Component: MySystrayItem
};
registry.category("systray").add("myaddon.some_description", item, { sequence: 43 });
```

序号默认为50。如果给定，该数字将用于对项排序。在系统托盘菜单中，最小序号在右侧，最大序号在左侧。

### 用户菜单注册表

用户菜单注册表（类别：`user_menuitems`）包含打开用户菜单（导航栏右上角带有用户名的元素）时显示的所有菜单项。

用户菜单项由接受[环境](./framework_overview.md#frontend-framework-environment)并返回普通对象的函数定义，包含以下信息：

- `description`：菜单项文本，
- `href`：（可选）如果给定（且为真值），则将项文本放入带有给定属性href的`a`标签中，
- `callback`：选中该项时调用的回调，
- `hide`：（可选）指示是否应隐藏该项（默认为`false`），
- `sequence`：（可选）决定该项在其他下拉项中的排名（默认为100）。

用户菜单每次打开时都会调用所有定义项的函数。

示例：

```javascript
import { registry } from "@web/core/registry";

registry.category("user_menuitems").add("my item", (env) => {
    return {
        description: env._t("Technical Settings"),
        callback: () => { env.services.action_manager.doAction(3); },
        hide: (Math.random() < 0.5),
    };
});
```

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/frontend/registries.html
