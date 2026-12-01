---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/frontend/services.html
source_hash: sha256:cb88c5c00a9680b52ad38e9089786a97d9ed1dfea522245492058df33291acd3
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

<a id="services"></a>

# 服务

服务是提供某项功能的常驻代码片段。它们可以被组件（通过`useService`）或其他服务导入。此外，它们可以声明一组依赖。从这个意义上说，服务基本上是一个DI依赖注入系统。例如，`notification`服务提供了一种显示通知的方法，或者`rpc`服务是向Odoo服务器发起请求的正确方式。

以下示例注册了一个每5秒显示一次通知的简单服务：

```javascript
import { registry } from "@web/core/registry";

const myService = {
    dependencies: ["notification"],
    start(env, { notification }) {
        let counter = 1;
        setInterval(() => {
            notification.add(`Tick Tock ${counter++}`);
        }, 5000);
    }
};

registry.category("services").add("myService", myService);
```

启动时，Web客户端会启动`services`注册表中存在的所有服务。请注意，注册表中使用的名称即为服务的名称。

> **注意**
> 大多数不是组件的代码都应该被*打包*在服务中，特别是当它会产生某些副作用时。这对测试非常有用：测试可以选择激活哪些服务，因此意外副作用干扰被测试代码的可能性更小。

<a id="defining-a-service"></a>

## 定义服务

服务需要实现以下接口：

<a id="dependencies"></a>

`dependencies`

可选的字符串列表。它是此服务所需的所有依赖（其他服务）的列表。

`start(env, deps)`

- **参数**—— - **env**（`Environment()`）——应用环境 - **deps**（`Object()`）——所有请求的依赖
- **返回**——服务的值或Promise<服务的值>

这是服务的主要定义。它可以返回一个值或一个Promise。在这种情况下，服务加载器只需等待该Promise解析为一个值，该值即为服务的值。

某些服务不导出任何值。它们可能只完成自己的工作，而无需被其他代码直接调用。在这种情况下，它们在`env.services`中的值将被设为`null`。

`async`

可选值。如果给出，它应为`true`或字符串列表。

某些服务需要提供异步API。例如，`rpc`服务是一个异步函数，或者`orm`服务提供了一组调用Odoo服务器的函数。

在这种情况下，使用服务的组件有可能在异步函数调用结束之前被销毁。大多数时候，该异步函数调用需要被忽略。否则做可能会非常危险，因为底层组件已不再处于活动状态。`async`标志正是实现这一点的一种方式：它向服务创建者发出信号，如果组件已被销毁，则来自组件的所有异步调用都应保持挂起状态。

<a id="using-a-service"></a>

## 使用服务

依赖于其他服务并已正确声明其`dependencies`的服务，只需在`start`方法的第二个参数中接收对相应服务的引用即可。

`useService`钩子是在组件中使用服务的正确方式。它只返回对服务值的引用，组件稍后可以使用该引用。例如：

```javascript
import { rpc } from "@web/core/network/rpc";

class MyComponent extends Component {
  setup() {
    onWillStart(async () => {
      const result = await rpc(...);
    })
  }
}
```

<a id="reference-list"></a>

## 参考列表

