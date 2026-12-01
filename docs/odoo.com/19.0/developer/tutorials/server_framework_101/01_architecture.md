---
source_url: https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/01_architecture.html
source_hash: sha256:01fafc0305c3196dd18549cbb0e4c3e043971ccb4dacf810aa9f98b55edc9bda
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 第1章：架构概述

<a id="multitier-application"></a>

## 多层应用

Odoo遵循[多层架构](https://en.wikipedia.org/wiki/Multitier_architecture)，意味着表示层、业务逻辑和数据存储是分离的。更具体地说，它使用三层架构（图片来自维基百科）：

![三层架构](https://www.odoo.com/documentation/19.0/_images/three_tier.svg)

表示层是HTML5、JavaScript和CSS的组合。逻辑层完全用Python编写，而数据层仅支持PostgreSQL作为RDBMS。

根据您的模块的范围，Odoo开发可以在这些层中的任何一层中进行。因此，在继续之前，如果您对这些主题还没有达到中级水平，温习一下记忆可能是个好主意。

为了学习本教程，您需要具备非常基础的HTML知识和中级的Python水平。高级主题将需要更多其他方面的知识。有许多可免费获取的教程，因此我们无法推荐其中某一个，因为这取决于您的背景。

供参考，这是官方的[Python教程](https://docs.python.org/3.7/tutorial/)。

> **注意**
> 自15.0版本起，Odoo正在积极过渡到使用其自主开发的[OWL框架](https://odoo.github.io/owl/)作为其表示层的一部分。旧版JavaScript框架仍受支持，但将随着时间的推移被弃用。这将在高级主题中进一步讨论。

## Odoo模块

服务器和客户端扩展都打包为*模块*，可选择加载到*数据库*中。模块是针对单一用途的功能和数据的集合。

Odoo模块既可以向Odoo系统添加全新的业务逻辑，也可以更改和扩展现有业务逻辑。可以创建一个模块，将您所在国家的会计规则添加到Odoo的通用会计支持中，而另一个模块可以添加对公交车队实时可视化的支持。

在Odoo中，一切都始于模块，也终于模块。

术语：开发者将其业务功能归集到Odoo*模块*中。主要面向用户的模块被标记并公开为*应用*，但大多数模块不是应用。*模块*也可称为*附加模块*，Odoo服务器找到它们所在的目录构成`addons_path`。

<a id="composition-of-a-module"></a>

### 模块的组成

一个Odoo模块**可以**包含许多元素：

`Business objects`

业务对象（例如发票）被声明为Python类。由于ORM层，这些类中定义的字段会自动映射到数据库列。

`Object views`

定义用户界面显示。

`Data files`

声明模型数据的XML或CSV文件：

- [视图](../../reference/user_interface/view_architectures.md)或[报表](../../reference/backend/reports.md#reference-reports)、
- 配置数据（模块参数化、[安全规则](../../reference/backend/security.md#reference-security)）、
- 演示数据
- 等等

`Web controllers`

处理来自网页浏览器的请求。

`Static web data`

网站界面或网站使用的图片、CSS或JavaScript文件。

这些元素都不是强制性的。有些模块可能只添加数据文件（例如特定国家的会计配置），而其他模块可能只添加业务对象。在本培训期间，我们将创建业务对象、对象视图和数据文件。

<a id="module-structure"></a>

### 模块结构

每个模块都是*模块目录*中的一个目录。使用[`--addons-path`](../../reference/cli.md#cmdoption-odoo-bin-addons-path)选项指定模块目录。

Odoo模块由其[清单文件](../../reference/backend/module.md#reference-module-manifest)声明。

当Odoo模块包含业务对象（即Python文件）时，它们被组织为带有`__init__.py`文件的[Python包](https://docs.python.org/3/tutorial/modules.html#packages)。该文件包含模块中各种Python文件的导入说明。

以下是简化的模块目录：

```bash
module
├── models
│   ├── *.py
│   └── __init__.py
├── data
│   └── *.xml
├── __init__.py
└── __manifest__.py
```

<a id="odoo-editions"></a>

## Odoo版本

Odoo提供[两个版本](https://www.odoo.com/page/editions)：Odoo Enterprise（许可和共享源码）和Odoo Community（开源）。除支持或升级等服务外，企业版还为Odoo提供额外功能。从技术角度来看，这些功能只是在社区版提供的模块之上安装的新模块。

准备好开始了吗？现在是[编写您自己的应用程序](./02_newapp.md)的时候了！

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/01_architecture.html
