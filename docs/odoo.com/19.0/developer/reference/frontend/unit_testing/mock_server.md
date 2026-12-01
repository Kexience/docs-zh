---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/frontend/unit_testing/mock_server.html
source_hash: sha256:303c9bf09e2d81b0046d351bd0c1d686e7f503f59f54d2c5d00b2c23e2082706
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 模拟服务器

## 设计缘由

测试用例的复杂程度各不相同；从测试简单辅助函数的返回值，到渲染整个Web客户端以模拟多个组件／服务之间的交互。

在后一种情况下，许多交互都会触发服务器请求，没有这些请求，组件或功能将无法正常运行。然而，重要的是这些请求*不得*到达实际服务器，因为它们可能会影响数据库，而这绝对不是测试应该做的事情。

为克服这一问题，每个请求都应被拦截，并替换为使用测试（即虚假）数据模拟实际服务器响应的函数。

由于其中一些请求非常常见（例如ORM调用，如`web_search_read`或`web_save`，或其他方法，如`get_views`），已默认为每个生成env的测试实现了模拟服务器[1](#id2)。

这些模拟服务器针对每个测试独立运行，可以单独配置，并为Odoo中最常用的路由提供开箱即用的辅助函数。

[1] 一旦生成环境，就需要模拟服务器，因为一些[服务](../services.md)在启动后就会发送服务器请求。

<a id="overview"></a>

## 概述

模拟服务器本身实际上非常简单：它是一个对象，包含所有已定义的模拟模型的*集合*，以及路由与返回测试数据的回调之间的*映射*。

模拟模型本身保存了大部分CRUD逻辑，以及用于模拟服务器记录的数据。

一旦模拟服务器启动，它会劫持*所有*服务器请求，并针对每个请求检查其*映射*中是否有已注册的路由与请求的URL匹配。其预定义路由中最值得注意的示例是`/web/dataset/call_kw`，它负责在相应的模拟模型上调用ORM方法。

> **注意**
> 与Hoot未提供的大多数测试辅助函数一样，与模拟服务器相关的辅助函数和类可以在`"@web/../tests/web_test_helpers"`模块中找到。

<a id="configuration"></a>

## 配置

默认情况下，模拟服务器是*“空的”*，意味着它没有已定义的模拟模型。

但这并不意味着它没有用，因为它已经会处理一些预定义的路由，例如负责获取`menus`和`translations`的路由，这些路由在生成`env`后即由[服务](../services.md)生成。

但这意味着ORM方法将会失败，因为它们所针对的模型尚未定义。

要创建并定义模拟模型，需要2样东西：

- 扩展`models.Model`类的`class`；
  > - 以`_`为前缀的特殊键充当元数据持有者，如同在Python中一样（例如`_name`、`_order`、`_description`等）[2](#id5)[3](#id6)；
  > - `_records`保存表示虚假记录数据的对象列表；
  > - `_views`可以是视图类型与XML架构的映射；
  > - 其他[公共类字段](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Classes/Public_class_fields)将被解释为字段（通过调用`fields`中的相应方法）；
  > - 模型特定的方法（例如`"res.users"`的`has_group`）也可以在此定义。
- 使用上面定义的类调用`defineModels`。

[2] 这些特殊键中只有一部分会产生实际效果。例如，`_inherit`不会按预期工作，请使用标准的类扩展。

[3] 每个测试都可以更改这些键，而无需考虑清理：在特殊键上所做的任何更改都将在测试结束时还原。

下面是一个简单的虚假`"res.partner"`模型的基本示例：

```javascript
import { defineModels, fields, models } from "@web/../tests/web_test_helpers";

class ResPartner extends models.Model {
    _name = "res.partner";

    name = fields.Char({ required: true );

    _records = [
        { name: "Mitchel Admin" },
    ];

    _views = {
        form: /* xml */`
            <form>
                <field name="name" />
            </form>
        `,
        list: /* xml */`
            <list>
                <field name="display_name" />
            </list>
        `,
    };
}

defineModels({ ResPartner });
```

此代码将使这些数据可用于当前测试文件中的*所有*测试。当然，也可以在给定测试*内部*定义类并调用`defineModels`，以将该模型的作用域限制为当前测试。

其他方法，如`defineMenus`、`defineActions`或`defineParams`，也可用于配置当前模拟服务器。它们的大多数API都非常直观（即它们接收类似JSON的菜单、动作等的描述）。

### 模拟模型：请求

许多测试用例只需要一个或几个模拟模型即可工作。但有时，在模型内实现模拟逻辑过于麻烦，或者*路由*（即服务器请求URL）根本与Python模型无关。

在这种情况下，应调用`onRpc`方法，以将路由或ORM方法与回调关联。

> **注意**
> 多个`onRpc`调用可以与同一路由／ORM方法关联；在这种情况下，它们将按从后定义到先定义的顺序依次调用。返回*非空或非未定义*的值将中断当前链，并将该值作为服务器请求的最终结果返回。

它可以通过4种不同方式使用：

#### `onRpc`：使用路由（`"/"`）

当第一个参数是以`"/"`开头的`string`时，回调应为*路由*回调，接收`Request_`对象：

```javascript
onRpc("/route/to/test", async (request) => {
    const { ids }  = await request.json();
    expect.step(ids);
    return {};
});
```

默认情况下，这些回调的返回值会被包装在模拟`Response_`对象的`body`中。

这对大多数用例来说没有问题，但有时回调需要使用具有自定义`status`或`headers`的`Response_`对象进行响应。

在这种情况下，可以传递*可选*字典作为第3个参数，以指定回调是否应被视为*“纯”*，意味着其返回值应按原样返回给服务器调用方：

```javascript
onRpc(
    "/not/found",
    () => new Response("{}", { status: 404 }),
    { pure: true }
);
```

> **注意**
> 使用*“纯”*请求回调也可用于返回除`Response_`对象之外的任何其他内容，在这种情况下，返回值仍将被包装在模拟`Response_`的主体中，以符合`fetch_`／`XMLHttpRequest_`API。

#### `onRpc`：使用方法名

当第一个参数是不以`"/"`开头的`string`或`strings`列表时，回调应为ORM回调，仅在请求的`method`与作为参数给定的方法匹配时调用。

回调将接收包含以下内容的对象：

- 包含在请求主体中的*展开*`params`值（通常为：`args`、`kwargs`、`model`和`method`）；
- `parent()`函数，调用时将调用在此之前定义的ORM回调；
- `route`键，包含请求的`pathname`（通常为：`/web/dataset/call_kw`）；
- `request`对象。

```javascript
onRpc("web_read", async ({ args, parent }) => {
    const result = parent();
    expect.step(args[0]); // Contains the list of IDs
    result.some_meta_data = { foo: "bar" };
    return result;
});
```

#### `onRpc`：使用模型名和方法名

当：

- 第一个参数是不以`"/"`开头的`string`或`strings`列表；
- 第二个参数也是`string`或`strings`列表；

则回调应为ORM回调，仅在请求的`method`*和*`model`与参数中给定的匹配时调用。

这与上述形式的工作方式完全相同，只是增加了一个`model`过滤器：

```javascript
onRpc("web_read", "res.partner", ({ args }) => {
    expect.step(args[0]);
});
```

#### `onRpc`：针对*每个*ORM方法／模型

当*唯一*的参数是回调时，它应为ORM回调，将针对*每次*ORM调用而调用：

```javascript
onRpc(({ method }) => {
    expect.step(method); // Will step every ORM method call on every model
});
```

### 模拟模型：字段

模型字段可以通过2种方式声明：

- 作为[公共类字段](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Classes/Public_class_fields)；
- 在`_fields`特殊键下。例如：
  > ```javascript
test("test view with date fields", async () => {
    // `_fields` can be assigned over, or extended directly.
    ResPartner._fields.date = fields.Date({ string: "Registration date" });
});
```

字段构造函数可以接受参数字典来决定其行为。对于其中一些字段，这是必需的，例如关系字段，需要`relation`属性才能正常工作。

与实际的Python服务器字段相比，模拟字段的功能有限，但最基本的属性应受支持：`readonly`、`required`、`string`等。

`compute`和`related`适用于最基本的用例，但不要期望它们能像在实际服务器上那样可靠地运行。

> **注意**
> 为每个创建的模型预定义了4个默认字段：`id`、`display_name`、`created_at`和`updated_at`。它们在行为上与其服务器端对应项一致（例如`id`是递增的，`display_name`具有与其服务器对应项类似的`compute`函数），并可在需要时被覆盖。

### 模拟模型：记录

模型记录基于*模型加载时*`_records`特殊键中包含的每个对象生成。它们根据当前模型上可用的字段进行验证；如果属性与模型上定义的字段不匹配，则会抛出错误。

> **重要**
> `_records`在模型加载*后*，即模拟服务器启动后，*不能*更改。此键仅用于生成初始记录。如果应在模型创建*后*添加记录，请通过UI中的可用组件，或通过对模拟服务器实例的直接ORM调用来完成。

### 模拟模型：视图

由于实际视图需要声明`"ir.ui.view"`模型，模拟模型使用简化的*映射*来提供视图架构。

`_view`特殊键是一个字典，其*键*为视图类型，可选择附带视图ID，其*值*为XML架构的字符串表示形式。

默认情况下，视图ID为`false`，但可以使用将视图类型与其ID组合的逗号分隔键显式指定：

```javascript
// Will simulate a list view with no ID (false).
ResPartner._views.list = /* xml */ `
    <list>
        <field name="display_name" />
    </list>
`;

// Will simulate a form view with ID 418.
ResPartner._views["form,418"] = /* xml */ `
    <form>
        <field name="name" />
        <field name="date" />
    </form>
`;
```

## 生成模拟服务器

与大多数情况一样，对于给定测试，一次只能有一个服务器处于活动状态。

如上所述，创建`env`将自动部署模拟服务器。

这意味着所有这些方法都将*同时*创建模拟服务器，因为它们确实会创建`env`：

- [makeMockEnv](./web_helpers.md#web-test-helpers-environment)；
- [mountWithCleanup](./web_helpers.md#web-test-helpers-components)（调用[makeMockEnv](./web_helpers.md#web-test-helpers-environment)）；
- [mountView](./web_helpers.md#web-test-helpers-views)（调用[mountWithCleanup](./web_helpers.md#web-test-helpers-components)）。

然而，一些低级功能可能需要在*没有*环境的情况下生成模拟服务器。为此，可以单独调用`makeMockServer`辅助函数来启动模拟服务器。

> **注意**
> `makeMockServer`*仅*应由低级功能使用，例如在没有环境的情况下测试`rpc`函数。它并非用作检索当前模拟服务器实例的手段。为此，请参阅[MockServer.current](#mock-server-interacting)。

> **注意**
> 需要注意的是，在模拟服务器启动后对`makeMockServer`的后续调用将被直接忽略。

## 与服务器交互

虽然大多数服务器交互预计由测试用例中生成的生产代码直接或间接完成，但有时绕过UI直接调用模拟服务器是有意义的（例如模拟其他地方的另一个用户以某种方式更改了数据库）。

这可以通过检索包含当前模拟服务器实例的`MockServer.current`静态属性来完成（仅在初始化后）：

```javascript
// Most common ORM methods are provided out of the box by server models,
// and are synchronous. Although, be careful that this will NOT trigger a
// UI re-render, and will ONLY affect the (fake) database.
const ids = MockServer.env["res.partner"].create([
    { name: "foo" },
    { name: "bar" },
]);
```

`MockServer.env`只是`MockServer.current.env`的快捷方式。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/frontend/unit_testing/mock_server.html
