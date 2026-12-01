---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/user_interface/scss_inheritance.html
source_hash: sha256:bfdbc54081e155ef1e4ac752a405a973d4f6f53e8844c18676978164d4863d8a
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# SCSS继承

<a id="overview"></a>

## 概述

在Odoo中管理SCSS资源不如在其他一些环境中那么简单，但它非常高效。

模块化是关键。下文所述的继承方案使Odoo能够：

- 自定义Bootstrap CSS框架；
- 处理两种不同的web客户端设计（社区版和企业版）；
- 分别处理后端和前端资源包（包括用户的网站设计）；
- 按上下文仅加载必要的资源；
- 处理多种配色方案（例如：深色模式）；

<a id="scss-s-default-directive"></a>

## SCSS的`!default`指令

“直接变量重写”在技术上在SCSS中是可行的，但在像Odoo这样复杂的环境中可能会导致不一致的结果。

> **示例**
> <a id="id1"></a>
>
> `library.scss`
>

```scss
$foo: red;
```

> <a id="id2"></a>
>
> `customization_layer.scss`
>

```scss
$foo: blue; // -> Don't!
```

事实上，由于编译过程作用于不同的相互依赖的资源包，在“错误的位置”重新分配变量可能会导致意外的级联结果。

SCSS提供了几种技术来克服这些问题（例如：[遮蔽](https://sass-lang.com/documentation/variables#shadowing)），但在Odoo中最关键的方法是使用`!default`标志。

使用`!default`标志时，编译器**仅**在该变量尚未定义时赋值。

由于采用了这种技术，变量赋值的优先级与资源的加载顺序一致。

> **示例**
> <a id="id3"></a>
>
> `customization_layer.scss`
>

```scss
$foo: red !default;
```

> `library.scss`
>

```scss
$foo: blue !default; // -> Already defined, line ignored.
$bar: black !default; // -> Not defined yet, value assigned.
```

> `component.scss`
>

```
.component {
   color: $foo; // -> 'color: red;'
   background: $bar; // -> 'background: black;'
}
```

> **另见**
> `!default`标志，参见[SASS文档](https://sass-lang.com/documentation/variables#default-values)

<a id="odoo-s-scss-inheritance-system"></a>

## Odoo的SCSS继承系统

下图从概念上说明了CSS和SCSS变量定义的编译顺序。

```text
↓ [Compilation starts]
⏐
↓ web.dark_mode_variables
⏐   ├─ Primary Variables
⏐   └─ Components Variables
⏐
↓ web._assets_primary_variables
⏐   ├─ Primary Variables (enterprise)
⏐   ├─ Components Variables (enterprise)
⏐   ├─ Primary Variables (community)
⏐   └─ Components Variables (community)
⏐
↓ web._assets_bootstrap
⏐
↓ web.assets_backend
⏐   ├─ ...
⏐   ├─ CSS variables definition
⏐   └─ CSS variables contextual adaptations
⏐
● [Visual result on screen]
```

> **重要**
> 该图并不完整，与当前资源包的组织结构不符。阅读更多关于[资源包](../frontend/assets.md#reference-assets-bundle)的内容。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/user_interface/scss_inheritance.html
