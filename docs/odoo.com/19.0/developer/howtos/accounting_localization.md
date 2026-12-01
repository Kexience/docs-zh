---
source_url: https://www.odoo.com/documentation/19.0/developer/howtos/accounting_localization.html
source_hash: sha256:501520133dae08a387f4c0bfc841f5dbf7a521a141715057e203a004fb98f327
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 会计本地化

> **警告**
> 本教程需要了解如何在Odoo中构建模块的知识（参见[服务器框架101](../tutorials/server_framework_101.md)）。

<a id="installation-procedure"></a>

## 安装流程

在安装[account](https://github.com/odoo/odoo/blob/19.0/addons/account)模块时，与公司国家代码对应的本地化模块会自动安装。如果未设置国家代码或未找到本地化模块，则默认安装[l10n_generic_coa](https://github.com/odoo/odoo/blob/19.0/addons/l10n_generic_coa)(US)本地化模块。详情请查看[post init钩子](https://github.com/odoo/odoo/blob/19.0/addons/account/__init__.py)。

例如，如果公司的国家为`Switzerland`，则会安装[l10n_ch](https://github.com/odoo/odoo/blob/19.0/addons/l10n_ch)。

<a id="building-a-localization-module"></a>

## 构建本地化模块

基本`l10n_XX`模块的结构可以用以下`__manifest__.py`文件来描述：

```python
{
    "name": "COUNTRY - Accounting",
    "version": "1.0.0",
    "category": "Accounting/Localizations/Account Charts",
    "license": "LGPL-3",
    "depends": [
        "account",
    ],
    "data": [
        "data/other_data.xml",
        "views/xxxmodel_views.xml",
    ],
    "demo": [
        "demo/demo_company.xml",
    ]
}
```

您的工作树应如下所示

```bash
l10n_xx
├── data
│   ├── template
│   │   ├── account.account-xx.csv
│   │   ├── account.group-xx.csv
│   │   └── account.tax.group-xx.csv
│   └── other_data.xml
├── views
│   └── xxxmodel_views.xml
├── demo
│   └── demo_company.xml
├── models
│   ├── template_xx.py
│   └── __init__.py
├── __init__.py
└── __manifest__.py
```

在第一个文件`models/template_xx.py`中，我们设置了会计科目表的名称以及一些基本字段。

> **另见**
> [科目表模板参考](../reference/standard_modules/account.md)

> **示例**
> [addons/l10n_be/models/template_be.py](https://github.com/odoo/odoo/blob/19.0/addons/l10n_be/models/template_be.py)
>
> ```python
    def _get_be_template_data(self):
        return {
            'name': _('Base'),
            'visible': False,
            'code_digits': '6',
            'property_account_receivable_id': 'a400',
            'property_account_payable_id': 'a440',
            'downpayment_account_id': 'a46',
        }

    @template('be', 'res.company')
    def _get_be_res_company(self):
        return {
            self.env.company.id: {
                'account_fiscal_country_id': 'base.be',
                'bank_account_code_prefix': '550',
                'cash_account_code_prefix': '570',
                'transfer_account_code_prefix': '580',
                'account_default_pos_receivable_account_id': 'a4001',
                'income_currency_exchange_account_id': 'a754',
                'expense_currency_exchange_account_id': 'a654',
                'account_journal_suspense_account_id': 'a499',
                'account_journal_early_pay_discount_loss_account_id': 'a657000',
                'account_journal_early_pay_discount_gain_account_id': 'a757000',
                'account_sale_tax_id': 'attn_VAT-OUT-21-L',
                'account_purchase_tax_id': 'attn_VAT-IN-V81-21',
                'account_purchase_receipt_fiscal_position_id': 'fiscal_position_template_6',
                'default_cash_difference_income_account_id': 'a757100',
                'default_cash_difference_expense_account_id': 'a657100',
                'transfer_account_id': 'a58',
                'expense_account_id': 'a600',
                'income_account_id': 'a7000',
                'account_stock_journal_id': 'inventory_valuation',
                'account_stock_valuation_id': 'a300',
            },
        }

    @template('be', 'account.journal')
    def _get_be_account_journal(self):
        return {
            'sale': {'refund_sequence': True},
            'purchase': {'refund_sequence': True},
        }

    @template('be', 'account.reconcile.model')
```

## 会计科目表

<a id="account-tags"></a>

### 科目标签

> **另见**
> [科目标签参考](../reference/standard_modules/account/account_account_tag.md#reference-account-account-tag)

标签是对科目进行分类的一种方式。例如，假设你要创建一份有多行的财务报表，但却找不到按`code`分配科目的规则。解决方案是使用标签，每一报表行使用一个标签，以按你的需要筛选科目。

将标签放在`data/account_account_tag_data.xml`文件中。

> **示例**
> [addons/l10n_lt/data/template/account.account-lt.csv](https://github.com/odoo/odoo/blob/19.0/addons/l10n_lt/data/template/account.account-lt.csv)
>
> ```csv
"id","name","code","account_type","tag_ids","reconcile","non_trade","name@lt"
"account_account_template_1130","Software Acquisition Cost","1130","asset_non_current","l10n_lt.account_account_tag_a_1_3","False","","Programinės įrangos įsigijimo savikaina"
"account_account_template_1138","Amortization of Software Value (-)","1138","asset_non_current","l10n_lt.account_account_tag_a_1_3","False","","Programinės įrangos vertės amortizacija (−)"
"account_account_template_1200","Land Acquisition Cost","1200","asset_fixed","l10n_lt.account_account_tag_a_2_1","False","","Žemės įsigijimo savikaina"
"account_account_template_1201","Change of Land Value after Revaluation","1201","asset_fixed","l10n_lt.account_account_tag_a_2_1","False","","Žemės vertės pokytis dėl perkainojimo"
```

<a id="accounts"></a>

### 科目

> **另见**
> - [科目参考](../reference/standard_modules/account/account_account.md#reference-account-account)
> - [会计科目表](https://www.odoo.com/documentation/19.0/applications/finance/accounting/get_started/chart_of_accounts.html)

显然，没有科目就不存在会计科目表。你需要在`data/account.account.template.csv`中指定它们。

> **示例**
> [addons/l10n_ch/data/template/account.account-ch.csv](https://github.com/odoo/odoo/blob/19.0/addons/l10n_ch/data/template/account.account-ch.csv)
>
> ```csv
"id","name","code","account_type","reconcile","non_trade","name@de","name@it","name@fr"
"ch_coa_1060","Securities (with stock exchange price)","1060","asset_current","False","","Wertpapiere (mit Börsenkurs)","Titoli","Titres"
"ch_coa_1069","Accumulated depreciation on securities","1069","asset_current","False","","Kumulierte Abschreibungen auf Wertpapiere","Rettifica valore titoli","Ajustement de la valeur des titres"
"ch_coa_1090","Salary-Pass-Through Account","1090","asset_current","True","","Gehaltsdurchlaufkonto","Conto di trasferimento dello stipendio","Compte de transfert de salaire"
"ch_coa_1091","Transfer account: Salaries","1091","asset_current","True","","Transferkonto: Gehälter","Conto d'attesa - Salari","Compte d'attente pour salaires"
"ch_coa_1099","Transfer account: miscellaneous","1099","asset_current","True","","Transferkonto: Verschiedenes","Conto d'attesa - Altro","Compte d'attente autre"
"ch_coa_1100","Accounts receivable from goods and services (Debtors)","1100","asset_receivable","True","","Forderungen aus Lieferungen und Leistungen (Debitoren)","Crediti da forniture e prestazioni (debitori)","Débiteurs"
"ch_coa_1101","Receivable (PoS)","1101","asset_receivable","True","","Forderungen (PoS)","Crediti (Punti vendita)","Débiteurs (PoS)"
"ch_coa_1109","Del credere (Acc. depr. on debtors)","1109","asset_current","False","","Delkredere (Akontoabzug für Schuldner)","Del credere","Ducroire"
"ch_coa_1140","Advances and loans","1140","asset_current","False","","Vorschüsse und Darlehen","Anticipi e prestiti","Avances et prêts"
"ch_coa_1149","Advances and loans adjustments","1149","asset_current","False","","Anpassungen von Vorschüssen und Darlehen","Rettifica valore anticipi e prestiti","Ajustement de la valeur des avances et des prêts"
"ch_coa_1170","Input Tax (VAT) receivable on material, goods, services, energy","1170","asset_current","False","","Vorsteuer (MwSt.) auf Material, Waren, Dienstleistungen, Energie","IVA, imposta precedente su materiale, merce, servizi ed energia","Impôt préalable: TVA s/matériel, marchandises, prestations et énergie"
"ch_coa_1171","Input Tax (VAT) receivable on investments, other operating expenses","1171","asset_current","False","","Vorsteuer (MwSt.) auf Investitionen, sonstige betriebliche Aufwendungen","IVA, imposta precedente su investimenti e altri costi d’esercizio","Impôt préalable: TVA s/investissements et autres charges d’exploitation"
```

> **警告**
> - 避免使用`asset_cash``account_type`！实际上，银行和现金科目是在安装本地化模块时直接创建的，然后会链接到`account.journal`。
> - 对于通用情况，只需一个应付／应收类型的科目就足够了。但我们还需要定义一个PoS应收科目。（在科目表中链接）
> - 不要创建太多科目：200-300个就足够了。但大多数情况下，我们会尽量找到一个良好的平衡，使科目表在之后对大多数公司只需进行最少的调整。

<a id="account-groups"></a>

### 科目组

> **另见**
> [科目组参考](../reference/standard_modules/account/account_group.md#reference-account-group)

科目组用于描述会计科目表的层级结构。需要在报表中激活筛选器，然后当你展开到日记账分录时，它将显示科目的父级。

它通过前缀*start*／*end*来工作，因此每个编码开头介于*start*和*end*之间的科目都将以此`account.group`作为父级组。此外，科目组还可以拥有父级科目组，从而形成层级结构。

> **示例**
> [addons/l10n_il/data/template/account.group-il.csv](https://github.com/odoo/odoo/blob/19.0/addons/l10n_il/data/template/account.group-il.csv)
>
> | id | code_prefix_start | code_prefix_end | name | [name@he_IL](mailto:name%40he_IL) |
> |---|---|---|---|---|
> | il_group_100100 | 100100 | 100499 | Fixed Assets | רכוש קבוע |
> | il_group_101110 | 101110 | 101400 | Current Assets | רכוש שוטף |
> | il_group_101401 | 101401 | 101799 | Bank And Cash | בנק ומזומנים |
> | il_group_111000 | 111000 | 111999 | Current Liabilities | התחייבויות שוטפות |
> | il_group_112000 | 112000 | 112210 | Non-current Liabilities | התחייבויות לא שוטפות |
> | il_group_200000 | 200000 | 200199 | Sales Income | הכנסות ממכירות |
> | il_group_200200 | 200200 | 200300 | Other Income | הכנסות אחרות |
> | il_group_201000 | 201000 | 201299 | Cost of Goods | עלות המכר |
> | il_group_202000 | 202000 | 220900 | Expenses | הוצאות |
> | il_group_300000 | 300000 | 399999 | Capital And Shares | הון ומניות |

<a id="taxes"></a>

### 税

> **另见**
> - [税参考](../reference/standard_modules/account/account_tax.md#reference-account-tax)
> - [税](https://www.odoo.com/documentation/19.0/applications/finance/accounting/taxes.html)

要添加税，你首先需要指定财税头寸和税组。通常每种税率只需一个税组，但0%除外，因为你常常需要区分免税、0%、不征税、……等税。此模型只有两个必填字段：`name`和`country`。创建文件`data/template/account.tax.group-xx.csv`并列出分组。

税应至少属于一个财税头寸，但可由多个共享。如果你希望该税由所有财税头寸共享，请将该字段留空。

> **示例**
> [addons/l10n_uk/data/template/account.tax.group-uk.csv](https://github.com/odoo/odoo/blob/19.0/addons/l10n_uk/data/template/account.tax.group-uk.csv)
>
> ```csv
"id","name","country_id","tax_payable_account_id","tax_receivable_account_id","preceding_subtotal"
"tax_group_0","VAT 0%","base.uk","220200","220200","Subtotal"
"tax_group_5","VAT 5%","base.uk","220200","220200","Subtotal"
"tax_group_175","VAT 17.5%","base.uk","220200","220200","Subtotal"
"tax_group_20","VAT 20%","base.uk","220200","220200","Subtotal"
```

现在你可以通过`data/template/account.tax-xx.csv`文件添加税。你定义的第一个采购／销售税也会成为产品的默认采购／销售税。

> **示例**
> [addons/l10n_ae/data/template/account.tax-ae.csv](https://github.com/odoo/odoo/blob/19.0/addons/l10n_ae/data/template/account.tax-ae.csv)
>
> ```xml
"id","name","type_tax_use","amount","amount_type","description","invoice_label","tax_group_id","repartition_line_ids/repartition_type","repartition_line_ids/document_type","repartition_line_ids/tag_ids","repartition_line_ids/account_id","repartition_line_ids/factor_percent","fiscal_position_ids","original_tax_ids","repartition_line_ids/use_in_tax_closing","include_base_amount","price_include_override"
"uae_sale_tax_5_dubai","5% DU","sale","5.0","percent","Dubai","5%","ae_tax_group_5","base","invoice","1(b)B","","","account_fiscal_position_dubai","","","",""
"","","","","","","","","tax","invoice","1(b)T","uae_account_201017","","","","","",""
"","","","","","","","","base","refund","1(b)B","","","","","","",""
"","","","","","","","","tax","refund","1(b)T","uae_account_201017","","","","","",""
"uae_sale_tax_5_abu_dhabi","5% AZ","sale","5.0","percent","Abu Dhabi","5%","ae_tax_group_5","base","invoice","1(a)B","","","account_fiscal_position_abu_dhabi","uae_sale_tax_5_dubai","","",""
"","","","","","","","","tax","invoice","1(a)T","uae_account_201017","","","","","",""
"","","","","","","","","base","refund","1(a)B","","","","","","",""
"","","","","","","","","tax","refund","1(a)T","uae_account_201017","","","","","",""
"uae_sale_tax_5_sharjah","5% SH","sale","5.0","percent","Sharjah","5%","ae_tax_group_5","base","invoice","1(c)B","","","account_fiscal_position_sharjah","uae_sale_tax_5_dubai","","",""
"","","","","","","","","tax","invoice","1(c)T","uae_account_201017","","","","","",""
"","","","","","","","","base","refund","1(c)B","","","","","","",""
"","","","","","","","","tax","refund","1(c)T","uae_account_201017","","","","","",""
"uae_sale_tax_5_ajman","5% AJ","sale","5.0","percent","Ajman","5%","ae_tax_group_5","base","invoice","1(d)B","","","account_fiscal_position_ajman","uae_sale_tax_5_dubai","","",""
"","","","","","","","","tax","invoice","1(d)T","uae_account_201017","","","","","",""
"","","","","","","","","base","refund","1(d)B","","","","","","",""
"","","","","","","","","tax","refund","1(d)T","uae_account_201017","","","","","",""
"uae_sale_tax_5_umm_al_quwain","5% UQ","sale","5.0","percent","Umm Al Quwain","5%","ae_tax_group_5","base","invoice","1(e)B","","","account_fiscal_position_umm_al_quwain","uae_sale_tax_5_dubai","","",""
"","","","","","","","","tax","invoice","1(e)T","uae_account_201017","","","","","",""
"","","","","","","","","base","refund","1(e)B","","","","","","",""
"","","","","","","","","tax","refund","1(e)T","uae_account_201017","","","","","",""
"uae_sale_tax_5_ras_al_khaima","5% RK","sale","5.0","percent","Ras Al-Khaima","5%","ae_tax_group_5","base","invoice","1(f)B","","","account_fiscal_position_ras_al_khaima","uae_sale_tax_5_dubai","","",""
```

税也可以替换另一个税。当使用目标财税头寸时，此替换适用。

<a id="tax-report"></a>

### 税务报表

企业版功能

税务报表在开票（`account`）应用中声明，但仅在安装了会计（`account_accountant`）后才能访问该报表。

> **另见**
> - [报表行](../reference/standard_modules/account/account_report_line.md)
> - [纳税申报（增值税报表）](https://www.odoo.com/documentation/19.0/applications/finance/accounting/reporting/tax_returns.html)

在上一节中，你注意到了字段`invoice_repartition_line_ids`或`refund_repartition_line_ids`，可能对它们完全不理解。好消息：对此不理解的不只你一个人。坏消息：你必须稍加弄清楚。这个主题很复杂。确实如此：

![digraph foo { graph [ newrank=true, overlap=false,];
  node [
    fontname="Ubuntu"
    fontsize=10,
    style="filled,setlinewidth(6)",
    shape=box,
    height=0.1,
    width=0.1,
  ];
  edge [
    fontsize=8,
  ];
  res_country[label="res.country", fillcolor=white, penwidth=1];
  subgraph cluster_invoice {
    style = filled;
    label = "Invoices";
    color = lightyellow;
    node [style=filled, color=white];
    edge [fontsize=8,];
    account_move_line[label="account.move.line"]
    account_tax[label="account.tax"]
    account_tax_repartition_line[label="account.tax.repartition.line"];
    account_account_tag[label="account.account.tag"];
    account_move_line -> account_tax [label="tax_ids | tax_line_ids"];
    account_move_line -> account_tax_repartition_line [label="tax_repartition_line_id"];
    account_move_line -> account_account_tag [label="tag_ids"];
    account_tax_repartition_line -> account_account_tag [label="tag_ids"];
    account_tax -> account_tax_repartition_line [label="1 for base, 1..* for tax amount"];
  }
  subgraph cluster_reporting {
    style = filled;
    label = "Reporting";
    color = mistyrose;
    node [style=filled, color=white];
    edge [fontsize=8,];
    account_tax_report [label="account.report"];
    account_tax_report_line [label="account.report.line"];
    account_report_expression [label="account.report.expression"];
    account_tax_report -> account_tax_report_line [label="0..*"]
  }
  subgraph cluster_templates {
    style = filled;
    label = "Templates";
    color = lightblue;
    node [style=filled, color=white];
    edge [fontsize=8,];
    account_tax_template[label="account.tax.template"];
    account_tax_repartition_line_template[label="account.tax.repartition.line.template"];
    account_tax_template -> account_tax_repartition_line_template [label="1 for base, 1..* for tax amount"];
  }
  {
    rank=same;
    account_move_line;
    account_tax_report;
  }
  {
    rank=same;
    account_tax;
    account_tax_repartition_line;
    account_account_tag;
    res_country;
  }
  {
    rank=same;
    account_report_expression;
    account_tax_template;
    account_tax_repartition_line_template;
  }
  account_tax -> account_tax_template [label="    Creates when\n    installing CoA", dir=back];
  account_tax_repartition_line -> account_tax_repartition_line_template[label="    Creates when\n   installing CoA", dir=back];
  account_tax_repartition_line_template -> account_account_tag [label="tag_ids"];
  account_tax_report_line -> account_report_expression [label="0..*"];
  account_tax_report_line -> account_tax_report_line [label="children_ids"];
  account_report_expression -> account_account_tag [label="Engine tax_tags 1..*"];
  account_tax_report -> res_country [label="0..1"];
  account_account_tag -> res_country [label="0..1"];
}](https://www.odoo.com/documentation/19.0/_images/graphviz-a6f9dd5b1e5c804f44b7307d6723656c048761d4.png)

简单来说，在税模板中，你在发票／退款分配行中指明税基或一定比例的税需要在哪个报表行中申报（通过*minus/plus_report_line_ids*字段）。当你在Odoo界面中查看税配置时（或查看文档[税参考](../reference/standard_modules/account/account_tax.md#reference-account-tax)、[税分配参考](../reference/standard_modules/account/account_tax_repartition.md#reference-account-tax-repartition)），这一点也会变得清晰。

因此，一旦你正确配置了税，你只需添加`data/account_tax_report_data.xml`文件，其中包含你的`account.report`记录。要将其视为税务报表，你需要为其提供正确的`root_report_id`。

```xml
<odoo>
    <record id="tax_report" model="account.report">
        <field name="name">Tax Report</field>
        <field name="root_report_id" ref="account.generic_tax_report"/>
        <field name="country_id" ref="base.XX"/>
    </record>

    ...
</odoo>
```

……后跟其行的声明，作为`account.report.line`记录。

> **示例**
> [addons/l10n_au/data/account_tax_report_data.xml](https://github.com/odoo/odoo/blob/19.0/addons/l10n_au/data/account_tax_report_data.xml)
>
> ```xml
    <record id="tax_report" model="account.report">
        <field name="name">BAS Report</field>
        <field name="root_report_id" ref="account.generic_tax_report"/>
        <field name="country_id" ref="base.au"/>
        <field name="allow_foreign_vat" eval="True"/>
        <field name="availability_condition">country</field>
        <field name="integer_rounding">DOWN</field>
        <field name="column_ids">
            <record id="tax_report_balance" model="account.report.column">
                <field name="name">Balance</field>
                <field name="expression_label">balance</field>
            </record>
        </field>
        <field name="line_ids">
            <record id="account_tax_report_gstrpt_sale_total" model="account.report.line">
                <field name="name">GST amounts you owe the Tax Office from sales</field>
                <field name="hierarchy_level">0</field>
                <field name="children_ids">
                    <record id="account_tax_report_gstrpt_g1" model="account.report.line">
                        <field name="name">G1: Total Sales (including any GST)</field>
                        <field name="code">G1</field>
                        <field name="expression_ids">
                            <record id="account_tax_report_gstrpt_g1_tag" model="account.report.expression">
                                <field name="label">balance</field>
                                <field name="engine">tax_tags</field>
                                <field name="formula">-G1</field>
                            </record>
                        </field>
                        <field name="children_ids">
                            <record id="account_tax_report_gstrpt_g2" model="account.report.line">
                                <field name="name">G2: Export sales</field>
                                <field name="code">G2</field>
                                <field name="expression_ids">
                                    <record id="account_tax_report_gstrpt_g2_tag" model="account.report.expression">
                                        <field name="label">balance</field>
                                        <field name="engine">tax_tags</field>
                                        <field name="formula">-G2</field>
                                    </record>
                                </field>
                            </record>
```

<a id="fiscal-positions"></a>

### 财税头寸

> **另见**
> - [财税头寸参考](../reference/standard_modules/account/account_fiscal_position.md#reference-account-fiscal-position)
> - [财税头寸（税和科目映射）](https://www.odoo.com/documentation/19.0/applications/finance/accounting/taxes/fiscal_positions.html)

在`data/template/account.fiscal.position-xx.csv`文件中指定财税头寸。与公司国家匹配的第一个财税头寸被视为国内财税头寸。

> **示例**
> [addons/l10n_es/data/template/account.fiscal.position-es_common_mainland.csv](https://github.com/odoo/odoo/blob/19.0/addons/l10n_es/data/template/account.fiscal.position-es_common_mainland.csv)
>
> ```csv
"id","sequence","name","name@es","name@ca","auto_apply","vat_required","country_id","country_group_id","account_ids/account_src_id","account_ids/account_dest_id"
"l10n_es_domestic_fiscal_position","10","ES Domestic","España Península","Espanya Península","1","","base.es","l10n_es.mainland_es","",""
"fp_intra_private","30","EU private","EU privado","EU privat","1","","","account.europe_vat","",""
```

<a id="final-steps"></a>

## 最后步骤

最后，你可以添加一家演示公司，以便在演示模式下轻松测试本地化。

> **示例**
> [addons/l10n_ch/demo/demo_company.xml](https://github.com/odoo/odoo/blob/19.0/addons/l10n_ch/demo/demo_company.xml)
>
> ```xml
    <record id="base.partner_demo_company_ch" model="res.partner" forcecreate="1">
        <field name="name">CH Company</field>
        <field name="vat">CHE-530781296TVA</field>
        <field name="street">Meierskappelerstrasse 14</field>
        <field name="city">Risch-Rotkreuz</field>
        <field name="country_id" ref="base.ch"/>

        <field name="zip">6343</field>
        <field name="phone">+41 78 123 45 67</field>
        <field name="email">info@company.chexample.com</field>
        <field name="website">www.chexample.com</field>
        <field name="is_company" eval="True"/>
    </record>

    <record id="base.demo_bank_ch" model="res.partner.bank" forcecreate="1">
        <field name="acc_type">iban</field>
        <field name="acc_number">CH1500240123456789012</field>
        <field name="l10n_ch_qr_iban">CH4431999123000889012</field>
        <field name="partner_id" ref="base.partner_demo_company_ch"/>
        <field name="allow_out_payment" eval="True"/>
    </record>

    <record id="base.demo_company_ch" model="res.company" forcecreate="1">
        <field name="name">CH Company</field>
        <field name="partner_id" ref="base.partner_demo_company_ch"/>
    </record>

    <function model="res.company" name="_onchange_country_id">
        <value eval="[ref('base.demo_company_ch')]"/>
    </function>

    <function model="res.users" name="write">
        <value eval="[ref('base.user_root'), ref('base.user_admin'), ref('base.user_demo')]"/>
        <value eval="{'company_ids': [(4, ref('base.demo_company_ch'))]}"/>
    </function>

    <function model="account.chart.template" name="try_loading">
        <value eval="[]"/>
        <value>ch</value>
        <value model="res.company" eval="obj().env.ref('base.demo_company_ch')"/>
        <value name="install_demo" eval="True"/>
    </function>
```

<a id="accounting-reports"></a>

## 会计报表

企业版功能

> **另见**
> [报表](https://www.odoo.com/documentation/19.0/applications/finance/accounting/reporting.html)

会计报表应通过单独的模块`l10n_XX_reports`添加，该模块应放入[enterprise仓库](https://github.com/odoo/enterprise/blob/19.0)。

此类模块的基本`__manifest__.py`文件如下所示：

```python
{
    "name": "COUNTRY - Accounting Reports",
    "category": "Accounting/Localizations/Reporting",
    "version": "1.0.0",
    "author": "Odoo S.A.",
    "license": "OEEL-1",
    "depends": [
        "l10n_XX", "account_reports"
    ],
    "data": [
        "data/balance_sheet.xml",
        "data/profit_and_loss.xml",
    ],
    "auto_install": True,
}
```

财务报表的功能概述见此处：[报表](https://www.odoo.com/documentation/19.0/applications/finance/accounting/reporting.html)。

一些好的示例：

- [l10n_ch_reports/data/account_financial_html_report_data.xml](https://github.com/odoo/enterprise/blob/19.0/l10n_ch_reports/data/account_financial_html_report_data.xml)
- [l10n_be_reports/data/account_financial_html_report_data.xml](https://github.com/odoo/enterprise/blob/19.0/l10n_be_reports/data/account_financial_html_report_data.xml)

你可以在此处查看字段的含义：

- [报表](../reference/standard_modules/account/account_report.md)
- [报表行](../reference/standard_modules/account/account_report_line.md)

如果你已为报表指定了`root_report_id`，则它现在已在其变体选择器中可用。如果没有，你仍需为其添加一个菜单项。可以从报表的表单视图中点击动作‣创建菜单项来创建默认菜单项。然后你需要刷新页面才能看到它。或者，要在报表菜单中为全新的报表创建专用部分，你需要创建一条新的`ir.ui.menu`记录（通常在主`l10n_XX`模块中）和一个新的`ir.actions.client`（通常在新的报表XML文件中），该动作使用新的**报表id**调用`account.report`。然后，在动作模型中将新菜单设为`parent_id`字段。

> **示例**
> - [ir.ui.menu创建](https://github.com/odoo/odoo/blob/19.0/addons/l10n_be/data/menuitem_data.xml)
> - [ir.actions.client和菜单项创建](https://github.com/odoo/enterprise/blob/19.0/l10n_be_reports/data/partner_vat_listing.xml)

##### 在本页

- 会计本地化
  - 安装流程
  - 构建本地化模块
  - 会计科目表
    - 科目标签
    - 科目
    - 科目组
    - 税
    - 税务报表
    - 财税头寸
  - 最后步骤
  - 会计报表

#### **获取帮助

联系支持

咨询Odoo社区

![Odoo](https://www.odoo.com/documentation/19.0/_images/odoo_logo.svg)

### 导航

- 索引
- 模块
- 下一页
- 上一页
- Odoo19.0文档
- 开发者
- 操作指南
- 会计本地化

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/howtos/accounting_localization.html
