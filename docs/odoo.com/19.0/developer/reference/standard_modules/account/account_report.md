---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/standard_modules/account/account_report.html
source_hash: sha256:74e2ae2e22cc8c3cdc58abc1dde01d23f1cb2bf183ef0c0e687f9dd79cdb9d1d
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 报表

## 来自`account`的原始定义

`model odoo.addons.account.models.account_report.AccountReport(env: Environment, ids: tuple[IdType, ...], prefetch_ids: Reversible[IdType])`

`_name = account.report`

`name: str`

- **必填**
- **名称** — 名称

`line_ids: Sequence[odoo.orm.commands.Command]`

- **名称** — 行
- **关联模型** — [account.report.line](./account_report_line.md#model-account-report-line)

`column_ids: Sequence[odoo.orm.commands.Command]`

- **名称** — 列
- **关联模型** — account.report.column

`root_report_id: int`

- **名称** — 根报表
- **关联模型** — [account.report](#model-account-report)

此报表作为其变体所基于的报表。

`country_id: int`

- **名称** — 国家
- **关联模型** — res.country
- **可能值** — [odoo/addons/base/data/res_country_data.xml](https://github.com/odoo/odoo/blob/19.0/odoo/addons/base/data/res_country_data.xml)

`only_tax_exigible: bool`

- **名称** — 仅应税行

`availability_condition: str`

- **名称** — 可用性
- **选项** — `country`：国家匹配 `coa`：会计科目表匹配 `always`：始终

`load_more_limit: int`

- **名称** — 加载更多限制

`search_bar: bool`

- **名称** — 搜索栏

`default_opening_date_filter: str`

- **名称** — 默认打开
- **选项** — `this_year`：今年 `this_quarter`：本季度 `this_month`：本月 `today`：今天 `previous_month`：上月 `previous_quarter`：上季度 `previous_year`：去年 `this_return_period`：本申报期 `previous_return_period`：上一申报期

`filter_multi_company: str`

- **名称** — 多公司
- **选项** — `selector`：使用公司选择器 `tax_units`：使用税务单元

`filter_date_range: bool`

- **名称** — 日期范围

`filter_show_draft: bool`

- **名称** — 草稿分录

`filter_unreconciled: bool`

- **名称** — 未对账分录

`filter_unfold_all: bool`

- **名称** — 展开全部

`filter_period_comparison: bool`

- **名称** — 期间比较

`filter_growth_comparison: bool`

- **名称** — 增长比较

`filter_journals: bool`

- **名称** — 日记账

`filter_analytic: bool`

- **名称** — 分析筛选

`filter_hierarchy: str`

- **名称** — 会计科目组
- **选项** — `by_default`：默认启用 `optional`：可选 `never`：从不

`filter_account_type: str`

- **名称** — 科目类型
- **选项** — `both`：应付和应收 `payable`：应付 `receivable`：应收 `disabled`：已禁用

`filter_partner: bool`

- **名称** — 业务伙伴

`allow_foreign_vat: bool`

- **名称** — 允许国外增值税

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/standard_modules/account/account_report.html
