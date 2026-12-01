---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/frontend/hooks.html
source_hash: sha256:468dbe4dea2072e45efc3e47999df3d1da1b2712ef2b4fce657b6bf85444ac85
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 钩子

[Owl钩子](https://github.com/odoo/owl/blob/master/doc/v2/reference/hooks.md)是对代码进行因式分解的一种方式，即使它依赖于某个组件生命周期。Owl提供的大多数钩子都与组件的生命周期相关，但其中一些（例如[useComponent](https://github.com/odoo/owl/blob/master/doc/v2/reference/hooks.md#usecomponent)）提供了一种构建特定钩子的方法。

使用这些钩子，可以构建许多有助于解决特定问题或使一些常见任务更轻松的自定义钩子。本页的其余部分记录了Odoo网页框架提供的钩子列表。

| 名称 | 简短描述 |
|---|---|
| [useAssets](#frontend-hooks-useassets) | 加载资源 |
| [useAutofocus](#frontend-hooks-useautofocus) | 自动聚焦由autofocus引用的元素 |
| [useBus](#frontend-hooks-usebus) | 订阅总线并取消订阅 |
| [usePager](#frontend-hooks-usepager) | 显示视图的控制面板的分页器。 |
| [usePosition](#frontend-hooks-useposition) | 相对于目标定位元素 |
| [useSpellCheck](#frontend-hooks-usespellcheck) | 在聚焦时为input或textarea激活拼写检查 |

<a id="useassets"></a>

## useAssets

### 位置

`@web/core/assets`

<a id="description"></a>

### 描述

有关更多详细信息，请参阅[延迟加载资源](./assets.md#frontend-assets-lazy-loading)部分。

<a id="useautofocus"></a>

## useAutofocus

<a id="id1"></a>

### 位置

`@web/core/utils/hooks`

<a id="id2"></a>

### 描述

一旦当前组件中由t-ref=”autofocus”引用的元素出现在DOM中，并且之前未显示，就聚焦该元素。

```javascript
import { useAutofocus } from "@web/core/utils/hooks";

class Comp {
  setup() {
    this.inputRef = useAutofocus();
  }
  static template = "Comp";
}
```

```xml
<t t-name="Comp">
  <input t-ref="autofocus" type="text"/>
</t>
```

<a id="api"></a>

### API

`useAutofocus()`

- **返回** — 元素引用。

<a id="usebus"></a>

## useBus

<a id="id3"></a>

### 位置

`@web/core/utils/hooks`

### 描述

向总线添加事件监听器并清除该监听器。此钩子确保在组件卸载时正确清除监听器。

```javascript
import { useBus } from "@web/core/utils/hooks";

class MyComponent {
  setup() {
    useBus(this.env.bus, "some-event", event => {
      console.log(event);
    });
  }
}
```

### API

`useBus(bus, eventName, callback)`

- **参数** — - **bus** (`EventBus()`) – 目标事件总线 - **eventName** (`string()`) – 我们想要监听的事件名称 - **callback** (`function()`) – 监听器回调

<a id="usepager"></a>

## usePager

### 位置

`@web/search/pager_hook`

### 描述

显示视图的控制面板的[分页器](./owl_components.md#frontend-pager)。此钩子正确设置`env.config`以向分页器提供属性。

```javascript
import { usePager } from "@web/search/pager_hook";

class CustomView {
  setup() {
    const state = owl.hooks.useState({
      offset: 0,
      limit: 80,
      total: 50,
    });
    usePager(() => {
      return {
        offset: this.state.offset,
        limit: this.state.limit,
        total: this.state.total,
        onUpdate: (newState) => {
          Object.assign(this.state, newState);
        },
      };
    });
  }
}
```

### API

`usePager(getPagerProps)`

- **参数** — - **getPagerProps** (`function()`) – 返回分页器属性的函数。

<a id="useposition"></a>

## usePosition

### 位置

`@web/core/position_hook`

### 描述

帮助将一个HTMLElement（即`popper`）相对于另一个HTMLElement（即`reference`）进行定位。此钩子确保在调整窗口大小／滚动时更新定位。

```javascript
import { usePosition } from "@web/core/position_hook";
import { Component, xml } from "@odoo/owl";

class MyPopover extends Component {
  static template = xml`
    <div t-ref="popper">
      I am positioned through a wonderful hook!
    </div>
  `;

  setup() {
    // Here, the reference is the target props, which is an HTMLElement
    usePosition(this.props.target);
  }
}
```

> **重要**
> 您应该使用[t-ref指令](https://github.com/odoo/owl/blob/master/v2/doc/reference/hooks.md#useref)指示您的`popper`元素。

### API

`usePosition(reference[, options])`

- **参数** — - **reference** (`HTMLElement or ()=>HTMLElement()`) – 作为定位基准的目标HTMLElement - **options** (`Options()`) – 定位选项（见下表）

| 选项 | 类型 | 描述 |
|---|---|---|
| `popper` | string | 这是一个[useRef引用](https://github.com/odoo/owl/blob/master/doc/v2/reference/hooks.md#useref)，用于将被定位的元素。默认为`"popper"`。 |
| `container` | HTMLElement | 期望popper不溢出的容器。如果发生溢出，将尝试其他popper位置，直到找到不溢出的位置。（默认为`<html/>`节点） |
| `margin` | number | 在popper元素与reference元素之间添加的边距（默认为`0`） |
| `position` | Direction[-Variant] | 所需的位置。它是由一个`Direction`和一个`Variant`用短横线字符分隔组成的字符串。`Direction`可以是：`top`、`bottom`、`right`、`left`。`Variant`可以是：`start`、`middle`、`end`、`fit`。可以省略变体（默认变体为`middle`）。`fit`变体意味着popper将具有与所选方向相关的完全相同的宽度或高度。有效位置的示例：`right-end`、`top-start`、`left-middle`、`left`、`bottom-fit`。（默认位置：`bottom`） |
| `onPositioned` | (el: HTMLElement, position: PositioningSolution) => void | 每次发生定位时都会调用的回调（例如，在组件挂载／打补丁、文档滚动、窗口调整大小时……）。可用于例如针对当前位置的动态样式。`PositioningSolution`是具有以下类型的对象：`{ direction: Direction, variant: Variant, top: number, left: number }`。 |

> **示例**
> ```javascript
import { Component, xml, useRef } from "@odoo/owl";
import { usePosition } from "@web/core/position_hook";

class DropMenu extends Component {
  static template = xml`
    <button t-ref="toggler">Toggle Menu</button>
    <div t-ref="menu">
      <t t-slot="default">
        This is the menu default content.
      </t>
    </div>
  `;

  setup() {
    const toggler = useRef("toggler");
    usePosition(
      () => toggler.el,
      {
        popper: "menu",
        position: "right-start",
        onPositioned: (el, { direction, variant }) => {
          el.classList.add(`dm-${direction}`); // -> "dm-top" "dm-right" "dm-bottom" "dm-left"
          el.style.backgroundColor = variant === "middle" ? "red" : "blue";
        },
      },
    );
  }
}
```

<a id="usespellcheck"></a>

## useSpellCheck

### 位置

`@web/core/utils/hooks`

### 描述

通过当前组件中的`t-ref="spellcheck"`为input或textarea在聚焦时激活拼写检查状态。此状态随后在失焦时被移除，红色轮廓也会被移除，从而提高内容的可读性。

该钩子还可用于具有`contenteditable`属性的任何HTML元素。要在可能被该钩子启用的元素上完全禁用拼写检查，请在该元素上明确将`spellcheck`属性设置为`false`。

> **示例**
> 在以下示例中，拼写检查将在第一个input、textarea和具有`contenteditable="true"`的div上启用。
>
> ```javascript
import { useSpellCheck } from "@web/core/utils/hooks";

class Comp {
  setup() {
    this.simpleRef = useSpellCheck();
    this.customRef = useSpellCheck({ refName: "custom" });
    this.nodeRef = useSpellCheck({ refName: "container" });
  }
  static template = "Comp";
}
```
>
> ```xml
<t t-name="Comp">
  <input t-ref="spellcheck" type="text"/>
  <textarea t-ref="custom"/>
  <div t-ref="container">
    <input type="text" spellcheck="false"/>
    <div contenteditable="true"/>
  </div>
</t>
```

### API

`useSpellCheck([options])`

- **参数** — - **options** (`Options()`) – 拼写检查选项（见下表）

| 选项 | 类型 | 描述 |
|---|---|---|
| `refName` | string | 这是一个[useRef引用](https://github.com/odoo/owl/blob/master/doc/v2/reference/hooks.md#useref)，用于将被启用拼写检查的元素。 |

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/frontend/hooks.html
