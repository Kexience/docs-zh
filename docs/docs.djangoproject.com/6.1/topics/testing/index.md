---
source_url: https://docs.djangoproject.com/en/6.1/topics/testing/
source_hash: sha256:b3870d161f53bce10c8ec1c549e5e50566d7c7b0a3244a006167c479cd4ed56e
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 在 Django 中进行测试

对现代 Web 开发者来说，自动化测试是一款极其有用的消灭 bug 的工具。你可以用一组测试 —— 一个**测试套件** —— 来解决或避免许多问题：

- 在编写新代码时，你可以用测试来验证代码是否按预期工作。
- 在重构或修改旧代码时，你可以用测试来确保你的改动没有意外影响应用的行为。

测试 Web 应用是一项复杂的任务，因为 Web 应用由多层逻辑组成 —— 从 HTTP 层的请求处理，到表单的校验和处理，再到模板渲染。借助 Django 的测试执行框架和各种实用工具，你可以模拟请求、插入测试数据、检查应用的输出，并总体验证代码在做它该做的事。

在 Django 中编写测试的首选方式是使用 Python 标准库内置的 [`unittest`](https://docs.python.org/3/library/unittest.html#module-unittest) 模块。这在 [编写并运行测试](overview/index.md) 文档中有详细介绍。

你也可以使用任何*其他* Python 测试框架；Django 为此类集成提供了 API 和工具。它们描述在 [高级测试主题](advanced/index.md) 的 [使用不同的测试框架](advanced/index.md#other-testing-frameworks) 一节中。

> **有社区维护的解决方案！**
>
> Django 拥有活跃的生态。[社区生态](https://www.djangoproject.com/community/ecosystem/#testing-fixtures) 页面上有测试和夹具（fixture）相关的解决方案。Django Packages 的 [测试工具列表](https://djangopackages.org/grids/g/testing/) 还有更多选择！

- 编写并运行测试
- 测试工具
- 高级测试主题
