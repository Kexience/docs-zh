---
source_url: https://docs.djangoproject.com/en/6.1/faq/admin/
source_hash: sha256:868a585f5b3a75a5c4b51455b759155c8f5c403bfb7b9858177da0552cb1c310
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 常见问题：管理后台

## 我登录不了。当我输入有效的用户名和 password 时，它只是一遍又一遍地重新显示登录页，没有任何错误消息。

登录 cookie 没有被正确设置，因为 Django 发出的 cookie 的域与浏览器中的域不匹配。试着把 [`SESSION_COOKIE_DOMAIN`](../../ref/settings/index.md#std-setting-SESSION_COOKIE_DOMAIN) 配置设为与你的域一致。例如，如果你在浏览器中访问的是 “[https://www.example.com/admin/](https://www.example.com/admin/)”，就设置 `SESSION_COOKIE_DOMAIN = 'www.example.com'`。

## 我登录不了。当我输入有效的用户名和 password 时，它又显示登录页，并给出“请输入正确的用户名和 password”的错误。

如果你确信用户名和 password 是正确的，请确认你的用户账号的 [`is_active`](../../ref/contrib/auth/index.md#django.contrib.auth.models.User.is_active) 和 [`is_staff`](../../ref/contrib/auth/index.md#django.contrib.auth.models.User.is_staff) 都设为 True。管理站点只允许这两个字段都设为 True 的用户访问。

## 我如何在管理后台中自动把字段的值设为最后编辑该对象的用户？

[`ModelAdmin`](../../ref/contrib/admin/index.md#django.contrib.admin.ModelAdmin) 类提供了定制钩子，让你能够在对象保存时利用请求中的信息对它进行变换。通过从请求中取出当前用户并定制 [`save_model()`](../../ref/contrib/admin/index.md#django.contrib.admin.ModelAdmin.save_model) 钩子，你可以更新对象以反映编辑它的用户。示例见 [ModelAdmin 方法的文档](../../ref/contrib/admin/index.md#model-admin-methods)。

## 我如何限制管理后台的访问，使对象只能由创建它们的用户编辑？

[`ModelAdmin`](../../ref/contrib/admin/index.md#django.contrib.admin.ModelAdmin) 类同样提供了定制钩子，让你能够控制管理后台中对象的可见性与可编辑性。使用同样从请求中取出用户的技巧，可以用 [`get_queryset()`](../../ref/contrib/admin/index.md#django.contrib.admin.ModelAdmin.get_queryset) 和 [`has_change_permission()`](../../ref/contrib/admin/index.md#django.contrib.admin.ModelAdmin.has_change_permission) 来控制管理后台中对象的可见性与可编辑性。

## 我用开发服务器时管理站点的 CSS 和图片显示正常，但用 mod_wsgi 时它们不显示。

参见“如何将 Django 与 mod_wsgi 一起使用”文档中的[提供管理文件](../../howto/deployment/wsgi/modwsgi/index.md#serving-the-admin-files)一节。

## 我的“list_filter”包含一个 ManyToManyField，但过滤器不显示。

如果没有相关联的对象，Django 就不会费心为 `ManyToManyField` 显示过滤器。

例如，如果你的 [`list_filter`](../../ref/contrib/admin/index.md#django.contrib.admin.ModelAdmin.list_filter) 包含 [sites](../../ref/contrib/sites/index.md)，而你的数据库里没有任何站点，它就不会显示“Site”过滤器。在那种情况下，按站点过滤毫无意义。

## 有些对象没有出现在管理后台中。

行数不一致可能是由缺失的外键值造成的，也可能是外键字段被错误地设为 [`null=False`](../../ref/models/fields/index.md#django.db.models.Field.null)。如果你有一条记录，其 [`ForeignKey`](../../ref/models/fields/index.md#django.db.models.ForeignKey) 指向一个不存在的对象，并且该外键被包含在 [`list_display`](../../ref/contrib/admin/index.md#django.contrib.admin.ModelAdmin.list_display) 中，那么这条记录不会显示在管理后台的变更列表中，因为 Django 模型声明了一个数据库层面并未实现的完整性约束。

## 我如何自定义管理后台界面的功能？

你有几个选项。如果你想在 Django 自动生成的添加/修改表单之上做文章，可以通过模型的类 Admin [js 参数](../../ref/contrib/admin/index.md#modeladmin-asset-definitions) 把任意的 JavaScript 模块附加到页面上。该参数是一个由字符串组成的 URL 列表，指向通过 `<script>` 标签包含进管理表单的 JavaScript 模块。

如果你想要比调整自动生成的表单更大的灵活性，可以随意为管理后台编写自定义视图。管理后台由 Django 自身驱动，你可以编写自定义视图，接入认证系统、检查权限，以及做它们需要做的任何其他事情。

如果你想自定义管理后台界面的外观和感觉，请阅读下一个问题。

## 动态生成的管理站点太丑了！我怎样才能改变它？

我们很喜欢它，但如果你不同意，可以编辑 CSS 样式表和/或相关的图片文件来修改管理站点的呈现方式。该站点使用语义化 HTML 和大量 CSS 钩子构建，所以你想做的任何改动都应该可以通过编辑样式表来实现。

## 使用管理后台支持哪些浏览器？

管理后台为近期版本的现代、符合 Web 标准的浏览器提供功能完整的体验。在桌面上，这意味着 Chrome、Edge、Firefox、Opera、Safari 以及其他浏览器。

在移动电话和平板设备上，管理后台为符合 Web 标准的浏览器提供响应式体验。这包括 Android 和 iOS 上的主流浏览器。

取决于特性支持情况，浏览器之间*可能*存在细微的风格差异。这些被视为可接受的渲染差异。

## 使用管理后台支持哪些辅助技术？

管理后台旨在兼容广泛的辅助技术，但目前仍有许多阻碍。支持目标是所有主流辅助技术的最新版本，包括 Dragon、JAWS、NVDA、Orca、TalkBack、Voice Control、VoiceOver iOS、VoiceOver macOS、Windows 对比度主题、ZoomText 和屏幕放大器。
