---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/standard_modules/payment/payment_transaction.html
source_hash: sha256:14e07e95fe9ed307a63255722ee79b485cfe5d2053c3fe28db18b7558c6c1a83
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 支付交易

`class odoo.addons.payment.models.payment_transaction.PaymentTransaction`

`_apply_updates(payment_data)`

根据从提供商处收到的付款数据更新交易。

这些更新通常包括付款的状态、提供商引用和所选的付款方式。

不应直接调用此方法；付款数据应通过[`_process()`](#odoo.addons.payment.models.payment_transaction.PaymentTransaction._process)进行处理。

提供商必须重写此方法，以根据付款数据更新交易。

注意：来自[`_process()`](#odoo.addons.payment.models.payment_transaction.PaymentTransaction._process)的`self.ensure_one()`

- **参数** — **payment_data** ([*dict*](https://docs.python.org/3/library/stdtypes.html#dict)) – 由提供商发送的付款数据。
- **返回** — None

`_compute_reference(provider_code, prefix=None, separator='-', **kwargs)`

为交易计算唯一引用。

如果不存在具有该前缀的其他交易，则该引用对应于该前缀。否则，它遵循`{computed_prefix}{separator}{sequence_number}`模式，其中：

- `{computed_prefix}`为：
  - 提供的自定义前缀（如果有）。
  - 如果未填写自定义前缀，但填写了kwargs，则为[`_compute_reference_prefix()`](#odoo.addons.payment.models.payment_transaction.PaymentTransaction._compute_reference_prefix)的计算结果。
  - 如果既未填写自定义前缀，也未填写kwargs，则为`'tx-{datetime}'`。
- `{separator}`是用于分隔前缀与序列号的字符串。
- `{sequence_number}`是共享相同前缀的引用序列中的下一个整数。如果只有一个匹配的引用，则该序列以`1`开头。

> **示例**
> - 给定自定义前缀`'example'`，该前缀与现有引用均不匹配，则完整引用将为`'example'`。
> - 给定自定义前缀`'example'`（与现有引用`'example'`匹配）以及自定义分隔符`'-'`，则完整引用将为`'example-1'`。
> - 给定kwargs`{'invoice_ids': [1, 2]}`、自定义分隔符`'-'`且无自定义前缀，如果没有现有引用具有相同前缀，则完整引用将为`'INV1-INV2'`（或类似值），如果有`n`个现有引用具有相同前缀，则为`'INV1-INV2-n'`。

- **参数** — - **provider_code** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 处理交易的提供商代码。 - **prefix** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 用于计算完整引用的自定义前缀。 - **separator** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 用于分隔前缀与后缀的自定义分隔符。 - **kwargs** ([*dict*](https://docs.python.org/3/library/stdtypes.html#dict)) – 如果未提供自定义前缀，则传递给[`_compute_reference_prefix()`](#odoo.addons.payment.models.payment_transaction.PaymentTransaction._compute_reference_prefix)的可选值。
- **返回** — 该交易的唯一引用。
- **返回类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`_compute_reference_prefix(separator, **values)`

根据交易值计算引用前缀。

注意：应在sudo模式下调用此方法，以便访问交易值中引用的单据（发票、销售订单）。

- **参数** — - **separator** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 用于分隔所计算引用前缀各部分的自定义分隔符。 - **values** ([*dict*](https://docs.python.org/3/library/stdtypes.html#dict)) – 用于计算引用前缀的交易值。
- **返回** — 所计算的引用前缀。
- **返回类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`_extract_amount_data(payment_data)`

从付款数据中提取金额、货币和舍入精度。

提供商必须重写此方法，以从付款数据中解析金额数据。如果提供商返回`None`，则跳过金额验证。

- **参数** — **payment_data** ([*dict*](https://docs.python.org/3/library/stdtypes.html#dict)) – 由提供商发送的付款数据。
- **返回** — 金额数据，采用{amount: float, currency_code: str, precision_digits: int}格式。
- **返回类型** — [dict](https://docs.python.org/3/library/stdtypes.html#dict)|[None](https://docs.python.org/3/library/constants.html#None)

`_extract_reference(provider_code, payment_data)`

从付款数据中提取交易引用。

提供商必须重写此方法，以从付款数据中提取引用。

- **参数** — - **provider_code** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 处理交易的提供商代码。 - **payment_data** ([*dict*](https://docs.python.org/3/library/stdtypes.html#dict)) – 由提供商发送的付款数据。
- **返回** — 交易引用。
- **返回类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`_extract_token_values(payment_data)`

从付款数据中提取令牌的创建值。

提供商可以重写此方法，以根据付款数据提供其自身的令牌数据。

注意：来自:meth:`_tokenize`的`self.ensure_one()`

- **参数** — **payment_data** ([*dict*](https://docs.python.org/3/library/stdtypes.html#dict)) – 由提供商发送的数据。
- **返回** — 用于创建付款令牌的数据。
- **返回类型** — [dict](https://docs.python.org/3/library/stdtypes.html#dict)

`_get_specific_create_values(provider_code, values)`

使用提供商特定值补全`create`方法的各值。

提供商若要添加其自身的创建值，必须重写此方法并返回一个值字典。提供商特定值优先于通用创建值字典中的值。

- **参数** — - **provider_code** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 处理该交易的提供商代码。 - **values** ([*dict*](https://docs.python.org/3/library/stdtypes.html#dict)) – 原始创建值。
- **返回** — 提供商特定创建值字典。
- **返回类型** — [dict](https://docs.python.org/3/library/stdtypes.html#dict)

`_get_specific_processing_values(processing_values)`

返回用于处理交易的提供商特定值字典。

提供商若要添加其自身的处理值，必须重写此方法，并基于此方法返回的通用值返回一个提供商特定值字典。提供商特定值优先于通用处理值字典中的值。

- **参数** — **processing_values** ([*dict*](https://docs.python.org/3/library/stdtypes.html#dict)) – 该交易的通用处理值。
- **返回** — 提供商特定处理值字典。
- **返回类型** — [dict](https://docs.python.org/3/library/stdtypes.html#dict)

`_get_specific_rendering_values(processing_values)`

返回用于渲染重定向表单的提供商特定值字典。

提供商若要添加其自身的渲染值，必须重写此方法，并基于处理值（包括提供商特定处理值）返回一个提供商特定值字典。

- **参数** — **processing_values** ([*dict*](https://docs.python.org/3/library/stdtypes.html#dict)) – 该交易的处理值。
- **返回** — 提供商特定渲染值字典。
- **返回类型** — [dict](https://docs.python.org/3/library/stdtypes.html#dict)

`_process(provider_code, payment_data)`

处理从提供商处收到的付款数据并更新交易。

- **参数** — - **provider_code** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 处理交易的提供商代码。 - **payment_data** ([*dict*](https://docs.python.org/3/library/stdtypes.html#dict)) – 由提供商发送的付款数据。
- **返回** — 更新后的交易。
- **返回类型** — payment.transaction

`_search_by_reference(provider_code, payment_data)`

根据付款数据搜索交易。

- **参数** — - **provider_code** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 处理交易的提供商代码。 - **payment_data** ([*dict*](https://docs.python.org/3/library/stdtypes.html#dict)) – 由提供商发送的付款数据。
- **返回** — 找到的交易（如果找到）。
- **返回类型** — payment.transaction

`_send_api_request(method, endpoint, *, params=None, data=None, json=None, **kwargs)`

向API发送请求。

此方法用作辅助方法，以：

1. 将交易引用传递给提供商的[`_send_api_request()`](./payment_provider.md#odoo.addons.payment.models.payment_provider.PaymentProvider._send_api_request)方法。
2. 如果请求失败，将交易的状态设为`error`，并以异常消息作为`state_message`。

注意：`self.ensure_one()`

- **参数** — - **method** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 请求的HTTP方法。 - **endpoint** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 随请求访问的API端点。 - **params** ([*dict*](https://docs.python.org/3/library/stdtypes.html#dict)) – 请求的查询字符串参数。 - **data** ([*dict*](https://docs.python.org/3/library/stdtypes.html#dict)*|*[*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 请求的主体。 - **json** ([*dict*](https://docs.python.org/3/library/stdtypes.html#dict)) – 请求的JSON格式主体。 - **kwargs** ([*dict*](https://docs.python.org/3/library/stdtypes.html#dict)) – 转发给专用辅助方法的提供商特定数据。
- **返回** — 响应的格式化内容。
- **返回类型** — [dict](https://docs.python.org/3/library/stdtypes.html#dict)|[str](https://docs.python.org/3/library/stdtypes.html#str)
- **引发** — [**ValidationError**](../../backend/orm.md#odoo.exceptions.ValidationError) – 如果发生HTTP错误。

`_send_capture_request()`

请求处理交易的提供商发送捕获请求。

提供商若要支持授权，必须重写此方法并发送API请求以捕获付款。

注意：来自`_capture()`的`self.ensure_one()`

- **返回** — None

`_send_payment_request()`

请求处理交易的提供商发送令牌付款请求。

此方法专门用于通过令牌付款，这对应于交易`operation`字段的`online_token`和`offline`。

提供商若要支持令牌化，必须重写此方法并发送API请求以进行付款。

注意：来自`_charge_with_token()`的`self.ensure_one()`

- **返回** — None

`_send_refund_request()`

请求处理交易的提供商发送退款请求。

提供商若要支持退款，必须重写此方法并发送API请求以进行退款。

注意：来自`_refund()`的`self.ensure_one()`

- **返回** — None

`_send_void_request()`

请求处理交易的提供商发送作废请求。

提供商若要支持授权，必须重写此方法并发送API请求以作废付款。

注意：来自`_void()`的`self.ensure_one()`

- **返回** — None

`_set_authorized(*, state_message=None, extra_allowed_states=())`

将交易的状态更新为`authorized`。

- **参数** — - **state_message** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 将交易设为`authorized`状态的原因。 - **extra_allowed_states** ([*tuple*](https://docs.python.org/3/library/stdtypes.html#tuple)*[*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*]*) – 应被视为源状态‘authorized’的允许目标状态的额外状态。
- **返回** — 更新后的交易。
- **返回类型** — `payment.transaction`的记录集

`_set_canceled(state_message=None, extra_allowed_states=())`

将交易的状态更新为`cancel`。

- **参数** — - **state_message** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 将交易设为`cancel`状态的原因。 - **extra_allowed_states** ([*tuple*](https://docs.python.org/3/library/stdtypes.html#tuple)*[*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*]*) – 应被视为源状态‘canceled’的允许目标状态的额外状态。
- **返回** — 更新后的交易。
- **返回类型** — `payment.transaction`的记录集

`_set_done(*, state_message=None, extra_allowed_states=())`

将交易的状态更新为`done`。

- **参数** — - **state_message** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 将交易设为`done`状态的原因。 - **extra_allowed_states** ([*tuple*](https://docs.python.org/3/library/stdtypes.html#tuple)*[*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*]*) – 应被视为源状态‘done’的允许目标状态的额外状态。
- **返回** — 更新后的交易。
- **返回类型** — `payment.transaction`的记录集

`_set_error(state_message, extra_allowed_states=())`

将交易的状态更新为`error`。

- **参数** — - **state_message** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 将交易设为`error`状态的原因。 - **extra_allowed_states** ([*tuple*](https://docs.python.org/3/library/stdtypes.html#tuple)*[*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*]*) – 应被视为源状态‘error’的允许目标状态的额外状态。
- **返回** — 更新后的交易。
- **返回类型** — `payment.transaction`的记录集

`_set_pending(*, state_message=None, extra_allowed_states=())`

将交易的状态更新为`pending`。

- **参数** — - **state_message** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 将交易设为`pending`状态的原因。 - **extra_allowed_states** ([*tuple*](https://docs.python.org/3/library/stdtypes.html#tuple)*[*[*str*](https://docs.python.org/3/library/stdtypes.html#str)*]*) – 应被视为源状态‘pending’的允许目标状态的额外状态。
- **返回** — 更新后的交易。
- **返回类型** — `payment.transaction`的记录集

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/standard_modules/payment/payment_transaction.html
