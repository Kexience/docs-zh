---
source_url: https://www.odoo.com/documentation/19.0/developer/howtos/website_themes/shapes.html
source_hash: sha256:3d194cc3e93513c753669f0d4cbe41545c142eaa5afb3c5836ee828338d87457
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 形状

形状非常方便，如果您想为您的网站增添个性。在本章中，您将学习如何添加标准和自定义背景／图像形状。

它们是SVG文件，您可以将其作为装饰性背景添加到不同版块中，或直接应用于图像。每个形状都有一个或多个可自定义的颜色，其中一些形状具有动画效果。

> **警告**
> Odoo的默认形状使用[Odoo默认调色板](https://github.com/odoo/odoo/blob/b6628011e86f3c8469dea5452ecbce778ece0755/addons/html_editor/static/src/utils/color.js#L19)映射作为参考。这样，每当新的[调色板](./theming.md#theming-module-variables-colors)发生变化时，颜色都会自动适配：

```scss
default_palette = {
   '1': '#3AADAA',
   '2': '#7C6576',
   '3': '#F6F6F6',
   '4': '#FFFFFF',
   '5': '#383E45',
}
```

## 背景形状

<a id="standard"></a>

### 标准

有大量默认背景形状可供选择。

<a id="usage"></a>

#### 用法

```xml
<section data-oe-shape-data="{'shape':'html_builder/Zigs/06'}">
   <div class="o_we_shape o_html_builder_Zigs_06" />
   <div class="container">
      <!-- Content -->
   </div>
</section>
```

`data-oe-shape-data`是一个JSON对象，包含有关形状的信息，例如SVG文件的位置、重复和翻转选项等。

例如，您可以通过使用X轴或Y轴像这样水平或垂直**翻转形状**：

```xml
<section data-oe-shape-data="{'shape':'html_builder/Zigs/06','flip':['x','y']}">
   <div class="o_we_shape o_html_builder_Zigs_06" />
   <div class="container">
       <!-- Content -->
   </div>
</section>
```

#### 颜色映射

您还可以通过切换当前映射中的颜色，或在不修改初始映射的情况下创建备用映射，来更改形状的默认颜色映射。

<a id="switch-colors-mapping"></a>

##### 切换颜色映射

首先，我们可以像这样使用一个形状：

![初始形状](https://www.odoo.com/documentation/19.0/_images/shapes-initial.png)

```xml
<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" preserveAspectRatio="none" width="100%" height="100%">
   <defs>
      <svg id="zigs06_top" viewBox="0 0 30 30" preserveAspectRatio="xMinYMin meet" fill="#383E45" width="100%">
         <path d="M30,7.9C22.5,7.9,22.5,20,15,20S7.5,7.9,0,7.9V0h30V7.9z" />
      </svg>
      <svg id="zigs06_bottom" viewBox="0 0 30 30" preserveAspectRatio="xMinYMax meet" fill="#FFFFFF" width="100%">
         <path d="M0,22.1C7.5,22.1,7.5,10,15,10s7.5,12.1,15,12.1V30H0V22.1z" />
      </svg>
   </defs>
   <svg>
      <use xlink:href="#zigs06_top" />
      <use xlink:href="#zigs06_bottom" />
   </svg>
</svg>
```

在此，我们使用`#383E45`和`#FFFFFF`，它们分别对应Odoo默认调色板中的第5种和第4种颜色。

该形状在SCSS中声明如下：

/website_airproof/static/src/scss/primary_variables.scss

```sass
'Zigs/06': ('position': bottom, 'size': 30px 100%, 'colors': (4, 5), 'repeat-x': true),
```

![形状颜色](https://www.odoo.com/documentation/19.0/_images/shapes-bg.jpg)

偏黑的颜色用于顶部（`c5`），偏浅的颜色（`c4`）用于底部，中间部分形状只是透明的。

我们将使用一些`key: value`键值对重写`colors`映射：

**使用调色板引用和自定义颜色**

/website_airproof/static/src/scss/primary_variables.scss

```scss
 $o-bg-shapes: change-shape-colors-mapping('html_builder', 'Zigs/06', (4: 3, 5: rgb(187, 27, 152)))
```

**或仅使用引用**

/website_airproof/static/src/scss/primary_variables.scss

```scss
 $o-bg-shapes: change-shape-colors-mapping('html_builder', 'Zigs/06', (4: 3, 5: 1));
```

`c4`（白色）将被`c3`（灰白色）替换，`c5`（黑色）将被`c1`（白色）替换。

**结果**

![最终形状](https://www.odoo.com/documentation/19.0/_images/shapes-final.png)

![最终形状选项](https://www.odoo.com/documentation/19.0/_images/shapes-final-options.png)

<a id="add-extra-colors-mapping"></a>

##### 添加额外的颜色映射

添加额外的颜色映射允许您在保留原始形状的同时，向形状的模板添加颜色变体。

/website_airproof/static/src/scss/boostrap_overridden.scss

```scss
$o-bg-shapes: add-extra-shape-colors-mapping('html_builder', 'Zigs/06', 'second', (4: 3, 5: 1));
```

```xml
<section data-oe-shape-data="{'shape':'html_builder/Zigs/06'}">
   <div class="o_we_shape o_html_builder_Zigs_06 o_second_extra_shape_mapping" />
   <div class="container">
      <!-- Content -->
   </div>
</section>
```

<a id="custom"></a>

### 自定义

有时，您的设计可能需要创建一个或多个自定义形状。

首先，您需要为形状创建一个SVG文件。

/website_airproof/static/shapes/waves/01.svg

```xml
<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 1309 581">
   <path style="fill: #3AADAA;" d="..." />
</svg>
```

> **重要**
> 确保为形状使用来自默认Odoo调色板的颜色（如[上文](#website-themes-shapes-bg)所述）。

<a id="attachment"></a>

#### 附件

声明您的形状文件。

/website_airproof/data/shapes.xml

```xml
<record id="shape_waves_01" model="ir.attachment">
   <field name="name">waves_01.svg</field>
   <field name="datas" type="base64" file="website_airproof/static/shapes/waves/01.svg" />
   <field name="url">/html_editor/shape/website_airproof/waves/01.svg</field>
   <field name="public" eval="True" />
</record>
```

| 字段 | 描述 |
|---|---|
| name | 形状的名称 |
| datas | 形状的路径 |
| url | 形状在HTML编辑器中的位置。该文件由网站构建器自动复制到`/html_editor/shape/website_airproof`中。 |
| public | 使形状可供以后编辑。 |

<a id="scss"></a>

#### SCSS

定义形状的样式。

/website_airproof/static/src/scss/primary_variables.scss

```scss
$o-bg-shapes: map-merge($o-bg-shapes,
   (
      'website_airproof': (
         'waves/01': ('position': left bottom, 'size': 100% auto, 'colors': (1)),
      ),
   )
);
```

| 键 | 描述 |
|---|---|
| 文件位置 | `waves/01`对应于文件在`shapes`文件夹中的位置。 |
| position | 定义形状的位置。 |
| size | 定义形状的尺寸。 |
| colors | 定义您希望其具有的颜色c*（这将覆盖您在SVG中指定的颜色）。 |
| repeat-x | 定义形状是否水平重复。此键为可选，仅在设置为`true`时才需要定义。 |
| repeat-y | 定义形状是否垂直重复。此键为可选，仅在设置为`true`时才需要定义。 |

<a id="add-the-option"></a>

#### 添加选项

最后，通过扩展`background_shape_groups_providers`资源，将您的形状添加到网站构建器上可用的形状列表中。

/website_airproof/static/src/builder/background_shapes_option_plugin.js

```javascript
import { Plugin } from "@html_editor/plugin";
import { _t } from "@web/core/l10n/translation";
import { registry } from "@web/core/registry";

export class AirproofBackgroundShapesOptionPlugin extends Plugin {
   static id = "airproofBackgroundShapesOption";
   resources = {
      background_shape_groups_providers: () => ({
         airproof: {
            label: _t("Airproof"),
            subgroups: {
               airproof: {
                  label: _t("Airproof"),
                  shapes: {
                     "website_airproof/waves/01": {
                        selectLabel: _t("Waves 01"),
                     },
                  },
               },
            },
         },
      }),
   };
}

registry.category("website-plugins").add(
   AirproofBackgroundShapesOptionPlugin.id,
   AirproofBackgroundShapesOptionPlugin
);
```

> **注意**
> 将JavaScript文件添加到`website.website_builder_assets`资源包中，以便编辑器加载它。

<a id="use-it-into-your-pages"></a>

#### 在页面中使用它

在您的XML页面中，您可以像使用其他形状一样使用您的形状。

```xml
<section class="..." data-oe-shape-data="{'shape': 'website_airproof/waves/01', 'colors': {'c1': '#BBE1FA'}, 'flip': ['x']}">
   <div
      class="o_we_shape o_website_airproof_waves_01 o_we_flip_x"
      style="background-image: url('/html_editor/shape/website_airproof/waves/01.svg?c1=%23BBE1FA'); background-position: 100% 100%;" />
   <div class="container">
      <!-- Content -->
   </div>
</section>
```

您还可以使用`data-oe-shape-data`属性重新定义颜色，但这是可选的。

## 图像形状

图像形状是SVG文件，您可以将其作为剪贴蒙版添加到图像上。一些形状具有可自定义的颜色，一些具有动画效果。

### 标准

有大量默认图像形状可供选择。

<a id="website-themes-shapes-img-standard-use"></a>

#### 用法

形状只能应用于已在`ir.attachment`记录中事先声明的图像，因为网站构建器需要重新处理图像。简而言之，系统将原始图像注入到同时包含图像和形状的SVG文件中。

完全处理后，带形状的图像如下例所示：

```xml
<img
   src="..."
   class="img img-fluid mx-auto"
   alt="..."
   data-shape="html_builder/solid/solid_blob_2"
   data-shape-colors="#0B8EE6;;;;"
   data-mimetype="image/svg+xml"
   data-mimetype-before-conversion="image/jpeg"
   data-original-src="/website/static/src/img/snippets_demo/s_picture.jpg"
   data-file-name="s_text_image.svg"
   data-original-id="590"
   data-attachment-id="590" />
```

`img`包含不同的数据属性，允许网站构建器在再次编辑时重新处理图像：

| 属性 | 描述 |
|---|---|
| data-shape | 形状的位置 |
| data-shape-colors | 应用于形状的颜色（最多5种）（每个值，即使为空，均用分号分隔） |
| data-mimetype | 带形状图像的Mimetype |
| data-mimetype-before-conversion | 原始图像的Mimetype |
| data-original-src | 原始图像文件的路径 |
| data-file-name | 形状修改后创建的文件的名称（始终使用`.svg`扩展名，因为图像形状应用于包含形状和原始图像的SVG文件中）。 |
| data-original-id | 原始`ir.attachment`的标识符（与上传的图像相关） |
| data-attachment-id | 与带形状图像相关的`ir.attachment`的标识符。 |

**调用形状**

插入带形状的图像需要使用最少必需属性调用已处理的附件，而不仅仅是原始图像。

**以下是调用带彩色元素的形状所需的最小示例：**

```xml
<img
   src="..."
   class="img img-fluid mx-auto"
   alt="..."
   data-shape="html_builder/solid/solid_blob_2"
   data-shape-colors="#0B8EE6;;;;"
   data-format-mimetype="image/jpeg"
   data-file-name="s_text_image.svg"
   loading="lazy" />
```

当使用网站构建器手动应用形状时：

1. 原始记录被处理，`src`属性使用`base64`图像更新。
2. 保存页面后，base64图像被移动到最终SVG中（在`data-file-name`中指定）。
3. 最后，`src`属性使用以下路径结构更新：`/web/image/<attachment_id>-<attachment_checksum>/<finale_image>.svg`，并且网站构建器会生成一些数据属性（`data-original-id`、`data-attachment-id`、`data-mimetype`、`data-mimetype-before-conversion`等）。

但这里有2个问题：

1. 将最终图像转换为`base64`格式并不那么容易（因为这并不是真正的*人类可读*）。
2. 最终`ir.attachment`的`checksum`计算使用了一种算法。

无论如何，都需要外部工具，但`html_editor`模块提供了一个带有实用路由的控制器，可以混合图像形状和图像文件：

```python
@http.route([
   '/web_editor/image_shape/<string:img_key>/<module>/<path:filename>',
   '/html_editor/image_shape/<string:img_key>/<module>/<path:filename>'],
   type='http', auth="public", website=True)
```

> **另见**
> [HTML编辑器－图像形状路由](https://github.com/odoo/odoo/blob/3e47cbf5a634a48ee22c223cc2c3c6a151ad350a/addons/html_editor/controllers/main.py#L583)

关注`/html_editor`路径，它是直至Odoo 18使用的旧Web编辑器的“新名称”，并用真实数据替换占位符：

```xml
<img
   src="/html_editor/image_shape/website_airproof.img_drone_robin/html_builder/solid/solid_blob_2.svg"
   class="img img-fluid mx-auto"
   alt="..."
   data-shape="html_builder/solid/solid_blob_2"
   data-shape-colors="#0B8EE6;;;;"
   data-mimetype="image/svg+xml"
   data-mimetype-before-conversion="image/webp"
   data-original-src="website_airproof/static/src/img/content/drone-robin.webp"
   data-file-name="drone-robin.svg"
   data-original-id="560"
   data-attachment-id="560" />
```

如果形状在任何编辑之前显示默认Odoo颜色（与`data-shape-colors`中定义的内容相比），请传递与`data-shape-colors`中定义的相同的转义颜色的调色板参数：

```xml
<img
   src="/html_editor/image_shape/website_airproof.img_drone_robin/html_builder/solid/solid_blob_2.svg?c1=%230B8EE6" />
```

`The c* matches the position within the data-shape-colors:`

- `c1`与`#0B8EE6;;;;`
- `c2`与`;#0B8EE6;;;`
- 等

> **重要**
> 请记住，只要图像未使用网站构建器手动保存，它就不会作为记录存储在数据库中，**它会为每位浏览该页面的访客实时生成**。因此，它可能会影响网站的加载性能。

<a id="colors"></a>

#### 颜色

图像形状最多可包含5种颜色。由于SVG文件包含与Odoo默认调色板相关的颜色，系统能够映射文件中存在的颜色，并匹配图像的`data-shape-colors`属性中调用的颜色。

```xml
<img
   src="..."
   class="img img-fluid mx-auto"
   alt="..."
   data-shape="html_builder/solid/solid_blob_2"
   data-shape-colors="#0B8EE6;;;;"
   data-mimetype="image/svg+xml"
   data-mimetype-before-conversion="image/jpeg"
   data-original-src="/website/static/src/img/snippets_demo/s_picture.jpg"
   data-file-name="s_text_image.svg"
   data-original-id="590"
   data-attachment-id="590" />
```

在上例中，颜色`#0B8EE6`用作调色板的第一种颜色。考虑到默认调色板中的第一种颜色是`#3AADAA`，网站构建器将`#3AADAA`替换为`#0B8EE6`。

![颜色编辑](https://www.odoo.com/documentation/19.0/_images/image-shape-colors-example.jpg)

<a id="transformations-stretch"></a>

#### 变换与拉伸

一些形状可以通过变换（翻转、旋转）进行调整：

![变换和拉伸选项](https://www.odoo.com/documentation/19.0/_images/img-shape-slanted-transform.png)

```xml
<img
   src="..."
   class="img img-fluid mx-auto"
   alt="..."
   data-shape="html_builder/geometric/geo_slanted"
   data-shape-flip="xy"
   data-shape-rotate="90"
   data-aspect-ratio="1/1"
   data-mimetype="image/svg+xml"
   data-mimetype-before-conversion="image/jpeg"
   data-original-src="/website/static/src/img/snippets_demo/s_picture.jpg"
   data-file-name="s_text_image.svg"
   data-original-id="590"
   data-attachment-id="590" />
```

| 属性 | 描述 |
|---|---|
| data-shape-flip | 沿x轴（`x`）、y轴（`y`）或两者（`xy`）翻转形状。 |
| data-shape-rotate | 将形状旋转90度（`90`、`180`、`270`）。 |
| data-aspect-ratio | 将形状拉伸至图像比例：`1/1`（默认情况下，图像填充形状）或`0/0`（启用拉伸选项，形状适应图像纵横比） |

<a id="animation"></a>

#### 动画

一些形状具有动画效果，可以调整其速度：

![动画图像形状的速度选项](https://www.odoo.com/documentation/19.0/_images/img-shape-speed.png)

```xml
<img
   src="..."
   class="img img-fluid mx-auto"
   alt="..."
   data-shape="html_builder/geometric/geo_square_1"
   data-shape-animation-speed="2"
   data-mimetype="image/svg+xml"
   data-mimetype-before-conversion="image/jpeg"
   data-original-src="/website/static/src/img/snippets_demo/s_picture.jpg"
   data-file-name="s_text_image.svg"
   data-original-id="590"
   data-attachment-id="590" />
```

| 属性 | 描述 |
|---|---|
| data-shape-animation-speed | 动画速度（范围从`-2`到`2`，步长为`0.1`） |

### 自定义

自定义图像形状的创建非常简单，依赖于2个步骤：

1. 创建具有特定结构的SVG文件
2. 将自定义形状添加到列表

<a id="create-the-svg"></a>

#### 创建SVG

首先，为您的图像形状创建一个SVG文件。

/website_airproof/static/image_shapes/duo/01.svg

```xml
<svg xmlns="http://www.w3.org/2000/svg"
   xmlns:xlink="http://www.w3.org/1999/xlink"
   width="800"
   height="800">
   <defs>
      <!-- Mask -->
      <clipPath id="clip-path" clipPathUnits="objectBoundingBox">
         <use xlink:href="#filterPath" fill="none" />
      </clipPath>
      <!-- Vector used in the mask definition (Clip-path) -->
      <path id="filterPath" d="M0.325,0.75H0.125c-0.069,0-0.125-0.056-0.125-0.125V0.125C0,0.056,
      0.056,0,0.125,0h0.2c0.069,0,0.125,0.056,0.125,0.125v0.5c0,0.069-0.056,0.125-0.125,0.125ZM1,
      0.875v-0.5c0-0.069-0.056-0.125-0.125-0.125h-0.2c-0.069,0-0.125,0.056-0.125,0.125v0.5c0,
      0.069,0.056,0.125,0.125,0.125h0.2c0.069,0,0.125-0.056,0.125-0.125Z" />
   </defs>

   <!-- Other decorative element around (not used as a mask) -->
   <svg viewBox="0 0 1 1" preserveAspectRatio="none">
      <rect x="0.494"
         y="0.325"
         width="0.0125"
         height="0.35"
         rx="0.00625"
         ry="0.00625"
         fill="#7C6576" />
   </svg>

   <!-- Preview of the Path declared in the <defs> -->
   <svg viewBox="0 0 1 1" id="preview" preserveAspectRatio="none">
      <use xlink:href="#filterPath" fill="darkgrey" />
   </svg>

   <!-- Future image that on wich the mask is applied -->
   <image xlink:href="" clip-path="url(#clip-path)">
      <!-- Compatibility hack (Safari, Firefox) for non-animated shapes -->
      <animateMotion dur="1ms" repeatCount="indefinite" />
   </image>
</svg>
```

SVG文件可以在任何矢量编辑软件中创建，但需要进行一些调整才能与网站构建器正常配合。让我们分解上面的示例。

**主SVG**

图像形状被包裹在单个主SVG对象中，具有以像素为单位的显式`width`和`height`属性：

```xml
<svg
   xmlns="http://www.w3.org/2000/svg"
   xmlns:xlink="http://www.w3.org/1999/xlink"
   width="800"
   height="800">
   ...
</svg>
```

**蒙版**

蒙版在`<defs>`标签中定义，以便可重用（即使并未重用）。它由2个元素组成：`clip-path`和矢量（在我们的形状中为`path`）。在此步骤中，设置在`defs`中的内容不会显示。

```xml
<defs>
   <!-- Mask -->
   <clipPath id="clip-path" clipPathUnits="objectBoundingBox">
      <use xlink:href="#filterPath" fill="none" />
   </clipPath>
   <!-- Vector used in the mask definition (Clip-path) -->
   <path id="filterPath" d="M0.325,0.75H0.125c-0.069,0-0.125-0.056-0.125-0.125V0.125C0,0.056,
   0.056,0,0.125,0h0.2c0.069,0,0.125,0.056,0.125,0.125v0.5c0,0.069-0.056,0.125-0.125,0.125ZM1,
   0.875v-0.5c0-0.069-0.056-0.125-0.125-0.125h-0.2c-0.069,0-0.125,0.056-0.125,0.125v0.5c0,
   0.069,0.056,0.125,0.125,0.125h0.2c0.069,0,0.125-0.056,0.125-0.125Z" />
</defs>
```

**附加装饰**

如果形状包含任何其他装饰元素，它们将设置在主SVG中但在`defs`之外

```xml
<svg viewBox="0 0 1 1" preserveAspectRatio="none">
   <rect
      x="0.494"
      y="0.325"
      width="0.0125"
      height="0.35"
      rx="0.00625"
      ry="0.00625"
      fill="#7C6576" />
</svg>
```

主SVG具有以像素表示的`width`和`height`属性（在此示例中为800），但viewBox始终标准化为0到1之间的值。由于SVG是可缩放格式，它确保图像无论呈现尺寸如何都清晰。

此装饰具有可使用网站构建器编辑的`fill`颜色：

![颜色编辑](https://www.odoo.com/documentation/19.0/_images/img-shape-colors.png)

> **重要**
> 不要忘记使用来自Odoo默认调色板的颜色，以使其可通过网站构建器编辑（如[上文](#website-themes-shapes-bg)所述）。

**预览**

然后通过引用之前设置的`ìd`（`filterPath`）在“预览”中呈现蒙版：

```xml
<svg viewBox="0 0 1 1" id="preview" preserveAspectRatio="none">
   <use xlink:href="#filterPath" fill="darkgrey" />
</svg>
```

**图像**

最后，添加带有`clip-path`引用的`image`标签。它将接收您未来的图像（`base64`格式）。

```xml
<image xlink:href="" clip-path="url(#clip-path)">
   <!-- Compatibility hack (Safari, Firefox) for non-animated shapes -->
   <animateMotion dur="1ms" repeatCount="indefinite" />
</image>
```

欢迎在浏览器中[运行此工具](https://github.com/odoo/odoo/blob/19.0/addons/html_builder/static/image_shapes/convert-to-percentages.html)，将源SVG文件转换为与图像形状兼容的文件。

<a id="add-it-to-the-list"></a>

#### 将其添加到列表

最后，将自定义形状添加到列表：

/website_airproof/static/src/website_builder/image_shapes_option_plugin.js

```javascript
import { Plugin } from "@html_editor/plugin";
import { _t } from "@web/core/l10n/translation";
import { registry } from "@web/core/registry";
export class AirproofImageShapesOptionPlugin extends Plugin {
   static id = "airproofImageShapesOption";
   resources = {
      image_shape_groups_providers: () => ({
         airproof: {
            label: _t("Airproof"),
            subgroups: {
               airproof_duo: {
                  label: _t("Duo"),
                  shapes: {
                     "website_airproof/duo/01": {
                        selectLabel: _t("Duo 01"),
                        transform: true,
                        togglableRatio: true,
                     },
                  },
               },
            },
         },
      }),
   };
}

registry.category("website-plugins").add(
   AirproofImageShapesOptionPlugin.id,
   AirproofImageShapesOptionPlugin
);
```

| 属性 | 描述 |
|---|---|
| selectLabel | 在列表中显示的形状的名称 |
| transform | 显示／隐藏变换选项（垂直和水平镜像、向左和向右旋转）。 |
| togglableRatio | 显示／隐藏拉伸选项。 |
| animated | 指示形状是否包含一些动画 |
| imgSize | 设置用于设备的图像比例（例如：`0.46:1`） |

![变换和拉伸选项](https://www.odoo.com/documentation/19.0/_images/img-shape-transform-ratio.png)

变换和拉伸选项

<a id="website-themes-shapes-img-custom-use"></a>

#### 在页面中使用它

自定义图像形状现在可以应用于图像，例如，在您的静态页面中：

```xml
<img
   src="/html_editor/image_shape/website_airproof.img_drone_robin/website_airproof/duo/01.svg?c2=%230B8EE6"
   class="img img-fluid mx-auto"
   alt="..."
   data-shape="website_airproof/duo/01"
   data-shape-colors=";#0B8EE6;;;"
   data-format-mimetype="image/webp"
   data-file-name="drone-robin.svg"
   loading="lazy" />
```

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/howtos/website_themes/shapes.html
