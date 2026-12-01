---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/standard_modules/payment/payment_method.html
source_hash: sha256:78847a357f9b915dd852c33dd8c3658f93043187851efc6ed6348e97ab633a46
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 付款方式

`class odoo.addons.payment.models.payment_method.PaymentMethod`

`_get_compatible_payment_methods(provider_ids, partner_id, currency_id=None, force_tokenization=False, is_express_checkout=False, report=None, **kwargs)`

搜索并返回符合兼容性标准的付款方式。

兼容性标准要求付款方式必须：至少受其中一个提供商支持；如果业务伙伴所在国家存在，则支持该业务伙伴所在国家；为主付款方式（而非品牌）。如果提供了可选关键字参数，则会进一步细化标准。

- **参数** —
- **provider_ids** ([*列表*](https://docs.python.org/3/library/stdtypes.html#list)) – 付款方式必须至少受其部分支持才可被视为兼容的提供商列表，作为`payment.provider`编号列表。
- **partner_id** ([*整数*](https://docs.python.org/3/library/functions.html#int)) – 进行付款的业务伙伴，作为`res.partner`编号。
- **currency_id** ([*整数*](https://docs.python.org/3/library/functions.html#int)) – 付款货币（如果事先已知），作为`res.currency`编号。
- **force_tokenization** ([*布尔值*](https://docs.python.org/3/library/functions.html#bool)) – 是否只能匹配支持令牌化的付款方式。
- **is_express_checkout** ([*布尔值*](https://docs.python.org/3/library/functions.html#bool)) – 付款是否通过快速结账完成。
- **report** ([*字典*](https://docs.python.org/3/library/stdtypes.html#dict)) – 必须在其中记录每个提供商的可用性状态和原因的报表。
- **kwargs** ([*字典*](https://docs.python.org/3/library/stdtypes.html#dict)) – 可选数据。此参数在此处未使用。
- **返回** — 兼容的付款方式。
- **返回类型** — payment.method

`_get_from_code(code, mapping=None)`

获取与给定的提供商特定代码对应的付款方式。

如果给定了映射，则搜索使用与给定的提供商特定代码对应的通用付款方式代码。

- **参数** —
- **code** ([*字符串*](https://docs.python.org/3/library/stdtypes.html#str)) – 要获取的付款方式的提供商特定代码。
- **mapping** ([*字典*](https://docs.python.org/3/library/stdtypes.html#dict)) – 通用付款方式代码到提供商特定代码的非详尽映射。
- **返回** — 对应的付款方式（如果有）。
- **返回类型** — payment.method

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/standard_modules/payment/payment_method.html
