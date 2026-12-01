---
source_url: https://www.odoo.com/documentation/19.0/developer/howtos/scss_tips.html
source_hash: sha256:a90429060f4af1f17175e94371f25bf10db34f1e26dcff4e39716ea50e813ca4
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 编写精简且易于维护的CSS

有许多精简和简化SCSS的方法。第一步是确定是否根本需要自定义代码。

Odoo的Web客户端被设计为模块化的，这意味着（可能所有的）类都可以跨视图共享。在创建新类之前，请检查代码。很可能已经存在一个类或HTML标签，其作用与您要寻找的完全一致。

除此之外，Odoo依赖于[Bootstrap](https://getbootstrap.com/docs/5.1/getting-started/introduction/)（BS），这是现有的最完整的CSS框架之一。该框架已针对Odoo的设计进行了定制（包括社区版和企业版），这意味着您可以直接在Odoo中使用任何BS类，并获得与我们UI一致的视觉效果。

> **警告**
> - 一个类实现了所需的视觉效果，并不一定意味着它是完成这项工作的正确选择。例如，请注意会触发JS行为的类。
> - 请注意类的语义。将**按钮类**应用于**标题**不仅在语义上是错误的，还可能导致迁移问题和视觉不一致。

以下部分介绍了**仅当自定义代码是唯一可行方法时**精简SCSS代码行的技巧。

<a id="browser-defaults"></a>

## 浏览器默认值

默认情况下，每个浏览器都使用*用户代理样式表*来呈现内容。为了克服浏览器之间的不一致，其中一些规则被[Bootstrap Reboot](https://getbootstrap.com/docs/5.1/content/reboot/)覆盖。

在此阶段，所有“browser-specific-decoration”规则都已被剥离，但定义基本布局信息的大部分规则被保留（或由*Reboot*出于一致性原因而加强）。

您可以依赖这些规则。

> **示例**
> 对`<div/>`应用`display: block;`通常是不必要的。
>
> ```css
div.element {
   display: block;
   /* not needed 99% of the time */
}
```

> **示例**
> 在这种情况下，您可以选择切换HTML标签，而不是添加新的CSS规则。
>
> ```css
span.element {
   display: block;
   /* replace <span> with <div> instead
      to get 'display: block' by default */
}
```

以下是默认规则的非详尽列表：

| 标签／属性 | 默认值 |
|---|---|
| `<div/>`, `<section/>`, `<header/>`, `<footer/>`… | `display: block` |
| `<span/>`, `<a/>`, `<em/>`, `<b/>`… | `display: inline` |
| `<button/>`, `<label/>`, `<output/>`… | `display: inline-block` |
| `<img/>`, `<svg/>` | `vertical-align: middle` |
| `<summary/>`, `[role="button"]` | `cursor: pointer;` |
| `<q/>` | :before {content: open-quote} :after {content: close-quote} |
| … | … |

> **另见**
> [GitHub上的Bootstrap Reboot](https://github.com/twbs/bootstrap/blob/1a6fdfae6b/scss/_reboot.scss)

<a id="html-tags"></a>

## HTML标签

这可能看起来显而易见，但让文本看起来像标题的最简单且最**一致**的方法是使用标题标签（`<h1>`、`<h2>`、……）。除了reboot规则外，几乎所有标签都带有Odoo定义的装饰样式。

> **示例**
> > **危险**
> > 不要这样做
> >
> > ```html
<span class="o_module_custom_title">
   Hello There!
</span>

<span class="o_module_custom_subtitle">
   I'm a subtitle.
</span>
```
> >
> > ```css
.o_module_custom_title {
   display: block;
   font-size: 120%;
   font-weight: bold;
   animation: 1s linear 1s mycustomAnimation;
}

.o_module_custom_subtitle {
   display: block;
   font-size: 12px;
   font-weight: bold;
   animation: 2s linear 1s mycustomAnimation;
}
```
>
> > **完成**
> > 要这样做
> >
> > ```html
<h5 class="o_module_custom_title">
   Hello There!
</h5>

<div class="o_module_custom_subtitle">
   <b><small>I'm a subtitle.</small></b>
</div>
```
> >
> > ```css
.o_module_custom_title {
   animation: 1s linear 1s mycustomAnimation;
}

.o_module_custom_subtitle {
   animation: 2s linear 1s mycustomAnimation;
}
```

> **注意**
> 除了减少代码量之外，模块化设计方法（使用类、标签、mixins……）可以保持视觉效果一致且易于**维护**。
>
> 沿用上一个示例，如果Odoo标题的设计发生变化，由于`o_module_custom_title`元素使用了`<h5>`标签，这些变化也将应用于该元素。

## 实用类

我们的框架定义了大量实用类，旨在涵盖几乎所有的布局／设计／交互需求。只要有可能，一个类已经存在的简单事实就证明了应优先使用它，而不是使用自定义CSS。

以`position-relative`为例。

```css
position-relative {
   position: relative !important;
}
```

由于已定义了实用类，任何带有`position: relative`声明的CSS代码行都**可能**是多余的。

Odoo依赖于默认的[Bootstrap实用类](https://getbootstrap.com/docs/5.1/utilities/background/)堆栈，并使用[Bootstrap API](https://getbootstrap.com/docs/5.1/utilities/api/)定义自己的实用类。

> **另见**
> - [Bootstrap实用类](https://getbootstrap.com/docs/5.1/utilities/api/)
> - [GitHub上的Odoo自定义实用工具](https://github.com/odoo/odoo/blob/19.0/addons/web/static/src/scss/utilities_custom.scss)

<a id="handling-utility-classes-verbosity"></a>

### 处理实用类的冗长问题

实用类的缺点是可能缺乏可读性。

> **示例**
> ```html
<myComponent t-attf-class="d-flex border px-lg-2 card
{{props.readonly ? 'o_myComponent_disabled' : ''}}
card d-lg-block position-absolute {{props.active ?
'o_myComponent_active' : ''}}  myComponent px-3"/>
```

要克服这个问题，您可以结合不同的方法：

- 在Qweb属性中，仅使用需要*即时*切换的类；
- 为每个属性使用新行；
- 使用[odoo组件][bootstrap组件][css声明顺序]约定对类进行排序。

> **示例**
> ```html
<myComponent
   t-att-class="{
      o_myComponent_disabled: props.readonly,
      o_myComponent_active: props.active
   }"
   class="myComponent card position-absolute d-flex d-lg-block border px-3 px-lg-2"
/>
```

> **另见**
> [Odoo CSS属性顺序](https://www.odoo.com/documentation/19.0/contributing/development/coding_guidelines.html#contributing-coding-guidelines-scss-properties-order)

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/howtos/scss_tips.html
