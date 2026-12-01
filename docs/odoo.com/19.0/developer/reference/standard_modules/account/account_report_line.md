---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/standard_modules/account/account_report_line.html
source_hash: sha256:e1ed6d97038833f1ac8d2df565b12a2dcb1a37aeb0c6a927dd14a258334ecdd4
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 报表行

## 来自`account`的原始定义

`model odoo.addons.account.models.account_report.AccountReportLine(env: Environment, ids: tuple[IdType, ...], prefetch_ids: Reversible[IdType])`

`_name = account.report.line`

`name: str`

- **必填**
- **名称** — 名称

`expression_ids: Sequence[odoo.orm.commands.Command]`

- **名称** — 表达式
- **关联模型** — account.report.expression

`report_id: int`

- **必填**
- **名称** — 父级报表
- **关联模型** — [account.report](./account_report.md#model-account-report)

`hierarchy_level: int`

- **必填**
- **名称** — 层级

`parent_id: int`

- **名称** — 父级行
- **关联模型** — [account.report.line](#model-account-report-line)

`children_ids: Sequence[odoo.orm.commands.Command]`

- **名称** — 子行
- **关联模型** — [account.report.line](#model-account-report-line)

`foldable: bool`

- **名称** — 可折叠

默认情况下，我们始终展开可以展开的行。如果勾选此项，该行默认不会展开，并将显示一个折叠按钮。

`print_on_new_page: bool`

- **名称** — 在新页面打印

勾选后，此行及其之后的所有内容将在新页面上打印。

`action_id: int`

- **名称** — 动作
- **关联模型** — ir.actions.actions

设置此字段会将该行变为链接，点击时执行该动作。

`hide_if_zero: bool`

- **名称** — 为零时隐藏

当此行及其子行的所有列均为0时，此行及其子行将被隐藏。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/standard_modules/account/account_report_line.html