| 技术名称 | 简短描述 |
|---|---|
| [cookie](#frontend-services-cookie) | 读取或修改Cookie |
| [effect](#frontend-services-effect) | 显示图形效果 |
| [http](#frontend-services-http) | 执行底层http调用 |
| [notification](#frontend-services-notification) | 显示通知 |
| [router](#frontend-services-router) | 管理浏览器网址 |
| [rpc](#frontend-services-rpc) | 向服务器发送请求 |
| [scroller](#frontend-services-scroller) | 处理对锚点元素的点击 |
| [title](#frontend-services-title) | 读取或修改窗口标题 |
| [user](#frontend-services-user) | 提供与当前用户相关的一些信息 |

### Cookie服务

<a id="overview"></a>

#### 概述

- 技术名称：`cookie`
- 依赖：无

提供了一种操作Cookie的方法。例如：

```javascript
cookieService.setCookie("hello", "odoo");
```

<a id="api"></a>

#### API

`current`

表示每个Cookie及其值（如果有）（或空字符串）的对象。

`setCookie(name[, value, ttl])`

- **参数**—— - **name**（`string()`）——应设置的Cookie的名称 - **value**（`any()`）——可选。如果给出，Cookie将被设为该值 - **ttl**（`number()`）——可选。Cookie被删除之前的秒数（默认为1年）

将Cookie`name`设为值`value`，最大期限为`ttl`。

`deleteCookie(name)`

- **参数**—— - **name**（`string()`）——Cookie的名称

删除Cookie`name`。

### Effect服务

<a id="id1"></a>

#### 概述

- 技术名称：`effect`
- 依赖：无

效果是可以临时显示在页面顶部的图形元素，通常用于向用户反馈发生了某些有趣的事情。

一个很好的例子是彩虹人：

![彩虹人效果](https://www.odoo.com/documentation/19.0/_images/rainbow_man.png)

以下是显示它的方法：

```javascript
const effectService = useService("effect");
effectService.add({
  type: "rainbow_man", // can be omitted, default type is already "rainbow_man"
  message: "Boom! Team record for the past 30 days.",
});
```

> **警告**
> 钩子`useEffect`与效果服务无关。

<a id="id2"></a>

#### API

`effectService.add(options)`

- **参数**—— - **options**（`object()`）——效果的选项。它们将被传递给底层的效果组件。

显示一个效果。

选项定义如下：

```ts
interface EffectOptions {
  // The name of the desired effect
  type?: string;
  [paramName: string]: any;
}
```

#### 可用效果

目前，唯一的效果是彩虹人。

##### RainbowMan

```javascript
effectService.add({ type: "rainbow_man" });
```

| 名称 | 类型 | 描述 |
|---|---|---|
| `params.Component` | `owl.Component?` | 要在RainbowMan内部实例化的组件类（将替换消息）。 |
| `params.props` | `object?={}` | 如果给出了params.Component，可以通过此参数传递其属性。 |
| `params.message` | `string?="Well Done!"` | 消息是彩虹人手持的通知。如果用户禁用了效果，彩虹人将不会出现，而会显示一条简单通知作为替代。如果启用了效果并且给出了params.Component，则不使用params.message。该消息是一个简单字符串或表示html的字符串（如果希望在DOM中进行交互，请优先使用params.Component）。 |
| `params.messageIsHtml` | `boolean?=false` | 如果消息表示html，则设为真，以便它能被正确插入DOM。 |
| `params.img_url` | `string?=/web/static/img/smile.svg` | 要在彩虹内部显示的图片的网址。 |
| `params.fadeout` | `("slow"\|"medium"\|"fast"\|"no")?="medium"` | 彩虹人消失的延迟。`"fast"`将使彩虹人快速消失。`"medium"`和`"slow"`将在消失前等待稍长时间（当`params.message`较长时可以使用）。`"no"`将使彩虹人一直停留在屏幕上，直到用户点击彩虹人以外的任意位置。 |

#### 如何添加效果

效果存储在名为`effects`的注册表中。你可以通过提供名称和函数来添加新效果。

```javascript
const effectRegistry = registry.category("effects");
effectRegistry.add("rainbow_man", rainbowManEffectFunction);
```

该函数必须遵循以下API：

`<newEffectFunction>(env, params)`

- **参数**—— - **env**（`Env()`）——服务接收到的环境 - **params**（`object()`）——从服务上的add函数接收到的参数。
- **返回**——`({Component, props} | void)`一个组件及其属性或空。

此函数必须创建一个组件并返回它。该组件会被挂载在效果组件容器内部。

#### 示例

假设我们想添加一个使页面呈现深褐色外观的效果。

```javascript
import { registry } from "@web/core/registry";
import { Component, xml } from "@odoo/owl";

class SepiaEffect extends Component {
  static template = xml`
    <div style="
        position: absolute;
        left: 0;
        top: 0;
        width: 100%;
        height: 100%;
        pointer-events: none;
        background: rgba(124,87,0, 0.4);
    "></div>
  `;
}

export function sepiaEffectProvider(env, params = {}) {
    return {
        Component: SepiaEffect,
    };
}

const effectRegistry = registry.category("effects");
effectRegistry.add("sepia", sepiaEffectProvider);
```

然后，在你想要的地方调用它，你就会看到结果。在此示例中，它在webclient.js中被调用，以使其在各处可见。

```javascript
const effectService = useService("effect");
effectService.add({ type: "sepia" });
```

![深褐色调的Odoo](https://www.odoo.com/documentation/19.0/_images/odoo_sepia.png)

### Http服务

<a id="id3"></a>

#### 概述

- 技术名称：`http`
- 依赖：无

虽然Odoo中客户端与服务器之间的大多数交互都是`RPC`（`XMLHTTPRequest`），但有时可能需要对请求进行更底层的控制。

此服务提供了一种发送`get`和`post`[http请求](https://developer.mozilla.org/en-US/docs/Web/HTTP/Methods)的方法。

#### API

`async get(route[, readMethod = "json"])`

- **参数**—— - **route**（`string()`）——要发送请求的目标网址 - **readMethod**（`string()`）——响应内容类型。可以是“text”、“json”、“formData”、“blob”、“arrayBuffer”。
- **返回**——以readMethod参数定义的格式表示的请求结果。

发送get请求。

`async post(route[, params = {}, readMethod = "json"])`

- **参数**—— - **route**（`string()`）——要发送请求的目标网址 - **params**（`object()`）——要在请求的表单数据部分中设置的键值数据 - **readMethod**（`string()`）——响应内容类型。可以是“text”、“json”、“formData”、“blob”、“arrayBuffer”。
- **返回**——以readMethod参数定义的格式表示的请求结果。

发送post请求。

#### 示例

```javascript
const httpService = useService("http");
const data = await httpService.get("https://something.com/posts/1");
// ...
await httpService.post("https://something.com/posts/1", { title: "new title", content: "new content" });
```

### Notification服务

#### 概述

- 技术名称：`notification`
- 依赖：无

`notification`服务允许在屏幕上显示通知。

```javascript
const notificationService = useService("notification");
notificationService.add("I'm a very simple notification");
```

#### API

`add(message[, options])`

- **参数**—— - **message**（`string()`）——要显示的通知消息 - **options**（`object()`）——通知的选项
- **返回**——关闭该通知的函数

显示一条通知。

选项定义如下：

| 名称 | 类型 | 描述 |
|---|---|---|
| `title` | string | 为通知添加标题 |
| `type` | `warning` \| `danger` \| `success` \| `info` | 根据类型更改背景颜色 |
| `sticky` | boolean | 通知是否应一直保留直到被关闭 |
| `className` | string | 将添加到通知的附加css类 |
| `onClose` | function | 通知关闭时要执行的回调 |
| `buttons` | button[]（见下文） | 要在通知中显示的按钮列表 |
| `autocloseDelay` | number | 通知自动关闭之前的持续时间（以毫秒为单位） |

按钮定义如下：

| 名称 | 类型 | 描述 |
|---|---|---|
| `name` | string | 按钮文本 |
| `onClick` | function | 点击按钮时要执行的回调 |
| `primary` | boolean | 该按钮是否应 styled 为主要按钮 |

<a id="examples"></a>

#### 示例

在达成一笔销售交易时显示的通知，其中带有一个跳转到某种佣金页面的按钮。

```javascript
// in setup
this.notificationService = useService("notification");
this.actionService = useService("action");

// later
this.notificationService.add("You closed a deal!", {
  title: "Congrats",
  type: "success",
  buttons: [
      {
          name: "See your Commission",
          onClick: () => {
              this.actionService.doAction("commission_action");
          },
      },
  ],
});
```

![通知示例](https://www.odoo.com/documentation/19.0/_images/notification_service.png)

一秒后关闭的通知：

```javascript
const notificationService = useService("notification");
const close = notificationService.add("I will be quickly closed");
setTimeout(close, 1000);
```

### Router服务

#### 概述

- 技术名称：`router`
- 依赖：无

`router`服务提供三项功能：

- 有关当前路由的信息
- 应用根据其状态更新网址的一种方式
- 监听每次哈希变化，并通知应用的其余部分

#### API

`current`

当前路由可以通过`current`键访问。它是一个包含以下信息的对象：

- `pathname (string)`：当前位置的路径（很可能是`/web`）
- `search (object)`：将网址中每个搜索关键字（查询字符串）映射到其值的字典。如果没有明确给出值，则值为空字符串
- `hash (object)`：与上述相同，但针对哈希中描述的值。

例如：

```javascript
// url = /web?debug=assets#action=123&owl&menu_id=174
const { pathname, search, hash } = env.services.router.current;
console.log(pathname); //   /web
console.log(search); //   { debug="assets" }
console.log(hash); //   { action:123, owl: "", menu_id: 174 }
```

更新网址通过`pushState`方法完成：

`pushState(hash: object[, replace?: boolean])`

- **参数**—— - **hash**（`Object()`）——包含从某些键到某些值的映射的对象 - **replace**（`boolean()`）——如果为真，网址将被替换，否则仅更新来自`hash`的键／值对。

使用来自`hash`对象的每个键／值对更新网址。如果某个值被设为空字符串，则该键会被添加到网址中，不带任何对应值。

如果为真，`replace`参数告诉路由器应完全替换网址哈希（因此不存在于`hash`对象中的值将被移除）。

此方法调用不会重新加载页面。它也不会触发`hashchange`事件，也不会在[主总线](./framework_overview.md#frontend-framework-bus)中触发`ROUTE_CHANGE`。这是因为此方法仅用于更新网址。调用此方法的代码有责任确保屏幕也得到更新。

例如：

```javascript
// url = /web#action_id=123
routerService.pushState({ menu_id: 321 });
// url is now /web#action_id=123&menu_id=321
routerService.pushState({ yipyip: "" }, replace: true);
// url is now /web#yipyip
```

最后，`redirect`方法将把浏览器重定向到指定的网址：

`redirect(url[, wait])`

- **参数**—— - **url**（`string()`）——有效的网址 - **wait**（`boolean()`）——如果为真，等待服务器就绪，然后重定向

将浏览器重定向到`url`。此方法会重新加载页面。`wait`参数很少使用：它在某些情况下很有用，此时我们知道服务器将在短时间内不可用，通常是在附加模块更新或安装操作之后。

> **注意**
> 每当当前路由发生变化时，路由器服务都会在[主总线](./framework_overview.md#frontend-framework-bus)上发出`ROUTE_CHANGE`事件。

### RPC服务

#### 概述

- 技术名称：`rpc`
- 依赖：无

`rpc`服务提供单个异步函数，用于向服务器发送请求。调用控制器非常简单：路由应为第一个参数，可选地，可以将`params`对象作为第二个参数给出。

```javascript
import { rpc } from "@web/core/network/rpc";

 // somewhere else, in an async function:
 const result = await rpc("/my/route", { some: "value" });
```

> **注意**
> 请注意，`rpc`服务被视为底层服务。它应仅用于与Odoo控制器交互。要处理模型（这是迄今为止最重要的用例），应改用`orm`服务。

#### API

`rpc(route, params, settings)`

- **参数**—— - **route**（`string()`）——请求目标路由 - **params**（`Object()`）——（可选）发送到服务器的参数 - **settings**（`Object()`）——（可选）请求设置（见下文）

`settings`对象可以包含：

- `xhr`，它应为`XMLHTTPRequest`对象。在这种情况下，`rpc`方法将直接使用它，而不是创建一个新的。当需要访问`XMLHTTPRequest`API的高级功能时，这很有用。
- `silent (boolean)`如果设为`true`，Web客户端将不提供存在待处理rpc的反馈。

`rpc`服务通过使用配置为处理`application/json`内容类型的`XMLHTTPRequest`对象与服务器通信。因此，请求的内容显然应可JSON序列化。此服务发出的每个请求都使用`POST`http方法。

服务器错误实际上返回带有http代码200的响应。但`rpc`服务会将其视为错误。

<a id="error-handling"></a>

#### 错误处理

rpc失败主要有两个原因：

- odoo服务器返回错误（因此，我们称之为`server`错误）。在这种情况下，http请求将返回http代码200，但响应对象中包含`error`键。
- 或者存在其他某种网络错误

当rpc失败时，则：

- 表示该rpc的期约会被拒绝，因此调用代码将会崩溃，除非它处理了该情况
- 事件`RPC_ERROR`会在主应用程序总线上触发。该事件负载包含对错误原因的描述：
  如果是服务器错误（服务器代码抛出了异常）。在这种情况下，事件负载将是一个包含以下键的对象：
  - `type = 'server'`
  - `message(string)`
  - `code(number)`
  - `name(string)`（可选，用于错误服务查找处理该错误时使用的适当对话框）
  - `subType(string)`（可选，通常用于确定对话框标题）
  - `data(object)`（可选对象，可包含多个键，其中包括`debug`：主要调试信息，包含调用栈）
  如果是网络错误，则错误描述只是一个对象`{type: 'network'}`。当发生网络错误时，会显示[通知](#frontend-services-notification)，并会定期联系服务器，直到其响应为止。该通知会在服务器响应后立即关闭。

### Scroller服务

#### 概述

- 技术名称：`scroller`
- 依赖项：无

每当用户点击网络客户端中的锚点时，此服务会自动滚动到目标（如适用）。

该服务添加事件监听器以获取文档上的`click`事件。该服务检查其href属性中包含的选择器是否有效，以区分锚点和Odoo动作（例如`<a href="#target_element"></a>`）。如果不是这种情况，则不执行任何操作。

如果点击似乎针对某个元素，则事件`SCROLLER:ANCHOR_LINK_CLICKED`会在主应用程序总线上触发。该事件包含一个自定义事件，其中包含匹配的`element`及其`id`作为引用。它可以允许其他部分处理与锚点本身相关的行为。还会给出原始事件，因为可能需要阻止它。如果该事件未被阻止，则用户界面将滚动到目标元素。

#### API

上文所述的`anchor-link-clicked`自定义事件中包含以下值。

| 名称 | 类型 | 描述 |
|---|---|---|
| `element` | `HTMLElement \| null` | href所针对的锚点元素 |
| `id` | `string` | href中包含的id |
| `originalEv` | `Event` | 原始点击事件 |

> **注意**
> scroller服务在[主总线](./framework_overview.md#frontend-framework-bus)上发出`SCROLLER:ANCHOR_LINK_CLICKED`事件。为避免scroller服务的默认滚动行为，必须对提供给监听器的事件使用`preventDefault()`，以便可以从监听器正确实现自己的行为。

### Title服务

#### 概述

- 技术名称：`title`
- 依赖项：无

`title`服务提供了一个简单的应用程序接口，允许读取／修改文档标题。例如，如果当前文档标题为“Odoo”，我们可以使用以下命令将其更改为“Odoo 15 - Apple”：

```javascript
// in some component setup method
const titleService = useService("title");

titleService.setParts({ odoo: "Odoo 15", fruit: "Apple" });
```

#### API

`title`服务操作以下接口：

```ts
interface Parts {
    [key: string]: string | null;
}
```

每个键代表标题一部分的标识，每个值是显示的字符串，如果已被移除则为`null`。

其应用程序接口为：

`current`

这是一个表示当前标题的字符串。其结构如下：`value_1 - ... - value_n`，其中每个`value_i`是在`Parts`对象（由`getParts`函数返回）中找到的（非空）值。

`getParts()`

- **返回**——title服务维护的当前`Parts`对象

`setParts(parts)`

- **参数**——- **parts**（`Parts()`）——表示所需更改的对象

`setParts`方法允许添加／替换／删除标题的多个部分。删除一部分（一个值）可通过将关联键值设置为`null`来完成。

请注意，可以只修改单个部分而不影响其他部分。例如，如果标题由以下部分组成：

```javascript
{ odoo: "Odoo", action: "Import" }
```

其`current`值为`Odoo - Import`，则

```javascript
setParts({
  action: null,
});
```

将把标题更改为`Odoo`。

### User服务

#### 概述

- 技术名称：`user`
- 依赖项：`rpc`

`user`服务提供了一堆与已连接用户有关的数据和一些辅助函数。

#### API

| 名称 | 类型 | 描述 |
|---|---|---|
| `context` | `Object` | [用户上下文](./framework_overview.md#frontend-framework-user-context) |
| `db` | `Object` | 有关数据库的信息 |
| `home_action_id` | `(number \| false)` | 用作用户首页的动作的编号 |
| `isAdmin` | `boolean` | 用户是否为管理员（组`base.group_erp_manager`或超级用户） |
| `isSystem` | `boolean` | 用户是否属于系统组（`base.group_system`） |
| `lang` | `string` | 所使用的语言 |
| `name` | `string` | 用户的名称 |
| `partnerId` | `number` | 用户的业务伙伴实例的编号 |
| `tz` | `string` | 用户的时区 |
| `userId` | `number` | 用户的编号 |
| `userName` | `string` | 用户的备用昵称 |

`updateContext(update)`

- **参数**——- **update**（`object()`）——用于更新上下文的对象

使用给定对象更新[用户上下文](./framework_overview.md#frontend-framework-user-context)。

```javascript
userService.updateContext({ isFriend: true })
```

`removeFromContext(key)`

- **参数**——- **key**（`string()`）——目标属性的键

从[用户上下文](./framework_overview.md#frontend-framework-user-context)中移除具有给定键的值。

```javascript
userService.removeFromContext("isFriend")
```

`hasGroup(group)`

- **参数**——- **group**（`string()`）——要查找的组的xml_id
- **返回**——`Promise<boolean>`用户是否在该组中

检查用户是否属于某个组。

```javascript
const isInSalesGroup = await userService.hasGroup("sale.group_sales")
```

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/frontend/services.html
