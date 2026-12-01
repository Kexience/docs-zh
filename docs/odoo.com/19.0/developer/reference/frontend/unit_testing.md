---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/frontend/unit_testing.html
source_hash: sha256:76a331db1d1212dcafdd66c31488f94adc7908f2d032fef1e989b9fd966693eb
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# JavaScript单元测试

编写单元测试与编写代码本身同样重要：它有助于确保代码按照给定的规范编写，并在其演进过程中保持正确。

<a id="testing-framework"></a>

## 测试框架

测试代码始于测试框架。该框架提供了一层抽象，使人们能够以简单高效的方式编写测试。它还提供了一组工具来运行测试、进行断言并报告结果。

Odoo开发者使用名为HOOT的自研测试框架。使用自定义框架的主要原因是它允许我们根据需求对其进行扩展（标签系统、全局对象的模拟等）。

在该框架之上，我们构建了一组工具来帮助我们为网页客户端编写测试（`web_test_helpers`），以及一个用于模拟服务器端的模拟服务器（`mock_server`）。

您可以在下方找到指向这些各部分参考的链接，以及一个充满编写测试示例和最佳实践的章节。

<a id="setup"></a>

## 设置

在学习如何编写测试之前，最好先从基础开始。以下步骤将确保您的测试文件能被测试运行器正确拾取。

请注意，在现有的附加模块中，由于正确的文件夹结构和资源包可能已经设置好，因此可以跳过其中大多数步骤。

1. 在正确的**位置**编写文件：
   > 所有JavaScript测试文件都应放在相关附加模块的`/static/tests`文件夹下（例如`/web/static/tests/env.test.js`）。
2. 使用正确的**名称**：
   > 测试文件必须以`.test.js`结尾。这不仅是一种约定，更是测试文件能被运行器拾取的要求。所有其他JavaScript文件将被解释为生产代码（即待测试的代码），或测试辅助文件（例如[web_test_helpers](https://github.com/odoo/odoo/blob/19.0/addons/web/static/tests/web_test_helpers.js)）。
   >
   > > **注意**
   > > 需要注意的是，`.hoot.js`文件是一个例外，它们不被视为测试文件，而是被视为整个测试运行的全局模块，而其他JavaScript模块会为每个测试套件重新创建。由于这些模块的同一实例将在整个测试运行期间运行，它们遵循严格的约束，例如受限的导入，或高级的内存管理技术，以确保没有副作用影响测试。
3. 在正确的**包**中调用文件：
   > 添加在正确文件夹中的测试文件，必须包含在`web.assets_unit_tests`包中。为了便于使用，可以使用通配符语法来导入所有测试和测试辅助文件：
   >
   > ```python
# Unit test files
'web.assets_unit_tests': [
    'my_addon/static/tests/**/*',
],
```
4. 前往正确的**网址**：
   > 要运行测试，您可以前往`/web/tests`网址。
   >
   > 此页面可以通过**调试菜单‣运行单元测试访问。

<a id="writing-tests"></a>

## 编写测试

创建并包含测试文件后，就可以编写测试了。您可以参考以下文档章节来了解测试框架。

- [HOOT](./unit_testing/hoot.md)
- [Web测试辅助工具](./unit_testing/web_helpers.md)
- [模拟服务器](./unit_testing/mock_server.md)

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/frontend/unit_testing.html
