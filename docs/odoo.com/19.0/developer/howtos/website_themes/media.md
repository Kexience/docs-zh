---
source_url: https://www.odoo.com/documentation/19.0/developer/howtos/website_themes/media.html
source_hash: sha256:89117963abb8f46455bd019ad515afb53de736d036061b8db64dbb1325025d94
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 媒体

在本章中，我们将了解如何在Odoo中包含媒体元素，例如图片、视频或图标。

## 图片

在数据库中记录图片，并在您的设计／代码中稍后使用它们。它们还将通过*媒体对话框*提供给最终用户。

![媒体窗口](https://www.odoo.com/documentation/19.0/_images/media-window.png)

网站构建器支持以下图片文件格式：JPG、GIF、PNG和SVG。

> **警告**
> 网站构建器提供的某些选项仅适用于已注册到记录中的媒体。如果您使用指向模块文件夹的相对路径直接添加图片，您可能看不到某些选项。

<a id="declaration"></a>

### 声明

要在代码中使用图片并将其包含在构建器的图库中（以便客户可以重复使用它们），请按如下方式声明它们：

<a id="id1"></a>

/website_airproof/data/images.xml

```xml
<record id="img_about_01" model="ir.attachment">
   <field name="name">About Image 01</field>
   <field name="datas" type="base64" file="website_airproof/static/src/img/content/img_about_01.jpg" />
   <field name="res_model">ir.ui.view</field>
   <field name="public" eval="True" />
</record>
```

| 字段 | 描述 |
|---|---|
| id | 用于在代码中使用的图片名称 |
| name | 图片的描述性名称 |
| datas | 图片的位置 |

<a id="use"></a>

### 使用

<a id="regular-images"></a>

#### 常规图片

在您的xml模板中，按如下方式调用您的图片：

```xml
<img src="/web/image/website_airproof.img_about_01" alt="" />
```

`img_about_01`是您为图片指定的id。

<a id="background-images"></a>

#### 背景图片

```xml
<section style="background-image: url('/web/image/website_airproof.img_about_01');">
   <!-- Content -->
</section>
```

<a id="company-logo"></a>

#### 公司徽标

对于公司徽标，用法略有不同。首先在`website.xml`文件中声明它，然后使用正确的模板调用它。例如，要在页眉内调用，我们将使用`<t t-call="website.placeholder_header_brand">`。

<a id="id2"></a>

/website_airproof/data/images.xml

```xml
<record id="website.default_website" model="website">
   <field name="logo" type="base64" file="website_airproof/static/src/img/content/logo.png" />
</record>
```

> **注意**
> 您可以在[此处](./theming.md#theming-module-website)找到有关公司徽标设置和全局网站设置预设的更多信息。

为确保图片不会拖慢网页速度且不会占用过多空间，请尽量遵守以下几点：

- **重量**：<200Kb。
- **尺寸**：如无必要，不超过1500px。
- **扩展名**：使用svg或jpg、png或gif。
- **名称**：无空格、重音符号或特殊字符，并用短横线分隔单词。尽可能使用相关的词语。
- 大于1920px的图片将被网站构建器大幅压缩。如果<1920px，它们将保持不变。

<a id="videos"></a>

## 视频

将视频添加为背景。

```xml
<section class="o_background_video" data-bg-video-src="...">
   <!-- Content -->
</section>
```

| 属性 | 描述 |
|---|---|
| data-bg-video-src | 视频网址。 |

将视频添加为内容。

```xml
<div class="media_iframe_video" data-oe-expression="...">
   <div class="css_editable_mode_display" />
   <div class="media_iframe_video_size" contenteditable="false" />
   <iframe
      src="..."
      frameborder="0"
      contenteditable="false"
      allowfullscreen="allowfullscreen" />
</div>
```

| 属性 | 描述 |
|---|---|
| data-oe-expression | 视频网址。 |
| src | 视频网址。 |

<a id="icons"></a>

## 图标

默认情况下，网站构建器中包含Font Awesome图标库。您可以使用CSS前缀`fa`和图标名称将图标放置在任何位置。Font Awesome旨在与内联元素一起使用。为简洁起见，您可以使用`<i>`标签，但使用`<span>`在语义上更正确。

```xml
<span class="fa fa-picture-o" />
```

> **另见**
> [Font Awesome v4图标](https://fontawesome.com/v4/icons/)

启用网站构建器样式选项。

```xml
<span class="fa fa-2x fa-picture-o rounded-circle" />
```

增大图标尺寸（fa-2x、fa-3x、fa-4x或fa-5x类）。

```xml
<span class="fa fa-2x fa-picture-o" />
```

![图标选项](https://www.odoo.com/documentation/19.0/_images/icon-options.png)

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/howtos/website_themes/media.html
