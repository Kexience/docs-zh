---
source_url: https://docs.djangoproject.com/en/6.1/contents/
source_hash: sha256:a8bde4d426660925561acb1b023ebbbb3eeeebfe1fee98b1f2a209025d46a219
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# Django 文档内容

- 入门

  - Django 一览

    - 设计你的模型
    - 安装它
    - 享用免费的 API
    - 一个动态的管理界面：它不只是脚手架——而是整栋房子
    - 设计你的 URL
    - 编写你的视图
    - 设计你的模板
    - 这仅仅是表面
  - 快速安装指南

    - 安装 Python
    - 配置数据库
    - 安装 Django
    - 验证
    - 就这样！
  - 编写你的第一个 Django 应用，第 1 部分

    - 创建项目
    - 开发服务器
    - 创建投票应用
    - 编写你的第一个视图
  - 编写你的第一个 Django 应用，第 2 部分

    - 数据库设置
    - 创建模型
    - 激活模型
    - 试用 API
    - 介绍 Django 管理后台
  - 编写你的第一个 Django 应用，第 3 部分

    - 概览
    - 编写更多视图
    - 编写真正做事的视图
    - 抛出 404 错误
    - 使用模板系统
    - 去除模板中硬编码的 URL
    - 为 URL 名称添加命名空间
  - 编写你的第一个 Django 应用，第 4 部分

    - 编写一个最简表单
    - 使用通用视图：代码越少越好
  - 编写你的第一个 Django 应用，第 5 部分

    - 介绍自动化测试
    - 基本测试策略
    - 编写我们的第一个测试
    - 测试视图
    - 测试时，越多越好
    - 进一步的测试
    - 接下来做什么？
  - 编写你的第一个 Django 应用，第 6 部分

    - 定制你的*应用*的外观和感觉
    - 添加背景图
  - 编写你的第一个 Django 应用，第 7 部分

    - 定制管理后台的表单
    - 添加关联对象
    - 定制管理后台的修改列表
    - 定制管理后台的外观和感觉
    - 定制管理后台首页
  - 编写你的第一个 Django 应用，第 8 部分

    - 安装 Django 调试工具栏
    - 向他人求助
    - 安装其他第三方包
    - 接下来做什么？
  - 进阶教程：如何编写可复用的应用

    - 可复用性很重要
    - 你的项目与可复用的应用
    - 安装一些前置依赖
    - 打包你的应用
    - 使用你自己的包
    - 发布你的应用
    - 使用虚拟环境安装 Python 包
  - 接下来读什么

    - 查找文档
    - 文档是如何组织的
    - 文档是如何更新的
    - 在哪里获取文档
    - 各版本之间的差异
  - 为 Django 编写你的第一个贡献

    - 简介
    - 行为准则
    - 安装 Git
    - 获取 Django 开发版的副本
    - 首次运行 Django 的测试套件
    - 开发已获批的新特性
    - 创建分支
    - 为你的工单编写测试
    - 为你的工单编写代码
    - 第二次运行 Django 的测试套件
    - 编写文档
    - 预览你的修改
    - 提交修改
    - 推送提交并创建拉取请求
    - 接下来的步骤
