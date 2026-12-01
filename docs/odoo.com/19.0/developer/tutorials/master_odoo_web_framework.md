---
source_url: https://www.odoo.com/documentation/19.0/developer/tutorials/master_odoo_web_framework.html
source_hash: sha256:d05ddc0a8d81759bad0964679e3e62fe764762cf6bfab0dfe14ef359e58f509c
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 掌握Web框架

> **危险**
> 本教程已过时。

- [第1章：构建点击游戏](./master_odoo_web_framework/01_build_clicker_game.md)
- [第2章：创建图库视图](./master_odoo_web_framework/02_create_gallery_view.md)
- [第3章：自定义看板视图](./master_odoo_web_framework/03_customize_kanban_view.md)

本教程专为已完成[探索Web框架](./discover_js_framework.md)教程并希望加深对Web框架了解的人员而设计。它由四个独立项目组成，每个项目侧重于Odoo的不同功能。

> **注意**
> 这些章节中的每一章都可以独立完成，按任意顺序进行。另外，请注意，其中一些章节涵盖了大量内容，因此可能会相当长。

第一个项目是关于构建[点击游戏](https://en.wikipedia.org/wiki/Incremental_game)。在开发过程中，你将学习Web框架的各个方面：systray、命令面板、对话框、通知、自定义现有组件等等。

第二个项目侧重于一类重要的组件：字段。字段组件表示一条记录的某个字段的值，它们出现在Web客户端的许多地方：显然在表单视图中会出现，但在看板和列表视图中也会出现，甚至可以单独使用，无需视图。由于它们的重要性，学习如何创建和操作此类组件是很有意义的。

在Web框架的语境中，视图通常是指表示一条或多条记录的组件的javascript实现，具体取决于某个描述（`ir.ui.view`）。此类组件实际上相当复杂，通常需要各种子系统（渲染器、模型、控制器、arch解析器，…）。在第3章中，我们将从零开始创建一个新视图来表示图像列表。

最后，第4章中的最后一个项目是关于通过在其左侧添加搜索面板来自定义现有视图（看板视图）。了解如何利用现有代码并对其进行修改以满足我们的需求是很有趣的。此外，这是一个实际的项目，将涉及在使用Odoo时出现的许多常见问题。

<a id="setup"></a>

## 设置

1. 克隆[Odoo官方教程仓库](https://github.com/odoo/tutorials)并切换到分支`19.0`。
2. 将克隆的仓库添加到你的[`--addons-path`](../reference/cli.md#cmdoption-odoo-bin-addons-path)中。
3. 启动新的Odoo数据库，并为你想要学习的每一章安装模块：`awesome_clicker`（第1章）、`awesome_fields`（第2章）、`awesome_gallery`（第3章）或`awesome_kanban`（第4章）。

<a id="content"></a>

## 内容

- [第1章：构建点击游戏](./master_odoo_web_framework/01_build_clicker_game.md)
- [第2章：创建图库视图](./master_odoo_web_framework/02_create_gallery_view.md)
- [第3章：自定义看板视图](./master_odoo_web_framework/03_customize_kanban_view.md)

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/tutorials/master_odoo_web_framework.html
