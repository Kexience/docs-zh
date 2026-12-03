---
source_url: https://docs.djangoproject.com/en/6.1/ref/models/lookups/
source_hash: sha256:5cb1ee5c9f2bec19e07c44d9004e94d5fa147e409cf5091784c907f972ca1890
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 查找 API 参考

本文档给出查找（lookup）的 API 参考，查找是 Django 中用于构建数据库查询 `WHERE` 子句的 API。要了解如何*使用*查找，请参阅[执行查询](../../../topics/db/queries/index.md)；要了解如何*创建*新的查找，请参阅[如何编写自定义查找](../../../howto/custom-lookups/index.md)。

查找 API 有两个组成部分：注册查找的 [`RegisterLookupMixin`](#django.db.models.lookups.RegisterLookupMixin) 类，以及[查询表达式 API](#query-expression)，后者是一组方法，类必须实现它们才能被注册为查找。

Django 有两个遵循查询表达式 API 的基类，所有 Django 内置查找都派生自它们：

- [`Lookup`](#django.db.models.Lookup)：用于查找字段（例如 `field_name__exact` 中的 `exact`）
- [`Transform`](#django.db.models.Transform)：用于转换字段

一个查找表达式由三部分组成：

- 字段部分，例如 `Book.objects.filter(author__best_friends__first_name...)`；
- 转换部分（可以省略）（例如 `__lower__first3chars__reversed`）；
- 一个查找（例如 `__icontains`），如果省略则默认为 `__exact`。

## 注册 API

Django 使用 [`RegisterLookupMixin`](#django.db.models.lookups.RegisterLookupMixin) 赋予一个类在自身或其实例上注册查找的接口。两个显著的例子是 [`Field`](../fields/index.md#django.db.models.Field)（所有模型字段的基类）和 [`Transform`](#django.db.models.Transform)（所有 Django 转换的基类）。

**class lookups.RegisterLookupMixin**

一个在类上实现查找 API 的 mixin。

**classmethod register_lookup(*lookup*, *lookup_name=None*)**

在类或类实例中注册一个新的查找。例如：

```python
DateField.register_lookup(YearExact)
User._meta.get_field("date_joined").register_lookup(MonthExact)
```

会在 `DateField` 上注册 `YearExact` 查找，并在 `User.date_joined` 上注册 `MonthExact` 查找（你可以使用[字段访问 API](../meta/index.md#model-meta-field-api) 获取单个字段实例）。它会覆盖已存在的同名查找。在字段实例上注册的查找优先于在类上注册的查找。如果提供 `lookup_name`，它将作为该查找的名称，否则将使用 `lookup.lookup_name`。

**get_lookup(*lookup_name*)**

返回在类或类实例中注册的名为 `lookup_name` 的 [`Lookup`](#django.db.models.Lookup)，具体取决于调用者是谁。默认实现会递归地在所有父类上查找，检查是否有任何父类注册了名为 `lookup_name` 的查找，并返回第一个匹配项。实例查找会覆盖任何 `lookup_name` 相同的类查找。

**get_lookups()**

返回一个字典，把在类或类实例中注册的每个查找名称映射到对应的 [`Lookup`](#django.db.models.Lookup) 类。

**get_transform(*transform_name*)**

返回在类或类实例中注册的名为 `transform_name` 的 [`Transform`](#django.db.models.Transform)。默认实现会递归地在所有父类上查找，检查是否有任何父类注册了名为 `transform_name` 的转换，并返回第一个匹配项。

一个类要成为查找，必须遵循[查询表达式 API](#query-expression)。[`Lookup`](#django.db.models.Lookup) 和 [`Transform`](#django.db.models.Transform) 天然遵循这个 API。

## 查询表达式 API

查询表达式 API 是一组通用方法，类定义这些方法以便可用于查询表达式中，把自己转换为 SQL 表达式。直接字段引用、聚合以及 `Transform` 都是遵循此 API 的例子。当一个类实现了以下方法时，就说它遵循查询表达式 API：

**as_sql(*compiler*, *connection*)**

生成该表达式的 SQL 片段。返回一个元组 `(sql, params)`，其中 `sql` 是 SQL 字符串，`params` 是查询参数的列表或元组。`compiler` 是一个 `SQLCompiler` 对象，它有一个 `compile()` 方法可用于编译其他表达式。`connection` 是用于执行查询的连接。

调用 `expression.as_sql()` 通常是错误的——而应当使用 `compiler.compile(expression)`。`compiler.compile()` 方法会负责调用表达式的厂商特定方法。

如果 `as_vendorname()` 方法或子类很可能需要提供数据来覆盖 SQL 字符串的生成，则可以在此方法上定义自定义关键字参数。示例用法请参阅 [`Func.as_sql()`](../expressions/index.md#django.db.models.Func.as_sql)。

**as_vendorname(*compiler*, *connection*)**

工作方式与 `as_sql()` 方法相同。当表达式由 `compiler.compile()` 编译时，Django 会首先尝试调用 `as_vendorname()`，其中 `vendorname` 是用于执行查询的后端的厂商名称。对于 Django 的内置后端，`vendorname` 是 `postgresql`、`oracle`、`sqlite` 或 `mysql` 之一。

**get_lookup(*lookup_name*)**

必须返回名为 `lookup_name` 的查找。例如，通过返回 `self.output_field.get_lookup(lookup_name)`。

**get_transform(*transform_name*)**

必须返回名为 `transform_name` 的查找。例如，通过返回 `self.output_field.get_transform(transform_name)`。

**output_field**

定义 `get_lookup()` 方法返回的类的类型。它必须是一个 [`Field`](../fields/index.md#django.db.models.Field) 实例。

## `Transform` 参考

**class Transform[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/lookups.py#L211)**

`Transform` 是一个用于实现字段转换的通用类。一个显著的例子是 `__year`，它把 `DateField` 转换为 `IntegerField`。

在查找表达式中使用 `Transform` 的记法是 `<expression>__<transformation>`（例如 `date__year`）。

该类遵循[查询表达式 API](#query-expression)，这意味着你可以使用 `<expression>__<transform1>__<transform2>`。它是一个专门的 [Func() 表达式](../expressions/index.md#func-expressions)，只接受一个参数。它也可以用在过滤器的右侧，或直接用作注解。

**bilateral**

一个布尔值，指示该转换是否应同时应用于 `lhs` 和 `rhs`。双向转换会按照它们在查找表达式中出现的相同顺序应用到 `rhs`。默认设置为 `False`。示例用法请参阅[如何编写自定义查找](../../../howto/custom-lookups/index.md)。

**lhs[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/lookups.py#L221)**

左侧——即被转换的对象。它必须遵循[查询表达式 API](#query-expression)。

**lookup_name**

该查找的名称，用于在解析查询表达式时识别它。它不能包含字符串 `"__"`。

**output_field**

定义该转换输出的类。它必须是一个 [`Field`](../fields/index.md#django.db.models.Field) 实例。默认与其 `lhs.output_field` 相同。

## `Lookup` 参考

**class Lookup[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/lookups.py#L29)**

`Lookup` 是一个用于实现查找的通用类。查找是一个查询表达式，具有左侧 [`lhs`](#django.db.models.Lookup.lhs)、右侧 [`rhs`](#django.db.models.Lookup.rhs)，以及一个 `lookup_name`，后者用于在 `lhs` 与 `rhs` 之间产生布尔比较，例如 `lhs in rhs` 或 `lhs > rhs`。

在表达式中使用查找的主要记法是 `<lhs>__<lookup_name>=<rhs>`。查找也可以直接用在 `QuerySet` 过滤器中：

```python
Book.objects.filter(LessThan(F("word_count"), 7500))
```

……或注解中：

```python
Book.objects.annotate(is_short_story=LessThan(F("word_count"), 7500))
```

**lhs**

左侧——即被查找的对象。该对象通常遵循[查询表达式 API](#query-expression)。它也可以是一个普通值。

**rhs**

右侧——即 `lhs` 与之比较的对象。它可以是一个普通值，或者编译成 SQL 的东西，通常是 `F()` 对象或 `QuerySet`。

**lookup_name**

该查找的名称，用于在解析查询表达式时识别它。它不能包含字符串 `"__"`。

**prepare_rhs**

默认为 `True`。当 [`rhs`](#django.db.models.Lookup.rhs) 是普通值时，[`prepare_rhs`](#django.db.models.Lookup.prepare_rhs) 决定它是否应当被准备为查询中的参数。为此，如果定义了 `lhs.output_field.get_prep_value()` 就调用它，否则把 `rhs` 包装在 [`Value()`](../expressions/index.md#django.db.models.Value) 中。

**process_lhs(*compiler*, *connection*, *lhs=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/lookups.py#L107)**

返回一个元组 `(lhs_string, lhs_params)`，即 `compiler.compile(lhs)` 的返回值。可以重写该方法来调整 `lhs` 的处理方式。

`compiler` 是一个 `SQLCompiler` 对象，用于像 `compiler.compile(lhs)` 那样编译 `lhs`。`connection` 可用于编译厂商特定的 SQL。如果 `lhs` 不为 `None`，就用它作为处理后的 `lhs`，而不是 `self.lhs`。

**process_rhs(*compiler*, *connection*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/lookups.py#L117)**

对右侧的行为与 [`process_lhs()`](#django.db.models.Lookup.process_lhs) 相同。