- 使用 Django

  - 如何安装 Django

    - 安装 Python
    - 安装 Apache 和 `mod_wsgi`
    - 让你的数据库运行起来
    - 安装 Django 代码
  - 模型与数据库

    - 模型
    - 执行查询
    - 获取模式
    - 聚合
    - 搜索
    - 管理器
    - 执行原生 SQL 查询
    - 数据库事务
    - 多数据库
    - 表空间
    - 数据库访问优化
    - 数据库插桩
    - 夹具
    - 模型关系 API 用法示例
  - 处理 HTTP 请求

    - URL 分发器
    - 编写视图
    - 视图装饰器
    - 文件上传
    - Django 快捷函数
    - 通用视图
    - 中间件
    - 如何使用会话
  - 使用表单

    - HTML 表单
    - Django 在表单中的角色
    - Django 中的表单
    - 构建表单
    - 关于 Django `Form` 类的更多内容
    - 使用表单模板
    - 进阶主题
  - 模板

    - Django 模板语言
    - 对模板引擎的支持
  - 基于类的视图

    - 基于类的视图简介
    - 内置的基于类的通用视图
    - 用基于类的视图处理表单
    - 在基于类的视图中使用 mixin
    - 基本示例
    - 在 URLconf 中的用法
    - 子类化通用视图
    - 异步的基于类的视图
  - 迁移

    - 命令
    - 后端支持
    - 工作流程
    - 事务
    - 依赖关系
    - 迁移文件
    - 为应用添加迁移
    - 回滚迁移
    - 历史模型
    - 移除模型字段时的注意事项
    - 数据迁移
    - 压缩迁移
    - 序列化值
    - 支持多个 Django 版本
  - 管理文件

    - 在模型中使用文件
    - `File` 对象
    - 文件存储
  - 在 Django 中测试

    - 编写并运行测试
    - 测试工具
    - 进阶测试主题
  - Django 中的用户认证

    - 概览
    - 安装
    - 用法
  - Django 缓存框架

    - 设置缓存
    - 整站缓存
    - 按视图缓存
    - 模板片段缓存
    - 底层缓存 API
    - 异步支持
    - 下游缓存
    - 使用 `Vary` 头
    - 控制缓存：使用其他头
    - `MIDDLEWARE` 的顺序
  - 条件视图处理

    - `condition` 装饰器
    - 只计算一个值的快捷方式
    - 与其他 HTTP 方法一起使用装饰器
    - 与中间件条件处理的比较
  - 复合主键

    - 迁移到复合主键
    - 复合主键与关系
    - 复合主键与数据库函数
    - 表单中的复合主键
    - 模型校验中的复合主键
    - 构建支持复合主键的应用
  - 加密签名

    - 保护 `SECRET_KEY` 与 `SECRET_KEY_FALLBACKS`
    - 使用底层 API
  - 发送邮件

    - 快速示例
    - 配置邮件
    - 发送消息
    - 邮件后端
    - 为开发配置邮件
  - 国际化与本地化

    - 概览
    - 定义
  - 日志

    - 概览
    - 安全影响
    - 配置日志
  - 分页

    - `Paginator` 类
    - 示例
    - 为 `ListView` 分页
    - 在视图函数中使用 `Paginator`
  - Django 中的安全

    - 始终清理用户输入
    - 跨站脚本（XSS）防护
    - 跨站请求伪造（CSRF）防护
    - SQL 注入防护
    - 点击劫持防护
    - SSL/HTTPS
    - Host 头校验
    - Referrer 策略
    - 跨源打开者策略
    - 跨源资源共享（CORS）
    - 会话安全
    - 用户上传的内容
    - 表单提交
    - 内容安全策略
    - 其他安全主题
  - 性能与优化

    - 简介
    - 通用方法
    - 缓存
    - 理解惰性求值
    - 数据库
    - HTTP 性能
    - 模板性能
    - 使用可用软件的不同版本
  - 序列化 Django 对象

    - 序列化数据
    - 反序列化数据
    - 序列化格式
    - 自然键
  - Django 配置

    - 基础
    - 指定配置
    - 默认配置
    - 在 Python 代码中使用配置
    - 在运行时修改配置
    - 安全
    - 可用的配置项
    - 创建你自己的配置
    - 在不设置 `DJANGO_SETTINGS_MODULE` 的情况下使用配置
  - 信号

    - 监听信号
    - 定义并发送信号
    - 断开信号
  - 系统检查框架

    - 编写你自己的检查
  - 异步支持

    - 异步视图
    - 异步安全
    - 异步适配函数
  - Django 任务框架

    - 后台任务基础
    - 配置任务后端
    - 定义任务
    - 将任务入队
    - 任务结果
- 操作指南

  - 模型、数据与数据库

    - 如何为模型提供初始数据
    - 如何将 Django 与遗留数据库集成
    - 如何创建自定义模型字段
    - 如何创建数据库迁移
    - 如何编写自定义查找
  - 模板与输出

    - 如何生成 CSV 输出
    - 如何创建 PDF 文件
    - 如何覆盖模板
    - 如何实现自定义模板后端
    - 如何创建自定义模板标签和过滤器
  - 项目配置与管理

    - 如何管理静态文件（例如图片、JavaScript、CSS）
    - 如何配置并使用日志
    - 如何管理错误报告
    - 如何删除 Django 应用
  - 安装、部署与升级

    - 如何将 Django 升级到更新的版本
    - 如何在 Windows 上安装 Django
    - 如何部署 Django
    - 如何部署静态文件
  - 其他指南

    - 如何使用 `REMOTE_USER` 进行认证
    - 如何使用 Django 的内容安全策略
    - 如何使用 Django 的 CSRF 防护
    - 如何编写自定义存储类
    - 如何创建自定义 `django-admin` 命令
    - 如何定制 `shell` 命令
    - 将邮件迁移到 mailers
