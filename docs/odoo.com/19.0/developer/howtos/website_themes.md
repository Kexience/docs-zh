---
source_url: https://www.odoo.com/documentation/19.0/developer/howtos/website_themes.html
source_hash: sha256:47cb7b043b53f0ac1f68aa86e99b09b42baaf70da77903a8f67e2616c72a3a39
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 网站主题

![“网页设计”的艺术插图](https://www.odoo.com/documentation/19.0/_images/web-design.png)

Odoo网站构建器是一款出色的工具，可用于创建与其他Odoo应用完全集成的网站。使用主题的选项和构建块非常简单，可让您按照您想要的方式个性化您的网络形象。但是，您可以更进一步。

在本文档中，您将学习在不触碰Odoo核心文件的情况下完全自定义您的网站，并以此方式保留网站构建器的编辑选项。

本文档中汇编的信息基于我们过去的经验——既有失败也有成功。我们邀请您以此为基础构建您自己的网站，并根据您的需求进行调整。

- [设置](#)
  - [安装](./website_themes/setup.md#install)
  - [数据库](./website_themes/setup.md#databases)
  - [入门](./website_themes/setup.md#getting-started)
- [主题定制](#)
  - [主题模块](./website_themes/theming.md#theme-module)
  - [默认选项](./website_themes/theming.md#default-options)
  - [资源](./website_themes/theming.md#assets)
- [布局](#)
  - [默认](./website_themes/layout.md#default)
  - [XPath](./website_themes/layout.md#xpath)
  - [QWeb](./website_themes/layout.md#qweb)
  - [自定义字段](./website_themes/layout.md#custom-fields)
  - [背景](./website_themes/layout.md#background)
  - [页眉](./website_themes/layout.md#header)
  - [页脚](./website_themes/layout.md#footer)
  - [版权](./website_themes/layout.md#copyright)
  - [放置区](./website_themes/layout.md#drop-zone)
  - [响应式](./website_themes/layout.md#responsive)
- [导航](#)
  - [默认](./website_themes/navigation.md#default)
  - [菜单项](./website_themes/navigation.md#menu-item)
  - [下拉菜单](./website_themes/navigation.md#dropdown-menu)
  - [巨型菜单](./website_themes/navigation.md#mega-menu)
- [页面](#)
  - [默认页面](./website_themes/pages.md#default-pages)
  - [主题页面](./website_themes/pages.md#theme-pages)
- [媒体](#)
  - [图片](./website_themes/media.md#images)
  - [视频](./website_themes/media.md#videos)
  - [图标](./website_themes/media.md#icons)
- [构建块](#)
  - [文件结构](./website_themes/building_blocks.md#file-structure)
  - [布局](./website_themes/building_blocks.md#layout)
  - [兼容性系统](./website_themes/building_blocks.md#compatibility-system)
  - [自定义片段](./website_themes/building_blocks.md#custom-snippet)
- [形状](#)
  - [背景形状](./website_themes/shapes.md#background-shapes)
  - [图片形状](./website_themes/shapes.md#image-shapes)
- [渐变](#)
  - [标准](./website_themes/gradients.md#standard)
  - [自定义](./website_themes/gradients.md#custom)
- [动画](#)
  - [出现时](./website_themes/animations.md#on-appearance)
  - [滚动时](./website_themes/animations.md#on-scroll)
  - [悬停时](./website_themes/animations.md#on-hover)
- [表单](#)
  - [默认表单](./website_themes/forms.md#default-form)
  - [动作](./website_themes/forms.md#actions)
  - [成功](./website_themes/forms.md#success)
- [翻译](#)
  - [前端](./website_themes/translations.md#frontend)
  - [后端](./website_themes/translations.md#backend)
  - [导出](./website_themes/translations.md#export)
  - [PO文件](./website_themes/translations.md#po-file)
  - [导入](./website_themes/translations.md#import)
- [上线](#)
  - [模块导入](./website_themes/going_live.md#module-import)
  - [接下来是什么？](./website_themes/going_live.md#what-s-next)

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/howtos/website_themes.html
