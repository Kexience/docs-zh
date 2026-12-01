---
source_url: https://www.odoo.com/documentation/19.0/developer/howtos/website_themes/translations.html
source_hash: sha256:c7307385b3e8c853dc7b8c13cc260bb0b7720557478eccd3a6f726df758d59b5
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

<a id="translations"></a>

# 翻译

使用Odoo，您可以将网站翻译成不同语言。

在本章中，您将学习如何：

- 翻译模块的内容。
- 导入和导出翻译。
- 将翻译集成到模块。

## 前端

要使用网站构建器翻译页面，请前往您的网站并点击语言选择器以切换到该语言。如果您的网站从未被翻译为目标语言，请点击添加语言…，在弹出窗口中选择该语言，然后点击添加。

点击翻译开始翻译。根据语言的不同，部分文本会自动翻译并以绿色突出显示，而所有需要手动翻译的内容则以黄色突出显示。

![翻译按钮](https://www.odoo.com/documentation/19.0/_images/translate-button.png)

但是，您必须了解通过网站构建器翻译内容时底层发生了什么。

<a id="default-pages"></a>

### 默认页面

网站安装后，Odoo会创建一个基础视图。如果您使用构建器编辑页面，将创建一个重复视图，您的所有修改都将保存到该视图中（翻译也是如此）。唯一的例外是首页（默认情况下，Odoo甚至在您编辑任何内容之前就会创建基础视图和重复视图）。

![翻译重复页面](https://www.odoo.com/documentation/19.0/_images/translations-page.png)

我们建议您非常注意进行翻译或源语言修改的顺序，无论您是通过网站构建器创建页面，还是通过带有记录的源代码创建页面。请注意，对源语言的每一次修改（`Edit master`）都会断开源语言与现有翻译之间的链接。换句话说，如果您编辑源语言，则必须重新创建翻译。

### 可翻译字符串

<a id="t-att-t-attf"></a>

#### t-att- / t-attf-

如果您要设置可翻译字符串，请尽可能优先使用`t-attf-`，而不是`t-att-`。

**示例**

要编写“Hello *username*”，您可以采用以下方式：

```xml
<div t-attf-title="Hello #{user.name}" />
```

> **警告**
> 您也可以使用如下例所示的`t-att-title`实现相同的结果。但是，该结果不会被原生视为可翻译字符串：
>
> ```xml
<div t-att-title="'Hello' + user.name" />
```

<a id="exception-t-value-t-valuef"></a>

#### 例外：t-value / t-valuef

`t-value`和`t-valuef`有些不同。它们都不是显式可翻译的，因此您可以编写如下内容：

```xml
<t t-set="additional_title">My Page Title Shown in the Browser Tab</t>
```

由于我们正在编写XML上下文，位于两个XML标签之间的文本是可翻译的。

<a id="mixing-translatable-and-non-translatable"></a>

#### 混合可翻译和不可翻译内容

在只需要在唯一一处设置可翻译文本的情况下：

```xml
<t t-set="label">Foo</t>
```

然后我们需要在不同位置调用它：

```xml
<div t-att-title="label" />
...
<nav t-att-title="label" />
```

在这里，我们只是将可翻译内容调用到不可翻译的属性（`t-att-title`）中。因此，`t-att-title`不可翻译，但所转换的变量是可翻译的。

<a id="t-call"></a>

#### t-call

由于可以将参数传递给`t-call`，因此可以调用`*.translate`函数使其值可翻译。

```xml
<t t-call="website.layout" additional_title.translate="My Page" />
```

> **另见**
> [设置t-call的参数](./layout.md#website-themes-layout-qweb)

<a id="backend"></a>

## 后端

直接从后端翻译页面允许您同时翻译多种语言。为此，请前往设置‣技术‣用户界面：视图，搜索要翻译的页面的名称，然后点击编辑翻译按钮。

![编辑翻译](https://www.odoo.com/documentation/19.0/_images/edit-translations.png)

<a id="export"></a>

## 导出

翻译完成后，您需要导出翻译以将其集成到模块中。要一次性导出所有内容，请打开数据库，激活[开发者模式](https://www.odoo.com/documentation/19.0/applications/general/developer_mode.html#developer-mode)，然后前往设置‣翻译‣导出翻译。选择您翻译的语言，在文件格式下选择*PO文件*，并将*website_airproof*作为要导出的应用。

下载该文件并将其移动到`i18n`文件夹。如果需要，您之后可以手动编辑`.po`文件。

<a id="po-file"></a>

## PO文件

您可以通过编辑`.po`文件或自行创建该文件来直接翻译。查看[翻译模块文档](../translations.md)以编写翻译。

<a id="id1"></a>

`/website_airproof/i18n/fr_BE.po`

```po
#. module: website_airproof
#: model_terms:ir.ui.view,arch_db:website_airproof.s_custom_snippet
msgid "..."
msgstr "..."
```

<a id="import"></a>

## 导入

要将翻译文件导入Odoo，请前往设置‣翻译‣导入翻译并上传它们。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/howtos/website_themes/translations.html