- Django 常见问题

  - 常见问题：一般性问题

    - 这个项目为什么存在？
    - “Django”是什么意思，怎么发音？
    - Django 稳定吗？
    - Django 具备可伸缩性吗？
    - 幕后是谁？
    - Django 采用什么许可证？
    - 为什么 Django 包含 Python 的许可证文件？
    - 哪些站点在使用 Django？
    - Django 看起来是一个 MVC 框架，但你们把控制器称为“视图”，把视图称为“模板”。为什么不用标准的名称？
    - <Framework X> 有 <feature Y> 功能——为什么 Django 没有？
    - 为什么你们从零开始编写整个 Django，而不使用其他 Python 库？
    - Django 是内容管理系统（CMS）吗？
    - 我怎样才能下载 Django 文档以便离线阅读？
    - 我如何引用 Django？
    - 在哪里可以找到更多 Django 资源？
  - 常见问题：安装

    - 我该如何开始？
    - Django 有哪些前提条件？
    - 我可以配合 Django 使用哪个 Python 版本？
    - 我应该配合 Django 使用哪个 Python 版本？
    - 我应该使用稳定版还是开发版？
  - 常见问题：使用 Django

    - 为什么导入 `DJANGO_SETTINGS_MODULE` 时会报错？
    - 我实在受不了你们的模板语言。我必须用它吗？
    - 我必须使用你们的模型/数据库层吗？
    - 如何使用图片字段和文件字段？
    - 如何让一个变量在所有模板中都可用？
  - 常见问题：获取帮助

    - 我该怎么做 X？为什么 Y 不工作？我可以去哪里寻求帮助？
    - 没有人回答我的问题！我该怎么办？
    - 我想我发现了一个 bug！我该怎么办？
    - 我想我发现了一个安全问题！我该怎么办？
  - 常见问题：数据库与模型

    - 我怎样才能看到 Django 正在执行的原生 SQL 查询？
    - 我可以在已有数据库上使用 Django 吗？
    - 如果我修改了模型，如何更新数据库？
    - Django 模型支持多列主键吗？
    - Django 支持 NoSQL 数据库吗？
    - 如何为我的 CREATE TABLE 语句添加特定于数据库的选项，例如将表类型指定为 MyISAM？
  - 常见问题：管理后台

    - 我无法登录。当我输入有效的用户名和 password 时，它只是再次显示登录页面，没有任何错误信息。
    - 我无法登录。当我输入有效的用户名和 password 时，它再次显示登录页面，并提示“请输入正确的用户名和 password”错误。
    - 如何自动把字段的值设为在管理后台最后编辑该对象的用户？
    - 如何限制管理后台的访问，使对象只能由创建它们的用户编辑？
    - 使用开发服务器时我的管理站点 CSS 和图片显示正常，但使用 mod_wsgi 时它们却不显示。
    - 我的“list_filter”包含一个 ManyToManyField，但该过滤器不显示。
    - 有些对象没有出现在管理后台中。
    - 如何定制管理后台界面的功能？
    - 动态生成的管理站点真难看！我该如何修改它？
    - 使用管理后台支持哪些浏览器？
    - 使用管理后台支持哪些辅助技术？
  - 常见问题：贡献代码

    - 我怎样才能开始向 Django 贡献代码？
    - 几周前我提交了一个 bug 修复。为什么你们无视我的贡献？
    - 我可以在什么时候、以什么方式提醒团队我关心的某项改动？
    - 但我已经提醒过你们好几次了，你们仍然无视我的贡献！
    - 我确信我的工单绝对 100% 完美，我可以自己把它标记为“Ready For Checkin”吗？
  - 故障排查

    - 运行 `django-admin` 时的问题
    - 杂项
