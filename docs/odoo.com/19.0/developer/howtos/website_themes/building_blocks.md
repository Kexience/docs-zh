---
source_url: https://www.odoo.com/documentation/19.0/developer/howtos/website_themes/building_blocks.html
source_hash: sha256:d4c9744afc6761695f0ef02ca3d0b073a480cfaa86ee703431a7ea3b9e290690
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

<a id="building-blocks"></a>

# 构建块

构建块（亦称为代码片段）是用户设计和布局页面的方式。它们是设计中的重要XML元素。

构建块分为两种类型：

1. **结构块**：在视觉上用作“整行”，并分布到多个类别中（简介、列、内容、图片、人物等）
2. **内部内容块**：在其他构建块内部使用

在本章结束时，您将能够[创建自定义代码片段](#website-themes-building-blocks-custom)并将其添加到专用类别中。

<a id="file-structure"></a>

## 文件结构

视图模板位于`views/snippets/`下：

```
views
└── snippets
    ├── snippets.xml
    └── s_snippet_name.xml
```

客户端资源位于`static/src/`下，并按用途分组：

```
static
└── src
   ├── snippets
   │   └── s_snippet_name
   │       ├── snippet_name.js
   │       ├── snippet_name.edit.js
   │       ├── 000.scss
   │       └── 000.xml
   └── website_builder
       ├── snippet_name_option.js
       ├── snippet_name_option.xml
       └── snippet_name_option_plugin.js
```

> **另见**
> [XML中的代码片段和分组注册表](https://github.com/odoo/odoo/blob/19.0/addons/website/views/snippets/snippets.xml)

`/snippets`下的JS文件是交互：[示例](https://github.com/odoo/odoo/blob/19.0/addons/website/static/src/snippets/s_floating_blocks/floating_blocks.js)（使用`s_floating_blocks`代码片段和基础[Interaction](https://github.com/odoo/odoo/blob/19.0/addons/web/static/src/public/interaction.js)类）。

必须安装演示数据才能访问此页面：

```
https://your-database.com/website/demo/snippets
```

## 布局

用户可以使用网站构建器编辑代码片段。一些Bootstrap类很重要，因为**它们会触发某些网站构建器选项**。

<a id="wrapper"></a>

### 包装器

任何代码片段的标准主容器都是`section`。任何section元素都可以像内容块一样进行编辑，您可以移动或复制它。

```xml
<section class="s_snippet_name" data-name="..." data-snippet="...">
   <!-- Content -->
</section>
```

对于内部内容代码片段，可以使用任何其他HTML标签。

```xml
<div class="s_snippet_name" data-name="..." data-snippet="...">
   <!-- Content -->
</div>
```

| 属性 | 描述 |
|---|---|
| class | 此代码片段的唯一类名 |
| data-name | 在右侧面板中显示为代码片段的名称。如果未找到，将回退为*Block*。 |
| data-snippet | 系统用于标识代码片段 |

系统会在拖放期间根据模板名称自动添加`data-name`和`data-snippet`属性。

> **警告**
> 当在主题页面上声明代码片段时，应专门添加这些属性。

> **警告**
> 避免在另一个`section`标签内添加`section`标签：这将两次触发网站构建器的选项。您可以改用内部内容代码片段。

要使用标准代码片段编写静态页面的内容，有两种可能的方法：

- `Pre-build the custom static pages with the Website Builder: Drag & drop snippets, then`
  将代码复制／粘贴到文件中并进行清理。
- `Code everything directly: But beware of compatibility with the Website Builder. It`
  需要某些类、名称、标识、数据等才能正常工作。最佳做法是在Odoo源文件中查找以标准代码创建的代码片段代码。请注意，网站构建器有时会在代码片段放入页面后向其添加类。

### 元素

有一个“功能”列表，我们可以通过使用特定CSS类来启用／禁用这些功能。

<a id="sizing"></a>

#### 尺寸

直接从`.row`元素派生（遵循Bootstrap结构）的任何大型Bootstrap列都将由网站构建器触发，以使其可调整大小。

```css
.row > .col-lg-*
```

在列和`<section>`上添加内边距。

```xml
class="pt80 pb80"
```

> **注意**
> `pb*`和`pt*`是用于控制处理程序的Odoo类。其值以**8的倍数**递增，直至**最大256**（0、8、16、24、32、40、48、…）。

启用列选择器。

```xml
<div class="container s_allow_columns">
```

禁用列数量选项。

```xml
<div class="row s_nb_column_fixed">
```

禁用所有子列的尺寸选项。

```xml
<div class="row s_col_no_resize">
```

禁用某一特定列的尺寸选项。

```xml
<div class="col-lg-* s_col_no_resize">
```

<a id="colors"></a>

#### 颜色

为列和`<section>`添加基于调色板的背景。

```xml
class="o_cc o_cc*"
```

禁用所有列的背景颜色选项。

```xml
<div class="row s_col_no_bgcolor">
```

禁用某一特定列的背景颜色选项。

```xml
<div class="col-lg-* s_col_no_bgcolor">
```

添加不透明度为50%的黑色滤镜。

```xml
<section>
   <div class="o_we_bg_filter bg-black-50" />
   <div class="container">
      <!-- Content -->
   </div>
</section>
```

添加不透明度为85%的白色滤镜。

```xml
<section>
   <div class="o_we_bg_filter bg-white-85" />
   <div class="container">
      <!-- Content -->
   </div>
</section>
```

添加自定义颜色滤镜。

```xml
<section>
   <div class="o_we_bg_filter" style="background-color: rgba(39, 110, 114, 0.54) !important;" />
   <div class="container">
      <!-- Content -->
   </div>
</section>
```

添加自定义渐变滤镜。

```xml
<section>
   <div class="o_we_bg_filter" style="background-image: linear-gradient(135deg, rgba(255, 204, 51, 0.5) 0%, rgba(226, 51, 255, 0.5) 100%) !important;" />
   <div class="container">
      <!-- Content -->
   </div>
</section>
```

#### 功能

<a id="non-editable-areas"></a>

##### 不可编辑区域

使元素不可编辑。

```xml
<div class="o_not_editable">
```

使元素不可删除。

```xml
<div class="oe_unremovable">
```

<a id="backgrounds"></a>

##### 背景

添加背景图片并使其居中。

```xml
<div class="oe_img_bg o_bg_img_center" style="background-image: url('...')">
```

添加视差效果。

```xml
<section
   class="parallax s_parallax_is_fixed s_parallax_no_overflow_hidden"
   data-scroll-background-ratio="1">
   <span
      class="s_parallax_bg oe_img_bg o_bg_img_center"
      style="background-image: url('...'); background-position: 50% 75%;" />
   <div class="container">
      <!-- Content -->
   </div>
</section>
```

> **注意**
> 可以在section上设置视频背景。请参阅本文档的[媒体](./media.md#website-themes-media-videos)章节。

<a id="text-highlights"></a>

##### 文本高亮

文本高亮是可以合并到特定单词或短语上以强调它们的SVG文件。文本高亮为颜色和粗细提供可自定义的选项。

![文本高亮示例](https://www.odoo.com/documentation/19.0/_images/text-highlight.jpg)

```xml
<h2>
   Title with
   <span
      class="o_text_highlight o_text_highlight_fill"
      style="--text-highlight-width: 10px !important; --text-highlight-color: #FFFF00;">
      <span class="o_text_highlight_item">
         highlighted text
         <svg fill="none" class="o_text_highlight_svg o_content_no_merge position-absolute overflow-visible top-0 start-0 w-100 h-100 pe-none">
            <!-- SVG path -->
         </svg>
      </span>
   </span>
</h2>
```

| CSS自定义属性 | 描述 |
|---|---|
| `--text-highlight-width` | SVG边框的粗细 |
| `--text-highlight-color` | SVG对象的颜色 |

### 网格布局

网格布局是CSS中强大而灵活的布局系统，使用户能够轻松设计复杂的构建块布局。

<a id="use"></a>

#### 使用

通过在`row`上添加`o_grid_mode`CSS类来启用网格布局。网格中的行数由`data-row-count`属性定义。网格始终包含12列。在`style`属性中指定的网格间隙决定行与列之间的间隙（或沟槽）。

```xml
<div class="row o_grid_mode" data-row-count="13" style="gap: 20px 10px">
   <!-- Content -->
</div>
```

<a id="items-in-a-grid"></a>

#### 网格中的项目

使用`o_grid_item`类在网格中添加项目。如果网格项目包含图片，请使用`o_grid_item_image`类。

```xml
<div class="row o_grid_mode" data-row-count="13">
   <div class="o_grid_item g-height-* g-col-lg-*" style="grid-area: 2 / 1 / 7 / 8; z-index: 3;">
      <!-- Content -->
   </div>
   <div class="o_grid_item o_grid_item_image g-height-* g-col-lg-*" style="grid-area: 1 / 6 / 9 / 13; z-index: 2;">
      <img src="..." alt="..." >
   </div>
</div>
```

网格项目的尺寸和位置由网格区域定义，该区域可与z-index一起在`style`属性中显式设置。

`g-height-*`和`g-col-lg-*`类由网站构建器为编辑目的生成。

<a id="grid-item-padding"></a>

#### 网格项目内边距

```xml
<div class="row o_grid_mode" data-row-count="13" style="gap: 20px 10px;">
   <div class="o_grid_item g-height-* g-col-lg-*" style="--grid-item-padding-y: 20px; --grid-item-padding-x: 15px; grid-area: 2 / 1 / 7 / 8; z-index: 3;">
      <!-- Content -->
   </div>
</div>
```

| CSS自定义属性 | 描述 |
|---|---|
| `--grid-item-padding-y` | 垂直内边距（Y轴） |
| `--grid-item-padding-x` | 水平内边距（X轴） |

<a id="compatibility-system"></a>

## 兼容性系统

`When a snippet has a data-vcss, data-vjs and/or data-vxml attribute, it means it is an updated`

版本，而非原始版本。

```xml
<section class="s_snippet_name" data-vcss="001" data-vxml="001" data-vjs="001">
   <!-- Content -->
</section>
```

这些数据属性向系统指示要为该代码片段加载哪个文件版本（例如，`001.js`、`002.scss`）。

## 自定义代码片段

一些更具体的需求将需要创建自定义代码片段。以下是创建自定义代码片段的方法/

### 模板

首先创建代码片段模板。然后，将其添加到列表中，并通过网站构建器使其可用。

<a id="declaration"></a>

#### 1. 声明

首先，创建自定义代码片段的模板：

<a id="id1"></a>

/website_airproof/views/snippets/s_airproof_snippet.xml

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>

   <template id="s_airproof_snippet" name="...">
      <section class="s_airproof_snippet">
         <!-- Content -->
      </section>
   </template>

</odoo>
```

> **警告**
> `data-name`和`data-snippet`属性必须在主题页面上声明代码片段时指定。否则，网站构建器将无法识别该代码片段，并且每当完成数据库升级时都可能出现问题。此外，请记住，名称属性在选项面板的块部分中显示为自定义代码片段的名称。

- 尽可能多地使用Bootstrap原生类。
- 为所有自定义类添加前缀。
- 使用下划线小写表示法命名类，例如，`.x_nav`、`.x_nav_item`。
- 避免在`section`内使用ID属性，因为页面中可能出现代码片段的多个实例（ID属性在页面上必须是唯一的）。

将自定义代码片段添加到标准代码片段列表中，以便用户可以直接从编辑面板将其拖放到页面上。

<a id="group-creation"></a>

#### 2. 分组创建

在列表顶部添加一个分组（可根据需要在该列表中放置）。

<a id="id2"></a>

/website_airproof/views/snippets/snippets.xml

```xml
<template id="snippets" inherit_id="website.snippets" name="Airproof - Snippets">
   <!-- Create the group -->
   <xpath expr="//snippets[@id='snippet_groups']/*[1]" position="before">
      <t snippet-group="airproof"
         t-snippet="website.s_snippet_group"
         string="Airproof"
         t-thumbnail="/website_airproof/static/src/img/wbuilder/s_airproof_group_thumbnail.svg" />
   </xpath>
</template>
```

| 属性 | 描述 |
|---|---|
| snippet-group | 分组的ID |
| t-snippet | 继承的模板ID |
| string | 向用户显示的分组名称 |
| t-thumbnail | 分组缩略图的路径 |

<a id="snippet-addition"></a>

#### 1. 代码片段添加

然后将自定义代码片段添加到包含同一级别上所有现有代码片段的`<snippets id="snippet_structure">`中。网站构建器将通过读取`<t t-snippet="">`上的`group`属性自动将其拆分为类别。

<a id="id3"></a>

/website_airproof/views/snippets/snippets.xml

```xml
<template id="snippets" inherit_id="website.snippets" name="Airproof - Snippets">
   <!-- Create the group -->
   <xpath expr="//snippets[@id='snippet_groups']/*[1]" position="before">
      <t snippet-group="airproof"
         t-snippet="website.s_snippet_group"
         string="Airproof" t-thumbnail="/website_airproof/static/src/img/wbuilder/s_airproof_group_thumbnail.svg" />
   </xpath>

   <!-- Add the custom snippet to the group -->
   <xpath expr="//snippets[@id='snippet_structure']/*[1]" position="before">
      <t t-snippet="website_airproof.s_airproof_snippet" string="Custom snippet" group="airproof">
         <keywords>Snippet</keywords>
      </t>
   </xpath>
</template>
```

| 属性 | 描述 |
|---|---|
| t-snippet | 要使用的代码片段模板 |
| group | 添加代码片段的分组。 |
| <keywords> | 用户在代码片段面板的搜索字段中输入的关键字 |

#### 内部内容代码片段

要使自定义代码片段显示在内部内容列表中，请改将其添加到`snippet_content`中：

/website_airproof/views/snippets/snippets.xml

```xml
<template id="snippets" inherit_id="website.snippets" name="Airproof - Snippets">
   <!-- Add the custom snippet to the group -->
   <xpath expr="//snippets[@id='snippet_content']/*[1]" position="before">
      <t t-snippet="website_airproof.s_airproof_snippet"
         string="Custom snippet"
         t-thumbnail="/website_airproof/static/src/img/wbuilder/s_airproof_snippet.svg" />
   </xpath>
</template>
```

<a id="inner-content-selectors"></a>

##### 内部内容选择器

要使自定义代码片段成为“内部内容”（可放入另一个构建块中），请将其选择器添加到包含所有现有内部内容构建块选择器的`so_content_addition_selector`资源中。

/website_airproof/static/src/website_builder/airproof_snippet_option_plugin.js

```javascript
export class AirproofSnippetOptionPlugin extends Plugin {
   static id = "airproofSnippetOption";
   resources = {
      so_content_addition_selector: [".s_airproof_snippet"],
   };
}
```

> **重要**
> - 不要忘记添加`t-thumbnail`并删除`group`属性，因为这种构建块可直接在网站构建器的右侧选项面板中使用。
> - 不要忘记[将该代码片段添加到所有可用的“内部内容”代码片段列表中](#website-themes-building-blocks-custom-inner-content-snippet)。

### 选项

选项允许用户使用网站构建器编辑代码片段的外观和行为。选项是在JavaScript中定义并使用XML模板呈现的OWL组件。每个选项都通过构建器插件注册，并在编辑器资源中加载。

> **注意**
> 将JavaScript和XML文件添加到模块中的`website.website_builder_assets`包中。

> **另见**
> - [HTML构建器选项](https://github.com/odoo/odoo/blob/19.0/addons/html_builder/static/src/plugins)
> - [网站构建器选项](https://github.com/odoo/odoo/blob/19.0/addons/website/static/src/builder/plugins)
> - [提醒选项示例](https://github.com/odoo/odoo/blob/19.0/addons/html_builder/static/src/plugins/alert_option_plugin.js)

<a id="component-and-template"></a>

#### 组件和模板

定义选项组件并在构建器插件中注册它。

/website_airproof/static/src/website_builder/airproof_snippet_option_plugin.js

```javascript
import { BaseOptionComponent } from "@html_builder/core/utils";
import { Plugin } from "@html_editor/plugin";
import { registry } from "@web/core/registry";

export class AirproofSnippetOption extends BaseOptionComponent {
   static template = "website_airproof.AirproofSnippetOption";
   static selector = ".s_airproof_snippet";
   static applyTo = ":scope > .row";
}

export class AirproofSnippetOptionPlugin extends Plugin {
   static id = "airproofSnippetOption";
   resources = {
      builder_options: [AirproofSnippetOption],
   };
}

registry.category("website-plugins").add(
   AirproofSnippetOptionPlugin.id,
   AirproofSnippetOptionPlugin
);
```

然后定义在选项面板中呈现的XML模板。

/website_airproof/static/src/website_builder/airproof_snippet_option.xml

```xml
<templates xml:space="preserve">
   <t t-name="website_airproof.AirproofSnippetOption">
      <BuilderRow label.translate="Layout">
         <BuilderSelect>
            <BuilderSelectItem classAction="''">Default</BuilderSelectItem>
            <BuilderSelectItem classAction="'s_airproof_snippet_portrait'">Portrait</BuilderSelectItem>
            <BuilderSelectItem classAction="'s_airproof_snippet_square'">Square</BuilderSelectItem>
            <BuilderSelectItem classAction="'s_airproof_snippet_landscape'">Landscape</BuilderSelectItem>
         </BuilderSelect>
      </BuilderRow>
      <BuilderRow label.translate="Space">
         <BuilderButtonGroup>
            <BuilderButton classAction="'mt-0'">1</BuilderButton>
            <BuilderButton classAction="'mt-3'">2</BuilderButton>
            <BuilderButton classAction="'mt-5'">3</BuilderButton>
         </BuilderButtonGroup>
      </BuilderRow>
   </t>
</templates>
```

#### 选项逻辑

在`BaseOptionComponent`类上用JavaScript定义选项行为，并在构建器插件资源中注册模板使用的任何`BuilderAction`。

<a id="plugin-api"></a>

##### 插件API

构建器插件通过`resources`对象注册选项组件、动作和编辑器钩子。它们被添加到`website-plugins`注册表类别中，以便编辑器访问。插件实例在编辑器启动时创建，在编辑器关闭时销毁，它们在整个编辑器会话期间存在。

| 属性 | 用途 |
|---|---|
| `static dependencies` | 在运行设置之前声明所需的插件。 |
| `static shared` | 向其他插件公开共享方法。 |
| `setup()` | 初始化插件状态。 |

| 资源 | 用途 |
|---|---|
| `builder_options` | 为选项面板注册`BaseOptionComponent`类。 |
| `builder_actions` | 注册选项模板引用的`BuilderAction`类。 |
| `dropzone_selector` | 定义代码片段放置规则（`selector`、`dropIn`、`dropNear`、`exclude`、`excludeNearParent`）。 |
| `so_content_addition_selector` | 扩展内部内容选择器列表。 |
| **处理程序** | 在插件上注册的编辑器生命周期钩子。 |
| `on_snippet_dropped_handlers` | 在代码片段被放置并插入DOM后调用。 |
| `on_cloned_handlers` | 在元素被克隆并插入DOM后调用。 |
| `on_will_remove_handlers` | 在元素被删除之前调用。 |
| `on_removed_handlers` | 在元素被删除后调用。 |
| `clean_for_save_handlers` | 在保存前对DOM的已清理克隆调用。 |
| `before_save_handlers` | 在保存过程开始时调用。 |
| `after_save_handlers` | 在保存过程完成后调用。 |

> **另见**
> [完整资源列表](https://github.com/odoo/odoo/blob/19.0/addons/html_builder/static/src/%40types/plugins.d.ts)

<a id="baseoptioncomponent-api"></a>

##### BaseOptionComponent API

选项组件继承自`BaseOptionComponent`并定义静态元数据以及可选的组件行为。当当前选择与其选择器匹配时实例化它们，当选择更改且不再匹配时销毁它们，从而形成较短的生命周期。

| 属性 | 描述 |
|---|---|
| `static template` | 在选项面板中呈现的OWL模板名称。 |
| `static selector` | 将选项绑定到元素的CSS选择器。 |
| `static exclude` | 要从匹配中排除的元素的CSS选择器。 |
| `static applyTo` | 针对匹配代码片段的子元素的CSS选择器。 |
| `static components` | 模板中使用的子构建器组件。 |
| `setup()` | 初始化组件状态。 |

#### 绑定

<a id="selector"></a>

##### selector

选项组件声明控制其何时显示的选择器属性。

`selector`将选项组件绑定到与CSS选择器（类、ID等）匹配的元素。当选择匹配的元素时，将显示该选项。

```javascript
export class AirproofSnippetOption extends BaseOptionComponent {
   static selector = "section, h1, .custom_class, #custom_id";
}
```

它可以与`exclude`或`applyTo`结合使用。

<a id="applyto"></a>

##### applyTo

`applyTo`允许该选项应用于匹配选择器的子元素。

```javascript
export class AirproofSnippetOption extends BaseOptionComponent {
   static selector = ".s_airproof_snippet";
   static applyTo = ".row";
}
```

<a id="exclude"></a>

##### exclude

`exclude`从匹配中删除特定选择器。

如果选择了`<ul>`标签（不带`.navbar-nav`类），则显示该选项

```javascript
export class AirproofSnippetOption extends BaseOptionComponent {
   static selector = "ul";
   static exclude = ".navbar-nav";
}
```

<a id="dropzone-selector-dropin"></a>

##### dropzone_selector (dropIn)

`dropIn`定义代码片段可以放入的元素。

```javascript
export class AirproofSnippetOptionPlugin extends Plugin {
   static id = "airproofSnippetOption";
   resources = {
      dropzone_selector: {
         selector: ".s_airproof_snippet",
         dropIn: ".x_custom_location",
      },
   };
}
```

<a id="dropzone-selector-dropnear"></a>

##### dropzone_selector (dropNear)

`dropNear`定义代码片段可以放在其旁边的元素。

```javascript
export class AirproofSnippetOptionPlugin extends Plugin {
   static id = "airproofSnippetOption";
   resources = {
      dropzone_selector: {
         selector: ".s_airproof_snippet_card",
         dropNear: ".card",
      },
   };
}
```

#### 布局和字段

使用构建器组件组成选项面板用户界面。

<a id="builderrow"></a>

##### `<BuilderRow>`

创建带标签的行以对选项字段分组。使用`label.translate`作为行标题，并使用`level`缩进嵌套行。

```xml
<BuilderRow label.translate="My option">
   <BuilderSelect>...</BuilderSelect>
   <BuilderButtonGroup>...</BuilderButtonGroup>
</BuilderRow>
```

此情况的完美示例是动画行：

![将不同的选项字段分组到同一行中。](https://www.odoo.com/documentation/19.0/_images/builder-row.png)

<a id="builderbutton"></a>

##### `<BuilderButton>`

此标签用于`<BuilderButtonGroup>`内部或单独使用。

```xml
<BuilderButtonGroup>
   <BuilderButton classAction="'mt-0'">1</BuilderButton>
   <BuilderButton classAction="'mt-3'">2</BuilderButton>
   <BuilderButton classAction="'mt-5'">3</BuilderButton>
</BuilderButtonGroup>
```

添加`classAction`以指示选择此选项时应用于目标元素的类。与任何XML节点一样，添加其他属性以改进样式和／或用户体验。

```xml
<BuilderButton
   icon="'fa-align-right'"
   title.translate="Align right"
   classAction="'ms-auto'" />
```

![添加选项并使用一些图标设置其样式](https://www.odoo.com/documentation/19.0/_images/builder-button.png)

<a id="builderselect"></a>

##### `<BuilderSelect>`

将选项格式化为下拉列表。

```xml
<BuilderSelect>
   <BuilderSelectItem classAction="''">Default</BuilderSelectItem>
   <BuilderSelectItem classAction="'s_layout_variant'">Variant</BuilderSelectItem>
</BuilderSelect>
```

![添加下拉列表字段](https://www.odoo.com/documentation/19.0/_images/builder-select.png)

<a id="builderbuttongroup"></a>

##### `<BuilderButtonGroup>`

将选项格式化为彼此相邻的按钮，并处理选择状态。

```xml
<BuilderButtonGroup>...</BuilderButtonGroup>
```

![添加一组按钮](https://www.odoo.com/documentation/19.0/_images/builder-button-group.png)

<a id="buildercheckbox"></a>

##### `<BuilderCheckbox>`

将选项格式化为切换开关。

```xml
<BuilderCheckbox
   classAction="'s_airproof_snippet_tooltip'" />
```

![添加切换开关。](https://www.odoo.com/documentation/19.0/_images/builder-checkbox.png)

<a id="builderrange"></a>

##### `<BuilderRange>`

将选项格式化为滑块。

`<BuilderRange>`可用于设置数值：

```xml
<BuilderRange
   action="'setSpeed'"
   min="0"
   max="10"
   step="1"
   displayRangeValue="true" />
```

它还可用于将每个步骤映射到`actionParam`中的条目：

```xml
<BuilderRange
   action="'setClassRange'"
   actionParam="['o_spc-none', 'o_spc-small', 'o_spc-medium', 'o_spc-big']"
   max="3" />
```

![添加范围滑块。](https://www.odoo.com/documentation/19.0/_images/builder-range.png)

<a id="buildernumberinput-and-buildertextinput"></a>

##### `<BuilderNumberInput>`和`<BuilderTextInput>`

将选项格式化为数字字段或文本字段。

`unit`、`saveUnit`和`step`为可选

```xml
<BuilderNumberInput
   styleAction="'animation-duration'"
   unit="'s'"
   saveUnit="'ms'"
   step="0.1" />
```

![添加数字输入。](https://www.odoo.com/documentation/19.0/_images/builder-number-input.png)

`<BuilderNumberInput>`附带可选属性：

| 属性 | 说明 |
|---|---|
| `unit` | 显示预期的计量单位。 |
| `saveUnit` | 设置用户输入的值经转换并保存时所用的计量单位。 |
| `step` | 设置字段可递增的数值。 |

<a id="builderlist"></a>

##### `<BuilderList>`

在选项面板中呈现并编辑项目列表（添加、删除、重新排序）。适用于预填值、自定义选项或映射到对象列表的设置。

包含两个字段的简单列表

```xml
<BuilderList
   action="'setPrefilledOptions'"
   addItemTitle.translate="Add"
   itemShape="{ value: 'number', description: 'text' }"
   default="{ value: '50', description: 'Add a description here' }"
   columnWidth="{ value: 'w-25' }"
   sortable="true" />
```

| 属性 | 说明 |
|---|---|
| `itemShape` | 每列的字段类型。支持的类型：`text`、`number`、`boolean`、`exclusive_boolean`。 |
| `default` | 新项目的默认值。键必须与`itemShape`匹配。 |
| `records` | 可用记录的可选列表（JSON列表）。设置后，添加按钮将变为下拉列表。 |
| `defaultNewValue` | 创建新项目时注入的额外值（例如，记录ID）。 |
| `sortable` | 允许拖放重新排序（默认：true）。 |
| `hiddenProperties` | 按名称隐藏特定列。 |
| `columnWidth` | 应用于每列的CSS类（例如，`w-25`）。 |
| `forbidLastItemRemoval` | 防止删除最后一个剩余项目。 |

<a id="buildercolorpicker"></a>

##### `<BuilderColorPicker>`

将选项格式化为可选择的颜色／渐变。

```xml
<BuilderColorPicker
   action="'selectFilterColor'"
   defaultOpacity="50"
   enabledTabs="['custom', 'gradient']" />
```

![添加颜色选择器。](https://www.odoo.com/documentation/19.0/_images/builder-colorpicker.png)

| 属性 | 说明 |
|---|---|
| `enabledTabs` | 限制可用的选择器选项卡（例如，`['theme', 'gradient', 'custom']`）。 |
| `defaultColor` | 未应用任何选择时显示的默认颜色。 |
| `defaultOpacity` | 选择器的默认透明度值。 |

<a id="actions"></a>

#### 动作

生成器组件触发`BuilderAction`类。使用简写动作属性或声明自定义动作，并通过模板中的`action`ID引用它们。

<a id="core-actions"></a>

##### 核心动作

核心动作可用作生成器组件上的简写属性。

| 动作／属性 | 说明 |
|---|---|
| `classAction` | 在目标元素上添加／删除CSS类。 |
| `styleAction` | 在目标元素上设置内联样式属性。 |
| `attributeAction` | 设置或删除DOM属性。 |
| `dataAttributeAction` | 设置或删除数据集键（不带`data-`前缀）。 |
| `setClassRange` | 根据所选范围值从预定义列表中应用一个类。 |
| `action` + `actionParam` | 调用在生成器插件中注册的自定义动作。 |

<a id="action-lifecycle"></a>

##### 动作生命周期

`BuilderAction`类可以实现生成器根据微件调用的生命周期：

| 方法 | 说明 |
|---|---|
| `prepare` | 在组件使用前准备异步数据。 |
| `load` | 在预览动作时于`apply`之前加载数据。 |
| `apply` | 将动作应用于目标元素。 |
| `clean` | 当新选项取代它时重置动作。 |
| `getValue` | 返回输入微件的当前值。 |
| `isApplied` | 返回动作对于可选择微件是否处于活动状态。 |
| `getPriority` | 当多个均有效时决定哪个可选择项目获胜。 |

<a id="custom-actions"></a>

##### 自定义动作

要创建自定义行为，请定义`BuilderAction`并将其注册到生成器插件中。

/website_airproof/static/src/website_builder/airproof_snippet_option_plugin.js

```javascript
import { BuilderAction } from "@html_builder/core/builder_action";
import { Plugin } from "@html_editor/plugin";
import { registry } from "@web/core/registry";

export class AirproofLayoutAction extends BuilderAction {
   static id = "airproofLayout";
   apply({ editingElement, params: { mainParam } }) {
      editingElement.classList.toggle("s_airproof_snippet_portrait", mainParam === "portrait");
      editingElement.classList.toggle("s_airproof_snippet_square", mainParam === "square");
   }
   isApplied({ editingElement, params: { mainParam } }) {
      return editingElement.classList.contains(`s_airproof_snippet_${mainParam}`);
   }
}

export class AirproofSnippetOptionPlugin extends Plugin {
   static id = "airproofSnippetOption";
   resources = {
      builder_actions: { AirproofLayoutAction },
   };
}

registry.category("website-plugins").add(
   AirproofSnippetOptionPlugin.id,
   AirproofSnippetOptionPlugin
);
```

最后，可以从XML模板调用自定义动作。

```xml
<t t-name="website_airproof.AirproofSnippetOption">
   <BuilderRow label.translate="Layout">
      <BuilderButtonGroup action="'airproofLayout'">
         <BuilderButton actionParam="'portrait'">Portrait</BuilderButton>
         <BuilderButton actionParam="'square'">Square</BuilderButton>
      </BuilderButtonGroup>
   </BuilderRow>
</t>
```

> **另见**
> - [生成器动作API](https://github.com/odoo/odoo/blob/19.0/addons/html_builder/static/src/core/builder_action.js)

### 动态内容模板

默认情况下，动态内容块在网站生成器中提供了一系列可选模板。通过对模板ID属性使用相同的命名约定，也可以自动将自定义模板添加到列表中。

<a id="call-the-template"></a>

#### 调用模板

所选动态片段根据`data-template-key`和自定义CSS类，用正确的模板替换`<div class="dynamic_snippet_template"/>`占位符：

```xml
<section
   data-snippet="s_blog_posts"
   data-name="Blog Posts"
   class="s_blog_post_airproof s_dynamic_snippet_blog_posts s_blog_posts_post_picture_size_default s_dynamic pt64 pb64 s_blog_post_card o_colored_level o_dynamic_snippet_loading"
   data-template-key="website_airproof.dynamic_filter_template_blog_post_airproof"
   data-custom-template-data="{
      blog_posts_post_author_active:true,
      blog_posts_post_teaser_active:true,
      blog_posts_post_date_active:true,
      blog_posts_post_category_active:true,
      blog_posts_post_new_active:true
   }"
   data-number-of-records="16"
   data-filter-by-blog-id="-1"
   data-filter-id="1"
   data-extra-classes="g-3"
   data-column-classes="col-12 col-sm-6 col-lg-4 col-xxl-3">
   <div class="s_dynamic_snippet_container container">
      <div class="row s_nb_column_fixed">
            <section class="s_dynamic_snippet_holder d-none px-4 placeholder-glow o_colored_level">
               <div class="row">
                  <span class="placeholder col-3 rounded" />
                  <span class="placeholder col-2 offset-7 rounded" />
                  <span class="placeholder mt-3 col-6 rounded" />
               </div>
               <div class="row mt-4">
                  <span class="placeholder col-12 rounded" style="height: 250px;" />
               </div>
            </section>
            <section class="s_dynamic_snippet_title oe_unremovable oe_unmovable flex-column flex-md-row mb-lg-0 pb-3 pb-md-0 s_col_no_resize o_colored_level d-flex justify-content-between">
               <div>
                  <h2 class="h3">Our latest content</h2>
                  <p class="lead">Check out what's new in our company!</p>
               </div>
               <div>
                  <a title="See All" href="/blog">
                     See all<span class="fa fa-long-arrow-right ms-2" />
                  </a>
               </div>
            </section>
            <section class="s_dynamic_snippet_content oe_unremovable oe_unmovable o_not_editable col s_col_no_resize o_colored_level">
               <div class="css_non_editable_mode_hidden">
                  <div class="missing_option_warning alert alert-info fade show d-none d-print-none rounded-0">
                        Your Dynamic Snippet will be displayed here... This message is displayed because you did not provide enough options to retrieve its content.<br/>
                  </div>
               </div>
               <div class="dynamic_snippet_template" />
            </section>
      </div>
   </div>
</section>
```

`data-custom-template-data`可以接收模板呈现所需的任何自定义数据，作为JSON字符串。它允许设置模板中用于显示／隐藏元素的一些变量（作者、发布日期、……），或传递内容呈现所需的任何特定信息。

<a id="examples"></a>

#### 示例

`/website_airproof/views/snippets/s_snippet_name.xml`

```xml
<template id="dynamic_filter_template_blog_post_airproof" name="...">
   <div t-foreach="records"
        t-as="data"
        class="s_blog_posts_post"
        data-extra-classes="g-3"
        data-column-classes="col-12 col-sm-6 col-lg-4 col-xxl-3">
      <t t-set="record" t-value="data['_record']" />
      <!-- Content -->
   </div>
</template>
```

| 属性 | 说明 |
|---|---|
| id | 模板的ID。必须以`dynamic_filter_template_blog_post_`开头 |
| name | 模板的人可读名称 |
| data-extra-classes | 在博客文章列的父级`.row`上添加的CSS类。 |
| data-column-classes | 在博客文章卡片的父级列上添加的CSS类。 |

`/website_airproof/views/snippets/s_snippet_name.xml`

```xml
<template id="dynamic_filter_template_product_product_airproof" name="...">
   <t t-foreach="records"
      t-as="data"
      data-number-of-elements="4"
      data-number-of-elements-small-devices="1"
      data-number-of-records="8">
      <t t-set="record" t-value="data['_record']" />
      <!-- Content -->
   </t>
</template>
```

| 属性 | 说明 |
|---|---|
| id | 模板的ID。必须以`dynamic_filter_template_product_product_`开头 |
| name | 模板的人可读名称 |
| data-number-of-elements | 桌面端每张幻灯片的产品数量 |
| data-number-of-elements-small-devices | 移动端每张幻灯片的产品数量 |
| data-number-of-records | 获取的产品总数 |

`/website_airproof/views/snippets/s_snippet_name.xml`

```xml
<template id="dynamic_filter_template_event_event_airproof" name="...">
   <t t-foreach="records"
      t-as="data"
      data-extra-classes="g-3"
      data-column-classes="col-12 col-sm-6 col-lg-4 col-xxl-3"
      data-number-of-records="16">
      <t t-set="record" t-value="data['_record']._set_tz_context()" />
      <!-- Content -->
   </t>
</template>
```

| 属性 | 说明 |
|---|---|
| id | 模板的ID。必须以`dynamic_filter_template_event_event_`开头 |
| name | 模板的人可读名称 |
| data-extra-classes | 在活动列的父级`.row`上添加的CSS类。 |
| data-column-classes | 在活动卡片的父级列上添加的CSS类。 |
| data-number-of-records | 获取的活动总数 |

#### 动态产品

动态产品片段在卡片设计下引入了一系列微样式选项。要设置其中一个选项，请将相关的CSS类插入`section`中。除了一些依赖CSS变量的例外情况外，添加类会将选项设置为正确的值。

![产品卡片设计的可用选项](https://www.odoo.com/documentation/19.0/_images/cards-design.png)

<a id="card-options"></a>

##### 卡片选项

以下是这些可用选项的非详尽列表：

| 选项 | 说明 | CSS类／值 |
|---|---|---|
| 悬停效果 | 悬停时的背景颜色 | `o_wsale_products_opt_hover_background` |
| 悬停时背景缩放 | `o_wsale_products_opt_hover_background o_wsale_products_opt_hover_background_zoom` |  |
| 间距 | 产品卡片之间的间距（从0到28px） | 例如：`style="--o-wsale-products-grid-gap: 16px;"` |
| 圆角 | 产品卡片的边框半径 | `o_wsale_products_opt_rounded_0` |
| `o_wsale_products_opt_rounded_1` |  |  |
| `o_wsale_products_opt_rounded_2` |  |  |
| `o_wsale_products_opt_rounded_3` |  |  |
| `o_wsale_products_opt_rounded_4` |  |  |
| `o_wsale_products_opt_rounded_5` |  |  |
| 颜色 | 应用在主题选项卡中定义的颜色组合 | `.o_wsale_products_opt_cc o_wsale_products_opt_cc1` |
| `o_wsale_products_opt_cc o_wsale_products_opt_cc2` |  |  |
| `o_wsale_products_opt_cc o_wsale_products_opt_cc3` |  |  |
| `o_wsale_products_opt_cc o_wsale_products_opt_cc4` |  |  |
| `o_wsale_products_opt_cc o_wsale_products_opt_cc5` |  |  |

| 选项 | 说明 | CSS类 |
|---|---|---|
| 对齐 | 常规：左对齐 | 无需类 |
| 居中：居中对齐 | `o_wsale_products_opt_text_align_center` |  |
| 标题样式 | 产品标题使用链接颜色 | 无需类 |
| 产品标题使用默认颜色 | `o_wsale_products_opt_name_color_regular` |  |
| 粗体 | 产品标题使用粗体字重 | `o_wsale_products_opt_name_weight_bold` |
| 字号 | 产品标题使用响应式字号 | 无需类 |
| 产品标题使用主题默认字号 | `o_wsale_products_opt_name_size_body` |  |
| 描述 | 显示产品描述 | `o_wsale_products_opt_has_description` |
| 评分 | 显示产品评分 | `o_wsale_products_opt_has_rating` |

| 选项 | 说明 | CSS类 |
|---|---|---|
| 图片比例 | 默认（1／1） | 无需类 |
| 横向（4／3） | `o_wsale_products_opt_thumb_4_3` |  |
| 水平（6／5） | `o_wsale_products_opt_thumb_6_5` |  |
| 宽屏（16／9） | `o_wsale_products_opt_thumb_16_9` |  |
| 纵向（4／5） | `o_wsale_products_opt_thumb_4_5` |  |
| 竖直（2／3） | `o_wsale_products_opt_thumb_2_3` |  |
| 自动裁剪 | 自动裁剪图片 | `o_wsale_products_opt_thumb_cover` |
| 悬停效果 | 无 | 无需类 |
| 放大 | `o_wsale_products_opt_img_hover_zoom_in` |  |
| 轻微放大 | `o_wsale_products_opt_img_hover_zoom_in_light` |  |
| 缩小 | `o_wsale_products_opt_img_hover_zoom_out` |  |
| 轻微缩小 | `o_wsale_products_opt_img_hover_zoom_out_light` |  |
| 图片阴影 | `o_wsale_products_opt_img_hover_shadow` |  |

| 选项 | 说明 | CSS类 |
|---|---|---|
| 按钮 | **：显示*加入购物车*按钮 | `o_wsale_products_opt_has_cta` |
| 始终显示内联动作按钮 | `o_wsale_products_opt_actions_inline` |  |
| 悬停时显示动作按钮 | `o_wsale_products_opt_actions_onhover o_wsale_products_opt_wishlist_fixed` |  |
| 样式 | 低调 | `o_wsale_products_opt_actions_subtle` |
| 推广** | `o_wsale_products_opt_actions_promote` |  |
| 主题颜色 | `o_wsale_products_opt_actions_theme` |  |

<a id="card-presets"></a>

##### 卡片预设

预设也可以被选择，而无需单独设置。它具有布局类（目录或列表）、特定样式类和所有类选项（见上文）。此动态片段被强制为目录显示（`o_wsale_products_opt_layout_catalog`）以及以下预设之一：

| 预设 | CSS类 |
|---|---|
| 缩略图 | `o_wsale_products_opt_design_thumbs` |
| 碎片 | `o_wsale_products_opt_design_chips` |
| 卡片 | `o_wsale_products_opt_design_cards` |
| 网格 | `o_wsale_products_opt_design_grid` |

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/howtos/website_themes/building_blocks.html
