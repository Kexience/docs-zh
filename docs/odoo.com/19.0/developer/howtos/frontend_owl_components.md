---
source_url: https://www.odoo.com/documentation/19.0/developer/howtos/frontend_owl_components.html
source_hash: sha256:e8d9306ef8ca3653eeca57733bd0e8d8343fbb0296ebbd6bf78e041e9f632e05
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 在门户和网站上使用Owl组件

在本文中，您将学习如何在门户和网站上利用Owl组件。

<a id="overview"></a>

## 概述

要在网站或门户上使用Owl组件，您需要执行以下几项操作：

- 创建您的Owl组件并将其注册到`public_components`注册表中
- 将该组件添加到`web.assets_frontend`资源包中
- 向网站或门户页面添加`<owl-component>`标签以使用该组件

<a id="creating-the-owl-component"></a>

## 1. 创建Owl组件

为了保持简单，让我们从一个非常简单的组件开始，该组件仅呈现“Hello, World!”。这将让我们一目了然地知道我们的设置是否正常工作。

首先，在`/your_module/static/src/portal_component/your_component.xml`中创建模板。

```xml
<?xml version="1.0" encoding="UTF-8"?>
<templates xml:space="preserve">
    <t t-name="your_module.YourComponent">
        Hello, World!
    </t>
</templates>
```

然后，在`/your_module/static/src/portal_component/your_component.js`中为该组件创建JavaScript文件，并将其添加到`public_components`注册表中：

```js
import { Component } from "@odoo/owl";
import { registry } from "@web/core/registry"

export class YourComponent extends Component {
    static template = "your_module.YourComponent";
    static props = {};
}

registry.category("public_components").add("your_module.YourComponent", YourComponent);
```

> **另见**
> [Owl组件参考](../reference/frontend/owl_components.md#frontend-components)。

<a id="adding-your-component-to-the-web-assets-frontend-bundle"></a>

## 2. 将您的组件添加到`web.assets_frontend`资源包中

`web.assets_frontend`资源包是门户和网站使用的资源包，您需要将组件的代码添加到该资源包中，以便公共组件服务可以找到您的组件并挂载它。在模块的清单文件中，在资源部分，为`web.assets_frontend`添加一个条目并添加组件的文件：

```py
{
    # ...
    'assets': {
        'web.assets_frontend': [
            'your_module/static/src/portal_component/**/*',
        ],
    }
}
```

> **另见**
> [模块清单文件参考](../reference/backend/module.md#reference-module-manifest)。

<a id="adding-an-owl-component-tag-to-a-page"></a>

## 3. 向页面添加`<owl-component>`标签

现在，我们需要添加一个`<owl-component>`标签，该标签将用作挂载组件的目标。为了本示例，我们将通过`/your_module/views/templates.xml`中的xpath将其直接添加到门户的主页。

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <template id="your_module.portal_my_home" inherit_id="portal.portal_my_home">
        <xpath expr="//*[hasclass('o_portal_my_home')]" position="before">
            <owl-component name="your_module.YourComponent" />
        </xpath>
    </template>
</odoo>
```

不要忘记将此文件添加到资源包的数据部分：

```py
{
    # ...
    'data': [
        'views/templates.xml',
    ]
}
```

就是这样！如果您打开门户的主页，您应该会在页面顶部看到消息“Hello, World!”。

## 注意事项

Owl组件完全由浏览器在JavaScript中呈现。这可能会导致一些问题：

- 布局偏移
- 搜索引擎索引效果较差

出于这些原因，您应该仅在下述特定用例中在门户和网站上使用Owl组件。

<a id="layout-shift"></a>

### 布局偏移

当页面最初呈现内容，并且该内容随后在页面内移动（“偏移”）时，这被称为布局偏移。在门户或网站中使用Owl组件时，围绕Owl组件的所有HTML都由服务器呈现，并且是首先向用户显示的内容。当JavaScript开始运行时，Owl将挂载您的组件，这可能会导致周围元素在页面上移动。这可能会导致糟糕的用户体验：用户看到页面上最初呈现的、想要与之交互的元素，因此他们将光标或手指移动到该元素上方。就在他们即将点击时，Owl组件被挂载，他们想要交互的元素被移动了。他们转而点击并与Owl应用交互。

这可能是一种令人沮丧的体验，因此在设计页面时，您应该注意确保Owl组件不会使元素四处移动。这可以通过多种方式实现，例如将其放置在所有其他现有元素下方、周围不放置其他交互元素，或使用CSS为Owl组件预留固定空间。

> **另见**
> [web.dev上的累积布局偏移](https://web.dev/articles/cls)

<a id="poorer-indexing-by-search-engines"></a>

### 搜索引擎索引效果较差

当搜索引擎构建其网络内容索引时，它们使用网络爬虫查找页面并分析其内容，以便在搜索结果中显示这些页面。虽然现代搜索引擎通常能够执行JavaScript代码，并且通常应该能够查看和索引在JavaScript中呈现的内容，但它们可能不会那么快地索引内容，并在搜索结果中惩罚该页面。

由于大多数搜索引擎不会透露它们抓取和索引网页的确切方式，因此并不总是容易知道客户端呈现可能对搜索引擎评分产生的影响程度。虽然这不太可能决定您的SEO策略的成败，但您仍应仅在Owl组件比服务器端呈现带来真正价值时才使用它们。

## 何时在门户和网站上使用Owl组件

如前几节所述，如果不小心，使用Owl组件可能会略微降低用户体验，还可能妨碍您的SEO。那么，您应该何时选择在这些地方使用Owl组件呢？以下是一些一般准则。

<a id="when-you-don-t-care-about-seo"></a>

### 当您不关心SEO时

如果页面因不对公众开放而无法被搜索引擎索引，例如用户门户中的任何内容，则SEO性能不是问题，因为网络爬虫无论如何都无法访问这些页面。还有一些您不想或不关心索引的内容，例如，如果您想要一个用户可以选择约会日期和时间的页面，您可能不希望搜索引擎索引在特定时刻可以约会的日期。

<a id="when-you-need-strong-interactivity"></a>

### 当您需要强大的交互性时

使用Owl的决定是在前面提到的缺点与Owl通过让您轻松构建丰富的交互式用户体验而节省的工作量之间的权衡。使用Owl的主要原因是当您想要构建一个能够实时对用户输入做出反应而无需重新加载页面的界面时。如果您主要想向用户显示静态内容，您可能不应该使用Owl组件。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/howtos/frontend_owl_components.html