- API 参考

  - 应用

    - 项目与应用
    - 配置应用
    - 应用配置
    - 应用注册表
    - 初始化过程
  - 系统检查框架

    - API 参考
    - 内置标签
    - 核心系统检查
    - `contrib` 应用检查
  - 内置的基于类的视图 API

    - 基础视图
    - 通用显示视图
    - 通用编辑视图
    - 通用日期视图
    - 基于类的视图 mixin
    - 基于类的通用视图——扁平索引
    - 规范
    - 基础视图与通用视图
  - 点击劫持防护

    - 点击劫持的一个示例
    - 防范点击劫持
    - 如何使用
    - 限制
  - `contrib` 包

    - Django 管理站点
    - `django.contrib.auth`
    - contenttypes 框架
    - flatpages 应用
    - GeoDjango
    - `django.contrib.humanize`
    - 消息框架
    - `django.contrib.postgres`
    - 重定向应用
    - 站点地图框架
    - “sites”框架
    - `staticfiles` 应用
    - 聚合提要框架
    - `admin`
    - `auth`
    - `contenttypes`
    - `flatpages`
    - `gis`
    - `humanize`
    - `messages`
    - `postgres`
    - `redirects`
    - `sessions`
    - `sites`
    - `sitemaps`
    - `syndication`
  - 内容安全策略

    - 概览
    - 配置
    - 策略违规报告
    - CSP 常量
    - 装饰器
    - nonce 的用法
  - 跨站请求伪造防护

    - 工作原理
    - 限制
    - 工具
    - 配置
    - 常见问题
  - 数据库

    - 通用说明
    - PostgreSQL 说明
    - MariaDB 说明
    - MySQL 说明
    - SQLite 说明
    - Oracle 说明
    - 子类化内置数据库后端
    - 使用第三方数据库后端
  - `django-admin` 与 `manage.py`

    - 用法
    - 可用命令
    - 应用提供的命令
    - 默认选项
    - 额外的小功能
  - 从代码中运行管理命令

    - 输出重定向
  - Django 异常

    - Django 核心异常
    - URL 解析器异常
    - 数据库异常
    - HTTP 异常
    - 会话异常
    - 事务异常
    - 测试框架异常
    - Python 异常
  - 文件处理

    - `File` 对象
    - 文件存储 API
    - 上传的文件与上传处理器
  - 表单

    - 表单 API
    - 表单字段
    - 模型表单
    - 表单集函数
    - 表单渲染 API
    - 小部件
    - 表单与字段校验
  - 日志

    - Django 默认日志配置
    - Django 日志扩展
  - 中间件

    - 可用的中间件
    - 中间件顺序
  - 迁移操作

    - 模式操作
    - 特殊操作
    - 操作类别
    - 编写你自己的操作
  - 模型

    - 模型字段参考
    - 字段属性参考
    - 模型索引参考
    - 约束参考
    - 模型 `_meta` API
    - 关联对象参考
    - 模型类参考
    - 模型 `Meta` 选项
    - 模型实例参考
    - `QuerySet` API 参考
    - 查找 API 参考
    - 查询表达式
    - 条件表达式
    - 数据库函数
  - 分页器

    - `Paginator` 类
    - `AsyncPaginator` 类
    - `Page` 类
    - `AsyncPage` 类
    - 异常
  - 请求与响应对象

    - 快速概览
    - `HttpRequest` 对象
    - `QueryDict` 对象
    - `HttpResponse` 对象
    - `JsonResponse` 对象
    - `StreamingHttpResponse` 对象
    - `FileResponse` 对象
    - `HttpResponseBase` 类
  - `SchemaEditor`

    - 方法
    - 属性
  - 配置

    - 核心配置
    - 认证
    - 消息
    - 会话
    - 站点
    - 静态文件
    - 核心配置主题索引
  - 信号

    - 模型信号
    - 管理信号
    - 请求/响应信号
    - 测试信号
    - 数据库包装器
    - 任务信号
  - 任务

    - 任务定义
    - 任务上下文
    - 任务结果
    - 后端
    - 异常
  - 模板

    - Django 模板语言
    - 内置模板标签与过滤器
    - Django 模板语言：面向 Python 程序员
  - `TemplateResponse` 与 `SimpleTemplateResponse`

    - `SimpleTemplateResponse` 对象
    - `TemplateResponse` 对象
    - 渲染过程
    - 使用 `TemplateResponse` 与 `SimpleTemplateResponse`
  - Unicode 数据

    - 创建数据库
    - 字符串处理通则
    - 模型
    - 模板
    - 文件
    - 表单提交
  - `django.urls` 工具函数

    - `reverse()`
    - `reverse_lazy()`
    - `resolve()`
    - `get_script_prefix()`
  - 用于 URLconf 的 `django.urls` 函数

    - `path()`
    - `re_path()`
    - `include()`
    - `register_converter()`
  - 用于 URLconf 的 `django.conf.urls` 函数

    - `static()`
    - `handler400`
    - `handler403`
    - `handler404`
    - `handler500`
  - Django 工具集

    - `django.utils.cache`
    - `django.utils.dateparse`
    - `django.utils.decorators`
    - `django.utils.encoding`
    - `django.utils.feedgenerator`
    - `django.utils.functional`
    - `django.utils.html`
    - `django.utils.http`
    - `django.utils.module_loading`
    - `django.utils.safestring`
    - `django.utils.text`
    - `django.utils.timezone`
    - `django.utils.translation`
  - 校验器

    - 编写校验器
    - 校验器如何运行
    - 内置校验器
  - 内置视图

    - 在开发中提供文件服务
    - 错误视图
