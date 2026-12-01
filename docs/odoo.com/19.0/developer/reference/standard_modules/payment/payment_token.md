---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/standard_modules/payment/payment_token.html
source_hash: sha256:409761eecd35316c1aa9d511bdb8630608fce1114f55a123d9a358a64ee0be8d
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 支付令牌

`class odoo.addons.payment.models.payment_token.PaymentToken`

`_get_available_tokens(providers_ids, partner_id, is_validation=False, **kwargs)`

返回与给定提供商和业务伙伴关联的可用令牌。

要检索可用令牌，模块必须重写此方法，并在kwargs中添加信息以定义请求的上下文。

- **参数** —
- **providers_ids** ([*list*](https://docs.python.org/3/library/stdtypes.html#list)) – 可用于交易的提供商的编号。
- **partner_id** ([*int*](https://docs.python.org/3/library/functions.html#int)) – 业务伙伴的编号。
- **is_validation** ([*bool*](https://docs.python.org/3/library/functions.html#bool)) – 交易是否为验证操作。
- **kwargs** ([*dict*](https://docs.python.org/3/library/stdtypes.html#dict)) – 本地未使用的关键字参数。
- **返回值** — 可用令牌。
- **返回类型** — payment.token

`_build_display_name(*args, max_length=34, should_pad=True, **kwargs)`

以`•••• 1234`格式构建所需最大长度的令牌名称。

支付详情在左侧用最多四个填充字符进行填充。仅在有足够空间时才添加填充。否则，将减少填充或完全不添加填充。如果支付详情也没有足够空间，则从左侧对其进行裁剪。

要自定义令牌的显示名称，模块必须重写此方法并返回自定义的显示名称。

注意：`self.ensure_one()`

- **参数** —
- **args** ([*list*](https://docs.python.org/3/library/stdtypes.html#list)) – 调用此方法时由QWeb传递的参数。
- **max_length** ([*int*](https://docs.python.org/3/library/functions.html#int)) – 令牌名称的所需最大长度。默认值为`34`，以适应最大的IBAN。
- **should_pad** ([*bool*](https://docs.python.org/3/library/functions.html#bool)) – 令牌是否应填充。
- **kwargs** ([*dict*](https://docs.python.org/3/library/stdtypes.html#dict)) – 在此方法的重写中使用的可选数据。
- **返回值** — 填充后的令牌名称。
- **返回类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`_get_specific_create_values(provider_code, values)`

用特定于提供商的值补充`create`方法的取值。

要添加自身的创建取值，提供商必须覆盖此方法并返回一个取值字典。特定于提供商的取值优先于通用创建取值字典中的取值。

- **参数** —
- **provider_code** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 管理令牌的提供商的代码。
- **values** ([*dict*](https://docs.python.org/3/library/stdtypes.html#dict)) – 原始创建取值。
- **返回值** — 特定于提供商的创建取值字典。
- **返回类型** — [dict](https://docs.python.org/3/library/stdtypes.html#dict)

`_handle_archiving()`

处理令牌的归档。

要在令牌归档时执行其他操作，模块必须重写此方法。

- **返回值** — 无

`get_linked_records_info()`

返回有关与当前令牌关联的记录的信息列表。

要实现付款并将单据关联到令牌，模块必须重写此方法，并将有关关联单据记录的信息添加到返回的列表中。

该信息必须构造为包含以下键的字典：

- `description`：记录的模型的描述（例如“Subscription”）。
- `id`：记录的编号。
- `name`：记录的名称。
- `url`：用于访问记录的网址。

注意：`self.ensure_one()`

- **返回值** — 有关关联单据记录的信息列表。
- **返回类型** — [list](https://docs.python.org/3/library/stdtypes.html#list)

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/standard_modules/payment/payment_token.html
