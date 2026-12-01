---
source_url: https://www.odoo.com/documentation/19.0/developer/howtos/upgrade_custom_db.html
source_hash: sha256:c945649678ce32d6d1ffcf26f86a4e9763731cf4d8d25133c2c46dbc3db0b3e8
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 升级定制化数据库

升级到新版本的Odoo可能颇具挑战，尤其是当您使用的数据库包含定制模块时。本页旨在解释升级包含定制模块的数据库的技术流程。请参阅[升级文档](https://www.odoo.com/documentation/19.0/administration/upgrade.html)，了解如何在没有定制模块的情况下升级数据库的指导。

我们将定制模块视为扩展Odoo标准代码且并非使用Studio应用构建的任何模块。在升级此类模块之前，或在请求升级此类模块之前，请查看[服务等级协议（SLA）](https://www.odoo.com/documentation/19.0/administration/upgrade.html#upgrade-sla)，以确认由谁负责。

在处理我们所称的数据库**定制升级**时，请牢记升级的目标：

1. 保持受支持
2. 获取最新功能
3. 享受性能提升
4. 减少技术债务
5. 受益于安全性改进

随着Odoo的每个新版本，都会引入变更。这些变更可能会影响已开发定制所基于的模块。这就是为什么升级包含定制模块的数据库需要额外步骤来升级源代码的原因。

以下是升级定制化数据库需遵循的步骤：

1. [停止开发并对其提出质疑](#upgrade-custom-stop-developments)。
2. [请求已升级的数据库](#upgrade-custom-request-upgrade)。
3. [使您的模块可在空数据库上安装](#upgrade-custom-empty-database)。
4. [使您的模块可在已升级的数据库上安装](#upgrade-custom-upgraded-database)。
5. [进行广泛测试并演练](#upgrade-custom-testing-rehearsal)。
6. [升级生产数据库](#upgrade-custom-production)。

<a id="step-1-stop-the-developments"></a>

## 步骤1：停止开发

开始升级需要投入和开发资源。如果同时继续进行开发，每次更改这些功能时，都需要重新升级和测试。这就是为什么我们建议在开始升级流程时完全冻结代码库的原因。不用说，错误修复不受此建议限制。

停止开发后，最佳做法是评估已完成的开发，并将其与当前版本和目标版本之间引入的功能进行比较。尽可能对这些开发提出质疑，并寻找功能性替代方案。消除您的开发与Odoo标准版本之间的冗余将使升级流程更为轻松，并减少技术债务。

> **注意**
> 您可以在[版本说明](https://odoo.com/page/release-notes)中找到有关版本之间变更的信息。

<a id="step-2-request-an-upgraded-database"></a>

## 步骤2：请求已升级的数据库

在定制模块的开发已停止，且已对实现的功能提出质疑以消除冗余和不必要的代码后，下一步是请求已升级的测试数据库。为此，请根据数据库的托管类型，按照[获取已升级的测试数据库](https://www.odoo.com/documentation/19.0/administration/upgrade.html#upgrade-request-test)中提到的步骤操作。

此阶段的目的不是开始在已升级的数据库中使用定制模块，而是确保标准升级流程顺利运行，且测试数据库已正确交付。如果并非如此，且升级请求失败，请通过[支持页面](https://odoo.com/help?stage=migration)选择与测试升级相关的选项，请求Odoo的协助。

## 步骤3：空数据库

在处理已升级的测试数据库之前，我们建议先使定制开发在升级目标版本的空数据库上运行。这可确保定制与新版本的Odoo兼容，有助于分析其行为以及与新功能的交互，并保证在升级数据库时不会引起任何问题。

使定制模块在空数据库上运行，还有助于避免生产数据库中可能存在的变更和错误配置（如Studio定制、定制化网站页面、电子邮件模板或翻译）。它们与定制模块没有内在关联，可能会在此升级阶段引发不必要的问题。

为使定制模块在空数据库上运行，我们建议遵循以下步骤：

1. [使定制模块可安装](#upgrade-custom-empty-database-modules-installable)
2. [测试与修复](#upgrade-custom-empty-database-test-fixes)
3. [清理代码](#upgrade-custom-empty-database-clean-code)
4. [使标准测试成功运行](#upgrade-custom-empty-database-standard-test)

<a id="make-custom-modules-installable"></a>

### 使定制模块可安装

第一步是使定制模块可在新版本的Odoo中安装。这意味着，首先要确保在安装期间没有回溯或警告。为此，请在新版本Odoo的空数据库中逐个安装定制模块，并修复由此出现的回溯和警告。

此流程将有助于检测模块安装期间的问题。例如：

- 无效的模块依赖。
- 语法变更：资源声明、OWL更新、attrs。
- 对已不存在或已重命名的标准字段、模型、视图的引用。
- 已移动或已从视图中移除的Xpath。
- 已重命名或已移除的方法。
- …

<a id="test-and-fixes"></a>

### 测试与修复

在安装模块时不再出现回溯后，下一步是测试它们。即使定制模块可在空数据库上安装，也不能保证其执行期间没有错误。因此，我们鼓励全面测试所有定制，以确保一切按预期运行。

此流程将有助于检测在模块安装期间未发现、只能在运行时检测到的进一步问题。例如，对标准Python或OWL函数的已弃用调用、对不存在的标准字段的引用等。

我们建议测试所有定制，尤其是以下元素：

- 视图
- 电子邮件模板
- 报表
- 服务器动作和自动化动作
- 标准工作流中的变更
- 计算字段

我们还鼓励编写自动化测试，以在测试迭代期间节省时间、提高测试覆盖率，并确保引入的变更和修复不会破坏现有流程。如果定制中已实现测试，请确保将其升级到新版本的Odoo并成功运行，修复可能存在的问题。

<a id="clean-the-code"></a>

### 清理代码

在升级流程的此阶段，我们还建议尽可能清理代码。这包括：

- 删除冗余和不必要的代码。
- 删除现已成为Odoo标准一部分的功能，如[步骤1：停止开发](#upgrade-custom-stop-developments)中所述。
- 如果不再需要，清理注释掉的代码。
- 如有需要，重构代码（函数、字段、视图、报表等）。

<a id="standard-tests"></a>

### 标准测试

完成上述步骤后，我们建议确保与定制模块的依赖相关的所有标准测试均通过。标准测试可确保验证代码逻辑并防止数据损坏。它们将帮助您在处理数据库之前识别错误或不良行为。

如果有标准测试失败，我们建议分析其失败原因：

- 定制改变了标准工作流：将标准测试适配到您的工作流。
- 定制未考虑特殊流程：调整您的定制以确保其适用于所有标准工作流。

## 步骤4：已升级的数据库

当定制模块可在空数据库中安装并正常运行后，就该使其在[已升级的数据库](https://www.odoo.com/documentation/19.0/administration/upgrade.html#upgrade-request-test)上运行了。

为确保定制代码在新版本中完美运行，请遵循以下步骤：

- [迁移数据](#upgrade-custom-upgraded-database-migrate-data)
- [测试定制模块](#upgrade-custom-upgraded-database-test-custom)

### 迁移数据

在升级定制模块期间，您可能需要使用[升级脚本](../reference/upgrades/upgrade_scripts.md)将源代码的变更反映到其相应数据中。结合升级脚本，您还可以使用[升级工具](../reference/upgrades/upgrade_utils.md)及其辅助函数。

- 在定制代码升级期间重命名的任何技术数据（模型、字段、外部标识符）都应使用升级脚本重命名，以避免在模块升级期间丢失数据。另请参阅：`rename_field()`、`rename_model()`、`rename_xmlid()`。
- 从较新版本Odoo的源代码中移除并在标准升级流程中从数据库中移除的标准模型的数据，如果旧模型表仍然存在，可能需要从中恢复。
  > > **示例**
  > > 模型`sale.subscription`的定制字段不会从Odoo 15自动迁移到Odoo 16（当时该模型已合并到`sale.order`中）。在这种情况下，可以在升级脚本上执行SQL查询，将数据从一个表移动到另一个表。请注意，所有列／字段必须已存在，因此请考虑在`post-`脚本中执行此操作（请参阅[升级脚本的阶段](../reference/upgrades/upgrade_scripts.md#upgrade-scripts-phases)）。
  > >
  > > 剧透
  > >
  > > ```python
def migrate(cr, version):
   cr.execute(
      """
      UPDATE sale_order so
         SET custom_field = ss.custom_field
        FROM sale_subscription ss
       WHERE ss.new_sale_order_id = so.id
      """
   )
```
  > >
  > > 有关[升级脚本](../reference/upgrades/upgrade_scripts.md)的更多信息，请查看文档。

升级脚本还可用于：

- 缩短升级的处理时间。例如，通过使用SQL查询，在具有过多记录的模型上存储已存储的计算字段的值。
- 如果其值的计算发生变化，重新计算字段。另请参阅`recompute_fields()`。
- 卸载不需要的定制模块。另请参阅`remove_module()`。
- 纠正错误数据或错误配置。

<a id="running-and-testing-upgrade-scripts"></a>

#### 运行和测试升级脚本

由于Odoo Online数据库上不允许安装包含Python文件的定制模块，因此无法在此平台上运行升级脚本。

如[获取已升级的测试数据库](https://www.odoo.com/documentation/19.0/administration/upgrade.html#upgrade-request-test)的`Odoo.sh`选项卡中所解释，Odoo.sh已与升级平台集成。

当暂存分支的升级处于“Update on commit”模式时，每次向该分支推送提交，都会恢复已升级的备份并更新所有定制模块。此更新包括升级脚本的执行。

在升级生产数据库时，升级脚本的执行也是平台在恢复已升级的数据库时对定制模块进行更新的一部分。

从[升级平台](https://upgrade.odoo.com)收到数据库的已升级转储后，请部署数据库，并通过在Shell中调用命令[odoo-bin](../reference/cli.md)更新所有定制模块。要更新定制模块，请使用选项：`-u <modules>, --update <modules>`。

> **重要**
> 如[CLI文档](../reference/cli.md)中所述，用于调用CLI的命令取决于您安装Odoo的方式。

<a id="test-the-custom-modules"></a>

### 测试定制模块

为确保定制模块与已升级数据库中的数据正常配合，还需要对其进行测试。这有助于确保数据库中存储的标准数据和定制数据均一致，且在升级过程中没有丢失任何内容。

需注意的事项：

- 视图无法运行：在升级期间，如果某个视图因其内容引起问题，该视图会被禁用。您可以在升级报告中找到有关已禁用视图的信息。此视图需要重新激活（如果不再有用，则删除）。为实现此目的，我们建议使用升级脚本。
- [模块数据](../tutorials/define_module_data.md)未更新：具有`noupdate`标志的定制记录在新数据库中升级模块时不会更新。对于因新版本变更而需要更新的定制数据，我们建议使用升级脚本进行更新。另请参阅：`update_record_from_xml()`。

<a id="step-5-testing-and-rehearsal"></a>

## 步骤5：测试与演练

当定制模块在已升级的数据库中正常运行后，进行另一轮测试以评估数据库可用性并检测先前测试中可能遗漏的任何问题至关重要。有关测试已升级数据库的更多信息，请查看[测试新版本的数据库](https://www.odoo.com/documentation/19.0/administration/upgrade.html#upgrade-testing)。

如[升级生产数据库](https://www.odoo.com/documentation/19.0/administration/upgrade.html#upgrade-production)中所述，标准升级脚本和您的数据库都在不断发展。因此，强烈建议频繁请求新的已升级测试数据库，并确保升级流程仍然成功。

除此之外，请在升级生产数据库前一天对升级流程进行完整演练，以避免升级期间出现不良行为，并检测迁移数据可能出现的任何问题。

<a id="step-6-production-upgrade"></a>

## 步骤6：生产升级

当您确信可以升级生产数据库后，请根据数据库的托管类型，按照[升级生产数据库](https://www.odoo.com/documentation/19.0/administration/upgrade.html#upgrade-production)中描述的流程操作。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/howtos/upgrade_custom_db.html