- 元文档与杂项

  - API 稳定性

    - “稳定”的含义
    - 稳定的 API
    - 例外情况
  - 设计理念

    - 总体
    - 模型
    - 数据库 API
    - URL 设计
    - 模板系统
    - 视图
    - 缓存框架
  - Django 的第三方发行版

    - 致发行者
- 术语表
- 发行说明

  - 最终版本

    - 6.1 版本
    - 6.0 版本
    - 5.2 版本
    - 5.1 版本
    - 5.0 版本
    - 4.2 版本
    - 4.1 版本
    - 4.0 版本
    - 3.2 版本
    - 3.1 版本
    - 3.0 版本
    - 2.2 版本
    - 2.1 版本
    - 2.0 版本
    - 1.11 版本
    - 1.10 版本
    - 1.9 版本
    - 1.8 版本
    - 1.7 版本
    - 1.6 版本
    - 1.5 版本
    - 1.4 版本
    - 1.3 版本
    - 1.2 版本
    - 1.1 版本
    - 1.0 版本
    - 1.0 之前的版本
  - 安全版本
- Django 内部机制

  - 为 Django 做贡献

    - 沟通渠道
    - 入门
    - 开发 Django 框架
    - 其他贡献方式
  - 邮件列表与论坛

    - Django 论坛
    - `django-announce`
    - `django-updates`
    - 归档的邮件列表
  - Django 项目的组织结构

    - 原则
    - 合并者
    - 发布者
    - 指导委员会
    - 变更组织结构
  - Django 的安全策略

    - 报告安全问题
    - Django 如何评估一份报告
    - 受支持的版本
    - 安全问题的严重程度等级
    - Django 如何披露安全问题
    - 谁会收到预先通知
    - 申请通知
  - Django 的发布流程

    - 正式版本
    - 发布节奏
    - 弃用策略
    - 受支持的版本
    - 发布流程
    - 年度发布周期
  - Django 弃用时间表

    - 2028
    - 6.1
    - 6.0
    - 5.1
    - 5.0
    - 4.1
    - 4.0
    - 3.1
    - 3.0
    - 2.1
    - 2.0
    - 1.10
    - 1.9
    - 1.8
    - 1.7
    - 1.6
    - 1.5
    - 1.4
    - 1.3
  - Django 源代码仓库

    - 高层概览
    - 主分支
    - 稳定分支
    - 标签
  - 如何发布 Django

    - 概览
    - 前提条件
    - 发布前任务
    - 特性冻结期任务
    - 实际执行发布
    - 向公众提供发布版本
    - 发布后
    - 关于设置 VERSION 元组的说明

## 索引、术语表与表格

- [索引](https://docs.djangoproject.com/en/6.1/genindex/)
- [模块索引](https://docs.djangoproject.com/en/6.1/py-modindex/)
- [术语表](../glossary/index.md)
