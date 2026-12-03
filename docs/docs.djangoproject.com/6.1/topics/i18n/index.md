---
source_url: https://docs.djangoproject.com/en/6.1/topics/i18n/
source_hash: sha256:1faaae190b7715315e4e8cfeae72c75857751cad07909a784cfe9de8d02d3217
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 国际化和本地化

## 概览

国际化和本地化的目标是让单个 Web 应用能够以适合受众的语言和格式提供内容。

Django 完全支持[文本翻译](translation/index.md)、[日期、时间和数字的格式化](formatting/index.md)以及[时区](timezones/index.md)。

本质上，Django 做两件事：

- 它让开发者和模板作者能够指明应用中的哪些部分应当为本地语言和文化进行翻译或格式化。
- 它使用这些钩子，根据特定用户的偏好为它们本地化 Web 应用。

翻译取决于目标语言，而格式化通常取决于目标国家。这些信息由浏览器在 `Accept-Language` 请求头中提供。然而，时区并不容易获得。

## 定义

“国际化”和“本地化”这两个词常常引起困惑；这里给出一个简化的定义：

**国际化**

为本地化准备软件。通常由开发者完成。

**本地化**

编写翻译和本地格式。通常由译者完成。

更多细节可以在 [W3C Web 国际化常见问题](https://www.w3.org/International/questions/qa-i18n)、[维基百科条目](https://en.wikipedia.org/wiki/Internationalization_and_localization)或 [GNU gettext 文档](https://www.gnu.org/software/gettext/manual/gettext.html#Concepts)中找到。

> **警告**
>
> 翻译由 [`USE_I18N`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-USE_I18N) 配置项控制。不过，它涉及国际化和本地化。这个配置项的名称是 Django 历史遗留的不幸结果。

以下是一些其他术语，有助于我们处理一门通用语言：

**locale 名称**

locale 名称，要么是形如 `ll` 的语言规格，要么是形如 `ll_CC` 的语言与国家组合规格。示例：`it`、`de_AT`、`es`、`pt_BR`、`sr_Latn`。语言部分始终为小写。国家部分如果超过 2 个字符，则采用首字母大写形式，否则为大写。分隔符是下划线。

**语言代码**

表示一门语言的名称。浏览器使用这种格式在 `Accept-Language` HTTP 请求头中发送它们所接受的语言名称。示例：`it`、`de-at`、`es`、`pt-br`。语言代码通常用小写表示，但 HTTP `Accept-Language` 请求头不区分大小写。分隔符是连字符。

**消息文件**

消息文件是一种纯文本文件，表示单一语言，包含所有可用的[翻译字符串](#term-translation-string)以及它们在给定语言中应当如何表示。消息文件的扩展名为 `.po`。

**翻译字符串**

可以被翻译的字面量。

**格式文件**

格式文件是一个 Python 模块，为给定的 locale 定义数据格式。
