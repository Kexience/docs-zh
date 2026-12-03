---
source_url: https://docs.djangoproject.com/en/6.1/index/
source_hash: sha256:fd61d9911ee36d342ad842b25bc867d2149eaa86b1ee375b644fd849d517d950
translated_at: 2026-12-03T16:06:17+08:00
translation_version: 1
---

# Django 文档

关于 Django 你需要知道的一切。

## 第一步

刚接触 Django 或刚接触编程？从这里开始！

- **从零开始：** [概览](intro/overview/index.md) | [安装](intro/install/index.md)
- **教程：** [第 1 部分：请求与响应](intro/tutorial01/index.md) | [第 2 部分：模型与管理站点](intro/tutorial02/index.md) | [第 3 部分：视图与模板](intro/tutorial03/index.md) | [第 4 部分：表单与通用视图](intro/tutorial04/index.md) | [第 5 部分：测试](intro/tutorial05/index.md) | [第 6 部分：静态文件](intro/tutorial06/index.md) | [第 7 部分：定制管理站点](intro/tutorial07/index.md) | [第 8 部分：引入第三方包](intro/tutorial08/index.md)
- **进阶教程：** [如何编写可复用的应用](intro/reusable-apps/index.md) | [为 Django 提交第一份贡献](https://docs.djangoproject.com/en/6.1/intro/contributing/)

## 寻求帮助

遇到问题？我们愿意帮忙！

- 试试[常见问题（FAQ）](https://docs.djangoproject.com/en/6.1/faq/)，许多常见问题都能在那里找到答案。
- 想找具体信息？可以查看[索引](https://docs.djangoproject.com/en/6.1/genindex/)、[模块索引](https://docs.djangoproject.com/en/6.1/py-modindex/)或[详细的目录](https://docs.djangoproject.com/en/6.1/contents/)。
- 还是没找到？请参阅 [FAQ：获取帮助](https://docs.djangoproject.com/en/6.1/faq/help/)，了解如何获得支持以及如何向社区提问。
- 要报告 Django 的 bug，请使用我们的[工单系统](https://code.djangoproject.com/)。

## 文档是如何组织的

Django 的文档很多。了解它的组织方式，能帮你快速判断该去哪里找某类内容：

- [教程](intro/index.md)会手把手带你一步步创建一个 Web 应用。如果你是 Django 或 Web 应用开发新手，从这里开始。也可以看看上面的“[第一步](#index-first-steps)”。
- [专题指南](https://docs.djangoproject.com/en/6.1/topics/)在较高的层次上讨论关键主题与概念，提供有用的背景信息和解释。
- [参考指南](https://docs.djangoproject.com/en/6.1/ref/)包含 API 以及 Django 其他机制的技术参考。它们说明这些机制如何工作、如何使用，并假定你已经理解了核心概念。
- [操作指南](https://docs.djangoproject.com/en/6.1/howto/)是“菜谱”。它们带你走完解决关键问题与典型用例的步骤。它们比教程更进阶，并假定你对 Django 的工作原理已有一定了解。

## 模型层

Django 提供了一个抽象层（“模型”），用于组织和操作 Web 应用中的数据。详情见以下内容：

- **模型：** [模型介绍](https://docs.djangoproject.com/en/6.1/topics/db/models/) | [字段类型](https://docs.djangoproject.com/en/6.1/ref/models/fields/) | [索引](https://docs.djangoproject.com/en/6.1/ref/models/indexes/) | [Meta 选项](https://docs.djangoproject.com/en/6.1/ref/models/options/) | [模型类](https://docs.djangoproject.com/en/6.1/ref/models/class/)
- **QuerySet：** [执行查询](https://docs.djangoproject.com/en/6.1/topics/db/queries/) | [QuerySet 方法参考](https://docs.djangoproject.com/en/6.1/ref/models/querysets/) | [查找表达式](https://docs.djangoproject.com/en/6.1/ref/models/lookups/)
- **模型实例：** [实例方法](https://docs.djangoproject.com/en/6.1/ref/models/instances/) | [访问关联对象](https://docs.djangoproject.com/en/6.1/ref/models/relations/)
- **迁移：** [迁移介绍](https://docs.djangoproject.com/en/6.1/topics/migrations/) | [操作参考](https://docs.djangoproject.com/en/6.1/ref/migration-operations/) | [SchemaEditor](https://docs.djangoproject.com/en/6.1/ref/schema-editor/) | [编写迁移](https://docs.djangoproject.com/en/6.1/howto/writing-migrations/)
- **进阶：** [管理器](https://docs.djangoproject.com/en/6.1/topics/db/managers/) | [原生 SQL](https://docs.djangoproject.com/en/6.1/topics/db/sql/) | [事务](https://docs.djangoproject.com/en/6.1/topics/db/transactions/) | [聚合](https://docs.djangoproject.com/en/6.1/topics/db/aggregation/) | [搜索](https://docs.djangoproject.com/en/6.1/topics/db/search/) | [自定义字段](https://docs.djangoproject.com/en/6.1/howto/custom-model-fields/) | [多数据库](https://docs.djangoproject.com/en/6.1/topics/db/multi-db/) | [自定义查找](https://docs.djangoproject.com/en/6.1/howto/custom-lookups/) | [查询表达式](https://docs.djangoproject.com/en/6.1/ref/models/expressions/) | [条件表达式](https://docs.djangoproject.com/en/6.1/ref/models/conditional-expressions/) | [数据库函数](https://docs.djangoproject.com/en/6.1/ref/models/database-functions/)
- **其他：** [支持的数据库](https://docs.djangoproject.com/en/6.1/ref/databases/) | [遗留数据库](https://docs.djangoproject.com/en/6.1/howto/legacy-databases/) | [提供初始数据](https://docs.djangoproject.com/en/6.1/howto/initial-data/) | [优化数据库访问](https://docs.djangoproject.com/en/6.1/topics/db/optimization/) | [PostgreSQL 特有功能](https://docs.djangoproject.com/en/6.1/ref/contrib/postgres/)

## 视图层

Django 用“视图”这一概念封装处理用户请求并返回响应的逻辑。通过下面的链接了解关于视图的一切：

- **基础：** [URLconf](https://docs.djangoproject.com/en/6.1/topics/http/urls/) | [视图函数](https://docs.djangoproject.com/en/6.1/topics/http/views/) | [快捷函数](https://docs.djangoproject.com/en/6.1/topics/http/shortcuts/) | [装饰器](https://docs.djangoproject.com/en/6.1/topics/http/decorators/) | [异步支持](https://docs.djangoproject.com/en/6.1/topics/async/)
- **参考：** [内置视图](https://docs.djangoproject.com/en/6.1/ref/views/) | [请求/响应对象](https://docs.djangoproject.com/en/6.1/ref/request-response/) | [TemplateResponse 对象](https://docs.djangoproject.com/en/6.1/ref/template-response/)
- **文件上传：** [概览](https://docs.djangoproject.com/en/6.1/topics/http/file-uploads/) | [文件对象](https://docs.djangoproject.com/en/6.1/ref/files/file/) | [存储 API](https://docs.djangoproject.com/en/6.1/ref/files/storage/) | [管理文件](https://docs.djangoproject.com/en/6.1/topics/files/) | [自定义存储](https://docs.djangoproject.com/en/6.1/howto/custom-file-storage/)
- **基于类的视图：** [概览](https://docs.djangoproject.com/en/6.1/topics/class-based-views/) | [内置展示视图](https://docs.djangoproject.com/en/6.1/topics/class-based-views/generic-display/) | [内置编辑视图](https://docs.djangoproject.com/en/6.1/topics/class-based-views/generic-editing/) | [使用 mixin](https://docs.djangoproject.com/en/6.1/topics/class-based-views/mixins/) | [API 参考](https://docs.djangoproject.com/en/6.1/ref/class-based-views/) | [平铺索引](https://docs.djangoproject.com/en/6.1/ref/class-based-views/flattened-index/)
- **进阶：** [生成 CSV](https://docs.djangoproject.com/en/6.1/howto/outputting-csv/) | [生成 PDF](https://docs.djangoproject.com/en/6.1/howto/outputting-pdf/)
- **中间件：** [概览](https://docs.djangoproject.com/en/6.1/topics/http/middleware/) | [内置中间件类](https://docs.djangoproject.com/en/6.1/ref/middleware/)

## 模板层

模板层提供了一套对设计者友好的语法，用来渲染呈现给用户的信息。下面介绍设计者如何使用这套语法，以及程序员如何扩展它：

- **基础：** [概览](https://docs.djangoproject.com/en/6.1/topics/templates/)
- **面向设计者：** [语言概览](https://docs.djangoproject.com/en/6.1/ref/templates/language/) | [内置标签与过滤器](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/) | [人性化显示](https://docs.djangoproject.com/en/6.1/ref/contrib/humanize/)
- **面向程序员：** [模板 API](https://docs.djangoproject.com/en/6.1/ref/templates/api/) | [自定义标签与过滤器](https://docs.djangoproject.com/en/6.1/howto/custom-template-tags/) | [自定义模板后端](https://docs.djangoproject.com/en/6.1/howto/custom-template-backend/)

## 表单

Django 提供了一套丰富的框架，便于创建表单和处理表单数据。

- **基础：** [概览](https://docs.djangoproject.com/en/6.1/topics/forms/) | [表单 API](https://docs.djangoproject.com/en/6.1/ref/forms/api/) | [内置字段](https://docs.djangoproject.com/en/6.1/ref/forms/fields/) | [内置控件](https://docs.djangoproject.com/en/6.1/ref/forms/widgets/)
- **进阶：** [模型表单](https://docs.djangoproject.com/en/6.1/topics/forms/modelforms/) | [集成媒体资源](https://docs.djangoproject.com/en/6.1/topics/forms/media/) | [表单集](https://docs.djangoproject.com/en/6.1/topics/forms/formsets/) | [自定义校验](https://docs.djangoproject.com/en/6.1/ref/forms/validation/)

## 开发过程

了解在开发与测试 Django 应用时会用到的各种组件和工具：

- **配置：** [概览](https://docs.djangoproject.com/en/6.1/topics/settings/) | [全部配置项](https://docs.djangoproject.com/en/6.1/ref/settings/)
- **应用：** [概览](https://docs.djangoproject.com/en/6.1/ref/applications/)
- **异常：** [概览](https://docs.djangoproject.com/en/6.1/ref/exceptions/)
- **django-admin 与 manage.py：** [概览](https://docs.djangoproject.com/en/6.1/ref/django-admin/) | [添加自定义命令](https://docs.djangoproject.com/en/6.1/howto/custom-management-commands/)
- **测试：** [介绍](https://docs.djangoproject.com/en/6.1/topics/testing/) | [编写并运行测试](https://docs.djangoproject.com/en/6.1/topics/testing/overview/) | [内置测试工具](https://docs.djangoproject.com/en/6.1/topics/testing/tools/) | [进阶主题](https://docs.djangoproject.com/en/6.1/topics/testing/advanced/)
- **部署：** [概览](https://docs.djangoproject.com/en/6.1/howto/deployment/) | [WSGI 服务器](https://docs.djangoproject.com/en/6.1/howto/deployment/wsgi/) | [ASGI 服务器](https://docs.djangoproject.com/en/6.1/howto/deployment/asgi/) | [部署静态文件](https://docs.djangoproject.com/en/6.1/howto/static-files/deployment/) | [通过邮件跟踪代码错误](https://docs.djangoproject.com/en/6.1/howto/error-reporting/) | [部署检查清单](https://docs.djangoproject.com/en/6.1/howto/deployment/checklist/)

## 管理后台

了解自动生成的管理界面——Django 最受欢迎的功能之一：

- [管理站点](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/)
- [管理操作](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/actions/)
- [管理文档生成器](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/admindocs/)

## 安全

安全在 Web 应用开发中至关重要，Django 提供了多种防护工具与机制：

- [安全概览](https://docs.djangoproject.com/en/6.1/topics/security/)
- [Django 已披露的安全问题](https://docs.djangoproject.com/en/6.1/releases/security/)
- [点击劫持防护](https://docs.djangoproject.com/en/6.1/ref/clickjacking/)
- [跨站请求伪造防护](https://docs.djangoproject.com/en/6.1/ref/csrf/)
- [加密签名](https://docs.djangoproject.com/en/6.1/topics/signing/)
- [安全中间件](https://docs.djangoproject.com/en/6.1/ref/middleware/#security-middleware)
- [内容安全策略（CSP）](https://docs.djangoproject.com/en/6.1/ref/csp/)

## 国际化与本地化

Django 提供了一套健壮的国际化与本地化框架，帮助你开发面向多种语言和地区的应用：

- [概览](https://docs.djangoproject.com/en/6.1/topics/i18n/) | [国际化](https://docs.djangoproject.com/en/6.1/topics/i18n/translation/) | [本地化](https://docs.djangoproject.com/en/6.1/topics/i18n/translation/#how-to-create-language-files) | [本地化的 Web 界面格式与表单输入](https://docs.djangoproject.com/en/6.1/topics/i18n/formatting/)
- [时区](https://docs.djangoproject.com/en/6.1/topics/i18n/timezones/)

## 性能与优化

有多种技术和工具可以帮助你的代码运行得更高效——更快，占用更少的系统资源。

- [性能与优化概览](https://docs.djangoproject.com/en/6.1/topics/performance/)

## 地理框架

[GeoDjango](https://docs.djangoproject.com/en/6.1/ref/contrib/gis/) 旨在成为一个世界级的地理 Web 框架。它的目标是让你尽可能轻松地构建 GIS Web 应用，并充分利用空间数据的威力。

## 常用 Web 应用工具

Django 提供了 Web 应用开发中常见的大量工具：

- **认证：** [概览](https://docs.djangoproject.com/en/6.1/topics/auth/) | [使用认证系统](https://docs.djangoproject.com/en/6.1/topics/auth/default/) | [密码管理](https://docs.djangoproject.com/en/6.1/topics/auth/passwords/) | [自定义认证](https://docs.djangoproject.com/en/6.1/topics/auth/customizing/) | [API 参考](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/)
- [缓存](https://docs.djangoproject.com/en/6.1/topics/cache/)
- [日志](https://docs.djangoproject.com/en/6.1/topics/logging/)
- [任务框架](https://docs.djangoproject.com/en/6.1/topics/tasks/)
- [发送邮件](https://docs.djangoproject.com/en/6.1/topics/email/)
- [聚合供稿（RSS/Atom）](https://docs.djangoproject.com/en/6.1/ref/contrib/syndication/)
- [分页](https://docs.djangoproject.com/en/6.1/topics/pagination/)
- [消息框架](https://docs.djangoproject.com/en/6.1/ref/contrib/messages/)
- [序列化](https://docs.djangoproject.com/en/6.1/topics/serialization/)
- [会话](https://docs.djangoproject.com/en/6.1/topics/http/sessions/)
- [站点地图](https://docs.djangoproject.com/en/6.1/ref/contrib/sitemaps/)
- [静态文件管理](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/)
- [数据校验](https://docs.djangoproject.com/en/6.1/ref/validators/)

## 其他核心功能

了解 Django 框架的其他一些核心功能：

- [条件内容处理](https://docs.djangoproject.com/en/6.1/topics/conditional-view-processing/)
- [内容类型与通用关系](https://docs.djangoproject.com/en/6.1/ref/contrib/contenttypes/)
- [Flatpages](https://docs.djangoproject.com/en/6.1/ref/contrib/flatpages/)
- [重定向](https://docs.djangoproject.com/en/6.1/ref/contrib/redirects/)
- [信号](https://docs.djangoproject.com/en/6.1/topics/signals/)
- [系统检查框架](https://docs.djangoproject.com/en/6.1/topics/checks/)
- [sites 框架](https://docs.djangoproject.com/en/6.1/ref/contrib/sites/)
- [Django 中的 Unicode](https://docs.djangoproject.com/en/6.1/ref/unicode/)

## Django 开源项目

了解 Django 项目自身的开发过程，以及你可以如何参与：

- **社区：** [为 Django 做贡献](https://docs.djangoproject.com/en/6.1/internals/contributing/) | [发布流程](https://docs.djangoproject.com/en/6.1/internals/release-process/) | [团队组织](https://docs.djangoproject.com/en/6.1/internals/organization/) | [Django 源码仓库](https://docs.djangoproject.com/en/6.1/internals/git/) | [安全策略](https://docs.djangoproject.com/en/6.1/internals/security/) | [邮件列表与论坛](https://docs.djangoproject.com/en/6.1/internals/mailing-lists/)
- **设计哲学：** [概览](https://docs.djangoproject.com/en/6.1/misc/design-philosophies/)
- **文档：** [关于本文档](https://docs.djangoproject.com/en/6.1/internals/contributing/writing-documentation/)
- **第三方发行版：** [概览](https://docs.djangoproject.com/en/6.1/misc/distributions/)
- **Django 的演进：** [API 稳定性](https://docs.djangoproject.com/en/6.1/misc/api-stability/) | [发布说明与升级指引](https://docs.djangoproject.com/en/6.1/releases/) | [弃用时间表](https://docs.djangoproject.com/en/6.1/internals/deprecation/)
