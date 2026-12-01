---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/frontend/owl_components.html
source_hash: sha256:cd36e9a964b10d88f136d375017c4adf710c582f9be35ccee27848aea6c9afcf
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# Owl组件

Odoo Javascript框架使用名为Owl的自定义组件框架。它是一个声明式组件系统，松散地受到Vue和React的启发。组件使用[QWeb模板](./qweb.md)定义，并通过一些Owl特有的指令进行增强。官方[Owl文档](https://github.com/odoo/owl/blob/master/doc/v2/readme.md)包含完整的参考和教程。

> **重要**
> 虽然代码可以在`web`模块中找到，但它是从单独的GitHub仓库维护的。因此，对Owl的任何修改都应通过在[https://github.com/odoo/owl](https://github.com/odoo/owl)上提交拉取请求来进行。

> **注意**
> 目前，所有Odoo版本（从版本14开始）共享相同的Owl版本。

<a id="using-owl-components"></a>

## 使用Owl组件

[Owl文档](https://github.com/odoo/owl/blob/master/doc/v2/readme.md)已经详细记录了Owl框架，因此本页将仅提供Odoo特有的信息。但首先，让我们看看如何在Odoo中制作一个简单的组件。

```javascript
import { Component, xml, useState } from "@odoo/owl";

class MyComponent extends Component {
    static template = xml`
        <div t-on-click="increment">
            <t t-esc="state.value">
        </div>
    `;

    setup() {
        this.state = useState({ value: 1 });
    }

    increment() {
        this.state.value++;
    }
}
```

此示例表明Owl作为全局命名空间中的库`owl`可用：它可以像Odoo中的大多数库一样简单地使用。请注意，我们在这里将模板定义为静态属性，但没有使用`static`关键字，该关键字在某些浏览器中不可用（Odoo javascript代码应符合Ecmascript 2019标准）。

我们在这里借助`xml`辅助函数在javascript代码中定义模板。然而，它仅对入门有用。实际上，Odoo中的模板应在xml文件中定义，以便可以翻译。在这种情况下，组件应仅定义模板名称。

实际上，大多数组件应定义2或3个位于相同位置的文件：一个javascript文件（`my_component.js`）、一个模板文件（`my_component.xml`），以及可选的一个scss（或css）文件（`my_component.scss`）。然后，这些文件应添加到某个资源包中。Web框架将负责加载javascript/css文件，并将模板加载到Owl中。

上述组件应按如下方式定义：

```javascript
import { Component, useState } from "@odoo/owl";

class MyComponent extends Component {
    static template = 'myaddon.MyComponent';

    ...
}
```

现在模板位于相应的xml文件中：

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<templates xml:space="preserve">

<t t-name="myaddon.MyComponent">
  <div t-on-click="increment">
    <t t-esc="state.value"/>
  </div>
</t>

</templates>
```

> **注意**
> 模板名称应遵循约定`addon_name.ComponentName`。

> **另见**
> - [Owl仓库](https://github.com/odoo/owl)

<a id="best-practices"></a>

## 最佳实践

首先，组件是类，因此它们有构造函数。但构造函数是javascript中的特殊方法，无法以任何方式重写。由于这是在Odoo中偶尔有用的模式，我们需要确保Odoo中的任何组件都不直接使用构造函数方法。相反，组件应使用`setup`方法：

```javascript
// correct:
class MyComponent extends Component {
    setup() {
        // initialize component here
    }
}

// incorrect. Do not do that!
class IncorrectComponent extends Component {
    constructor(parent, props) {
        // initialize component here
    }
}
```

另一个好的实践是为模板名称使用一致的约定：`addon_name.ComponentName`。这可以防止Odoo附加模块之间的名称冲突。

<a id="reference-list"></a>

## 参考列表

Odoo Web客户端是使用[Owl](https://github.com/odoo/owl)组件构建的。为了更方便，Odoo javascript框架提供了一套通用组件，可在一些常见情况下重用，例如下拉菜单、复选框或日期选择器。本页说明如何使用这些通用组件。

| 技术名称 | 简短描述 |
|---|---|
| [ActionSwiper](#frontend-owl-actionswiper) | 在触摸滑动时执行动作的滑动组件 |
| [CheckBox](#frontend-owl-checkbox) | 旁边带有标签的简单复选框组件 |
| [ColorList](#frontend-owl-colorlist) | 可供选择的颜色列表 |
| [Dropdown](#frontend-owl-dropdown) | 功能齐全的下拉菜单 |
| [Notebook](#frontend-owl-notebook) | 使用选项卡在页面之间导航的组件 |
| [Pager](#frontend-pager) | 处理分页的小组件 |
| [SelectMenu](#frontend-select-menu) | 在不同选项之间进行选择的下拉菜单组件 |
| [TagsList](#frontend-tags-list) | 以圆角药丸显示的标签列表 |

### ActionSwiper

#### 位置

`@web/core/action_swiper/action_swiper`

<a id="description"></a>

#### 描述

这是一个可以在元素被水平滑动时执行动作的组件。该滑动器包装目标元素以向其添加动作。一旦用户释放了已滑动超过其宽度一部分的滑动器，就会执行该动作。

```xml
<ActionSwiper onLeftSwipe="Object" onRightSwipe="Object">
  <SomeElement/>
</ActionSwiper>
```

最简单的方法是如上所示直接在xml模板中围绕目标元素使用该组件。但有时，你可能想要扩展现有元素，而又不想复制模板。完全可以做到这一点。

如果你想要扩展现有元素的行为，你必须通过直接包装将其放置在内部。此外，你可以有条件地添加属性，以管理元素何时可以滑动、其动画以及执行动作必须滑动的最小部分。

你可以使用该组件轻松地与记录、消息、列表中的项目等进行交互。

![ActionSwiper用法示例](https://www.odoo.com/documentation/19.0/_images/actionswiper.png)

以下示例创建了一个基本的ActionSwiper组件。在此，双向滑动均已启用。

```xml
<ActionSwiper
  onRightSwipe="
    {
      action: '() => Delete item',
      icon: 'fa-delete',
      bgColor: 'bg-danger',
    }"
  onLeftSwipe="
    {
      action: '() => Star item',
      icon: 'fa-star',
      bgColor: 'bg-warning',
    }"
>
  <div>
    Swipable item
  </div>
</ActionSwiper>
```

> **注意**
> 在使用从右到左（RTL）语言时，动作会被置换。

#### 属性

| 名称 | 类型 | 描述 |
|---|---|---|
| `animationOnMove` | `Boolean` | 可选布尔值，用于确定滑动期间是否存在平移效果 |
| `animationType` | `String` | 滑动结束后使用的可选动画（`bounce`或`forwards`） |
| `onLeftSwipe` | `Object` | 如果存在，滑动器可以向左滑动 |
| `onRightSwipe` | `Object` | 如果存在，滑动器可以向右滑动 |
| `swipeDistanceRatio` | `Number` | 执行动作必须滑动的可选最小宽度比例 |

你可以同时使用`onLeftSwipe`和`onRightSwipe`属性。

用于左滑／右滑的`Object`必须包含：

> - `action`，它是充当回调的可调用`Function`。一旦在给定方向上完成滑动，就会执行该动作。
> - `icon`是要使用的图标类，通常用于表示动作。它必须是`string`。
> - `bgColor`是背景颜色，用于装饰动作。可以是以下[Bootstrap上下文颜色](https://getbootstrap.com/docs/3.3/components/#available-variations)之一（`danger`、`info`、`secondary`、`success`或`warning`）。
>
> 必须提供这些值以定义滑动器的行为和视觉外观。

#### 示例：扩展现有组件

在以下示例中，你可以使用`xpath`将现有元素包装在ActionSwiper组件中。在此，已添加滑动器以在邮件中将消息标记为已读。

```xml
<xpath expr="//*[hasclass('o_Message')]" position="after">
  <ActionSwiper
    onRightSwipe="messaging.device.isMobile and messageView.message.isNeedaction ?
      {
        action: () => messageView.message.markAsRead(),
        icon: 'fa-check-circle',
        bgColor: 'bg-success',
      } : undefined"
  />
</xpath>
<xpath expr="//ActionSwiper" position="inside">
  <xpath expr="//*[hasclass('o_Message')]" position="move"/>
</xpath>
```

### CheckBox

<a id="id1"></a>

#### 位置

`@web/core/checkbox/checkbox`

<a id="id2"></a>

#### 描述

这是一个旁边带有标签的简单复选框组件。复选框与标签关联：每当点击标签时，复选框就会切换。

```xml
<CheckBox value="boolean" disabled="boolean" t-on-change="onValueChange">
  Some Text
</CheckBox>
```

<a id="id3"></a>

#### 属性

| 名称 | 类型 | 描述 |
|---|---|---|
| `value` | `boolean` | 如果为真，则复选框被选中，否则未被选中 |
| `disabled` | `boolean` | 如果为真，则复选框被禁用，否则被启用 |

### ColorList

#### 位置

`@web/core/colorlist/colorlist`

#### 描述

ColorList允许你从预定义列表中选择颜色。默认情况下，该组件显示当前选定的颜色，并且在存在`canToggle`属性之前不可展开。不同的属性可以改变其行为，以始终展开列表，或使其在点击后充当切换器，以显示可用颜色列表，直到选择了一个选项。

#### 属性

| 名称 | 类型 | 描述 |
|---|---|---|
| `canToggle` | `boolean` | 可选。颜色列表是否可以在点击时展开列表 |
| `colors` | `array` | 要在组件中显示的颜色列表。每种颜色都有唯一的`id` |
| `forceExpanded` | `boolean` | 可选。如果为真，则列表始终展开 |
| `isExpanded` | `boolean` | 可选。如果为真，则列表默认展开 |
| `onColorSelected` | `function` | 选择颜色后执行的回调 |
| `selectedColor` | `number` | 可选。选定的颜色`id` |

颜色`id`如下：

| 编号 | 颜色 |
|---|---|
| `0` | `No color` |
| `1` | `Red` |
| `2` | `Orange` |
| `3` | `Yellow` |
| `4` | `Light blue` |
| `5` | `Dark purple` |
| `6` | `Salmon pink` |
| `7` | `Medium blue` |
| `8` | `Dark blue` |
| `9` | `Fuchsia` |
| `12` | `Green` |
| `11` | `Purple` |

### Dropdown

#### 位置

`@web/core/dropdown/dropdown`和`@web/core/dropdown/dropdown_item`

#### 描述

Dropdown允许你在点击切换器时显示带有项目列表的菜单。它们可以与DropdownItem结合，以在选择项目时调用回调并关闭菜单。

Dropdown是出人意料地复杂的组件，它们提供的功能列表如下：

- 点击时切换项目列表
- 在外部点击时关闭
- 在选择项目时调用函数
- 可选择在选择项目时关闭项目列表
- SIY：自行设置样式
- 支持任意级别的子下拉菜单
- 可配置的热键，用于打开／关闭下拉菜单或选择下拉菜单项
- 键盘导航（箭头键、制表键、Shift+制表键、Home键、End键、回车键和Esc键）
- 每当页面滚动或调整大小时重新定位自身
- 智能选择其应打开的方向（从右到左的方向会自动处理）。
- 直接同级下拉菜单：当其中一个打开时，在悬停时切换其他下拉菜单

要正确使用`<Dropdown/>`组件，你需要填充两个[OWL插槽](https://github.com/odoo/owl/blob/master/doc/v2/reference/slots.md)：

- `default`插槽：它包含下拉菜单的*切换器*元素。默认情况下，点击事件将附加到此元素以打开和关闭下拉菜单。
- `content`插槽：它包含下拉菜单本身的*元素*，并在弹出框内呈现。虽然不是强制性的，但你可以在此插槽内放置一些`DropdownItem`，当选择这些项目时，下拉菜单将自动关闭。

```xml
<Dropdown>
  <!-- The content of the "default" slot is the component's toggle -->
  <button class="my-btn" type="button">
    Click me to toggle the dropdown menu!
  </button>

  <!-- The "content" slot is rendered inside the menu that pops up next to the toggle -->
  <t t-set-slot="content">
    <DropdownItem onSelected="selectItem1">Menu Item 1</DropdownItem>
    <DropdownItem onSelected="selectItem2">Menu Item 2</DropdownItem>
  </t>
</Dropdown>
```

#### Dropdown属性

| 名称 | 类型 | 描述 |
|---|---|---|
| `menuClass` | `String` | 添加到下拉菜单的可选类名 |
| `disabled` | `Boolean` | 可选，如果为真，则禁用下拉菜单，使用户无法再打开它。（默认值：`false`） |
| `items` | `Array` | 要在下拉菜单内显示为DropdownItem的可选项目列表 |
| `position` | `String` | 可选地定义所需的菜单打开位置。RTL方向会自动应用。应为有效的[usePosition](./hooks.md#frontend-hooks-useposition)钩子位置。（默认值：`bottom-start`） |
| `beforeOpen` | `Function` | 在打开之前调用的可选函数。可以是异步的。 |
| `onOpened` | `Function` | 在打开之后调用的可选函数。 |
| `onStateChanged` | `Function` | 在打开或关闭后调用的可选函数（提供一个布尔值作为单个参数，表示下拉菜单是打开还是关闭）。 |
| `state` | `Object` | 带有`open()`、`close()`和`isOpen`属性的可选对象，用于手动控制下拉菜单何时打开和关闭。 |
| `manual` | `Boolean` | 可选，当为真时，Dropdown组件将不会向切换器添加点击事件监听器。这允许更好地控制何时打开下拉菜单。（这应与`state`属性结合使用） |
| `navigationOptions` | `Boolean` | 可选地重写下拉菜单的导航选项（参见`web/core/navigation/navigation`）。 |
| `holdOnHover` | `Boolean` | 可选，如果为真，则在鼠标悬停时将Dropdown的菜单保持在相同位置，在菜单内容变化时提供更好的用户体验。 |
| `menuRef` | `Function` | 可选，允许获取下拉菜单的引用（期望从`useChildRef`返回的函数） |

#### DropdownItem属性

| 名称 | 类型 | 描述 |
|---|---|---|
| `class` | `String` or `Object` | 添加到根span类名的可选值（支持字符串和[OWL类名对象表示法](https://github.com/odoo/owl/blob/master/doc/v2/reference/templates.md#dynamic-class-attribute)）。 |
| `onSelected` | `Function` | 在选择下拉菜单项时调用的可选函数。 |
| `closingMode` | `"none"` \| `"closest"` \| `"all"` | 可选，控制选择项目时应关闭哪个父下拉菜单：`none`：下拉菜单不会关闭，`closest`：直接父级将关闭，`all`：每个嵌套的父下拉菜单都将关闭（默认值：`all`） |
| `attrs` | `Object` | 表示添加到根元素的属性的可选对象。`<DropdownItem attrs="{ title: 'A tooltip', 'data-hotkey': 'shift+a' }">`。（如果设置了`href`，该元素将自动变为`a`元素）。 |

> **重要**
> 为你的组件编写自定义css时，不要忘记菜单元素不在切换器旁边，而是在文档底部的覆盖容器内。因此，使用`menuClass`和`class`属性更轻松地编写选择器。（这种DOM魔法让我们避免了许多z-index问题。）

#### 嵌套Dropdown

Dropdown可以嵌套，要做到这一点，只需将新的Dropdown组件放在其他下拉菜单的内容插槽内。当父下拉菜单打开时，子下拉菜单将在悬停时自动打开。

默认情况下，选择DropdownItem将关闭整个Dropdown树。

> **示例**
> 此示例展示如何制作嵌套的File下拉菜单，其中New子元素带有子菜单。
>
> ```xml
<Dropdown>
  <button>File</button>
  <t t-set-slot="content">
    <DropdownItem onSelected="() => this.onItemSelected('file-save')">Save</DropdownItem>
    <DropdownItem onSelected="() => this.onItemSelected('file-open')">Open</DropdownItem>

    <Dropdown>
      <button>New</button>
      <t t-set-slot="content">
        <DropdownItem onSelected="() => this.onItemSelected('file-new-document')">Document</DropdownItem>
        <DropdownItem onSelected="() => this.onItemSelected('file-new-spreadsheet')">Spreadsheet</DropdownItem>
      </t>
    </Dropdown>
  </t>
</Dropdown>
```
>
> 在下面的示例中，我们递归调用模板以显示树状结构。
>
> ```xml
<t t-name="addon.MainTemplate">
  <div>
    <t t-call="addon.RecursiveDropdown">
      <t t-set="name" t-value="'Main Menu'" />
      <t t-set="items" t-value="state.menuItems" />
    </t>
  </div>
</t>

<t t-name="addon.RecursiveDropdown">
  <Dropdown>
    <button t-esc="name"></button>
    <t t-set-slot="content">
      <t t-foreach="items" t-as="item" t-key="item.id">

        <!-- If this item has no child: make it a <DropdownItem/> -->
        <DropdownItem t-if="!item.childrenTree.length" onSelected="() => this.onItemSelected(item)" t-esc="item.name"/>

        <!-- Else: recursively call the current dropdown template. -->
        <t t-else="" t-call="addon.RecursiveDropdown">
          <t t-set="name" t-value="item.name" />
          <t t-set="items" t-value="item.childrenTree" />
        </t>
      </t>
    </t>
  </Dropdown>
</t>
```

#### 受控Dropdown

如果需要，你也可以使用代码打开或关闭下拉菜单。为此，你必须将`useDropdownState`钩子与`state`属性一起使用。`useDropdownState`返回一个具有`open`和`close`方法（以及`isOpen`获取器）的对象。将该对象提供给你要控制的下拉菜单的`state`属性，调用相应的函数现在应打开和关闭你的下拉菜单。

如果你不希望将默认点击处理程序添加到切换器，还可以将`manual`设置为`true`。

> **示例**
> 以下示例展示了一个在挂载时自动打开的下拉菜单，并且在点击内部按钮时只有50%的几率关闭。
>
> ```javascript
import { Component, onMounted } from "@odoo/owl";
import { Dropdown } from "@web/core/dropdown/dropdown";
import { DropdownItem } from "@web/core/dropdown/dropdown_item";
import { useDropdownState } from "@web/core/dropdown/dropdown_hooks";

class MyComponent extends Component {

  static components = { Dropdown, DropdownItem };
  static template = xml`
    <Dropdown state="this.dropdown">
      <div>My Dropdown</div>

      <t t-set-slot="content">
        <button t-on-click="() => this.mightClose()">Close It!<button>
      </t>
    </Dropdown>
  `;

  setup() {
    this.dropdown = useDropdownState();

    onMounted(() => {
      this.dropdown.open();
    });
  }

  mightClose() {
    if (Math.random() > 0.5) {
      this.dropdown.close();
    }
  }
}
```

#### DropdownGroup

**位置：** `@web/core/dropdown/dropdown_group`

你可以使用DropdownGroup组件使Dropdown共享一个公共组，这意味着当其中一个Dropdown打开时，其他Dropdown将在鼠标悬停时自动打开，无需点击。

要执行此操作，请使用单个DropdownGroup包围所有Dropdown，或使用具有相同`group`键的DropdownGroups包围它们。

> **示例**
> 在下面的示例中，下面代码片段中的所有下拉菜单将共享同一组：
>
```xml
<DropdownGroup>
  <Dropdown>...</Dropdown>
  <Dropdown>...</Dropdown>
  <Dropdown>...</Dropdown>
</DropdownGroup>
```
>
> 而在以下代码片段中，只有第一个、第二个和第四个下拉菜单共享同一组：
>
```xml
<DropdownGroup group="'my-group'">
  <Dropdown>...</Dropdown>
  <Dropdown>...</Dropdown>
</DropdownGroup>

<DropdownGroup group="'my-other-group'">
  <Dropdown>...</Dropdown>
</DropdownGroup>

<DropdownGroup group="'my-group'">
  <Dropdown>...</Dropdown>
</DropdownGroup>
```

### Notebook

#### 位置

`@web/core/notebook/notebook`

#### 描述

Notebook用于在选项卡式界面中显示多个页面。选项卡可以位于元素的顶部以水平显示，或位于左侧以实现垂直布局。

有两种方法可以定义要实例化的Notebook页面，可以使用`slot`，也可以通过传递专用的`props`。

可以使用`isDisabled`属性禁用页面，该属性直接设置在插槽节点上，或设置在页面声明中（如果Notebook与作为属性给出的`pages`一起使用）。禁用后，相应的选项卡会变灰并同时设置为非活动状态。

#### 属性

| 名称 | 类型 | 描述 |
|---|---|---|
| `anchors` | `object` | 可选。允许锚点导航到不可见选项卡内的元素。 |
| `className` | `string` | 可选。在组件的根上设置的类名。 |
| `defaultPage` | `string` | 可选。默认显示的页面`id`。 |
| `icons` | `array` | 可选。选项卡中使用的图标列表。 |
| `orientation` | `string` | 可选。选项卡方向是`horizontal`还是`vertical`。 |
| `onPageUpdate` | `function` | 可选。页面更改后执行的回调。 |
| `pages` | `array` | 可选。包含要从模板填充的`page`列表。 |

> **示例**
> > 第一种方法是在组件的插槽中设置页面。
> >
```xml
<Notebook orientation="'vertical'">
  <t t-set-slot="page_1" title="'Page 1'" isVisible="true">
    <h1>My First Page</h1>
    <p>It's time to build Owl components. Did you read the documentation?</p>
  </t>
  <t t-set-slot="page_2" title="'2nd page'" isVisible="true">
    <p>Wise owl's silent flight. Through the moonlit forest deep, guides my path to code</p>
  </t>
</Notebook>
```
> >
> > 定义页面的另一种方法是通过传递属性。如果某些页面共享相同的结构，这可能会很有用。首先为可能使用的每个页面模板创建一个组件。
> >
```javascript
import { Component, xml } from "@odoo/owl";
import { Notebook } from "@web/core/notebook/notebook";

class MyTemplateComponent extends Component {
  static template = xml`
    <h1 t-esc="props.title" />
    <p t-esc="props.text" />
  `;
}

class MyComponent extends Component {
  static template = xml`
    <Notebook defaultPage="'page_2'" pages="pages" />
  `;

  get pages() {
    return [
      {
        Component: MyTemplateComponent,
        title: "Page 1",
        props: {
          title: "My First Page",
          text: "This page is not visible",
        },
      },
      {
        Component: MyTemplateComponent,
        id: "page_2",
        title: "Page 2",
        props: {
          title: "My second page",
          text: "You're at the right place!",
        },
      },
    ]
  }
}
```
>
> 两个示例如下所示：
>
> ![垂直和水平布局的示例](https://www.odoo.com/documentation/19.0/_images/notebook1.png)

### Pager

#### 位置

`@web/core/pager/pager`

#### 描述

Pager是一个用于处理分页的小组件。页面由`offset`和`limit`（页面大小）定义。它显示当前页面和元素的`total`数量，例如，“9-12／20”。在前面的示例中，`offset`为8，`limit`为4，`total`为20。它有两个按钮（“上一页”和“下一页”）用于在页面之间导航。

> **注意**
> Pager可以在任何地方使用，但其主要用途是在控制面板中。请参阅[usePager](./hooks.md#frontend-hooks-usepager)钩子，以操作控制面板的Pager。

```xml
<Pager offset="0" limit="80" total="50" onUpdate="doSomething" />
```

#### 属性

| 名称 | 类型 | 描述 |
|---|---|---|
| `offset` | `number` | 页面第一个元素的索引。它以0开头，但Pager显示`offset + 1`。 |
| `limit` | `number` | 页面的大小。`offset`与`limit`之和对应于页面最后一个元素的索引。 |
| `total` | `number` | 页面可以达到的元素总数。 |
| `onUpdate` | `function` | 当页面被Pager修改时调用的函数。此函数可以是异步的，在此函数执行期间无法编辑Pager。 |
| `isEditable` | `boolean` | 允许点击当前页面进行编辑（默认情况下为`true`）。 |
| `withAccessKey` | `boolean` | 在上一页按钮上绑定访问键`p`，在下一页按钮上绑定`n`（默认情况下为`true`）。 |

### SelectMenu

#### 位置

`@web/core/select_menu/select_menu`

#### 描述

当您想做比使用原生`select`元素更多的事情时，可以使用此组件。您可以定义自己的选项模板，允许在选项之间搜索，或将它们分组到子部分中。

> **注意**
> 首选原生HTML`select`元素，因为它默认提供无障碍功能，并且在移动设备上具有更好的用户界面。此组件旨在用于更复杂的用例，以克服原生元素的限制。

#### 属性

| 名称 | 类型 | 描述 |
|---|---|---|
| `choices` | `array` | 可选。要在下拉菜单中显示的`choice`列表。 |
| `class` | `string` | 可选。在SelectMenu组件的根上设置的类名。 |
| `groups` | `array` | 可选。包含要在下拉菜单中显示的`choices`的`group`列表。 |
| `multiSelect` | `boolean` | 可选。启用多选。启用多选后，所选值在SelectMenu输入中显示为[标签](#frontend-tags-list)。 |
| `togglerClass` | `string` | 可选。在切换按钮上设置的类名。 |
| `required` | `boolean` | 可选。所选值是否可以取消选择。 |
| `searchable` | `boolean` | 可选。搜索框在下拉菜单中是否可见。 |
| `searchPlaceholder` | `string` | 可选。显示为搜索框占位符的文本。 |
| `value` | `any` | 可选。当前所选值。它可以是任何类型。 |
| `onSelect` | `function` | 可选。选择选项时执行的回调。 |

`choice`的形状如下：

> - `value`是选项的实际值。它通常是技术字符串，但可以是`any`类型。
> - `label`是与选项关联的显示文本。它通常是更友好且已翻译的`string`。

`group`的形状如下：

> - `choices`是要为此组显示的`choice`列表。
> - `label`是与组关联的显示文本。这是在组顶部显示的`string`。

> **示例**
> 在以下示例中，SelectMenu将显示四个选项。其中一个显示在选项顶部，因为没有与之关联的组，但其他选项按其组的标签分隔。
>
```javascript
import { Component, xml } from "@odoo/owl";
import { SelectMenu } from "@web/core/select_menu/select_menu";

class MyComponent extends Component {
  static template = xml`
    <SelectMenu
      choices="choices"
      groups="groups"
      value="'value_2'"
    />
  `;

  get choices() {
    return [
        {
          value: "value_1",
          label: "First value"
        }
    ]
  }
  get groups() {
    return [
      {
          label: "Group A",
          choices: [
              {
                value: "value_2",
                label: "Second value"
              },
              {
                value: "value_3",
                label: "Third value"
              }
          ]
      },
      {
          label: "Group B",
          choices: [
              {
                value: "value_4",
                label: "Fourth value"
              }
          ]
      }
    ]
  }
}
```
>
> 您还可以使用相应的组件`slot`自定义切换器的外观并为选项设置自定义模板。
>
```xml
<SelectMenu
  choices="choices"
  groups="groups"
  value="'value_2'"
>
  Make a choice!
  <t t-set-slot="choice" t-slot-scope="choice">
    <span class="coolClass" t-esc="'👉 ' + choice.data.label + ' 👈'" />
  </t>
</SelectMenu>
```
>
> ![SelectMenu使用和自定义的示例](https://www.odoo.com/documentation/19.0/_images/select_menu.png)
>
> 当SelectMenu与多选一起使用时，`value`属性必须是包含所选选项值的`Array`。
>
> ![使用多选的SelectMenu示例](https://www.odoo.com/documentation/19.0/_images/select_menu_multiSelect.png)
>
> 对于更高级的用例，您可以使用`bottomArea`插槽自定义下拉菜单的底部区域。在这里，我们选择显示一个按钮，其对应值设置在搜索输入中。
>
```xml
<SelectMenu
    choices="choices"
>
    <span class="select_menu_test">Select something</span>
    <t t-set-slot="bottomArea" t-slot-scope="select">
        <div t-if="select.data.searchValue">
            <button class="btn text-primary" t-on-click="() => this.onCreate(select.data.searchValue)">
                Create this article "<i t-esc="select.data.searchValue" />"
            </button>
        </div>
    </t>
</SelectMenu>
```
>
> ![SelectMenu底部区域自定义的示例](https://www.odoo.com/documentation/19.0/_images/select_menu_bottomArea.png)

### TagsList

#### 位置

`@web/core/tags_list/tags_list`

#### 描述

此组件可以在圆角药丸中显示标签列表。这些标签可以简单地列出几个值，也可以是可编辑的，允许删除项目。可以使用`itemsVisible`属性限制显示项目的数量。如果列表长于此限制，则在最后一个标签旁边的圆圈中显示附加项目的数量。

#### 属性

| 名称 | 类型 | 描述 |
|---|---|---|
| `displayBadge` | `boolean` | 可选。标签是否显示为徽章。 |
| `displayText` | `boolean` | 可选。标签是否带文本显示。 |
| `itemsVisible` | `number` | 可选。列表中可见标签的限制。 |
| `tags` | `array` | 提供给组件的`tag`元素列表。 |

`tag`的形状如下：

> - `colorIndex`是可选的颜色编号。
> - `icon`是在显示文本之前显示的可选图标。
> - `id`是标签的唯一标识符。
> - `img`是在显示文本之前在圆圈中显示的可选图片。
> - `onClick`是可以提供给元素的可选回调。这允许父元素根据点击的标签处理任何功能。
> - `onDelete`是可以提供给元素的可选回调。这使得从标签列表中删除项目成为可能，并且必须由父元素处理。
> - `text`是与标签关联的显示`string`。

> **示例**
> 在下一个示例中，TagsList组件用于显示多个标签。由开发者从父级处理当标签被按下时或当删除按钮被点击时会发生什么。
>
```javascript
import { Component, xml } from "@odoo/owl";
import { TagsList } from "@web/core/tags_list/tags_list";

class Parent extends Component {
  static template = xml`<TagsList tags="tags" />`;
  static components = { TagsList };

  setup() {
    this.tags = [{
        id: "tag1",
        text: "Earth"
    }, {
        colorIndex: 1,
        id: "tag2",
        text: "Wind",
        onDelete: () => {...}
    }, {
        colorIndex: 2,
        id: "tag3",
        text: "Fire",
        onClick: () => {...},
        onDelete: () => {...}
    }];
  }
}
```
>
> 根据提供给每个标签的属性，它们的外观和行为会有所不同。
>
> ![使用不同属性和特性的TagsList示例](https://www.odoo.com/documentation/19.0/_images/tags_list.png)

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/frontend/owl_components.html
