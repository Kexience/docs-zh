---
source_url: https://docs.djangoproject.com/en/6.1/ref/forms/formsets/
source_hash: sha256:5d4ff126f1d5ffcc489f120ab3fd01689e5e34bd06f73c277c5972aca9702b81
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 表单集函数

表单集 API 参考。关于表单集的入门材料，请参阅 [表单集](../../../topics/forms/formsets/index.md) 主题指南。

## `formset_factory`

**formset_factory(*form*, *formset=BaseFormSet*, *extra=1*, *can_order=False*, *can_delete=False*, *max_num=None*, *validate_max=False*, *min_num=None*, *validate_min=False*, *absolute_max=None*, *can_delete_extra=True*, *renderer=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/forms/formsets.py#L534)**

为给定的 `form` 类返回一个 `FormSet` 类。

用法示例请参阅 [表单集](../../../topics/forms/formsets/index.md)。
