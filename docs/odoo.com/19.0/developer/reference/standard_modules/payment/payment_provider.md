---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/standard_modules/payment/payment_provider.html
source_hash: sha256:1a31b14d940e64481d7ccd5a113d6d8d1db1d6289520c65a42d4c79a5fc65570
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 支付提供商

`class odoo.addons.payment.models.payment_provider.PaymentProvider`

`_build_request_auth(**kwargs)`

设置请求的基本HTTP Auth。

此方法用作钩子，以允许提供商构建请求的基本HTTP Auth。

- **参数** — **kwargs** ([*dict*](https://docs.python.org/3/library/stdtypes.html#dict)) – 提供商特定数据。
- **返回** — 基本HTTP Auth（如果有）。
- **返回类型** — [tuple](https://docs.python.org/3/library/stdtypes.html#tuple)

`_build_request_headers(method, endpoint, payload, **kwargs)`

构建请求的标头。

此方法用作钩子，以允许提供商构建请求标头。

- **参数** — - **method** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 请求的HTTP方法。 - **endpoint** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 通过请求访问的API端点。 - **payload** ([*dict*](https://docs.python.org/3/library/stdtypes.html#dict)) – 请求的有效负载。 - **kwargs** ([*dict*](https://docs.python.org/3/library/stdtypes.html#dict)) – 提供商特定数据。
- **返回** — 请求标头。
- **返回类型** — [dict](https://docs.python.org/3/library/stdtypes.html#dict)

`_build_request_url(endpoint, **kwargs)`

构建请求的URL。

此方法用作钩子，以允许提供商构建请求URL。

- **参数** — - **endpoint** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 通过请求访问的API端点。 - **kwargs** ([*dict*](https://docs.python.org/3/library/stdtypes.html#dict)) – 提供商特定数据。
- **返回** — 请求URL。
- **返回类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`_compute_feature_support_fields()`

根据提供商计算功能支持字段。

功能支持字段用于指定给定提供商支持哪些附加功能。这些字段如下：

- `support_express_checkout`：是否支持“快速结账”功能。默认为`False`。
- `support_manual_capture`：是否支持“手动捕获”功能。默认为`False`。
- `support_refund`：支持哪种类型的“退款”功能：`None`、`'full_only'`或`'partial'`。默认为`None`。
- `support_tokenization`：是否支持“令牌化功能”。默认为`False`。

若提供商要指定其支持附加功能，则必须重写此方法，并在相应的`payment.provider`记录上将相关功能支持字段设置为所需值。

- **返回** — 无

`_get_code()`

返回提供商的代码。

注意：`self.ensure_one()`

- **返回** — 提供商的代码。
- **返回类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`_get_compatible_providers(company_id, partner_id, amount, currency_id=None, force_tokenization=False, is_express_checkout=False, is_validation=False, report=None, **kwargs)`

搜索并返回符合兼容性条件的提供商。

兼容性条件要求提供商必须：未被禁用；属于所提供的公司；如果业务伙伴所在国家存在，则支持该国家；如果提供了货币，则与该货币兼容。如果提供了可选关键字参数，则可进一步细化条件。

- **参数** — - **company_id** ([*int*](https://docs.python.org/3/library/functions.html#int)) – 提供商必须所属的公司，为`res.company`编号。 - **partner_id** ([*int*](https://docs.python.org/3/library/functions.html#int)) – 进行付款的业务伙伴，为`res.partner`编号。 - **amount** ([*float*](https://docs.python.org/3/library/functions.html#float)) – 要支付的金额。验证交易为`0`。 - **currency_id** ([*int*](https://docs.python.org/3/library/functions.html#int)) – 付款货币（如果事先已知），为`res.currency`编号。 - **force_tokenization** ([*bool*](https://docs.python.org/3/library/functions.html#bool)) – 是否仅匹配允许令牌化的提供商。 - **is_express_checkout** ([*bool*](https://docs.python.org/3/library/functions.html#bool)) – 付款是否通过快速结账完成。 - **is_validation** ([*bool*](https://docs.python.org/3/library/functions.html#bool)) – 操作是否为验证。 - **report** ([*dict*](https://docs.python.org/3/library/stdtypes.html#dict)) – 必须在其中记录每个提供商可用性状态和原因的报表。 - **kwargs** ([*dict*](https://docs.python.org/3/library/stdtypes.html#dict)) – 可选数据。此处未使用此参数。
- **返回** — 兼容的提供商。
- **返回类型** — payment.provider

`_get_default_payment_method_codes()`

返回此提供商的默认付款方式。

注意：`self.ensure_one()`

- **返回** — 默认付款方式代码。
- **返回类型** — [set](https://docs.python.org/3/library/stdtypes.html#set)

`_get_redirect_form_view(is_validation=False)`

返回用于渲染重定向表单的模板的视图。

若提供商要根据操作是否为验证返回不同视图，则必须重写此方法并返回相应视图。

注意：`self.ensure_one()`

- **参数** — **is_validation** ([*bool*](https://docs.python.org/3/library/functions.html#bool)) – 操作是否为验证。
- **返回** — 重定向表单模板的视图。
- **返回类型** — `ir.ui.view`的记录

`_get_provider_domain(provider_code, **kwargs)`

返回支付提供商域。

- **参数** — - **provider_code** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 要搜索的提供商代码。 - **kwargs** ([*dict*](https://docs.python.org/3/library/stdtypes.html#dict)) – 附加关键字参数。
- **返回** — 用于搜索提供商的域。
- **返回类型** — [list](https://docs.python.org/3/library/stdtypes.html#list)[[tuple](https://docs.python.org/3/library/stdtypes.html#tuple)]

`_get_removal_values()`

返回在其模块卸载时用于更新提供商的值。

若模块要指定附加移除值，则必须重写此方法，并用其特定值补充通用值。

- **返回** — 用于更新已移除提供商的移除值。
- **返回类型** — [dict](https://docs.python.org/3/library/stdtypes.html#dict)

`_get_supported_currencies()`

返回支付提供商支持的货币。

默认情况下，所有货币均被视为受支持，包括未启用的货币。若提供商要过滤掉特定货币，则必须重写此方法并返回受支持货币的子集。

注意：`self.ensure_one()`

- **返回** — 受支持的货币。
- **返回类型** — res.currency

`_get_validation_amount()`

返回用于验证操作的金额。

若提供商要支持令牌化，则必须重写此方法并返回验证金额。如果为`0`，则无需创建重写。

注意：`self.ensure_one()`

- **返回** — 验证金额。
- **返回类型** — [float](https://docs.python.org/3/library/functions.html#float)

`_get_validation_currency()`

返回用于验证操作的货币。

验证货币必须同时受提供商和付款方式支持。如果未传递付款方式，则仅考虑提供商支持的货币。如果未找到合适的货币，则改为返回提供商公司的货币。

若提供商要支持令牌化并指定不同的验证货币，则必须重写此方法并返回相应的验证货币。

注意：`self.ensure_one()`

- **返回** — 验证货币。
- **返回类型** — `res.currency`的记录集

`_is_tokenization_required(**kwargs)`

根据其上下文返回是否需要对交易进行令牌化。

若模块要根据付款上下文使令牌化成为必需，则必须重写此方法并返回是否需要。

- **参数** — **kwargs** ([*dict*](https://docs.python.org/3/library/stdtypes.html#dict)) – 付款上下文。此处未使用此参数。
- **返回** — 是否需要对交易进行令牌化。
- **返回类型** — [bool](https://docs.python.org/3/library/functions.html#bool)

`_parse_response_content(response, **kwargs)`

检索响应的JSON格式内容。

此方法用作钩子，以允许提供商解析响应内容。

- **参数** — - **response** (*requests.Response*) – 要解析的响应。 - **kwargs** ([*dict*](https://docs.python.org/3/library/stdtypes.html#dict)) – 提供商特定数据。
- **返回** — 响应内容。
- **返回类型** — [dict](https://docs.python.org/3/library/stdtypes.html#dict)

`_parse_response_error(response)`

从响应中检索错误消息。

此方法用作钩子，以允许提供商解析响应的错误消息。

- **参数** — **response** (*requests.Response*) – 要解析的响应。
- **返回** — 错误消息。
- **返回类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)

`_send_api_request(method, endpoint, *, params=None, data=None, json=None, reference=None, **kwargs)`

向API发送请求。

只要可能，应将对此方法的调用包装在try-except块中，以防止请求失败时引发的`ValidationError`向上冒泡。此规则的例外包括来自必须向客户端返回错误消息的控制器的调用。

注意：`self.ensure_one()`

- **参数** — - **method** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 请求的HTTP方法。 - **endpoint** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 通过请求访问的API端点。 - **params** ([*dict*](https://docs.python.org/3/library/stdtypes.html#dict)) – 请求的查询字符串参数。 - **data** ([*dict*](https://docs.python.org/3/library/stdtypes.html#dict)*|*[*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 请求的主体。 - **json** ([*dict*](https://docs.python.org/3/library/stdtypes.html#dict)) – 请求的JSON格式主体。 - **reference** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – 交易的参考（如果有）。 - **kwargs** ([*dict*](https://docs.python.org/3/library/stdtypes.html#dict)) – 转发给专用辅助方法的提供商特定数据。
- **返回** — 响应的格式化内容。
- **返回类型** — [dict](https://docs.python.org/3/library/stdtypes.html#dict)|[str](https://docs.python.org/3/library/stdtypes.html#str)
- **引发** — [**ValidationError**](../../backend/orm.md#odoo.exceptions.ValidationError) – 如果发生HTTP错误。

`_should_build_inline_form(is_validation=False)`

返回是否应实例化内联付款表单。

若提供商要同时处理直接付款和重定向付款，则必须重写此方法，并根据操作（在线付款或验证）返回是否应实例化内联付款表单（即付款是否为直接付款）。

- **参数** — **is_validation** ([*bool*](https://docs.python.org/3/library/functions.html#bool)) – 操作是否为验证。
- **返回** — 是否应实例化内联表单。
- **返回类型** — [bool](https://docs.python.org/3/library/functions.html#bool)

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/standard_modules/payment/payment_provider.html
