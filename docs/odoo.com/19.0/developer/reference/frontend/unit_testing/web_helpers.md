---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/frontend/unit_testing/web_helpers.html
source_hash: sha256:44802d97e188538430ed335c9b3d676a4bbec88329e9e4734c1e83f27910a948
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# Web测试辅助函数

<a id="overview"></a>

## 概述

在[“@odoo/hoot”](./hoot.md)模块之后，测试文件中请求第二多的模块应该是`"@web/../tests/web_test_helpers"`。

该模块包含将Hoot提供的底层辅助函数与Odoo测试中最常用的所有功能相结合的所有辅助函数。

这些辅助函数有很多，本节文档将仅重点介绍其中最常用的辅助函数，以及它们彼此交互的方式。

有关可用辅助函数的完整列表，请参阅[web_test_helpers文件](https://github.com/odoo/odoo/blob/19.0/addons/web/static/tests/web_test_helpers.js)。

## 模拟环境

`makeMockEnv`辅助函数是可以生成`env`的最底层辅助函数。

它将负责

- 创建`env`对象本身，该对象已预先配置了Web组件正常运行所需的所有属性，例如`getTemplate`或`translateFn`；
- 生成`MockServer`（如果该测试尚未存在`MockServer`）；
- 启动所有已注册的[服务](../services.md)，并等待直到它们全部就绪；
- 初始化与服务无关的其他功能，例如Web`router`；
- 保证在测试结束时拆除其设置中的所有功能。

该方法非常适合测试底层功能，例如[服务](../services.md)（与[组件](https://github.com/odoo/owl/blob/master/doc/v2/reference/component.md)无关）：

```javascript
// Can be further configured, but is already packed with all the necessary stuff
const env = await makeMockEnv();

expect(env.isSmall).toBe(false);
```

> **注意**
> 与[makeMockServer](./mock_server.md#mock-server-spawning)一样，对于给定测试，只能有一个`env`处于活动状态；无需手动调用`makeMockEnv`来检索当前环境实例，可以改为调用`getMockEnv`辅助函数。

> **示例**
> - [DateTime输入测试](https://github.com/odoo/odoo/blob/19.0/addons/web/static/tests/core/components/datetime/datetime_input.test.js)
> - [Name服务测试](https://github.com/odoo/odoo/blob/19.0/addons/web/static/tests/core/name_service.test.js)

## 挂载组件

通过使用`mountWithCleanup`辅助函数，将[组件](https://github.com/odoo/owl/blob/master/doc/v2/reference/component.md)实例化并附加到DOM应该很容易。它将在内部准备`env`（如果尚不存在），进而确保`MockServer`正在运行。

它将`Component`类作为其第一个参数，并将*可选*参数对象作为第二个参数，用于指定`props`或自定义`target`：

```javascript
await mountWithCleanup(Checkbox, {
    props: {
        value: false
    },
});
```

该辅助函数将返回活动的`Component`实例。

> **重要**
> 通常*不建议*检索`Component`实例以直接与其交互或对其内部变量执行断言。唯一“可接受”的用例是当`Component`在DOM中显示难以检索的信息时，例如[画布](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API)中的图形。对于大多数情况，强烈建议在DOM中查询派生信息。

> **示例**
> - [Checkbox测试](https://github.com/odoo/odoo/blob/19.0/addons/web/static/tests/core/checkbox.test.js)
> - [Popover测试](https://github.com/odoo/odoo/blob/19.0/addons/web/static/tests/core/popover/popover.test.js)
> - [DateTimePicker测试](https://github.com/odoo/odoo/blob/19.0/addons/web/static/tests/core/components/datetime/datetime_picker.test.js)

## 挂载视图

挂载视图只需将[mountWithCleanup](#web-test-helpers-components)与[视图](https://github.com/odoo/odoo/blob/19.0/addons/web/static/src/views/view.js)组件及正确的属性一起使用。

为此，Web测试辅助函数导出了`mountView`辅助函数，该函数接受一个参数对象，用于确定视图`type`、`resModel`以及其他可选属性，例如XML`arch`：

```javascript
// Resolves when the view is fully ready
await mountView({
    type: "list",
    resModel: "res.partner",
    arch: /* xml */ `
        <list>
            <field name="display_name" />
        </list>
    `,
});
```

与构建`mountView`所基于的前述辅助函数一样，它将确保`env`和`MockServer`都为当前测试运行。

> **注意**
> 与[mountWithCleanup](#web-test-helpers-components)一样，*不*建议检索返回的[视图](https://github.com/odoo/odoo/blob/19.0/addons/web/static/src/views/view.js)组件实例。但对于例如[Graph视图](https://github.com/odoo/odoo/blob/19.0/addons/web/static/src/views/graph/graph_view.js)的情况，可以这样做。

> **示例**
> - [Calendar视图测试](https://github.com/odoo/odoo/blob/19.0/addons/web/static/tests/views/calendar/calendar_view.test.js)
> - [Graph视图测试](https://github.com/odoo/odoo/blob/19.0/addons/web/static/tests/views/graph/graph_view.test.js)
> - [看板视图测试](https://github.com/odoo/odoo/blob/19.0/addons/web/static/tests/views/kanban/kanban_view.test.js)

## 与组件交互

Hoot提供了与DOM交互的辅助函数（例如`click`、`press`等）。然而，这些辅助函数在与更复杂的组件交互时存在2个问题：

1. 辅助函数尝试即时交互，而有时元素尚未附加到文档（在未知的时间内）；
2. 辅助函数每个分派的事件仅等待单个微任务节拍，而大多数基于Owl的UI至少需要完整的动画帧才能更新。

```javascript
// Edit record name
await click(".o_field_widget[name=name]");
await edit("Gaston Lagaffe");

// Potential error 1: button may not be in the DOM yet
await click(".btn:contains(Save)");

// Potential error 2: view is not yet updated
expect(".o_field_widget[name=name]").toHaveText("Gaston Lagaffe");
```

考虑到这些限制，Web测试辅助函数提供了`contains`辅助函数：

```javascript
// Combines 'click' + 'edit' + 'animationFrame' calls
await contains(".o_field_widget[name=name]").edit("Gaston Lagaffe");
// Waits for (at least) a full animation frame after the click
await contains(".btn:contains(Save)").click();
expect(".o_field_widget[name=name]").toHaveText("Gaston Lagaffe");
```

这种方法虽然看似与“单元测试”的概念渐行渐远，但仍然是测试更复杂单元的好用便捷方式，例如[视图](https://github.com/odoo/odoo/blob/19.0/addons/web/static/src/views/view.js)、[WebClient](https://github.com/odoo/odoo/blob/19.0/addons/web/static/src/webclient/webclient.js)，或[服务](../services.md)与组件之间成对的交互。

然而，它不应成为所有交互的默认方式，因为其中一些交互仍需在给定时间范围内*精确*发生，而这是`contains`完全忽略的概念。

> **注意**
> Hoot中的大多数辅助函数都可用作`contains`实例的方法，具有（通常）相同的形态和API。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/frontend/unit_testing/web_helpers.html
