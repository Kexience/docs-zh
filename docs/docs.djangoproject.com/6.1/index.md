---
source_url: https://docs.djangoproject.com/en/6.1/index/
source_hash: sha256:fd61d9911ee36d342ad842b25bc867d2149eaa86b1ee375b644fd849d517d950
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# Django 文档

关于 Django 你需要知道的一切。

## 第一步

刚接触 Django 或刚接触编程？从这里开始！

- **从零开始：** [概览](intro/overview/index.md) | [安装](intro/install/index.md)
- **教程：** [第 1 部分：请求与响应](intro/tutorial01/index.md) | [第 2 部分：模型与管理站点](intro/tutorial02/index.md) | [第 3 部分：视图与模板](intro/tutorial03/index.md) | [第 4 部分：表单与通用视图](intro/tutorial04/index.md) | [第 5 部分：测试](intro/tutorial05/index.md) | [第 6 部分：静态文件](intro/tutorial06/index.md) | [第 7 部分：定制管理站点](intro/tutorial07/index.md) | [第 8 部分：引入第三方包](intro/tutorial08/index.md)
- **进阶教程：** [如何编写可复用的应用](intro/reusable-apps/index.md) | [为 Django 提交第一份贡献](intro/contributing/index.md)

## 寻求帮助

遇到问题？我们愿意帮忙！

