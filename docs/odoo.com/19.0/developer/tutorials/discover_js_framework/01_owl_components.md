---
source_url: https://www.odoo.com/documentation/19.0/developer/tutorials/discover_js_framework/01_owl_components.html
source_hash: sha256:a65ca87e3ce43b88a5b76ca9fb252e3c9a8a8eaa75ea3562c599c7fb2c1fd7f0
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 第1章：Owl组件

本章介绍[Owl框架](https://github.com/odoo/owl)，这是一个为Odoo量身定制的组件系统。OWL的主要构建块是[组件](https://github.com/odoo/owl/blob/master/doc/v2/reference/component.md)和[模板](https://github.com/odoo/owl/blob/master/doc/v2/reference/templates.md)。

在Owl中，用户界面的每个部分都由组件管理：它们持有逻辑并定义用于渲染用户界面的模板。在实践中，组件由一个继承`Component`类的小型JavaScript类表示。

要开始学习，你需要一个正在运行的Odoo服务器和已搭建好的开发环境。在进入练习之前，请确保已按照本[教程介绍](../discover_js_framework.md#tutorials-discover-js-framework-setup)中描述的所有步骤操作。

如果你使用Chrome作为网页浏览器，可以安装`Owl Devtools`扩展。该扩展提供了许多功能，可帮助你理解和剖析任何Owl应用。

[视频：如何使用DevTools](https://www.youtube.com/watch?v=IUyQjwnrpzM)

在本章中，我们使用`awesome_owl`附加模块，它提供了一个仅包含Owl和少数其他文件的简化环境。目标是学习Owl本身，而不依赖Odoo网页客户端代码。

解答

本章每个练习的解答托管在[Odoo官方教程仓库](https://github.com/odoo/tutorials/commits/19.0-discover-js-framework-solutions/awesome_owl)上。建议先尝试自行解答，不要查看解答！

<a id="example-a-counter-component"></a>

## 示例：`Counter`组件

首先，让我们看一个简单的示例。下面所示的`Counter`组件是一个维护内部数字值、显示该值，并在用户每次点击按钮时更新它的组件。

```js
import { Component, useState } from "@odoo/owl";

export class Counter extends Component {
    static template = "my_module.Counter";

    setup() {
        this.state = useState({ value: 0 });
    }

    increment() {
        this.state.value++;
    }
}
```

`Counter`组件指定了表示其html的模板的名称。它使用QWeb语言以XML编写：

```xml
<templates xml:space="preserve">
   <t t-name="my_module.Counter">
      <p>Counter: <t t-esc="state.value"/></p>
      <button class="btn btn-primary" t-on-click="increment">Increment</button>
   </t>
</templates>
```

<a id="displaying-a-counter"></a>

## 1. 显示计数器

![../../../_images/counter.png](https://www.odoo.com/documentation/19.0/_images/counter.png)

作为第一个练习，让我们修改位于`awesome_owl/static/src/`中的`Playground`组件，将其变成一个计数器。要查看结果，你可以用浏览器访问`/awesome_owl`路由。

1. 修改`playground.js`，使其像上例一样充当计数器。类名保持为`Playground`。你需要使用[useState钩子](https://github.com/odoo/owl/blob/master/doc/v2/reference/hooks.md#usestate)，以便每当该组件读取过的状态对象的任何部分被修改时，组件都会重新渲染。
2. 在同一组件中，创建一个`increment`方法。
3. 修改`playground.xml`中的模板，使其显示你的计数器变量。使用[t-esc](https://github.com/odoo/owl/blob/master/doc/v2/reference/templates.md#outputting-data)来输出数据。
4. 在模板中添加一个按钮，并在按钮中指定[t-on-click](https://github.com/odoo/owl/blob/master/doc/v2/reference/event_handling.md#event-handling)属性，以便每当点击按钮时触发`increment`方法。

浏览器下载的Odoo JavaScript文件是经过压缩的。出于调试目的，文件未压缩时会更方便。切换到[带资源的调试模式](https://www.odoo.com/documentation/19.0/applications/general/developer_mode.html#developer-mode-activation)，使文件不被压缩。

本练习展示了Owl的一项重要特性：[响应式系统](https://github.com/odoo/owl/blob/master/doc/v2/reference/reactivity.md)。`useState`函数将值包装在代理中，以便Owl可以跟踪哪个组件需要状态的哪一部分，从而在值更改时进行更新。尝试去掉`useState`函数，看看会发生什么。

<a id="extract-counter-in-a-sub-component"></a>

## 2. 将`Counter`提取到子组件中

目前我们在`Playground`组件中有了计数器的逻辑，但它不可复用。让我们看看如何从中创建一个[子组件](https://github.com/odoo/owl/blob/master/doc/v2/reference/component.md#sub-components)：

1. 将计数器代码从`Playground`组件提取到新的`Counter`组件中。
2. 你可以先在同一文件中完成，但完成后，请更新代码，将`Counter`移到其自己的文件夹和文件中。从`./counter/counter`相对导入它。确保模板位于其自己的同名文件中。
3. 在`Playground`组件的模板中使用`<Counter/>`，在你的试验场中添加两个计数器。

![../../../_images/double_counter.png](https://www.odoo.com/documentation/19.0/_images/double_counter.png)

按照约定，大多数组件的代码、模板和css应与组件同名并使用蛇形命名。例如，如果我们有一个`TodoList`组件，其代码应位于`todo_list.js`、`todo_list.xml`中，如有必要，还包括`todo_list.scss`。

<a id="a-simple-card-component"></a>

## 3. 简单的`Card`组件

组件确实是将复杂用户界面划分为多个可复用部分的最自然方式。但要使它们真正有用，必须能够在它们之间传递一些信息。让我们看看父组件如何通过属性（通常称为[属性](https://github.com/odoo/owl/blob/master/doc/v2/reference/props.md)）向子组件提供信息。

本练习的目标是创建一个`Card`组件，它接受两个属性：`title`和`content`。例如，以下是它的使用方式：

```xml
<Card title="'my title'" content="'some content'"/>
```

上例应生成一些使用bootstrap的html，如下所示：

```html
<div class="card d-inline-block m-2" style="width: 18rem;">
    <div class="card-body">
        <h5 class="card-title">my title</h5>
        <p class="card-text">
         some content
        </p>
    </div>
</div>
```

1. 创建一个`Card`组件
2. 在`Playground`中导入它，并在其模板中显示几张卡片

![../../../_images/simple_card.png](https://www.odoo.com/documentation/19.0/_images/simple_card.png)

<a id="using-markup-to-display-html"></a>

## 4. 使用`markup`显示html

如果你在上一个练习中使用了`t-esc`，那么你可能已经注意到Owl会自动转义其内容。例如，如果你尝试像这样显示一些html：`<Card title="'my title'" content="this.html"/>`，其中`this.html = "<div>some content</div>""`，则生成的输出只会将html显示为字符串。

在这种情况下，由于`Card`组件可用于显示任何类型的内容，因此允许用户显示一些html是有意义的。这是通过[t-out指令](https://github.com/odoo/owl/blob/master/doc/v2/reference/templates.md#outputting-data)完成的。

然而，将任意内容显示为html是危险的，它可能被用来注入恶意代码，因此默认情况下，除非已使用`markup`函数明确标记为安全，Owl将始终转义字符串。

1. 更新`Card`以使用`t-out`
2. 更新`Playground`以导入`markup`，并将其用于一些html值
3. 确保你看到普通字符串始终被转义，而标记过的字符串则不会。

> **注意**
> `t-esc`指令仍可在Owl模板中使用。它比`t-out`稍快。

![../../../_images/markup.png](https://www.odoo.com/documentation/19.0/_images/markup.png)

<a id="props-validation"></a>

## 5. 属性验证

`Card`组件具有隐式API。它期望在其属性中接收两个字符串：`title`和`content`。让我们使该API更加明确。我们可以添加属性定义，让Owl在[开发模式](https://github.com/odoo/owl/blob/master/doc/v2/reference/app.md#dev-mode)下执行验证步骤。你可以在[应用配置](https://github.com/odoo/owl/blob/master/doc/v2/reference/app.md#configuration)中激活开发模式（但在`awesome_owl`试验场中默认已激活）。

为每个组件进行属性验证是一种良好的实践。

1. 为`Card`组件添加[属性验证](https://github.com/odoo/owl/blob/master/doc/v2/reference/props.md#props-validation)。
2. 在试验场模板中将`title`属性重命名为其他名称，然后在浏览器开发者工具的Console选项卡中检查是否能看到错误。

<a id="the-sum-of-two-counter"></a>

## 6. 两个`Counter`之和

我们在之前的练习中看到，`props`可用于将信息从父组件提供给子组件。现在，让我们看看如何以相反方向传递信息：在本练习中，我们要显示两个`Counter`组件，并在它们下方显示其值之和。因此，每当其中一个`Counter`的值更改时，都需要通知父组件（`Playground`）。

这可以通过使用[回调属性](https://github.com/odoo/owl/blob/master/doc/v2/reference/props.md#binding-function-props)来完成：即用作回调的函数类型属性。子组件可以选择使用任何参数调用该函数。在我们的例子中，我们将简单地添加一个可选的`onChange`属性，每当`Counter`组件递增时都会调用它。

1. 为`Counter`组件添加属性验证：它应接受一个可选的`onChange`函数属性。
2. 更新`Counter`组件，使其在每次递增时调用`onChange`属性（如果存在）。
3. 修改`Playground`组件以维护本地状态值（`sum`），初始设置为2，并在其模板中显示它
4. 在`Playground`中实现`incrementSum`方法
5. 将该方法作为属性传递给两个（或更多！）子`Counter`组件。

![../../../_images/sum_counter.png](https://www.odoo.com/documentation/19.0/_images/sum_counter.png)

> **重要**
> 回调属性有一个微妙之处：它们通常应使用`.bind`后缀定义。请参见[文档](https://github.com/odoo/owl/blob/master/doc/v2/reference/props.md#binding-function-props)。

<a id="a-todo-list"></a>

## 7. 待办事项列表

现在让我们通过创建待办事项列表来发现Owl的各种特性。我们需要两个组件：显示`TodoItem`组件列表的`TodoList`组件。待办事项列表是由`TodoList`维护的状态。

在本教程中，`todo`是包含三个值的对象：`id`（数字）、`description`（字符串）和标志`isCompleted`（布尔值）：

```js
{ id: 3, description: "buy milk", isCompleted: false }
```

1. 创建`TodoList`和`TodoItem`组件。
2. `TodoItem`组件应接收`todo`作为属性，并在`div`中显示其`id`和`description`。
3. 目前，将待办事项列表硬编码：
   ```js
// in TodoList
this.todos = useState([{ id: 3, description: "buy milk", isCompleted: false }]);
```
4. 使用[t-foreach](https://github.com/odoo/owl/blob/master/doc/v2/reference/templates.md#loops)在`TodoItem`中显示每个待办事项。
5. 在试验场中显示`TodoList`。
6. 为`TodoItem`添加属性验证。

![../../../_images/todo_list.png](https://www.odoo.com/documentation/19.0/_images/todo_list.png)

由于`TodoList`和`TodoItem`组件紧密耦合，将它们放在同一文件夹中是有意义的。

> **注意**
> `t-foreach`指令在Owl中与QWeb的python实现不完全相同：它需要唯一的`t-key`值，以便Owl可以正确协调每个元素。

<a id="use-dynamic-attributes"></a>

## 8. 使用动态属性

目前，`TodoItem`组件在视觉上未显示`todo`是否已完成。让我们通过使用[动态属性](https://github.com/odoo/owl/blob/master/doc/v2/reference/templates.md#dynamic-attributes)来实现。

1. 如果已完成，在`TodoItem`根元素上添加Bootstrap类`text-muted`和`text-decoration-line-through`。
2. 更改硬编码的`this.todos`值，以检查其是否正确显示。

尽管该指令名为`t-att`（表示属性），但它可用于设置`class`值（以及html属性，例如输入的`value`）。

![../../../_images/muted_todo.png](https://www.odoo.com/documentation/19.0/_images/muted_todo.png)

Owl允许你将静态类值与动态值组合。以下示例将按预期工作：

```xml
<div class="a" t-att-class="someExpression"/>
```

另见：[Owl：动态类属性](https://github.com/odoo/owl/blob/master/doc/v2/reference/templates.md#dynamic-class-attribute)

<a id="adding-a-todo"></a>

## 9. 添加待办事项

到目前为止，我们列表中的待办事项是硬编码的。让我们允许用户向列表添加待办事项，使其更加实用。

1. 删除`TodoList`组件中的硬编码值：
   ```javascript
this.todos = useState([]);
```
2. 在任务列表上方添加一个占位符为*输入新任务*的输入框。
3. 在`keyup`事件上添加名为`addTodo`的[事件处理器](https://github.com/odoo/owl/blob/master/doc/v2/reference/event_handling.md)。
4. 实现`addTodo`以检查是否按下了回车（`ev.keyCode === 13`），如果是，则以输入框的当前内容作为描述创建新的待办事项，并清空输入框的所有内容。
5. 确保待办事项具有唯一id。它可以只是一个在每个待办事项处递增的计数器。
6. 加分项：如果输入为空，则不执行任何操作。

![../../../_images/create_todo.png](https://www.odoo.com/documentation/19.0/_images/create_todo.png)

> **另见**
> [Owl：响应式](https://github.com/odoo/owl/blob/master/doc/v2/reference/reactivity.md)

<a id="theory-component-lifecycle-and-hooks"></a>

## 理论：组件生命周期和钩子

到目前为止，我们已经看到了一个钩子函数的示例：`useState`。[钩子](https://github.com/odoo/owl/blob/master/doc/v2/reference/hooks.md)是一种*钩入*组件内部的特殊函数。在`useState`的情况下，它会生成与当前组件关联的代理对象。这就是为什么钩子函数必须在`setup`方法中调用，且不能更晚！

![../../../_images/component_lifecycle.svg](https://www.odoo.com/documentation/19.0/_images/component_lifecycle.svg)

Owl组件会经历许多阶段：它可以被实例化、渲染、挂载、更新、分离、销毁……这就是[组件生命周期](https://github.com/odoo/owl/blob/master/doc/v2/reference/component.md#lifecycle)。上图显示了组件生命中最重要的事件（钩子以紫色显示）。粗略地说，组件被创建，然后更新（可能多次），最后被销毁。

Owl提供了多种内置的[钩子函数](https://github.com/odoo/owl/blob/master/doc/v2/reference/hooks.md)。所有这些函数都必须在`setup`函数中调用。例如，如果你想在组件挂载时执行一些代码，可以使用`onMounted`钩子：

```javascript
setup() {
  onMounted(() => {
    // do something here
  });
}
```

所有钩子函数都以`use`或`on`开头。例如：`useState`或`onMounted`。

<a id="focusing-the-input"></a>

## 10. 聚焦输入框

让我们看看如何使用[t-ref](https://github.com/odoo/owl/blob/master/doc/v2/reference/refs.md)和[useRef](https://github.com/odoo/owl/blob/master/doc/v2/reference/hooks.md#useref)访问DOM。主要思想是，需要在组件模板中使用`t-ref`标记目标元素：

```xml
<div t-ref="some_name">hello</div>
```

然后可以使用[useRef钩子](https://github.com/odoo/owl/blob/master/doc/v2/reference/hooks.md#useref)在JS中访问它。然而，仔细想想会有一个问题：组件创建时，组件实际的html元素并不存在。它仅在组件挂载时才存在。但钩子必须在`setup`方法中调用。因此，`useRef`返回一个对象，该对象包含一个`el`（表示元素）键，仅在组件挂载时才定义。

```js
setup() {
   this.myRef = useRef('some_name');
   onMounted(() => {
      console.log(this.myRef.el);
   });
}
```

1. 聚焦上一个练习中的`input`。这应该从`TodoList`组件完成（注意，输入html元素上有一个`focus`方法）。
2. 加分项：将代码提取到新的`awesome_owl/utils.js`文件中的专用[钩子](https://github.com/odoo/owl/blob/master/doc/v2/reference/hooks.md)`useAutofocus`中。

![../../../_images/autofocus.png](https://www.odoo.com/documentation/19.0/_images/autofocus.png)

引用通常以`Ref`为后缀，以明确表明它们是特殊对象：

```js
this.inputRef = useRef('input');
```

<a id="toggling-todos"></a>

## 11. 切换待办事项

现在，让我们添加一个新功能：将待办事项标记为已完成。这实际上比想象中更棘手。状态的所有者与显示它的组件不同。因此，`TodoItem`组件需要向其父组件传达需要切换待办事项状态。一种经典的方法是添加一个[回调属性](https://github.com/odoo/owl/blob/master/doc/v2/reference/props.md#binding-function-props)`toggleState`。

1. 在任务的id之前添加一个带有属性`type="checkbox"`的输入，如果状态`isCompleted`为真，则必须选中该输入。
   Owl不会创建使用`t-att`指令计算的属性，如果其求值为假值。
2. 向`TodoItem`添加回调属性`toggleState`。
3. 在`TodoItem`组件中的输入上添加`change`事件处理程序，并确保它使用待办事项id调用`toggleState`函数。
4. 使其生效！

![../../../_images/toggle_todo.png](https://www.odoo.com/documentation/19.0/_images/toggle_todo.png)

<a id="deleting-todos"></a>

## 12. 删除待办事项

最后一步是让用户删除待办事项。

1. 在`TodoItem`中添加新的回调属性`removeTodo`。
2. 在`TodoItem`组件的模板中插入`<span class="fa fa-remove"/>`。
3. 每当用户点击它时，应调用`removeTodo`方法。
4. 使其生效！
   如果使用数组存储待办事项列表，可以使用JavaScript的`splice`函数从中删除待办事项。

```
// find the index of the element to delete
const index = list.findIndex((elem) => elem.id === elemId);
if (index >= 0) {
      // remove the element at index from list
      list.splice(index, 1);
}
```

![../../../_images/delete_todo.png](https://www.odoo.com/documentation/19.0/_images/delete_todo.png)

<a id="generic-card-with-slots"></a>

## 13. 使用插槽的通用`Card`

在[上一个练习](#tutorials-discover-js-framework-simple-card)中，我们构建了一个简单的`Card`组件。但老实说，它相当有限。如果我们想在卡片内显示一些任意内容，例如子组件，该怎么办？嗯，这行不通，因为卡片的内容是由字符串描述的。然而，如果我们能将内容描述为一段模板，将会非常方便。

这正是Owl的[插槽](https://github.com/odoo/owl/blob/master/doc/v2/reference/slots.md)系统设计的目的：允许编写通用组件。

让我们修改`Card`组件以使用插槽：

1. 删除`content`属性。
2. 使用默认插槽定义正文。
3. 插入几个具有任意内容的卡片，例如`Counter`组件。
4. （加分）添加属性验证。

![../../../_images/generic_card.png](https://www.odoo.com/documentation/19.0/_images/generic_card.png)

> **另见**
> [Bootstrap：关于卡片的文档](https://getbootstrap.com/docs/5.2/components/card/)

<a id="minimizing-card-content"></a>

## 14. 最小化卡片内容

最后，让我们向`Card`组件添加一个功能，使其更有趣：我们想要一个按钮来切换其内容（显示或隐藏它）

1. 向`Card`组件添加一个状态，以跟踪它是打开（默认）还是关闭
2. 在模板中添加`t-if`以有条件地渲染内容
3. 在标题中添加一个按钮，并修改代码以在点击按钮时翻转状态

![../../../_images/toggle_card.png](https://www.odoo.com/documentation/19.0/_images/toggle_card.png)

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/tutorials/discover_js_framework/01_owl_components.html
