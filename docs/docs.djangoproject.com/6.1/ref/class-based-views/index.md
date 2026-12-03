---
source_url: https://docs.djangoproject.com/en/6.1/ref/class-based-views/
source_hash: sha256:ff443d655d520b661d56e1d6c185f22a0a591076a9d15bb1a6f5ec9f24642a1b
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 内置类视图 API

类视图 API 参考。入门材料请参见[基于类的视图](../../topics/class-based-views/index.md)主题指南。

- 基础视图

  - `View`
  - `TemplateView`
  - `RedirectView`
- 通用显示视图

  - `DetailView`
  - `ListView`
- 通用编辑视图

  - `FormView`
  - `CreateView`
  - `UpdateView`
  - `DeleteView`
- 通用日期视图

  - `ArchiveIndexView`
  - `YearArchiveView`
  - `MonthArchiveView`
  - `WeekArchiveView`
  - `DayArchiveView`
  - `TodayArchiveView`
  - `DateDetailView`
- 基于类的视图 mixin

  - 简单 mixin

    - `ContextMixin`
    - `TemplateResponseMixin`
  - 单对象 mixin

    - `SingleObjectMixin`
    - `SingleObjectTemplateResponseMixin`
  - 多对象 mixin

    - `MultipleObjectMixin`
    - `MultipleObjectTemplateResponseMixin`
  - 编辑 mixin

    - `FormMixin`
    - `ModelFormMixin`
    - `ProcessFormView`
    - `DeletionMixin`
  - 基于日期的 mixin

    - `YearMixin`
    - `MonthMixin`
    - `DayMixin`
    - `WeekMixin`
    - `DateMixin`
    - `BaseDateListView`
- 基于类的通用视图 - 扁平索引

  - 简单通用视图

    - `View`
    - `TemplateView`
    - `RedirectView`
  - 详情视图

    - `DetailView`
  - 列表视图

    - `ListView`
  - 编辑视图

    - `FormView`
    - `CreateView`
    - `UpdateView`
    - `DeleteView`
  - 基于日期的视图

    - `ArchiveIndexView`
    - `YearArchiveView`
    - `MonthArchiveView`
    - `WeekArchiveView`
    - `DayArchiveView`
    - `TodayArchiveView`
    - `DateDetailView`

## 规范

基于类的视图处理的每个请求都有独立的状态；因此，在实例上存储状态变量是安全的（即 `self.foo = 3` 是线程安全的操作）。

基于类的视图通过 [`as_view()`](base/index.md#django.views.generic.base.View.as_view) 类方法部署到 URL 模式中：

```python
urlpatterns = [
    path("view/", MyView.as_view(size=42)),
]
```

> **视图参数的线程安全**
>
> 传给视图的参数会在该视图的每个实例之间共享。这意味着你不应把列表、字典或任何其他可变对象作为视图的参数。如果你这样做了并且这个共享对象被修改，那么某位用户访问你的视图时的操作可能会影响随后访问同一视图的其他用户。

传入 [`as_view()`](base/index.md#django.views.generic.base.View.as_view) 的参数会被赋值到用于处理请求的那个实例上。沿用上一个示例，这意味着对 `MyView` 的每个请求都能使用 `self.size`。参数必须对应类上已经存在的属性（`hasattr` 检查会返回 `True`）。

## 基础视图与通用视图

基于类的基础视图可以看作是*父级*视图，它们既可以直接使用，也可以被继承。它们可能并不提供项目所需的全部能力，这种情况下还有 Mixin 来扩展基础视图的功能。

Django 的通用视图建立在这些基础视图之上，是为了给诸如显示对象详情这类常见用法提供捷径而开发的。它们把视图开发中的某些常见惯用法和模式抽象出来，让你能快速编写常见的数据视图，而无需重复自己。

大多数通用视图都需要 `queryset` 键，它是一个 `QuerySet` 实例；有关 `QuerySet` 对象的更多信息，请参见[执行查询](../../topics/db/queries/index.md)。
