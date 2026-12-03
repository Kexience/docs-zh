---
source_url: https://docs.djangoproject.com/en/6.1/internals/contributing/localizing/
source_hash: sha256:f5841b4f32d6cada26bafa14bd29132f50876d00ec10d13b4afba59ed47ef77e
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 本地化 Django

Django 的许多部分，例如管理站点和验证错误消息，都做了国际化。这意味着它们会根据每个用户的语言或国家显示不同的内容。为此，Django 使用的是与 Django 应用相同的国际化与本地化基础设施，详见 [i18n 文档](../../../topics/i18n/index.md)。

## 翻译

翻译由世界各地的 Django 用户贡献。翻译工作在 [Transifex](https://www.transifex.com/) 上进行协调。

如果你发现翻译有误，或者想讨论具体的翻译，请前往 [Django 项目页面](https://app.transifex.com/django/django/)。如果你想帮忙翻译，或者添加一种尚未翻译的语言，下面是该做的事：

- 在 [Django 国际化论坛](https://forum.djangoproject.com/c/internals/i18n/14)上介绍一下你自己。
- 请务必阅读关于 [Django 翻译的特殊之处](../../../topics/i18n/translation/index.md#specialties-of-django-i18n)的说明。
- 在 [Transifex](https://www.transifex.com/) 上注册，并访问 [Django 项目页面](https://app.transifex.com/django/django/)。
- 在 [Django 项目页面](https://app.transifex.com/django/django/)上，选择你想参与的语言，**或者**——如果该语言还不存在——通过点击“Request language”链接并选择合适的语言来申请一个新的语言团队。
- 然后，点击“Join this Team”按钮成为该团队的成员。每个团队至少有一位协调员，负责审核你的成员申请。你也可以联系团队协调员，以澄清流程上的问题并处理实际的翻译过程。
- 成为团队成员之后，在团队页面上选择你想更新的翻译资源。例如，“core”资源指的是包含所有非 contrib 翻译的翻译目录。每个 contrib 应用也都有自己的资源（以“contrib”为前缀）。

  > **注意**
  >
  > 关于如何使用 Transifex 的更多信息，请阅读 [Transifex 用户指南](https://help.transifex.com/)。

来自 Transifex 的翻译只会在新的[功能发行版](../../release-process/index.md#term-Feature-release)发布时被整合进 Django 仓库。我们会尝试在随后的某个[补丁发行版](../../release-process/index.md#term-Patch-release)期间再更新一次，但这取决于翻译管理者的空闲时间。所以不要错过字符串冻结期（在发行候选版与功能发行版之间），抓住机会完成并修正你所用语言的翻译！

## 格式

你也可以审查 `conf/locale/<locale>/formats.py`。这个文件描述了你的区域设置在日期、时间和数字格式方面的特殊性。详情见[格式本地化](../../../topics/i18n/formatting/index.md)。

格式文件不由 Transifex 管理。要修改它们，你必须：

- 像对待任何代码改动一样，针对 Django Git 的 `main` 分支[创建一个拉取请求](../writing-code/submitting-patches/index.md#patch-review-checklist)。
- 在 Django 的工单系统中开一个工单，把它的 `Component` 字段设为 `Translations`，设置“has patch”标记，并附上该拉取请求的链接。

## 文档

也有机会翻译文档，不过要完整翻译是一项巨大的工程（已经警告过你了！）。我们使用同样的 [Transifex 工具](https://app.transifex.com/django/django-docs/)。当你的语言中至少 `docs/intro/*` 文件被完整翻译后，翻译就会出现在 `https://docs.djangoproject.com/<language_code>/` 上。

翻译发布之后，来自 Transifex 的更新版本会被不定期地移植到 [django/django-docs-translations](https://github.com/django/django-docs-translations) 仓库和文档网站上。只有最新 Django 稳定发行版的翻译会被更新。
