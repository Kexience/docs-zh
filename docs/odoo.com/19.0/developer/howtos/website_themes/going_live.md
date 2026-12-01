---
source_url: https://www.odoo.com/documentation/19.0/developer/howtos/website_themes/going_live.html
source_hash: sha256:81a925960aaa8eb955e3292e72d5d3b20ef2a7fccefbdb7feec23560e9d02252
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 上线

所有网页设计和开发工作完成后，就可以在开发或生产数据库上部署它了。

<a id="module-import"></a>

## 模块导入

<a id="odoo-saas"></a>

### Odoo SaaS

首次导入模块时，请按照以下步骤操作：

1. 为您的模块创建一个ZIP文件。
2. 连接到项目数据库。
3. 启用[开发者模式](https://www.odoo.com/documentation/19.0/applications/general/developer_mode.html#developer-mode)。
4. 前往应用，搜索`base_import_module`，如有必要，请进行安装。
5. 在菜单中点击导入模块。
6. 上传您的ZIP文件，勾选强制初始化，然后点击导入应用按钮。

![在Odoo Online上导入模块](https://www.odoo.com/documentation/19.0/_images/screenshot-import-module.png)

如果在进行一些更改后需要重新导入模块，请按照相同的步骤操作，但在导入模块之前，请打开开发者菜单并选择成为超级用户。要退出超级用户模式，请注销并重新登录。

> **重要**
> - 如果第二次导入模块，请勿忘记取消勾选强制初始化。否则，现有数据可能会丢失。（[与noupdate=1相关](./pages.md#website-themes-pages-theme-pages-noupdate)）。
> - ZIP文件大小必须小于50MB。

> **另见**
> - [Odoo在线学习：注册免费域名](https://www.odoo.com/slides/slide/register-a-free-domain-name-1663)

<a id="odoo-sh"></a>

### Odoo.sh

前往应用并在菜单中点击更新应用列表。在列表中搜索您的模块并进行安装。

> **另见**
> [Odoo.sh简介](https://www.odoo.com/documentation/19.0/administration/odoo_sh.html)

<a id="what-s-next"></a>

## 接下来是什么？

在导入并安装模块之后、上线之前，请务必检查SEO和重定向以及您的域名。

> **另见**
> **SEO和重定向**
>
> - [搜索引擎优化（SEO）](https://www.odoo.com/documentation/19.0/applications/websites/website/structure/seo.html)
> - [URL重定向映射](https://www.odoo.com/documentation/19.0/applications/websites/website/structure/pages.html#website-pages-url-redirection)
>
> **域名**
>
> - [配置现有域名](https://www.odoo.com/documentation/19.0/applications/websites/website/configuration/domain_names.html#domain-name-existing)

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/howtos/website_themes/going_live.html