- 试试[常见问题（FAQ）](faq/index.md)，许多常见问题都能在那里找到答案。
- 想找具体信息？可以查看[索引](https://docs.djangoproject.com/en/6.1/genindex/)、[模块索引](https://docs.djangoproject.com/en/6.1/py-modindex/)或[详细的目录](contents/index.md)。
- 还是没找到？请参阅 [FAQ：获取帮助](faq/help/index.md)，了解如何获得支持以及如何向社区提问。
- 要报告 Django 的 bug，请使用我们的[工单系统](https://code.djangoproject.com/)。

## 文档是如何组织的

Django 的文档很多。了解它的组织方式，能帮你快速判断该去哪里找某类内容：

- [教程](intro/index.md)会手把手带你一步步创建一个 Web 应用。如果你是 Django 或 Web 应用开发新手，从这里开始。也可以看看上面的“[第一步](#index-first-steps)”。
- [专题指南](topics/index.md)在较高的层次上讨论关键主题与概念，提供有用的背景信息和解释。
- [参考指南](ref/index.md)包含 API 以及 Django 其他机制的技术参考。它们说明这些机制如何工作、如何使用，并假定你已经理解了核心概念。
- [操作指南](howto/index.md)是“菜谱”。它们带你走完解决关键问题与典型用例的步骤。它们比教程更进阶，并假定你对 Django 的工作原理已有一定了解。

## 模型层

Django 提供了一个抽象层（“模型”），用于组织和操作 Web 应用中的数据。详情见以下内容：

- **模型：** [模型介绍](topics/db/models/index.md) | [字段类型](ref/models/fields/index.md) | [索引](ref/models/indexes/index.md) | [Meta 选项](ref/models/options/index.md) | [模型类](ref/models/class/index.md)
- **QuerySet：** [执行查询](topics/db/queries/index.md) | [QuerySet 方法参考](ref/models/querysets/index.md) | [查找表达式](ref/models/lookups/index.md)
- **模型实例：** [实例方法](ref/models/instances/index.md) | [访问关联对象](ref/models/relations/index.md)
- **迁移：** [迁移介绍](topics/migrations/index.md) | [操作参考](ref/migration-operations/index.md) | [SchemaEditor](ref/schema-editor/index.md) | [编写迁移](howto/writing-migrations/index.md)
- **进阶：** [管理器](topics/db/managers/index.md) | [原生 SQL](topics/db/sql/index.md) | [事务](topics/db/transactions/index.md) | [聚合](topics/db/aggregation/index.md) | [搜索](topics/db/search/index.md) | [自定义字段](howto/custom-model-fields/index.md) | [多数据库](topics/db/multi-db/index.md) | [自定义查找](howto/custom-lookups/index.md) | [查询表达式](ref/models/expressions/index.md) | [条件表达式](ref/models/conditional-expressions/index.md) | [数据库函数](ref/models/database-functions/index.md)
- **其他：** [支持的数据库](ref/databases/index.md) | [遗留数据库](howto/legacy-databases/index.md) | [提供初始数据](howto/initial-data/index.md) | [优化数据库访问](topics/db/optimization/index.md) | [PostgreSQL 特有功能](ref/contrib/postgres/index.md)

## 视图层

Django 用“视图”这一概念封装处理用户请求并返回响应的逻辑。通过下面的链接了解关于视图的一切：

- **基础：** [URLconf](topics/http/urls/index.md) | [视图函数](topics/http/views/index.md) | [快捷函数](topics/http/shortcuts/index.md) | [装饰器](topics/http/decorators/index.md) | [异步支持](topics/async/index.md)
- **参考：** [内置视图](ref/views/index.md) | [请求/响应对象](ref/request-response/index.md) | [TemplateResponse 对象](ref/template-response/index.md)
- **文件上传：** [概览](topics/http/file-uploads/index.md) | [文件对象](ref/files/file/index.md) | [存储 API](ref/files/storage/index.md) | [管理文件](topics/files/index.md) | [自定义存储](howto/custom-file-storage/index.md)
- **基于类的视图：** [概览](topics/class-based-views/index.md) | [内置展示视图](topics/class-based-views/generic-display/index.md) | [内置编辑视图](topics/class-based-views/generic-editing/index.md) | [使用 mixin](topics/class-based-views/mixins/index.md) | [API 参考](ref/class-based-views/index.md) | [平铺索引](ref/class-based-views/flattened-index/index.md)
- **进阶：** [生成 CSV](howto/outputting-csv/index.md) | [生成 PDF](howto/outputting-pdf/index.md)
- **中间件：** [概览](topics/http/middleware/index.md) | [内置中间件类](ref/middleware/index.md)

## 模板层

模板层提供了一套对设计者友好的语法，用来渲染呈现给用户的信息。下面介绍设计者如何使用这套语法，以及程序员如何扩展它：

- **基础：** [概览](topics/templates/index.md)
- **面向设计者：** [语言概览](ref/templates/language/index.md) | [内置标签与过滤器](ref/templates/builtins/index.md) | [人性化显示](ref/contrib/humanize/index.md)
- **面向程序员：** [模板 API](ref/templates/api/index.md) | [自定义标签与过滤器](howto/custom-template-tags/index.md) | [自定义模板后端](howto/custom-template-backend/index.md)

## 表单

Django 提供了一套丰富的框架，便于创建表单和处理表单数据。

- **基础：** [概览](topics/forms/index.md) | [表单 API](ref/forms/api/index.md) | [内置字段](ref/forms/fields/index.md) | [内置控件](ref/forms/widgets/index.md)
- **进阶：** [模型表单](topics/forms/modelforms/index.md) | [集成媒体资源](topics/forms/media/index.md) | [表单集](topics/forms/formsets/index.md) | [自定义校验](ref/forms/validation/index.md)

## 开发过程

了解在开发与测试 Django 应用时会用到的各种组件和工具：

- **配置：** [概览](topics/settings/index.md) | [全部配置项](ref/settings/index.md)
- **应用：** [概览](ref/applications/index.md)
- **异常：** [概览](ref/exceptions/index.md)
- **django-admin 与 manage.py：** [概览](ref/django-admin/index.md) | [添加自定义命令](howto/custom-management-commands/index.md)
- **测试：** [介绍](topics/testing/index.md) | [编写并运行测试](topics/testing/overview/index.md) | [内置测试工具](topics/testing/tools/index.md) | [进阶主题](topics/testing/advanced/index.md)
- **部署：** [概览](howto/deployment/index.md) | [WSGI 服务器](howto/deployment/wsgi/index.md) | [ASGI 服务器](howto/deployment/asgi/index.md) | [部署静态文件](howto/static-files/deployment/index.md) | [通过邮件跟踪代码错误](howto/error-reporting/index.md) | [部署检查清单](howto/deployment/checklist/index.md)

## 管理后台

了解自动生成的管理界面——Django 最受欢迎的功能之一：

- [管理站点](ref/contrib/admin/index.md)
- [管理操作](ref/contrib/admin/actions/index.md)
- [管理文档生成器](ref/contrib/admin/admindocs/index.md)

## 安全

安全在 Web 应用开发中至关重要，Django 提供了多种防护工具与机制：

- [安全概览](topics/security/index.md)
- [Django 已披露的安全问题](https://docs.djangoproject.com/en/6.1/releases/security/)
- [点击劫持防护](ref/clickjacking/index.md)
- [跨站请求伪造防护](ref/csrf/index.md)
- [加密签名](topics/signing/index.md)
- [安全中间件](ref/middleware/index.md#security-middleware)
- [内容安全策略（CSP）](ref/csp/index.md)

## 国际化与本地化

Django 提供了一套健壮的国际化与本地化框架，帮助你开发面向多种语言和地区的应用：

- [概览](topics/i18n/index.md) | [国际化](topics/i18n/translation/index.md) | [本地化](topics/i18n/translation/index.md#how-to-create-language-files) | [本地化的 Web 界面格式与表单输入](topics/i18n/formatting/index.md)
- [时区](topics/i18n/timezones/index.md)

## 性能与优化

有多种技术和工具可以帮助你的代码运行得更高效——更快，占用更少的系统资源。

- [性能与优化概览](topics/performance/index.md)

## 地理框架

[GeoDjango](ref/contrib/gis/index.md) 旨在成为一个世界级的地理 Web 框架。它的目标是让你尽可能轻松地构建 GIS Web 应用，并充分利用空间数据的威力。

## 常用 Web 应用工具

Django 提供了 Web 应用开发中常见的大量工具：

- **认证：** [概览](topics/auth/index.md) | [使用认证系统](topics/auth/default/index.md) | [密码管理](topics/auth/passwords/index.md) | [自定义认证](topics/auth/customizing/index.md) | [API 参考](ref/contrib/auth/index.md)
- [缓存](topics/cache/index.md)
- [日志](topics/logging/index.md)
- [任务框架](topics/tasks/index.md)
- [发送邮件](topics/email/index.md)
- [聚合供稿（RSS/Atom）](ref/contrib/syndication/index.md)
- [分页](topics/pagination/index.md)
- [消息框架](ref/contrib/messages/index.md)
- [序列化](topics/serialization/index.md)
- [会话](topics/http/sessions/index.md)
- [站点地图](ref/contrib/sitemaps/index.md)
- [静态文件管理](ref/contrib/staticfiles/index.md)
- [数据校验](ref/validators/index.md)

## 其他核心功能

了解 Django 框架的其他一些核心功能：

- [条件内容处理](topics/conditional-view-processing/index.md)
- [内容类型与通用关系](ref/contrib/contenttypes/index.md)
- [Flatpages](ref/contrib/flatpages/index.md)
- [重定向](ref/contrib/redirects/index.md)
- [信号](topics/signals/index.md)
- [系统检查框架](topics/checks/index.md)
- [sites 框架](ref/contrib/sites/index.md)
- [Django 中的 Unicode](ref/unicode/index.md)

## Django 开源项目

了解 Django 项目自身的开发过程，以及你可以如何参与：

- **社区：** [为 Django 做贡献](internals/contributing/index.md) | [发布流程](internals/release-process/index.md) | [团队组织](internals/organization/index.md) | [Django 源码仓库](internals/git/index.md) | [安全策略](internals/security/index.md) | [邮件列表与论坛](internals/mailing-lists/index.md)
- **设计哲学：** [概览](misc/design-philosophies/index.md)
- **文档：** [关于本文档](internals/contributing/writing-documentation/index.md)
- **第三方发行版：** [概览](misc/distributions/index.md)
- **Django 的演进：** [API 稳定性](misc/api-stability/index.md) | [发布说明与升级指引](https://docs.djangoproject.com/en/6.1/releases/) | [弃用时间表](internals/deprecation/index.md)
