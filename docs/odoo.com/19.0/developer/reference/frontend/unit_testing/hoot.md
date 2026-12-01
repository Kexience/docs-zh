---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/frontend/unit_testing/hoot.html
source_hash: sha256:a6431a450996b577d616363270254e7987e1364f4b8f5301a42ad93eb8683c10
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# HOOT

<a id="overview"></a>

## 概述

HOOT是一个用Owl编写的测试框架，其主要特性有：

- 注册并运行测试和测试套件；
- 显示直观的界面以查看和过滤测试结果；
- 提供与DOM交互以模拟用户操作的方法；
- 提供允许模拟各种全局对象的底层辅助函数。

因此，它已作为`lib/`集成到Odoo代码库中，并导出2个主要模块：

- `@odoo/hoot-dom`：（可用于导览）辅助函数，用于：
  > - 与DOM**交互**，例如[`click()`](#click)和[`press()`](#press)；
  > - 从DOM**查询**元素，例如[`queryAll()`](#queryAll)和[`waitFor()`](#waitFor)；
- `@odoo/hoot`：（仅用于单元测试）测试框架的所有功能：
  > - `test`、`describe`和`expect`
  > - 像`after`和`afterEach`这样的测试钩子
  > - 使用`getFixture`处理固件
  > - 像`mockDate`或`advanceTime`这样的日期和时间处理
  > - 通过[`mockFetch()`](#mockFetch)或[`mockWebSocket()`](#mockWebSocket)模拟网络响应
  > - `@odoo/hoot-dom`导出的所有辅助函数

> **注意**
> 本节文档并非旨在列出Hoot中可用的*所有*辅助函数（完整列表可在[@odoo/hoot](https://github.com/odoo/odoo/blob/19.0/addons/web/static/lib/hoot/hoot.js)模块本身中找到）。此处的目标是展示最常用的辅助函数，并说明导致测试框架当前形态的一些决策依据。

<a id="running-tests"></a>

## 运行测试

在Odoo中，可以通过访问`/web/tests`网址来运行前端单元测试。调用测试运行器的大部分设置已就绪：

- `web.assets_unit_tests`资源包已定义，并会拾取大多数附加模块中定义的所有测试；
- `start.hoot.js`文件负责使用其导出的`start`入口点函数调用测试运行器。

访问测试页面时，将按顺序运行测试，结果将显示在控制台和图形界面中（如果未在`headless`模式下运行）。

### 运行器选项

运行器可以通过以下任一方式配置：

- 通过界面（使用配置下拉菜单和搜索栏）；
- 或通过网址查询参数（例如`?headless`以无头模式运行）。

以下是运行器的可用选项列表：

- `bail`
  失败测试数量，达到该数量后测试运行器将停止。假值（包括0）表示永远不应中止运行器。（默认值：`0`）
- `debugTest`
  与`FILTER_SCHEMA.test`过滤器相同，同时将测试运行器置于“调试”模式。更多信息请参见`TestRunner.debug`。（默认值：`false`）
- `fps`
  设置每秒帧数的值（该值将被转换为毫秒并用于`advanceFrame`）
- `filter`
  根据全名（包括其父套件）和标签过滤匹配的测试／套件的搜索字符串。（默认值：`""`）
- `frameRate`
  *估计*每秒渲染的帧数，用于模拟动画帧。（默认值：`60`fps）
- `fun`
  活跃气氛。（默认值：`false`）
- `headless`
  是否渲染测试运行器用户界面。（默认值：`false`）
- `id`
  要专门运行的套件或测试的ID。任务的ID根据其全名确定性生成。
- `loglevel`
  测试运行器使用的日志级别。级别越高，显示的日志越多：
  - `0`：仅显示运行器日志（默认值）
  - `1`：同时记录所有套件结果
  - `2`：同时记录所有测试结果
  - `3`：同时记录每个测试的调试信息
- `manual`
  页面加载后是否必须手动启动测试运行器（默认为自动启动）。（默认值：`false`）
- `notrycatch`
  移除每个测试运行函数周围`try .. catch`语句的安全保护，以便让错误冒泡到浏览器。（默认值：`false`）
- `order`
  决定测试执行顺序：
  - `"fifo"`：测试将按照文件系统中声明的顺序依次运行；
  - `"lifo"`：测试将按相反顺序依次运行；
  - `"random"`：在其父套件内随机排列测试和套件。
- `preset`
  测试运行器运行的环境。该参数用于决定其他功能的默认值，即：
  - 用户代理；
  - 触摸支持；
  - 视口的预期大小。
- `showdetail`
  决定失败测试在界面中必须如何展开。（默认值：`"first-fail"`）
- `tag`
  要专门运行的测试和套件的标签名称（不区分大小写）。（默认值：空）
- `timeout`
  测试将自动失败的持续时间（以毫秒为单位）。（默认值：`5`秒）

> **注意**
> 选择要运行的测试和套件时，将在*包含*过滤器之间应用隐式`OR`。这意味着添加更多包含性过滤器将导致运行更多测试。这适用于`filter`、`id`和`tag`过滤器（*排除*过滤器则会从要运行的测试列表中移除匹配的测试）。

<a id="writing-tests"></a>

## 编写测试

### 测试

编写测试可以非常简单，只需使用名称和包含测试逻辑的函数调用`test`函数即可。

下面是一个简单的示例：

```javascript
import { expect, test } from "@odoo/hoot";

test("My first test", () => {
    expect(2 + 2).toBe(4);
});
```

### 描述

大多数情况下，测试并没有那么简单。它们通常需要一些设置和拆卸，有时需要将它们分组到一个套件中。这就是`describe`函数发挥作用的地方。

以下是声明套件及其中的测试的方法：

```javascript
import { describe, expect, test } from "@odoo/hoot";

describe("My first suite", () => {
    test("My first test", () => {
        expect(2 + 2).toBe(4);
    });
});
```

> **重要**
> 在Odoo中，所有测试文件都在隔离环境中运行，并被包裹在全局`describe`块中（套件名称为测试文件的*路径*）。
>
> 考虑到这一点，您应该不需要在测试文件中声明套件，不过如果您仍想出于组织或标记目的拆分文件的套件，仍然可以在同一文件中声明子套件。

## 预期

`expect`函数是该框架的主要断言函数。它用于断言值或对象是预期的内容或处于应有的状态。为此，它提供了一些修饰符和广泛的匹配器。

### 修饰符

`expect`修饰符是一个取值器，它返回另一组将以特定方式运行的*更改后*匹配器。

- `not`
  反转以下匹配器的结果：如果匹配器失败则成功。
  ```javascript
expect(true).not.toBe(false);
```
- `resolves`
  在运行以下匹配器之前，等待值（`Promise`）被*“解决”*，并使用解决后的值。
  ```javascript
await expect(Promise.resolve(42)).resolves.toBe(42);
```
- `rejects`
  在运行以下匹配器之前，等待值（`Promise`）被*“拒绝”*，并使用拒绝原因。
  ```javascript
await expect(Promise.reject("error")).rejects.toBe("error");
```

> **注意**
> `resolves`和`rejects`修饰符仅在值为承诺时可用，并将返回一个在断言完成后解决的承诺。

### 常规匹配器

匹配器决定对被测试的值执行什么操作。有些将按原样采用该值，而另一些将在对其执行断言之前*转换*该值（即DOM匹配器）。

请注意，所有匹配器的最后一个参数都是带有附加选项的可选字典，其中可以给出自定义断言`message`以增加上下文／具体性。

第一组匹配器基于原始值或对象，是最常见的匹配器：

`toBe(expected[, options])`

预期接收到的值与`expected`值*严格相等*。

- 参数
  > - `expected`: `any`
  > - `options`: `{ message?: string }`
- 示例
  > ```javascript
expect("foo").toBe("foo");
expect({ foo: 1 }).not.toBe({ foo: 1 });
```

`toBeCloseTo(expected[, options])`

预期接收到的值与`expected`值*接近*，精确到给定的小数位数（默认为2）。

- 参数
  > - `expected`: `any`
  > - `options`: `{ message?: string, digits?: number }`
- 示例
  > ```javascript
expect(0.2 + 0.1).toBeCloseTo(0.3);
expect(3.51).toBeCloseTo(3.5, { digits: 1 });
```

`toBeEmpty([options])`

预期接收到的值为空：

> - `iterable`：无项
> - `object`：无键
> - `node`：无内容（即无值或文本）
> - 其他：假值（`false`、`0`、`""`、`null`、`undefined`）

- 参数
  > - `options`: `{ message?: string }`
- 示例
  > ```javascript
expect({}).toBeEmpty();
expect(["a", "b"]).not.toBeEmpty();
expect(queryOne("input")).toBeEmpty();
```

`toBeGreaterThan(min[, options])`

预期接收到的值*严格大于*`min`。

- 参数
  > - `min`: `number`
  > - `options`: `{ message?: string }`
- 示例
  > ```javascript
expect(5).toBeGreaterThan(-1);
expect(4 + 2).toBeGreaterThan(5);
```

`toBeInstanceOf(cls[, options])`

预期接收到的值是给定`cls`的实例。

- 参数
  > - `cls`: `Function`
  > - `options`: `{ message?: string }`
- 示例
  > ```javascript
expect({ foo: 1 }).not.toBeInstanceOf(Object);
expect(document.createElement("div")).toBeInstanceOf(HTMLElement);
```

`toBeLessThan(max[, options])`

预期接收到的值*严格小于*`max`。

- 参数
  > - `max`: `number`
  > - `options`: `{ message?: string }`
- 示例
  > ```javascript
expect(5).toBeLessThan(10);
expect(8 - 6).toBeLessThan(3);
```

`toBeOfType(type[, options])`

预期接收到的值是指定的`type`类型。

- 参数
  > - `type`: `string`
  > - `options`: `{ message?: string }`
- 示例
  > ```javascript
expect("foo").toBeOfType("string");
expect({ foo: 1 }).toBeOfType("object");
```

`toBeWithin(min, max[, options])`

预期接收到的值在`min`和`max`*之间*（两者均包含在内）。

- 参数
  > - `min`: `number`
  > - `max`: `number`
  > - `options`: `{ message?: string }`
- 示例
  > ```javascript
expect(3).toBeWithin(3, 9);
expect(-8.5).toBeWithin(-20, 0);
expect(100).toBeWithin(50, 100);
```

`toEqual(expected[, options])`

预期接收到的值与`expected`值*深度相等*。

- 参数
  > - `expected`: `any`
  > - `options`: `{ message?: string }`
- 示例
  > ```javascript
expect(["foo"]).toEqual(["foo"]);
expect({ foo: 1 }).toEqual({ foo: 1 });
```

`toHaveLength(length[, options])`

预期接收到的值具有给定`length`的长度。接收到的值可以是任何`Iterable`或`Object`。

- 参数
  > - `length`: `number`
  > - `options`: `{ message?: string }`
- 示例
  > ```javascript
expect("foo").toHaveLength(3);
expect([1, 2, 3]).toHaveLength(3);
expect({ foo: 1, bar: 2 }).toHaveLength(2);
expect(new Set([1, 2])).toHaveLength(2);
```

`toInclude(item[, options])`

预期接收到的值包含给定形状的`item`。

接收到的值可以是可迭代对象或对象（如果是对象，`item`应该是键或表示该对象中条目的元组）。

请注意，这不是严格比较：将针对可迭代对象中的每一项匹配该项的深度相等性。

- 参数
  > - `item`: `any`
  > - `options`: `{ message?: string }`
- 示例
  > ```javascript
expect([1, 2, 3]).toInclude(2);
expect({ foo: 1, bar: 2 }).toInclude("foo");
expect({ foo: 1, bar: 2 }).toInclude(["foo", 1]);
expect(new Set([{ foo: 1 }, { bar: 2 }])).toInclude({ bar: 2 });
```

`toMatch(matcher[, options])`

预期接收到的值与给定的`matcher`匹配。

- 参数
  > - `matcher`: `string | number | RegExp`
  > - `options`: `{ message?: string }`
- 示例
  > ```javascript
expect(new Error("foo")).toMatch("foo");
expect("a foo value").toMatch(/fo.*ue/);
```

`toThrow(matcher[, options])`

预期接收到的`Function`在被调用后抛出错误。

- 参数
  > - `matcher`: `string | number | RegExp`
  > - `options`: `{ message?: string }`
- 示例
  > ```javascript
expect(() => { throw new Error("Woops!") }).toThrow(/woops/i);
await expect(Promise.reject("foo")).rejects.toThrow("foo");
```

### DOM匹配器

下一组匹配器基于节点，用于断言节点或节点列表的状态。它们通常将[自定义选择器](#hoot-custom-dom-selectors)作为`expect`函数的参数（不过也接受`Node`或`Node`的可迭代对象）。

`toBeChecked([options])`

预期接收到的`Target`为`"checked"`，如果同名选项设为`true`，则为`"indeterminate"`。

- 参数
  > - `options`: `{ message?: string, indeterminate?: boolean }`
- 示例
  > ```javascript
expect("input[type=checkbox]").toBeChecked();
```

`toBeDisplayed([options])`

预期接收到的`Target`为*“已显示”*，即：

> - 它具有边界框；
> - 它包含在根文档中。

- 参数
  > - `options`: `{ message?: string }`
- 示例
  > ```javascript
expect(document.body).toBeDisplayed();
expect(document.createElement("div")).not.toBeDisplayed();
```

`toBeEnabled([options])`

预期接收到的`Target`为*“已启用”*，即它与`:enabled`伪选择器匹配。

- 参数
  > - `options`: `{ message?: string }`
- 示例
  > ```javascript
expect("button").toBeEnabled();
expect("input[type=radio]").not.toBeEnabled();
```

`toBeFocused([options])`

预期接收到的`Target`在其所有者文档中为*“已聚焦”*。

- 参数
  > - `options`: `{ message?: string }`

`toBeVisible([options])`

预期接收到的`Target`为*“可见”*，即：

> - 它具有边界框；
> - 它包含在根文档中；
> - 它未被CSS属性隐藏。

- 参数
  > - `options`: `{ message?: string }`
- 示例
  > ```javascript
expect(document.body).toBeVisible();
expect("[style='opacity: 0']").not.toBeVisible();
```

`toHaveAttribute(attribute, value[, options])`

预期接收到的`Target`设置了给定属性，且该属性值与给定的`value`匹配（如果有）。

- 参数
  > - `attribute`: `string`
  > - `value`: `string | number | RegExp`
  > - `options`: `{ message?: string }`
- 示例
  > ```javascript
expect("a").toHaveAttribute("href");
expect("script").toHaveAttribute("src", "./index.js");
```

`toHaveClass(className[, options])`

预期接收到的`Target`具有给定的类名。

- 参数
  > - `className`: `string | string[]`
  > - `options`: `{ message?: string }`
- 示例
  > ```javascript
expect("button").toHaveClass("btn btn-primary");
expect("body").toHaveClass(["o_webclient", "o_dark"]);
```

`toHaveCount(amount[, options])`

预期接收到的`Target`恰好包含`amount`个元素。请注意，可以省略`amount`参数，在这种情况下该函数将预期*至少*有一个元素。

- 参数
  > - `amount`: `number`
  > - `options`: `{ message?: string }`
- 示例
  > ```javascript
expect(".o_webclient").toHaveCount(1);
expect(".o_form_view .o_field_widget").toHaveCount();
expect("ul > li").toHaveCount(4);
```

`toHaveInnerHTML(expected[, options])`

预期接收到的`Target`的`innerHTML`与`expected`值匹配（经格式化后）。

- 参数
  > - `expected`: `string | RegExp`
  > - `options`: `{ message?: string, type?: "html" | "xml", tabSize?: number, keepInlineTextNodes?: boolean }`
- 示例
  > ```javascript
expect(".my_element").toHaveInnerHTML(`
    Some <strong>text</strong>
`);
```

`toHaveOuterHTML(expected[, options])`

预期接收到的`Target`的`outerHTML`与`expected`值匹配（经格式化后）。

- 参数
  > - `expected`: `string | RegExp`
  > - `options`: `{ message?: string, type?: "html" | "xml", tabSize?: number, keepInlineTextNodes?: boolean }`
- 示例
  > ```javascript
expect(".my_element").toHaveOuterHTML(`
    <div class="my_element">
        Some <strong>text</strong>
    </div>
`);
```

`toHaveProperty(property, value[, options])`

预期接收到的`Target`的给定属性值与给定的`value`匹配。如果未给出值：匹配器将改为检查给定属性是否存在于目标上。

- 参数
  > - `property`: `string`
  > - `value`: `any`
  > - `options`: `{ message?: string }`
- 示例
  > ```javascript
expect("button").toHaveProperty("tabIndex", 0);
expect("input").toHaveProperty("ontouchstart");
expect("script").toHaveProperty("src", "./index.js");
```

`toHaveRect(rect[, options])`

预期接收到的`Target`的`DOMRect`与给定的`rect`对象匹配。`rect`对象可以是：

> - `DOMRect`对象；
> - CSS选择器字符串（用于获取*唯一*匹配元素的矩形）；
> - 节点。

如果结果`rect`值为节点，则将比较两个节点的矩形。

- 参数
  > - `rect`: `Partial<DOMRect> | Target`
  > - `options`: `{ message?: string, trimPadding?: boolean }`
- 示例
  > ```javascript
expect("button").toHaveRect({ x: 20, width: 100, height: 50 });
expect("button").toHaveRect(".container");
```

`toHaveStyle(style[, options])`

预期接收到的`Target`与给定的样式属性匹配。

- 参数
  > - `style`: `string | Record<string, string | RegExp>`
  > - `options`: `{ message?: string }`
- 示例
  > ```javascript
expect("button").toHaveStyle({ color: "red" });
expect("p").toHaveStyle("text-align: center");
```

`toHaveText(text[, options])`

预期接收到的`Target`的`text`内容为以下任一情况：

> - 与给定字符串严格相等；
> - 与给定正则表达式匹配。

注意：使用`innerHTML`来检索文本内容，以将CSS可见性纳入考虑。这还意味着来自子元素的文本值将使用换行符作为分隔符进行连接。
- 参数
  > - `text`：`string | RegExp`
  > - `options`：`{ message?: string, raw?: boolean }`
- 示例
  > ```javascript
expect("p").toHaveText("lorem ipsum dolor sit amet");
expect("header h1").toHaveText(/odoo/i);
```
`toHaveValue(value[, options])`
期望接收到的`Target`的值满足以下任一条件：
> - 与给定的字符串或数字严格相等；
> - 与给定的正则表达式匹配；
> - 包含与给定的`files`列表匹配的文件对象。
- 参数
  > - `value`：`any`
  > - `options`：`{ message?: string }`
- 示例
  > ```javascript
expect("input[type=email]").toHaveValue("john@doe.com");
expect("input[type=file]").toHaveValue(new File(["foo"], "foo.txt"));
expect("select[multiple]").toHaveValue(["foo", "bar"]);
```
### 静态方法
`expect`辅助函数还包含静态方法，可用于执行与特定时刻的某一特定值无关的独立测试流程。
这些方法主要用于在当前测试的范围内注册步骤或错误，并在稍后对其进行评估。
`expect.assertions(expected)`
- **参数** — - **expected**（`number()`）–
期望当前测试具有`expected`数量的断言。此数字不能小于1。
> **注意**
> 通常更推荐使用[`expect.step()`](#expect.step)和[`expect.verifySteps()`](#expect.verifySteps)，因为它更可靠，并允许进行更广泛的测试。
`expect.errors(expected)`
- **参数** — - **expected**（`number()`）–
期望当前测试具有`expected`数量的错误。
这还意味着，从调用此函数的那一刻起，测试将在被视为失败之前接受该数量的错误。
`expect.step(value)`
- **参数** — - **value**（`unknown()`）–
为当前测试注册一个步骤，该步骤可由[`expect.verifySteps()`](#expect.verifySteps)使用。未被使用的步骤将导致测试失败。
`expect.verifyErrors(errors[, options])`
- **参数** — - **errors**（`unknown[]()`）– - **options**（`{ message?: string }()`）–
- **返回** — `boolean`
期望接收到的匹配器与自测试开始或上次调用[`expect.verifyErrors()`](#expect.verifyErrors)以来抛出的错误相匹配。调用此匹配器将重置当前错误列表。
```javascript
expect.verifyErrors([/RPCError/, /Invalid domain AST/]);
```
`expect.verifySteps(steps[, options])`
- **参数** — - **steps**（`unknown[]()`）– - **options**（`{ ignoreOrder?: boolean, message?: string, partial?: boolean }()`）–
- **返回** — `boolean`
期望接收到的步骤与自测试开始或上次调用[`expect.verifySteps()`](#expect.verifySteps)以来发出的步骤相等。调用此匹配器将重置当前步骤列表。
```javascript
expect.step("web_read_group");
expect.step([1, 2]);
expect.verifySteps(["web_read_group", [1, 2]]);
```
`expect.waitForErrors(errors[, options])`
- **参数** — - **errors**（`unknown[]()`）– - **options**（`{ message?: string }()`）–
- **返回** — `Promise<boolean>`
与[`expect.verifyErrors()`](#expect.verifyErrors)相同，但如果尚未捕获到错误，不会立即失败，而是会等待一定的超时时间（默认：2000毫秒），以允许稍后捕获错误。
检查会在最初、超时结束时以及每次检测到错误时执行。
```javascript
fetch("invalid/url");
await expect.waitForErrors([/RPCError/]);
```
`expect.waitForSteps(steps[, options])`
- **参数** — - **steps**（`unknown[]()`）– - **options**（`{ ignoreOrder?: boolean, message?: string, partial?: boolean }()`）–
- **返回** — `Promise<boolean>`
与[`expect.verifySteps()`](#expect.verifySteps)相同，但如果尚未注册步骤，不会立即失败，而是会等待一定的超时时间（默认：2000毫秒），以允许稍后注册步骤。
检查会在最初、超时结束时以及每次注册步骤时执行。
```javascript
// ... step on each 'web_read_group' call
fetch(".../call_kw/web_read_group");
await expect.waitForSteps(["web_read_group"]);
```
## DOM：查询
### 自定义DOM选择器
以下是关于Hoot中DOM选择器的简要说明，因为它们支持额外的伪类，可用于基于非标准特性（例如其文本内容或其在文档中的全局位置）来定位元素。
- `:contains(text)`
  匹配文本内容与给定的`text`相匹配的节点
  - 给定的*text*支持正则表达式语法（例如`:contains(/^foo.+/)`）且不区分大小写（除非在正则表达式末尾使用`i`标志）
- `:displayed`
  匹配为*“displayed”*的节点（参见`isDisplayed`）
- `:empty`
  匹配内容为空（值或文本内容）的节点
- `:eq(n)`
  基于其全局位置（从0开始的索引）返回第*n*个节点；
- `:first`
  返回与选择器匹配的第一个节点（在整个文档中）
- `:focusable`
  匹配可被*“focused”*的节点（参见`isFocusable`）
- `:hidden`
  匹配*非**“visible”*的节点（参见`isVisible`）
- `:iframe`
  匹配为`<iframe>`元素的节点，如果其`body`已就绪则返回其`body`
- `:last`
  返回与选择器匹配的最后一个节点（在整个文档中）
- `:selected`
  匹配被选中的节点（例如`<option>`元素）
- `:shadow`
  匹配具有影子根的节点，并返回其影子根
- `:scrollable`
  匹配可滚动的节点（参见`isScrollable`）
- `:value(text)`
  匹配值与给定的`text`相匹配的节点
  - 给定的*text*支持正则表达式语法（例如`:value(/^foo.+/)`）且不区分大小写（除非在正则表达式末尾使用`i`标志）
- `:visible`
  匹配为*“visible”*的节点（参见`isVisible`）
### 查询与节点属性辅助函数
Hoot提供了辅助函数，可以简洁优雅地查询节点及其某些属性。这主要可以通过使用`queryX`辅助函数来完成：
`queryAll(target[, options])`
返回与给定的`Target`匹配的节点列表。此函数既可以用作[模板字面量标签](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Template_literals#tagged_templates)（仅支持不带选项的字符串选择器），也可以按常规方式调用。
目标可以是：
> - `Node`（或节点的可迭代对象）或`Window`对象；
> - `Document`对象（将被转换为其正文）；
> - 表示[自定义选择器](#hoot-custom-dom-selectors)的字符串（将从`root`选项进行查询）。
可以指定`options`对象来过滤[1](#id2)结果：
> - `count`：要匹配的确切节点数（如果节点数不匹配则抛出错误）；
> - `displayed`：节点是否必须为“displayed”（参见`isDisplayed`）；
> - `focusable`：节点是否必须为“focusable”（参见`isFocusable`）；
> - `root`：在其中查询选择器的根节点（默认为当前固件）；
> - `visible`：节点是否必须为“visible”（参见`isVisible`）。*此选项意味着`displayed`
[1]这些过滤器（`count`和`root`除外）与在给定选择器字符串的最后一组上使用其同名伪类达到相同的结果，例如：
```javascript
// These 2 will return the same result
queryAll`ul > li:visible`;
queryAll("ul > li", { visible: true });
```
- **返回** — `Node[]`
`queryAllAttributes(target, attribute[, options])`
对给定的`target`执行[`queryAll()`](#queryAll)并返回属性值列表。
- **返回** — `string[]`属性值列表
`queryAllProperties(target, property[, options])`
对给定的`target`执行[`queryAll()`](#queryAll)并返回特性值列表。
- **返回** — `unknown[]`特性值列表
`queryAllTexts(target[, options])`
对给定的`target`执行[`queryAll()`](#queryAll)并返回文本内容列表。
- **返回** — `string[]`文本内容列表
`queryAllValues(target[, options])`
对给定的`target`执行[`queryAll()`](#queryAll)并返回值列表。
- **返回** — `string[]`值列表
`queryAttribute(target, attribute[, options])`
使用给定的参数执行[`queryOne()`](#queryOne)并返回匹配节点的给定`attribute`的值。
- **返回** — `string`属性值
`queryFirst(target[, options])`
使用给定的参数执行[`queryAll()`](#queryAll)并返回第一个结果或`null`。
- **返回** — `Node` | `null`第一个匹配的节点
`queryOne(target[, options])`
使用给定的参数执行[`queryAll()`](#queryAll)，并带有强制的`count: 1`选项，以确保只有一个节点与给定的`Target`匹配。
返回值是单个节点，而不是节点列表。
- **返回** — `Node`单个节点
`queryText(target[, options])`
使用给定的参数执行[`queryOne()`](#queryOne)并返回匹配节点的*文本*。
- **返回** — `string`匹配节点的文本
`queryValue(target[, options])`
使用给定的参数执行[`queryOne()`](#queryOne)并返回匹配节点的*值*。
- **返回** — `string`匹配节点的值
上述所有辅助函数都是同步的，这意味着它们将尝试即时查询节点。尽管某些用例需要等待元素任意长的时间，由于界面获取和渲染的复杂性，该时间事先未知。
对于此类情况，Hoot提供了2种方法，用于在一定的时间范围内（默认：`200`毫秒）等待元素出现／消失：
`waitFor(target[, options])`
[`queryAll()`](#queryAll)和[`waitUntil()`](#waitUntil)的组合：等待给定的目标与DOM中的元素匹配，并在其出现时返回第一个匹配的节点（如果已存在则立即返回）。
- **返回** — `Promise<Node>`包含第一个匹配的节点
`waitForNone(target[, options])`
与[`waitFor()`](#waitFor)相反，等待给定的目标从DOM中消失。
- **返回** — `Promise<number>`包含匹配节点的数量
## DOM：交互辅助函数
除了查询元素之外，通常还需要与它们进行交互。因此，Hoot提供了辅助函数来模拟对元素的各种用户交互。
根据其参数，这些辅助函数可分为2种类型：**基于指针的**交互辅助函数和其他交互辅助函数。
### 基于指针的交互辅助函数：
基于指针的交互辅助函数（例如[`click()`](#click)或[`drag()`](#drag)）将在给定的目标以及指针*应该*位于的任何先前元素上模拟实际的指针移动和事件。
`check(target[, options])`
确保给定的`Target`处于选中状态。
如果未选中，则在输入上模拟[`click()`](#click)。如果点击后输入仍未选中，则抛出错误。
- **返回** — `Promise<Event[]>`
```javascript
check("input[type=checkbox]"); // Checks the first <input> checkbox element
```
`click(target[, options])`
在给定的`Target`上执行点击序列。
事件序列如下：
> - `pointerdown`
> - [桌面]`mousedown`
> - [触摸]`touchstart`
> - [目标不是活动元素]`blur`
> - [目标可聚焦]`focus`
> - `pointerup`
> - [桌面]`mouseup`
> - [触摸]`touchend`
> - `click`
> - `dblclick`如果点击未被阻止且当前点击计数为偶数
- **返回** — `Promise<Event[]>`
```javascript
click("button"); // Clicks on the first <button> element
```
`dblclick(target[, options])`
在给定的`Target`上执行两次[`click()`](#click)序列。
- **返回** — `Promise<Event[]>`
```javascript
dblclick("button"); // Double-clicks on the first <button> element
```
`drag(target[, options])`
在给定的`Target`上开始拖拽序列。
返回一组用于指导该序列的辅助函数：
> - `moveTo`：将指针移动到给定的目标；
> - `drop`：将被拖拽的元素放到给定的目标上（如果有）；
> - `cancel`：取消拖拽序列。
- **返回** — `Promise<DragHelpers>`
```javascript
drag(".card:first").drop(".card:last"); // Drags the first card onto the last one

drag(".card:first").moveTo(".card:last").drop(); // Same as above

const { cancel, moveTo } = await drag(".card:first"); // Starts the drag sequence
moveTo(".card:eq(3)"); // Moves the dragged card to the 4th card
cancel(); // Cancels the drag sequence
```
`hover(target[, options])`
在给定的`Target`上执行悬停序列。
事件序列如下：
> - `pointerover`
> - [桌面]`mouseover`
> - `pointerenter`
> - [桌面]`mouseenter`
> - `pointermove`
> - [桌面]`mousemove`
> - [触摸]`touchmove`
- **返回** — `Promise<Event[]>`
```javascript
hover("button"); // Hovers the first <button> element
```
`pointerDown(target[, options])`
在给定的`Target`上执行指针按下操作。
事件序列如下：
> - `pointerdown`
> - [桌面]`mousedown`
> - [触摸]`touchstart`
> - [目标不是活动元素]`blur`
> - [目标可聚焦]`focus`
- **返回** — `Promise<Event[]>`
```javascript
pointerDown("button"); // Focuses to the first <button> element
```
`pointerUp(target[, options])`
在给定的`Target`上执行指针抬起操作。
事件序列如下：
> - `pointerup`
> - [桌面]`mouseup`
> - [触摸]`touchend`
- **返回** — `Promise<Event[]>`
```javascript
pointerUp("body"); // Triggers a pointer up on the <body> element
```
`scroll(target, position[, options])`
在给定的`Target`上执行滚动事件序列。
事件序列如下：
> - [桌面]`wheel`
> - `scroll`
- **返回** — `Promise<Event[]>`
```javascript
scroll("body", { y: 0 }); // Scrolls to the top of <body>
```
`setInputRange(target, value[, options])`
将给定值设置到当前的“input[type=range]”`Target`。
事件序列如下：
> - `pointerdown`
> - `input`
> - `change`
> - `pointerup`
- **返回** — `Promise<Event[]>`
`uncheck(target[, options])`
确保给定的`Target`处于未选中状态。
如果已选中，则在输入上触发[`click()`](#click)。如果点击后输入仍处于选中状态，则抛出错误。
- **返回** — `Promise<Event[]>`
```javascript
uncheck("input[type=checkbox]"); // Unchecks the first <input> checkbox element
```
### 其他交互辅助函数：
其他交互辅助函数将没有`target`参数。不需要该参数，因为按下键盘上的按键（例如）是在当前*活动元素*上完成的。
`clear([options])`
清除当前*活动元素*的值。
这是通过以下序列完成的：
> - 按下`"Control"`和`"A"`以选择整个值；
> - 按下`"Backspace"`以删除该值；
> - （可选）通过按下`"Enter"`触发`"change"`事件。
- **返回** — `Promise<Event[]>`
```javascript
clear(); // Clears the value of the current active element
```
`edit(value[, options])`
[`clear()`](#clear)和[`fill()`](#fill)的组合：
> - 首先，清除输入值（如果有）
> - 然后用给定值填充输入
- **返回** — `Promise<Event[]>`
```javascript
fill("foo"); // Types "foo" in the active element
edit("Hello World"); // Replaces "foo" by "Hello World"
```
`fill(value[, options])`
用给定的`value`填充当前*活动元素*。此辅助函数适用于`<input>`和`<textarea>`元素，但`"checkbox"`和`"radio"`类型除外，这两种类型应使用`check`辅助函数进行选择。
如果目标是可编辑的输入，其字符串`value`将逐个字符输入，每个字符都会生成其相应的键盘事件序列。可以通过传递`instantly`选项来覆盖此行为，这将改为模拟`control`+`v`键盘序列，从而粘贴整个文本。
请注意，给定值将追加到元素的当前值。
如果活动元素是`<input type="file"/>`，则`value`应为`File`／`File`对象列表。
- **返回** — `Promise<Event[]>`
```javascript
fill("Hello World"); // Types "Hello World" in the active element
fill("Hello World", { instantly: true }); // Pastes "Hello World" in the active element
fill(new File(["Hello World"], "hello.txt")); // Uploads a file named "hello.txt" with "Hello World" as content
```
`keyDown(keyStrokes[, options])`
在当前*活动元素*上执行按键按下序列。
事件序列如下：
> - `keydown`
将根据按下的按键执行其他操作：

> - `Tab`：聚焦下一个（使用`shift`时为上一个）可聚焦元素；
> - `c`：将当前选择复制到剪贴板；
> - `v`：将当前剪贴板内容粘贴到当前元素；
> - `Enter`：如果目标是`<button type="button">`或`<form>`元素，则提交表单，如果目标是`<input>`元素，则在其上触发`change`事件；
> - `Space`：如果目标是`<input type="checkbox">`元素，则在其上触发`click`事件。

- **返回**——`Promise<Event[]>`

```javascript
keyDown(" "); // Space key
```

`keyUp(keyStrokes[, options])`

在当前*活动元素*上执行按键松开序列。

事件序列如下：

> - `keyup`

- **返回**——`Promise<Event[]>`

```javascript
keyUp("Enter");
```

`leave([options])`

在当前`Window`上执行离开序列。

事件序列如下：

> - `pointermove`
> - [桌面]`mousemove`
> - [触摸]`touchmove`
> - `pointerout`
> - [桌面]`mouseout`
> - `pointerleave`
> - [桌面]`mouseleave`

- **返回**——`Promise<Event[]>`

```javascript
leave("button"); // Moves out of <button>
```

`press(keyStrokes[, options])`

在当前*活动元素*上执行键盘事件序列。

事件序列如下：

> - `keydown`
> - `keyup`

- **返回**——`Promise<Event[]>`

```javascript
pointerDown("button[type=submit]"); // Moves focus to <button>
keyDown("Enter"); // Submits the form

keyDown("Shift+Tab"); // Focuses previous focusable element

keyDown(["ctrl", "v"]); // Pastes current clipboard content
```

`resize([dimensions[, options]])`

在当前`Window`上执行调整大小事件序列。

事件序列如下：

> - `resize`

目标将被调整为给定尺寸，并通过`!important`样式属性强制执行。

- **返回**——`Promise<Event[]>`

```javascript
resize("body", { width: 1000, height: 500 }); // Resizes <body> to 1000x500
```

`select(value[, options])`

在当前活动元素上执行选择事件序列。此辅助函数仅适用于`<select>`元素。

事件序列如下：

> - `change`

- **返回**——`Promise<Event[]>`

```javascript
click("select[name=country]"); // Focuses <select> element
select("belgium"); // Selects the <option value="belgium"> element
```

`setInputFiles(files[, options])`

将给定的`File`列表提供给当前文件输入。此辅助函数仅在之前已与文件输入交互（通过点击它）的情况下有效。

- **返回**——`Promise<Event[]>`

`unload([options])`

在当前`Window`上触发“beforeunload”事件。

- **返回**——`Promise<Event[]>`

## 模拟

默认情况下，Hoot会模拟许多底层功能：`clipboard`、`fetch`、`localStorage`等。这些模拟旨在不产生任何会干扰测试运行器或其他测试上下文的副作用，同时仍提供相同的接口，以允许测试无缝依赖这些功能。

大多数时候，还需要对这些功能强制执行操作或为某个测试更改其行为，因此存在可与这些模拟功能交互的辅助函数。以下各节将列出主要的模拟功能以及与之交互的方法。

### 时间

大多数异步功能均已被模拟：“定时器”（`setTimeout`、`setInterval`和`requestAnimationFrame`）、`Date`和`performance`均表现正常，但可手动取消或加速，以大幅缩短测试的实际持续时间。例如：所有“定时器”都会在每次测试结束时取消，以避免对下一个测试产生副作用。

> > **重要**
> > 有2种主要的计时行为*未*被模拟：
> >
> > - `Promise`对象及相关API；
> > - OWL的计时器函数：要等待OWL渲染函数，必须使用`animationFrame`辅助函数。

#### 相关辅助函数

`advanceFrame(frameCount)`

以在界面中渲染给定`frameCount`数量的帧所需的时间调用`advanceTime`（即（1000／当前FPS）×帧数）。

`advanceTime(ms)`

将当前时间推进给定的毫秒数。这将影响所有超时、间隔、动画和日期对象。

它返回一个在所有相关回调均已执行后解决的承诺。

- **返回**——`Promise<number>`定时器消耗的时间（以毫秒为单位）

`animationFrame()`

返回一个在下一个动画帧后解决的承诺，通常允许Owl组件进行渲染。

- **返回**——`Promise<void>`

`cancelAllTimers()`

取消所有当前的超时、间隔和动画。

`delay()`

返回一个在给定毫秒数后解决的承诺（默认为`0`）。

```javascript
await delay(1000); // waits for 1 second
```

- **返回**——`Promise<void>`

`microTick()`

返回一个在下一个微任务节拍后解决的承诺。

- **返回**——`Promise<void>`

`mockDate(date[, tz])`

模拟当前日期和时间，如果有时区，也模拟时区。

日期可以是描述要模拟的日期和时间的对象，也可以是SQL或ISO格式的字符串（可省略时间和毫秒值）。有关时区参数，请参见[`mockTimeZone()`](#mockTimeZone)。

```javascript
mockDate("2023-12-25T20:45:00"); // 2023-12-25 20:45:00 UTC
mockDate({ year: 2023, month: 12, day: 25, hour: 20, minute: 45 }); // same as above
mockDate("2019-02-11 09:30:00.001", +2);
```

`mockTimeZone(tz)`

模拟当前时区。

时区可以是区域设置、时区或偏移量。

返回一个恢复默认时区的函数。

```javascript
mockTimeZone(+1); // UTC + 1
mockTimeZone("Europe/Brussels"); // UTC + 1 (or UTC + 2 in summer)
mockTimeZone("ja-JP"); // UTC + 9
```

`runAllTimers([preventTimers])`

计算运行所有当前超时、间隔和动画所需的时间量，然后将当前时间推进该时间量。

- **返回**——`Promise<void>`

`setFrameRate(frameRate)`

设置动画帧使用的当前帧率（以fps为单位）（默认为60fps）。

`tick()`

返回一个在下一个任务节拍后解决的承诺。

- **返回**——`Promise<void>`

`waitUntil(predicate[, options])`

返回一个在给定`predicate`返回真值时实现的承诺，该承诺的值为`predicate`的返回值。

`predicate`最初运行一次，然后在每次DOM发生变更时运行（有关更多信息，请参见`observe`）。

该承诺会在给定的`timeout`后自动拒绝（默认为5秒）。

- **返回**——`Promise<unknown>`带有谓词返回值的承诺

### 网络

一般来说，我们不希望在测试中执行实际的网络调用。为确保这一点，所有对`fetch`和`XMLHttpRequest`的调用均已重新路由到提供给[`mockFetch()`](#mockFetch)的函数。

> **注意**
> 在Odoo中，这通常由模拟环境生成的[模拟服务器](./mock_server.md#mock-server-configuration)隐式处理，即每次使用[mountWithCleanup](./web_helpers.md#web-test-helpers-components)辅助函数渲染组件时。

<a id="id3"></a>

#### 相关辅助函数

`mockFetch([fetchFn])`

通过用给定的`fetchFn`替换来模拟获取函数。

`fetchFn`的返回值用作模拟获取的响应，如果不符合所需格式，则包装在`MockResponse`对象中。

```javascript
mockFetch((input, init) => {
    if (input === "/../web_search_read") {
        return { records: [{ id: 3, name: "john" }] };
    }
    // ...
});
mockFetch((input, init) => {
    if (input === "/translations") {
        const translations = {
            "Hello, world!": "Bonjour, monde !",
            // ...
        };
        return new Response(JSON.stringify(translations));
    }
});
```

`mockWebSocket([onWebSocketConnected])`

激活模拟WebSocket类：

> - websocket连接将由`window.fetch`处理（参见[`mockFetch()`](#mockFetch)）；
> - 在websocket创建后，将调用`onWebSocketConnected`回调。

`mockWorker([onWorkerConnected])`

激活模拟`Worker`和`SharedWorker`类：

> - 由工作线程URL获取的实际代码将由`window.fetch`处理（参见[`mockFetch()`](#mockFetch)）；
> - 在工作线程创建后，将调用`onWorkerConnected`回调。

### 值得注意的全局功能

以下功能可能未添加任何特定的模拟功能，但它们能按预期工作，而不会更改其本应更改的实际属性：

- [文档](https://developer.mozilla.org/en-US/docs/Web/API/Document)
  > `title`和`cookie`均可设置和读取，而不会更改当前文档的实际属性。
- [历史记录](https://developer.mozilla.org/en-US/docs/Web/API/History)
  > `history`API已被模拟并绑定到`mockLocation`对象，以返回相同的值并提供一致性。
- [位置](https://developer.mozilla.org/en-US/docs/Web/API/Location)
  > Hoot返回一个`mockLocation`对象以代替`window.location`使用，但这依赖于在实际生产代码中使用间接层。
  >
  > > **重要**
  > > 仅当在生产代码与对`window.location`的调用之间设置了间接层时，此功能才有效。在Odoo中，它之所以有效，是因为`@web/core/browser`模块提供了这样一个间接层，并且该模块在测试环境中被模拟以重定向到`mockLocation`对象。
- [导航器](https://developer.mozilla.org/en-US/docs/Web/API/Navigator)
  > 最常用的导航器功能，例如`clipboard`API和`userAgent`，已被模拟以劫持其实际行为。其`permissions`对象已绑定到权限API的全局模拟。
- [通知](https://developer.mozilla.org/en-US/docs/Web/API/Notification)
  > 通知已被模拟，“notification”权限绑定到全局模拟权限API。
- [权限](https://developer.mozilla.org/en-US/docs/Web/API/Permissions_API)
  > 通过被赋予`"granted"`或`"denied"`状态，权限可以启用或禁用其他API。这可以通过`mockPermission`辅助函数完成。
- [存储](https://developer.mozilla.org/en-US/docs/Web/API/Storage)
  > `localStorage`和`sessionStorage`均指向“虚拟”存储。
- [触摸](https://developer.mozilla.org/en-US/docs/Web/API/Touch_events)
  > 对于给定的测试／套件，可以使用[`mockTouch()`](#mockTouch)辅助函数全局强制激活或停用触摸功能。它将同时模拟窗口上`ontouchstart`等触摸处理程序的存在，以及`"pointer"`媒体被设置为`fine`或`coarse`。

#### 相关辅助函数

`mockPermission(name[, value])`

为给定权限设置给定值。这允许启用或阻止某些API（参见[权限API](https://developer.mozilla.org/en-US/docs/Web/API/Permissions_API)）。

```javascript
// Prevents the whole notification API from working
mockPermission("notifications", "denied");
```

`mockTouch(setTouch)`

在当前`Window`中打开或关闭触摸功能。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/frontend/unit_testing/hoot.html
