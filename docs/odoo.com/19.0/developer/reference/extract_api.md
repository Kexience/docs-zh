---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/extract_api.html
source_hash: sha256:bb3aae2be39facca7dd935d26643c8cd7f4cc28020ad78c2ce0d795de49f0134
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 提取API

Odoo提供一项服务，用于自动处理**发票**、**银行对账单**、**费用**或**简历**类型的文档。

该服务使用OCR引擎扫描文档，然后使用基于AI的算法提取感兴趣的字段，例如*发票*的总计、到期日或发票行，*银行对账单*的期初和期末余额、日期，*费用*的总计、日期，或*简历*的姓名、电子邮件、电话号码。

此服务为付费服务。每处理一份文档将从您的文档数字化IAP账户中扣除一个点数。有关IAP账户的更多信息，请参见[此处](https://www.odoo.com/documentation/19.0/applications/essentials/in_app_purchase.html)。

您可以直接在会计、费用或招聘应用中使用此服务，也可以通过API使用。下一节详细介绍的Extract API允许您将我们的服务直接集成到您自己的项目中。

<a id="overview"></a>

## 概述

提取API使用[JSON-RPC2](https://www.jsonrpc.org/specification)协议；其端点路由位于`https://extract.api.odoo.com`。

<a id="version"></a>

### 版本

Extract API的版本在路由中指定。

`最新版本如下：`

- 发票：123
- 银行对账单：100
- 费用：132
- 应聘者：102

<a id="flow"></a>

### 流程

每种文档类型的流程都是相同的。

1. /parse
   document_token
2. /get_result
   webhook_url
   /parse

所有请求都应使用HTTP POST方法。发票完整流程的Python实现可参见[`此处`](https://www.odoo.com/documentation/19.0/_downloads/76a7a8244cb31658cafdcea576c90148/implementation.py)，集成测试用的令牌在[集成测试部分](#latestextract-api-integration-testing)中提供。

## 解析

请求文档的数字化处理。该路由将返回一个`document_token`，您可以使用它来获取请求的结果。

<a id="routes"></a>

### 路由

> - /api/extract/invoice/2/parse
> - /api/extract/bank_statement/1/parse
> - /api/extract/expense/2/parse
> - /api/extract/applicant/2/parse

<a id="request"></a>

### 请求

`jsonrpc (required)`

参见[JSON-RPC2](https://www.jsonrpc.org/specification)

`method (required)`

参见[JSON-RPC2](https://www.jsonrpc.org/specification)

`id (required)`

参见[JSON-RPC2](https://www.jsonrpc.org/specification)

`params`

`account_token (required)`

将从中扣除点数的[IAP](https://www.odoo.com/documentation/19.0/applications/essentials/in_app_purchase.html)账户的令牌。每次成功调用将消耗一个点数。

`version (required)`

版本将决定您的请求格式和服务器响应的格式。您应使用[最新可用版本](#extract-api-version)。

`documents (required)`

文档必须以ASCII编码的Base64字符串形式提供。该列表应仅包含一份文档。此字段为列表仅出于历史原因。支持的格式为*pdf*、*png*和*jpg*。

`dbuuid (optional)`

Odoo数据库的唯一标识符。

`webhook_url (optional)`

可以提供Webhook URL。当结果就绪时，将向`webhook_url/document_token`发送一个空POST请求。

`user_infos (optional)`

有关将文档发送到提取服务的人员的信息。可以是客户或供应商（取决于`perspective`）。此信息并非服务运行所必需，但可大幅提高结果质量。

`user_company_vat (optional)`

用户的VAT编号。

`user_company_name (optional)`

用户公司的名称。

`user_company_country_code (optional)`

用户的国家代码。格式：[ISO3166 alpha-2](https://www.iban.com/country-codes)。

`user_lang (optional)`

用户语言。格式：*language_code + _ + locale*（例如fr_FR、en_US）。

`user_email (optional)`

用户的电子邮件。

`purchase_order_regex (optional)`

用于采购订单识别的正则表达式。如果未提供，将默认为Odoo PO格式。

`perspective (optional)`

可以是`client`或`supplier`。此字段仅对发票有用。`client`表示所提供的用户信息与发票的客户相关。`supplier`表示与供应商相关。如果未提供，将使用client。

```js
{
    "jsonrpc": "2.0",
    "method": "call",
    "params": {
        "account_token": string,
        "version": int,
        "documents": [string],
        "dbuuid": string,
        "webhook_url": string,
        "user_infos": {
            "user_company_vat": string,
            "user_company_name": string,
            "user_company_country_code": string,
            "user_lang": string,
            "user_email": string,
            "purchase_order_regex": string,
            "perspective": string,
        },
    },
    "id": string,
}
```

> **注意**
> `user_infos`参数是可选的，但它可大幅提高结果质量，尤其是对于发票。您能提供的信息越多越好。

<a id="response"></a>

### 响应

`jsonrpc`

参见[JSON-RPC2](https://www.jsonrpc.org/specification)

`id`

参见[JSON-RPC2](https://www.jsonrpc.org/specification)

`result`

`status`

指示请求状态的代码。请参见下表。

`status_msg`

提供请求状态详细信息的字符串。

`document_token`

仅在请求成功时出现。

| status | status_msg |
|---|---|
| `success` | 成功 |
| `error_unsupported_version` | 不支持的版本 |
| `error_internal` | 发生错误 |
| `error_no_credit` | 您的点数不足 |
| `error_unsupported_format` | 不支持的文件格式 |
| `error_maintenance` | 服务器目前正在维护，请稍后再试 |

```js
{
    "jsonrpc": "2.0",
    "id": string,
    "result": {
        "status": string,
        "status_msg": string,
        "document_token": string,
    }
}
```

> **注意**
> 该API实际上不使用JSON-RPC错误机制。相反，该API在成功的JSON-RPC结果中捆绑了自己的错误机制。

## 获取结果

<a id="extract-api-get-result"></a>

### 路由

> - /api/extract/invoice/2/get_result
> - /api/extract/bank_statement/1/get_result
> - /api/extract/expense/2/get_result
> - /api/extract/applicant/2/get_result

<a id="id2"></a>

### 请求

`jsonrpc (required)`

参见[JSON-RPC2](https://www.jsonrpc.org/specification)

`method (required)`

参见[JSON-RPC2](https://www.jsonrpc.org/specification)

`id (required)`

参见[JSON-RPC2](https://www.jsonrpc.org/specification)

`params`

`version (required)`

版本应与传递给[/parse](#extract-api-parse)请求的版本一致。

`document_token (required)`

您要获取当前解析状态的`document_token`。

`account_token (required)`

用于提交文档的IAP账户的令牌。

```js
{
    "jsonrpc": "2.0",
    "method": "call",
    "params": {
        "version": int,
        "document_token": int,
        "account_token": string,
    },
    "id": string,
}
```

<a id="id3"></a>

### 响应

从解析获取结果时，检测到的字段因文档类型而异，差别很大。每个响应都是一个字典列表，每个文档对应一个字典。字典的键是字段的名称，值是字段的值。

`jsonrpc`

参见[JSON-RPC2](https://www.jsonrpc.org/specification)

`id`

参见[JSON-RPC2](https://www.jsonrpc.org/specification)

`result`

`status`

指示请求状态的代码。请参见下表。

`status_msg`

提供请求状态详细信息的字符串。

`results`

仅在请求成功时出现。

`full_text_annotation`

包含文档的OCR未处理的完整结果。

| status | status_msg |
|---|---|
| `success` | 成功 |
| `error_unsupported_version` | 不支持的版本 |
| `error_internal` | 发生错误 |
| `error_maintenance` | 服务器目前正在维护，请稍后再试 |
| `error_document_not_found` | 未找到该文档 |
| `error_unsupported_size` | 文档因太小而被拒绝 |
| `error_no_page_count` | 无法获取PDF文件的页数 |
| `error_pdf_conversion_to_images` | 无法将PDF转换为图片 |
| `error_password_protected` | PDF文件受密码保护 |
| `error_too_many_pages` | 文档包含过多页数 |

```js
{
    "jsonrpc": "2.0",
    "id": string,
    "result": {
        "status": string,
        "status_msg": string,
        "results": [
            {
                "full_text_annotation": string,
                "feature_1_name": feature_1_result,
                "feature_2_name": feature_2_result,
                ...
            },
            ...
        ]
    }
}
```

#### 通用字段

##### `feature_result`

我们要从文档中提取的每个感兴趣的字段，例如总计或到期日，也称为**特征**。与某种文档类型相关的所有已提取特征的详尽列表可在以下部分中找到。

对于每个特征，我们返回一个候选项列表，并突出显示我们的模型预测为该特征最佳匹配的候选项。

`selected_value (optional)`

此特征的最佳候选项。

`selected_values (optional)`

此特征的最佳候选项（多个）。

`candidates (optional)`

此特征的所有候选项列表，按置信度得分降序排列。

```js
"feature_name": {
    "selected_value": candidate_12,
    "candidates": [candidate_12, candidate_3, candidate_4, ...]
}
```

##### 候选项

对于每个候选项，我们给出其在文档中的表示和位置。候选项按合适程度降序排列。

`content`

候选项的表示。

`coords`

`[center_x, center_y, width, height, rotation_angle]`。位置和尺寸相对于页面大小，因此介于0和1之间。角度是以度为单位的顺时针旋转。

`page`

候选项所在的原始文档页面（从0开始）。

```js
"candidate": [
    {
        "content": string|float,
        "coords": [float, float, float, float, float],
        "page": int
    },
    ...
]
```

#### 发票

发票很复杂，可能有许多不同的字段。下表给出了我们可以从发票中提取的所有字段的详尽列表。

| 特征名称 | 具体说明 |
|---|---|
| `SWIFT_code` | `content`是编码为字符串的字典。它包含有关检测到的SWIFT代码（或[BIC](https://www.iso9362.org/isobic/overview.html)）的信息。键：`bic`检测到的BIC（字符串）。`name (optional)`银行名称（字符串）。`country_code`银行的ISO3166 alpha-2国家代码（字符串）。`city (optional)`银行所在城市（字符串）。`verified_bic`如果BIC已在我们的数据库中找到则为True（布尔值）。仅当verified_bic为true时才存在名称和城市。 |
| `iban` | `content`是字符串 |
| `aba` | `content`是字符串 |
| `VAT_Number` | `content`是字符串根据user_infos中perspective的值，这将是供应商或客户的VAT编号。如果perspective为client，则为供应商的VAT编号。如果为supplier，则为客户的VAT编号。 |
| `qr-bill` | `content`是字符串 |
| `payment_ref` | `content`是字符串 |
| `purchase_order` | `content`是字符串使用`selected_values`而不是`selected_value` |
| `country` | `content`是字符串 |
| `currency` | `content`是字符串 |
| `date` | `content`是字符串格式：*YYYY-MM-DD* |
| `due_date` | 与`date`相同 |
| `total_tax_amount` | `content`是浮点数 |
| `invoice_id` | `content`是字符串 |
| `subtotal` | `content`是浮点数 |
| `total` | `content`是浮点数 |
| `supplier` | `content`是字符串 |
| `client` | `content`是字符串 |
| `email` | `content`是字符串 |
| `website` | `content`是字符串 |

##### `invoice_lines`特征

它以字典列表的形式返回，其中每个字典代表一个发票行。

```js
"invoice_lines": [
    {
        "description": string,
        "quantity": float,
        "subtotal": float,
        "total": float,
        "taxes": list[float],
        "total": float,
        "unit_price": float
    },
    ...
]
```

#### 银行对账单

下表给出了从银行对账单中提取的所有字段的列表。

| 特征名称 | 具体说明 |
|---|---|
| `balance_start` | `content`是浮点数 |
| `balance_end` | `content`是浮点数 |
| `date` | `content`是字符串 |

##### `bank_statement_lines`特征

它以字典列表的形式返回，其中每个字典代表一个银行对账单行。

```js
"bank_statement_lines": [
    {
        "amount": float,
        "description": string,
        "date": string,
    },
    ...
]
```

#### 费用

费用比发票简单。下表给出了我们可以从费用报表中提取的所有字段的详尽列表。

| 特征名称 | 具体说明 |
|---|---|
| `description` | `content`是字符串 |
| `country` | `content`是字符串 |
| `date` | `content`是字符串 |
| `total` | `content`是浮点数 |
| `currency` | `content`是字符串 |

#### 应聘者

第三种文档类型用于处理简历。下表给出了我们可以从简历中提取的所有字段的详尽列表。

| 特征名称 | 具体说明 |
|---|---|
| `name` | `content`是字符串 |
| `email` | `content`是字符串 |
| `phone` | `content`是字符串 |
| `mobile` | `content`是字符串 |

<a id="integration-testing"></a>

## 集成测试

您可以通过在[/parse](#extract-api-parse)请求中使用*integration_token*作为`account_token`来测试您的集成。

使用此令牌允许您解析文档而不被计费。请注意，集成令牌受严格的每日速率限制，仅用于测试目的。如果超出此限制，您必须等待一整天，限制才会重置。

发票完整流程的Python实现可参见[`此处`](https://www.odoo.com/documentation/19.0/_downloads/76a7a8244cb31658cafdcea576c90148/implementation.py)。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/extract_api.html
