---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/postgres/validators/
source_hash: sha256:f4623e8cf49abd1d22119e904c9cae0d764452a66e2c532218924b6f9734386d
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 验证器

这些验证器可从 `django.contrib.postgres.validators` 模块获得。

## `KeysValidator`

**class KeysValidator(*keys*, *strict=False*, *messages=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/validators.py#L34)**

验证给定的一组键包含在值中。如果 `strict` 为 `True`，它还会检查不存在其他键。

传入的 `messages` 应是一个包含 `missing_keys` 和/或 `extra_keys` 键的字典。

> **注意**
>
> 请注意，这只检查给定键是否存在，而不检查某个键的值是否非空。

## 范围验证器

### `RangeMaxValueValidator`

**class RangeMaxValueValidator(*limit_value*, *message=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/validators.py#L76)**

验证范围的上界不大于 `limit_value`。

### `RangeMinValueValidator`

**class RangeMinValueValidator(*limit_value*, *message=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/validators.py#L85)**

验证范围的下界不小于 `limit_value`。
