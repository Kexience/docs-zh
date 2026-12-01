---
source_url: https://www.odoo.com/documentation/19.0/developer/tutorials/website_theme.html
source_hash: sha256:506ad1fc30f877d6764ca9a19c91c3b0707e4b0ec16a0f81d596cb320230d1da
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 构建网站主题

首先，您必须已[在本地安装Odoo](https://www.odoo.com/documentation/19.0/administration/on_premise/source.html)。您还需要掌握以下方面的一些知识：

- XML
- JavaScript（非必需）
- Bootstrap 5.3
- SCSS
- QWeb（Odoo自有的模板系统）
- OWL（JavaScript框架，非必需）

![Airproof主页。](https://www.odoo.com/documentation/19.0/_images/airproof-home.png)

README.md

Airproof模块

在本教程中，您将找到指向[操作指南：网站主题](../howtos/website_themes.md)文档各部分的“另请参阅”小节。请每次务必认真阅读该文档！有了它，您将找到每个练习的解决方案。

准备好了吗？让我们开始吧！

- [第1章——主题](#)
  - [设置](./website_theme/01_theming.md#setup)
  - [构建您的模块结构](./website_theme/01_theming.md#build-your-module-structure)
  - [声明Odoo变量](./website_theme/01_theming.md#declare-odoo-variables)
  - [声明Bootstrap变量](./website_theme/01_theming.md#declare-bootstrap-variables)
  - [定义预设](./website_theme/01_theming.md#define-presets)
- [第2章——构建您的网站](#)
  - [创建页面](./website_theme/02_build_website.md#create-a-page)
  - [添加媒体](./website_theme/02_build_website.md#add-a-media)
  - [添加构建块](./website_theme/02_build_website.md#add-building-blocks)
  - [导航](./website_theme/02_build_website.md#navigation)
- [第3章——定制，第一部分](#)
  - [添加自定义SCSS](./website_theme/03_customisation_part1.md#add-custom-scss)
  - [添加自定义JS](./website_theme/03_customisation_part1.md#add-custom-js)
  - [创建自定义页眉](./website_theme/03_customisation_part1.md#create-a-custom-header)
  - [创建自定义页脚](./website_theme/03_customisation_part1.md#create-a-custom-footer)
  - [创建您的自定义构建块](./website_theme/03_customisation_part1.md#create-your-custom-building-blocks)
  - [创建新的动态片段模板](./website_theme/03_customisation_part1.md#create-a-new-dynamic-snippets-template)
- [第4章——定制，第二部分](#)
  - [创建自定义背景形状](./website_theme/04_customisation_part2.md#create-a-custom-background-shape)
  - [创建自定义图片形状](./website_theme/04_customisation_part2.md#create-a-custom-image-shape)
  - [创建自定义渐变](./website_theme/04_customisation_part2.md#create-a-custom-gradient)
  - [动画](./website_theme/04_customisation_part2.md#animations)
  - [表单](./website_theme/04_customisation_part2.md#forms)
  - [创建页面模板](./website_theme/04_customisation_part2.md#create-a-page-template)
- [第5章——动态模板](#)
  - [调整商店模板](./website_theme/05_dynamic_templates.md#adapt-the-shop-template)
  - [调整产品页面模板](./website_theme/05_dynamic_templates.md#adapt-the-product-page-template)
- [第6章——上线](#)
  - [翻译](./website_theme/06_going_live.md#translations)
  - [模块导入](./website_theme/06_going_live.md#module-import)
  - [结论](./website_theme/06_going_live.md#conclusion)

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/tutorials/website_theme.html
