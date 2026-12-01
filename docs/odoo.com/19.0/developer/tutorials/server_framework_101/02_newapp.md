---
source_url: https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/02_newapp.html
source_hash: sha256:7152f913555acb9260b037e436256e57da1d9b2a0319f1d45306e9c914eb620b
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 第2章：新应用

本章的目的是为创建一个全新的Odoo模块奠定基础。我们将从零开始，以让Odoo识别我们的模块所需的最少内容起步。在接下来的章节中，我们将逐步添加功能，以构建一个真实的业务案例。

<a id="the-real-estate-advertisement-module"></a>

## 房地产广告模块

我们的新模块将涵盖一个非常具体的业务领域，因此未包含在标准模块集中：房地产。值得注意的是，在开发新模块之前，最佳做法是验证Odoo是否已提供满足该特定业务案例的方法。

以下是包含一些广告的主列表视图概览：

![列表视图01](https://www.odoo.com/documentation/19.0/_images/overview_list_view_01.png)

表单视图顶部区域汇总了该房产的重要信息，例如名称、房产类型、邮政编码等。第一个选项卡包含描述该房产的信息：卧室、居住面积、车库、花园……

![表单视图01](https://www.odoo.com/documentation/19.0/_images/overview_form_view_01.png)

第二个选项卡列出了该房产的报价。我们可以在此看到，潜在买家可以报出高于或低于预期售价的价格。是否接受报价由卖方决定。

![表单视图02](https://www.odoo.com/documentation/19.0/_images/overview_form_view_02.png)

以下是一段展示该模块工作流程的简短视频。

希望本视频能尽快录制完成:-)

<a id="prepare-the-addon-directory"></a>

## 准备附加模块目录

**参考**：与本主题相关的文档可在[清单文件](../../reference/backend/module.md#reference-module-manifest)中找到。

> **注意**
> **目标**：本节的目标是让Odoo识别我们的新模块，该模块目前将是一个空壳。它将列在应用中：
>
> ![新模块出现在列表中](https://www.odoo.com/documentation/19.0/_images/app_in_list.png)

模块创建的第一步是创建其目录。在`tutorials`目录中，添加新目录`estate`。

一个模块必须至少包含2个文件：`__manifest__.py`文件和`__init__.py`文件。`__init__.py`文件目前可以保持为空，我们将在下一章再回到它。另一方面，`__manifest__.py`文件必须描述我们的模块，不能保持为空。它唯一必需的字段是`name`，但它通常包含更多信息。

以[CRM文件](https://github.com/odoo/odoo/blob/67a952f30731fc00941587ae165b7a885da0e77e/addons/crm/__manifest__.py)为例进行查看。除了提供模块的描述（`name`、`category`、`summary`、`website`……）之外，它还列出了其依赖项（`depends`）。依赖项意味着Odoo框架将确保在安装我们的模块之前先安装这些模块。此外，如果卸载其中一个依赖项，则我们的模块以及**依赖于它的任何其他模块也将被卸载**。想想您最喜欢的Linux发行版包管理器（`apt`、`dnf`、`pacman`……）：Odoo以相同的方式工作。

> **练习**
> 创建所需的附加模块文件。
>
> 创建以下文件夹和文件：
>
> - `/home/$USER/src/tutorials/estate/__init__.py`
> - `/home/$USER/src/tutorials/estate/__manifest__.py`
>
> `__manifest__.py`文件应仅定义我们的模块的名称和依赖项。目前唯一必需的框架模块是`base`。

重新启动Odoo服务器并转到应用。单击“更新应用列表”，搜索`estate`，然后……瞧，您的模块出现了！没有出现吗？可以尝试移除默认的“应用”筛选器;-)

> **警告**
> 请记住按上一章所述启用[开发者模式](https://www.odoo.com/documentation/19.0/applications/general/developer_mode.html#developer-mode)。否则您将看不到“更新应用列表”按钮。

> **练习**
> 将您的模块设为“应用”。
>
> 向`__manifest__.py`添加适当的键，以便在启用“应用”筛选器时显示该模块。

您甚至可以安装该模块！但显然它是一个空壳，因此不会出现任何菜单。

一切顺利吗？如果是，那就[创建我们的第一个模型](./03_basicmodel.md)吧！

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/02_newapp.html
