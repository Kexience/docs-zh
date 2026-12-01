---
source_url: https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/15_final_word.html
source_hash: sha256:411fbf0d4c3d1aa21aba145fbbabd758c7f05b32f486b5ef09af8107e4f4478c
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 第15章：结语

<a id="coding-guidelines"></a>

## 编码规范

我们将开始重构代码，以符合Odoo编码规范。这些规范旨在提高Odoo应用代码的质量。

**参考**：您可以在[编码规范](https://www.odoo.com/documentation/19.0/contributing/development/coding_guidelines.html)中找到Odoo编码规范。

> **练习**
> 完善您的代码。
>
> 重构您的代码以遵守编码规范。不要忘记运行您的linter，并遵守模块结构、变量名、方法命名约定、模型属性顺序和xml标识。

<a id="test-on-the-runbot"></a>

## 在runbot上测试

Odoo有自己的CI服务器，名为[runbot](https://runbot.odoo.com/)。所有提交、分支和PR都将经过测试，以避免回归或破坏稳定版本。所有通过测试的运行都会连同演示数据一起部署在各自的服务器上。

> **练习**
> 体验runbot。
>
> 请随时访问runbot网站并打开Odoo的最新稳定版本，以查看所有可用的应用和功能。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/15_final_word.html
