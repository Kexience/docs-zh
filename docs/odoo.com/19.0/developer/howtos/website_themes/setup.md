---
source_url: https://www.odoo.com/documentation/19.0/developer/howtos/website_themes/setup.html
source_hash: sha256:6824387f3b2627f7c0e391289e87b743b9e134b92de585e80c042ab15b003598
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

<a id="setup"></a>

# 设置

在本章中，您将学习：

- 设置本地开发环境。
- Odoo数据库结构概述。
- 在本地环境中导出和导入Odoo数据库。
- 让Odoo实例正常运行。

<a id="install"></a>

## 安装

有多种方式可以[安装Odoo](https://www.odoo.com/documentation/19.0/administration/on_premise.html)，具体取决于预期用例。本文档假设您使用[源码安装](https://www.odoo.com/documentation/19.0/administration/on_premise/source.html)（从源码运行Odoo），这最适合Odoo设计师和开发者。

## 数据库

<a id="structure"></a>

### 结构

每个Odoo应用的工作方式类似；它们都是用相同的逻辑构建的。一个模型包含字段和关联到其他模型的关系字段。每个模型都有代表其所有字段的视图，包括后端视图和前端视图。

<a id="models"></a>

#### 模型

Odoo的基础是模型。模型使用字段来记录数据。记录存储在数据库中：因此它们关联到一个模型。在Odoo中，您可以通过启用[开发者模式](https://www.odoo.com/documentation/19.0/applications/general/developer_mode.html#developer-mode)，然后前往设置 ‣ 技术 ‣ 数据库结构：模型，在后端中找到不同的模型。

![模型页面](https://www.odoo.com/documentation/19.0/_images/models-page.png)

<a id="fields"></a>

#### 字段

在模型中，我们将集中管理字段（我们需要在代码中定位的字段名称）。

> **另见**
> [字段和小部件](https://www.odoo.com/documentation/19.0/applications/studio/fields.html)

<a id="classic-fields"></a>

##### 经典字段

- 日期
- 字符
- 选择
- …

<a id="relational-fields"></a>

##### 关系字段

关系字段调用来自另一个模型的字段。它们允许您将模型关联在一起并使它们轻松交互。换句话说，当您使用关系字段时，您将一条记录与另一条记录（位于另一个模型上）关联起来，使您能够检索位于此关联记录上的字段内容。

- **Many2one**字段通过从另一个模型上的记录列表中选择一条记录来填写（从*多条*记录中，您选择*一条*）。例如，报价单上的*客户*字段让您从*联系人*模型上的多个客户列表中选择一个客户。
- **One2many**字段是对现有many2one关系的反向搜索。例如，您可以在一个联系人上列出其所有现有报价单（从*一条*记录中，您显示*多条*）。
- **Many2many**字段通过从另一个模型上的记录列表中选择一条或多条记录来填写。例如，您可以在一个产品上放置多个标签，并且多个产品可以使用相同的标签（从*多条*记录中，您可以选择*多条*）。

<a id="views"></a>

#### 视图

视图定义应如何向最终用户显示记录。它们用XML指定，这意味着它们可以独立于其代表的模型进行编辑。它们非常灵活，允许对其控制的界面进行深度定制。

<a id="backend-vs-frontend"></a>

##### 后端 vs. 前端

- **后端视图**：看板、列表、表单等。
- **前端视图**：QWeb

<a id="static-vs-dynamic"></a>

##### 静态 vs. 动态

- **静态页面**具有稳定的内容，例如主页。您可以定义它们的URL并设置一些属性，如已发布、已索引等。
- **动态页面**是动态生成的，例如产品页面。它们的URL是动态的，默认所有人都可以访问（这可以通过配置访问权限来更改）。

<a id="base-vs-inherited-vs-duplicated"></a>

##### 基础视图 vs. 继承视图 vs. 复制视图

- **基础视图：**由Odoo原生实现的视图。它直接从其模型派生。绝不应修改基础视图，因为它允许在不覆盖客户修改的情况下更新Odoo数据库。

修改始终在复制视图或继承视图中进行，两者有一些区别：

- **继承视图**始终具有`inherit_id`，并基于其继承的基础视图的源码应用修改。
- **复制视图**是另一个视图的复制品。大多数情况下，当最终用户通过网站构建器应用修改时，Odoo会创建这种视图。此机制可防止在模块更新时丢失数据，因为只有源视图会被更新，而复制视图不会被更新。如果存在复制视图，则原始视图和复制视图在列表中都可见，但只有复制视图具有`external_id`（设置了`external_id`意味着该视图已由模块的源码创建）。

### 导入现有数据库

> **注意**
> 如果您不需要导入现有数据库，可以直接前往[主题](./theming.md)章节。

#### 转储

<a id="odoo-saas"></a>

##### Odoo SaaS

1. 使用具有足够访问权限的用户帐户登录。
2. 前往`<database_url>/saas_worker/dump`。

<a id="odoo-sh"></a>

##### Odoo.sh

1. 连接到Odoo.sh。
2. 选择您要备份的分支。
3. 选择BACKUPS选项卡。
4. 单击Create Backup按钮。
5. 该过程结束后，会出现一条通知。打开它并单击Go to Backup按钮。
6. 单击Download图标。在Purpose下选择Testing，在Filestore下选择With filestore。
   ![下载备份](https://www.odoo.com/documentation/19.0/_images/download-backup.png)
7. 当转储准备好下载时，您会收到一条通知。打开它并单击Download以获取您的转储。
   ![数据库备份](https://www.odoo.com/documentation/19.0/_images/database-backup.png)

<a id="move-filestore"></a>

#### 移动文件存储

复制filestore文件夹中包含的所有文件夹，并将它们粘贴到计算机上的以下位置：

- macOS：`/Users/<User>/Library/Application Support/Odoo/filestore/<database_name>`
- Linux：`/home/<User>/.local/share/Odoo/filestore/<database_name>`

> **注意**
> `/Library`是一个隐藏文件夹。

<a id="database-setup"></a>

#### 数据库设置

创建一个空数据库。

```bash
createdb <database_name>
```

将SQL文件导入到您刚刚创建的数据库中。

```bash
psql <database_name> < dump.sql
```

重置管理员用户密码。

```bash
psql \c
<database_name>
update res_users set login='admin', password='admin' where id=2;
```

如有必要，禁用双因素身份验证强制策略选项。

```bash
psql <database-name>
update res_users set totp_secret='' where id=2;
```

## 入门

<a id="running-odoo"></a>

### 运行Odoo

一旦设置好所有依赖项，就可以通过运行`odoo-bin`（服务器的命令行界面）来启动Odoo。它位于Odoo社区版目录的根目录。

- [运行Odoo](https://www.odoo.com/documentation/19.0/administration/on_premise/source.html#install-source-running-odoo)
- [Docker](https://hub.docker.com/_/odoo/)

要配置服务器，您可以指定命令行参数或配置文件。下面介绍第一种方法。

[CLI](../../reference/cli.md#reference-cmdline)提供了与Odoo相关的多种功能。您可以使用它来[运行服务器](../../reference/cli.md#reference-cmdline-server)、搭建Odoo主题、填充数据库或统计代码行数。

<a id="shell-script"></a>

### Shell脚本

[运行服务器](../../reference/cli.md#reference-cmdline-server)的一种典型方法是将所有命令行参数添加到`.sh`脚本中。

> **示例**
> ```xml
./odoo-bin --addons-path=../enterprise,addons --db-filter=<database> -d <database> -i website --dev=xml --without-demo=True
```

| 文件夹 | 描述 |
|---|---|
| [`--addons-path`](../../reference/cli.md#cmdoption-odoo-bin-addons-path) | 存储模块的目录的逗号分隔列表。将扫描这些目录以查找模块。 |
| [`-d`](../../reference/cli.md#cmdoption-odoo-bin-d) [`--database`](../../reference/cli.md#cmdoption-odoo-bin-d) | 安装或更新模块时使用的数据库。 |
| [`--db-filter`](../../reference/cli.md#cmdoption-odoo-bin-db-filter) | 隐藏与过滤器不匹配的数据库。 |
| [`-i`](../../reference/cli.md#cmdoption-odoo-bin-i) [`--init`](../../reference/cli.md#cmdoption-odoo-bin-i) | 在运行服务器之前要安装的模块的逗号分隔列表。（需要`-d`） |
| [`-u`](../../reference/cli.md#cmdoption-odoo-bin-u) [`--update`](../../reference/cli.md#cmdoption-odoo-bin-u) | 在运行服务器之前要更新的模块的逗号分隔列表。（需要`-d`） |
| [`--reinit`](../../reference/cli.md#cmdoption-odoo-bin-reinit) | 在启动服务器之前要重新初始化的模块的逗号分隔列表。（需要`-d`） |
| [`--dev`](../../reference/cli.md#cmdoption-odoo-bin-dev) | 功能的逗号分隔列表。仅用于开发目的。[更多信息](../../reference/cli.md#reference-cmdline-dev) |
| [`--without-demo`](../../reference/cli.md#cmdoption-odoo-bin-without-demo) | 阻止服务器加载演示数据。 |

<a id="sign-in"></a>

### 登录

服务器启动后（打印INFO日志`odoo.modules.loading: Modules loaded.`），在网页浏览器中打开[http://localhost:8069](http://localhost:8069)并使用基础管理员帐户登录。

在电子邮件处输入**admin**，在密码处输入**admin**。

![欢迎主页](https://www.odoo.com/documentation/19.0/_images/welcome-homepage.png)

按*CTRL+C*停止服务器。如有需要，按两次。

<a id="developer-mode"></a>

### 开发者模式

开发者模式也称为调试模式，对开发很有用，因为它可以访问其他工具。在接下来的章节中，假设您已启用开发者模式。

> **另见**
> [开发者模式（调试模式）](https://www.odoo.com/documentation/19.0/applications/general/developer_mode.html)

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/howtos/website_themes/setup.html
