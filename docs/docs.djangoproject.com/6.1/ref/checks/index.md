---
source_url: https://docs.djangoproject.com/en/6.1/ref/checks/
source_hash: sha256:e52c85e748bd5115706181edcc0647c48e4f46d39aa0c6cc7645b0c6253741a4
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 系统检查框架

系统检查框架是一组用于校验 Django 项目的静态检查。它能检测常见问题并提供修复提示。该框架是可扩展的，因此你可以轻松添加自己的检查。

有关如何添加自己的检查并将其与 Django 的系统检查集成的详细信息，请参见[系统检查主题指南](../../topics/checks/index.md)。

## API 参考

### `CheckMessage`

**class CheckMessage(*level*, *msg*, *hint=None*, *obj=None*, *id=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/checks/messages.py#L9)**

系统检查抛出的警告和错误必须是 `CheckMessage` 的实例。一个实例封装了单条可报告的错误或警告。它还提供适用于该消息的上下文和提示，以及一个用于过滤的唯一标识符。

构造函数参数为：

**`level`**

消息的严重程度。使用以下预定义值之一：`DEBUG`、`INFO`、`WARNING`、`ERROR`、`CRITICAL`。如果级别大于或等于 `ERROR`，Django 会阻止管理命令执行。级别低于 `ERROR` 的消息（即警告）会被报告到控制台，但可以被静默。

**`msg`**

描述问题的短字符串（少于 80 个字符）。该字符串应*不*包含换行符。

**`hint`**

提供修复问题提示的单行字符串。如果无法提供提示，或提示从错误消息中一看便知，可以省略该提示，或使用 `None` 值。

**`obj`**

可选。提供消息上下文的对象（例如发现问题的模型）。该对象应当是模型、字段、管理器或任何其他定义了 `__str__()` 方法的对象。该方法在报告所有消息时被使用，其结果会排在消息之前。

**`id`**

可选的字符串。问题的唯一标识符。标识符应遵循 `applabel.X001` 模式，其中 `X` 是字母 `CEWID` 之一，表示消息的严重程度（`C` 表示 critical，`E` 表示 error，依此类推）。数字可由应用自行分配，但在该应用内应当唯一。

有一些子类可让创建常见级别的消息更容易。使用它们时可以省略 `level` 参数，因为它由类名隐含。

**class Debug(*msg*, *hint=None*, *obj=None*, *id=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/checks/messages.py#L60)**

**class Info(*msg*, *hint=None*, *obj=None*, *id=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/checks/messages.py#L65)**

**class Warning(*msg*, *hint=None*, *obj=None*, *id=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/checks/messages.py#L70)**

**class Error(*msg*, *hint=None*, *obj=None*, *id=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/checks/messages.py#L75)**

**class Critical(*msg*, *hint=None*, *obj=None*, *id=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/checks/messages.py#L80)**

## 内置标签

Django 的系统检查使用以下标签组织：

- `admin`：检查任何管理站点声明。
- `async_support`：检查与异步相关的配置。
- `caches`：检查与缓存相关的配置。
- `compatibility`：标记版本升级可能带来的问题。
- `commands`：检查自定义管理命令相关的配置。
- `database`：检查与数据库相关的配置问题。数据库检查默认不运行，因为它们做的不仅仅是静态代码分析，而大多数常规检查只做静态分析。只有在执行 [`migrate`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-migrate) 命令时，或在调用 [`check`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-check) 命令时用 `--database` 选项指定已配置的数据库别名时，它们才会运行。
- `files`：检查与文件相关的配置。
- `gis`：检查 [`django.contrib.gis`](../contrib/gis/index.md#module-django.contrib.gis) 配置。
- `mail`：检查与电子邮件相关的配置。
- `models`：检查模型、字段和管理器定义。
- `security`：检查与安全相关的配置。
- `signals`：检查信号声明和处理器注册。
- `sites`：检查 [`django.contrib.sites`](https://docs.djangoproject.com/en/6.1/ref/contrib/sites/#module-django.contrib.sites) 配置。
- `staticfiles`：检查 [`django.contrib.staticfiles`](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/#module-django.contrib.staticfiles) 配置。
- `templates`：检查与模板相关的配置。
- `translation`：检查与翻译相关的配置。
- `urls`：检查 URL 配置。

有些检查可能注册多个标签。

Django 5.2.19 中变更：

添加了 `gis` 标签。

## 核心系统检查

### 异步支持

以下检查校验你的[异步支持](../../topics/async/index.md)配置：

- **async.E001**：你不应在部署中设置 [`DJANGO_ALLOW_ASYNC_UNSAFE`](../../topics/async/index.md#envvar-DJANGO_ALLOW_ASYNC_UNSAFE) 环境变量。它会禁用[异步安全保护](../../topics/async/index.md#async-safety)。

### 向后兼容性

兼容性检查会警告升级 Django 后可能出现的潜在问题。

- **2_0.W001**：你的 URL 模式 `<pattern>` 的 `route` 包含 `(?P<`、以 `^` 开头或以 `$` 结尾。这很可能是从 `url()` 迁移到 [`path()`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.urls.path) 时的疏忽。
- **4_0.E001**：自 Django 4.0 起，[`CSRF_TRUSTED_ORIGINS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CSRF_TRUSTED_ORIGINS) 配置中的值必须以协议方案（通常是 `http://` 或 `https://`）开头，但发现的是 `<hostname>`。

### 缓存

以下检查校验你的 [`CACHES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES) 配置是否正确：

- **caches.E001**：你必须在 [`CACHES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES) 配置中定义一个 `'default'` 缓存。
- **caches.W002**：你的 `<cache>` 配置可能暴露你的缓存或导致数据损坏，因为它的 [`LOCATION`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES-LOCATION) 与 [`MEDIA_ROOT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MEDIA_ROOT)/[`STATIC_ROOT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STATIC_ROOT)/[`STATICFILES_DIRS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STATICFILES_DIRS) 相同/位于其内部/包含它们。
- **caches.W003**：你的 `<cache>` 缓存的 [`LOCATION`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES-LOCATION) 是相对路径。请改用绝对路径。

### 数据库

#### MySQL 与 MariaDB

如果你使用 MySQL 或 MariaDB，将执行以下检查：

- **mysql.E001**：MySQL/MariaDB 不允许唯一 `CharField` 的 `max_length` > 255。*在 Django 3.1 中该检查被改为* `mysql.W003`，*因为真实的最大长度取决于许多因素。*
- **mysql.W002**：数据库连接 `<alias>` 未设置 MySQL/MariaDB 严格模式。另请参见[设置 sql_mode](https://docs.djangoproject.com/en/6.1/ref/databases/#mysql-sql-mode)。
- **mysql.W003**：MySQL/MariaDB 可能不允许唯一 `CharField` 的 `max_length` > 255。

### 邮件

以下检查校验你的 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 配置是否正确：

- **mail.E001**：你的 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 配置在 `'default'` 条目中使用了仅用于开发的电子邮件后端（`<backend>`）。（仅在使用 [`check --deploy`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#cmdoption-check-deploy) 选项时检查。）
- **mail.W001**：你的 [`MAILERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MAILERS) 配置没有 `'default'` 条目。在没有有效邮件发送器的情况下发送邮件将会失败。

### 管理文件

以下检查校验你[管理文件](../../topics/files/index.md)的配置：

- **files.E001**：[`FILE_UPLOAD_TEMP_DIR`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-FILE_UPLOAD_TEMP_DIR) 配置指向了不存在的目录 `<path>`。

### 模型字段

- **fields.E001**：字段名不能以下划线结尾。
- **fields.E002**：字段名不能包含 `"__"`。
- **fields.E003**：`pk` 是保留字，不能用作字段名。
- **fields.E004**：`choices` 必须是映射（例如字典）或有序的可迭代对象（例如列表或元组，但不能是集合）。
- **fields.E005**：`choices` 必须是实际值到人类可读名称的映射，或是包含 `(实际值, 人类可读名称)` 元组的可迭代对象。
- **fields.E006**：`db_index` 必须是 `None`、`True` 或 `False`。
- **fields.E007**：主键不能设置 `null=True`。
- **fields.E008**：所有 `validators` 都必须是可调用的。
- **fields.E009**：`max_length` 太小，无法容纳 `choices` 中最长的值（`<count>` 个字符）。
- **fields.E010**：`<field>` 的默认值应当是 callable 而不是实例，这样它就不会在所有字段实例之间共享。
- **fields.E011**：`<database>` 不支持带表达式的默认数据库值（`db_default`）。
- **fields.E012**：`<expression>` 不能用于 `db_default`。
- **fields.E013**：`CompositePrimaryKey` 必须命名为 `pk`。
- **fields.E100**：`AutoField` 必须设置 primary_key=True。
- **fields.E110**：`BooleanField` 不接受空值。*该检查出现在 Django 2.1 加入空值支持之前。*
- **fields.E120**：`CharField` 必须定义 `max_length` 属性。
- **fields.E121**：`max_length` 必须是正整数。
- **fields.W122**：与 `<integer field type>` 一起使用时，`max_length` 会被忽略。
- **fields.E130**：`DecimalField` 必须定义 `decimal_places` 属性。
- **fields.E131**：`decimal_places` 必须是非负整数。
- **fields.E132**：`DecimalField` 必须定义 `max_digits` 属性。
- **fields.E133**：`max_digits` 必须是正整数。
- **fields.E134**：`max_digits` 必须大于或等于 `decimal_places`。
- **fields.E135**：`DecimalField` 的 `max_digits` 和 `decimal_places` 必须同时定义或同时省略。
- **fields.E140**：`FilePathField` 必须把 `allow_files` 或 `allow_folders` 之一设为 True。
- **fields.E150**：若 `null=False`，`GenericIPAddressField` 不能设置 `blank=True`，因为空白值会被存储为 null。
- **fields.E160**：`auto_now`、`auto_now_add` 和 `default` 选项互斥。这些选项中只能出现一个。
- **fields.W161**：提供了固定的默认值。
- **fields.W162**：`<database>` 不支持在 `<field data type>` 列上建立数据库索引。
- **fields.W163**：`<database>` 不支持列注释（`db_comment`）。
- **fields.E170**：`BinaryField` 的 `default` 不能是字符串。请改用字节内容。
- **fields.E180**：`<database>` 不支持 `JSONField`。
- **fields.E190**：`<database>` 不支持在 `<field_type>` 上设置数据库排序规则。
- **fields.E220**：`<database>` 不支持 `GeneratedField`。
- **fields.E221**：`<database>` 不支持非持久化的 `GeneratedField`。
- **fields.E222**：`<database>` 不支持持久化的 `GeneratedField`。
- **fields.E223**：`GeneratedField.output_field` 有错误：…
- **fields.W224**：`GeneratedField.output_field` 有警告：…
- **fields.W225**：`null` 对 `GeneratedField` 没有作用。*该检查在 Django 6.1.2 中移除。*
- **fields.E900**：`IPAddressField` 已被移除，仅在历史迁移中仍受支持。
- **fields.W900**：`IPAddressField` 已被弃用。对它的支持（历史迁移除外）将在 Django 1.9 中移除。*该检查出现在 Django 1.7 和 1.8 中*。
- **fields.W901**：`CommaSeparatedIntegerField` 已被弃用。对它的支持（历史迁移除外）将在 Django 2.0 中移除。*该检查出现在 Django 1.10 和 1.11 中*。
- **fields.E901**：`CommaSeparatedIntegerField` 已被移除，仅在历史迁移中仍受支持。
- **fields.W902**：`FloatRangeField` 已被弃用，将在 Django 3.1 中移除。*该检查出现在 Django 2.2 和 3.0 中*。
- **fields.W903**：`NullBooleanField` 已被弃用。对它的支持（历史迁移除外）将在 Django 4.0 中移除。*该检查出现在 Django 3.1 和 3.2 中*。
- **fields.E903**：`NullBooleanField` 已被移除，仅在历史迁移中仍受支持。
- **fields.W904**：`django.contrib.postgres.fields.JSONField` 已被弃用。对它的支持（历史迁移除外）将在 Django 4.0 中移除。*该检查出现在 Django 3.1 和 3.2 中*。
- **fields.E904**：`django.contrib.postgres.fields.JSONField` 已被移除，仅在历史迁移中仍受支持。
- **fields.W905**：`django.contrib.postgres.fields.CICharField` 已被弃用。对它的支持（历史迁移除外）将在 Django 5.1 中移除。*该检查出现在 Django 4.2 和 5.0 中*。
- **fields.E905**：`django.contrib.postgres.fields.CICharField` 已被移除，仅在历史迁移中仍受支持。
- **fields.W906**：`django.contrib.postgres.fields.CIEmailField` 已被弃用。对它的支持（历史迁移除外）将在 Django 5.1 中移除。*该检查出现在 Django 4.2 和 5.0 中*。
- **fields.E906**：`django.contrib.postgres.fields.CIEmailField` 已被移除，仅在历史迁移中仍受支持。
- **fields.W907**：`django.contrib.postgres.fields.CITextField` 已被弃用。对它的支持（历史迁移除外）将在 Django 5.1 中移除。*该检查出现在 Django 4.2 和 5.0 中*。
- **fields.E907**：`django.contrib.postgres.fields.CITextField` 已被移除，仅对历史迁移仍受支持。

#### 文件字段

- **fields.E200**：`unique` 不是 `FileField` 的有效参数。*该检查在 Django 1.11 中移除*。
- **fields.E201**：`primary_key` 不是 `FileField` 的有效参数。
- **fields.E202**：`FileField` 的 `upload_to` 参数必须是相对路径，而不是绝对路径。
- **fields.E210**：无法使用 `ImageField`，因为未安装 Pillow。

#### 关系字段

- **fields.E300**：字段定义了与模型 `<model>` 的关系，而该模型要么未安装，要么是抽象模型。
- **fields.E301**：字段定义了与模型 `<app_label>.<model>` 的关系，而该模型已被替换。
- **fields.E302**：`<app_label>.<model>.<field name>` 的反向访问器 `<related model>.<accessor name>` 与字段名 `<app_label>.<model>.<field name>` 冲突。
- **fields.E303**：`<app_label>.<model>.<field name>` 的反向查询名与字段名 `<app_label>.<model>.<field name>` 冲突。
- **fields.E304**：`<app_label>.<model>.<field name>` 的反向访问器 `<related model>.<accessor name>` 与 `<app_label>.<model>.<field name>` 的反向访问器冲突。
- **fields.E305**：`<app_label>.<model>.<field name>` 的反向查询名与 `<app_label>.<model>.<field name>` 的反向查询名冲突。
- **fields.E306**：名称 `<name>` 对字段 `<model>.<field name>` 而言不是有效的 `related_name`。
- **fields.E307**：字段 `<app label>.<model>.<field name>` 以延迟引用的方式声明了对 `<app label>.<model>` 的引用，但应用 `<app label>` 未安装或未提供模型 `<model>`。
- **fields.E308**：反向查询名 `<related query name>` 不能以下划线结尾。
- **fields.E309**：反向查询名 `<related query name>` 不能包含 `'__'`。
- **fields.E310**：模型 `<model>` 上字段 `<field1>`、`<field2>`、… 的任何子集都不唯一。
- **fields.E311**：`<model>.<field name>` 必须唯一，因为它被 `ForeignKey` 引用。
- **fields.E312**：`to_field` `<field name>` 在相关模型 `<app label>.<model>` 上不存在。
- **fields.E320**：字段指定了 `on_delete=<set null option>`，但它不能为 null。
- **fields.E321**：字段指定了 `on_delete=SET_DEFAULT`，但没有 `default` 值。
- **fields.E322**：字段指定了 `on_delete=DB_SET_DEFAULT`，但没有 `db_default` 值。
- **fields.E323**：字段指定了数据库级/Python 级的 on_delete 变体，但被引用/自动创建的中间模型使用的是 Python 级/数据库级变体。
- **fields.E324**：`<database>` 不支持 `<database delete option>`。
- **fields.E330**：`ManyToManyField` 不能唯一。
- **fields.E331**：字段通过模型 `<model>` 指定了多对多关系，而该模型未安装。
- **fields.E332**：使用中间表的多对多字段不能是对称的。*该检查出现在 Django 3.0 之前。*
- **fields.E333**：该模型被 `<model>` 用作中间模型，但它对 `<model>` 有多个外键，这是有歧义的。你必须通过 `through_fields` 关键字参数指定 Django 应使用哪两个外键。
- **fields.E334**：该模型被 `<model>` 用作中间模型，但它有多个来自 `<model>` 的外键，这是有歧义的。你必须通过 `through_fields` 关键字参数指定 Django 应使用哪个外键。
- **fields.E335**：该模型被 `<model>` 用作中间模型，但它有多个指向 `<model>` 的外键，这是有歧义的。你必须通过 `through_fields` 关键字参数指定 Django 应使用哪个外键。
- **fields.E336**：该模型被 `<model>` 用作中间模型，但它没有指向 `<model>` 或 `<model>` 的外键。
- **fields.E337**：字段指定了 `through_fields`，但没有提供通过 `<model>` 建立关系时应使用的两个链接字段的名称。
- **fields.E338**：中间模型 `<through model>` 没有字段 `<field name>`。
- **fields.E339**：`<model>.<field name>` 不是指向 `<model>` 的外键。
- **fields.E340**：该字段的中间表 `<table name>` 与 `<model>`/`<model>.<field name>` 的表名冲突。
- **fields.W340**：`null` 对 `ManyToManyField` 没有作用。
- **fields.W341**：`ManyToManyField` 不支持 `validators`。
- **fields.W342**：在 `ForeignKey` 上设置 `unique=True` 的效果与使用 `OneToOneField` 相同。
- **fields.W343**：对于带 `through` 模型的 `ManyToManyField`，`limit_choices_to` 没有作用。*该检查出现在 Django 4.0 之前。*
- **fields.W344**：该字段的中间表 `<table name>` 与 `<model>`/`<model>.<field name>` 的表名冲突。
- **fields.W345**：对于对称关系（例如指向“self”的关系），`related_name` 对 `ManyToManyField` 没有作用。
- **fields.W346**：`db_comment` 对 `ManyToManyField` 没有作用。
- **fields.E347**：字段定义了涉及模型 `<model>` 的关系，而该模型拥有 `CompositePrimaryKey`，此类关系不受支持。
- **fields.E348**：`<model>.<field name>` 的相关名 `<related_name>` 与某个模型管理器的名称冲突。

### 模型

- **models.E001**：`<swappable>` 不是 `app_label.app_name` 的形式。
- **models.E002**：`<SETTING>` 引用了 `<model>`，而该模型未安装，或是抽象模型。
- **models.E003**：该模型通过中间模型 `<app_label>.<model>` 拥有两个完全相同的多对多关系。
- **models.E004**：只有当字段同时设置 `primary_key=True` 时，`id` 才能用作字段名。
- **models.E005**：父模型 `<model>` 中的字段 `<field name>` 与父模型 `<model>` 中的字段 `<field name>` 冲突。
- **models.E006**：字段 `<field name>` 与模型 `<model>` 中的字段 `<field name>` 冲突。
- **models.E007**：字段 `<field name>` 的列名 `<column name>` 已被另一个字段使用。
- **models.E008**：`index_together` 必须是列表或元组。*该检查出现在 Django 5.1 之前。*
- **models.E009**：`index_together` 的所有元素都必须是列表或元组。*该检查出现在 Django 5.1 之前。*
- **models.E010**：`unique_together` 必须是列表或元组。
- **models.E011**：`unique_together` 的所有元素都必须是列表或元组。
- **models.E012**：`constraints/indexes/unique_together` 引用了不存在的字段 `<field name>`。
- **models.E013**：`constraints/indexes/unique_together` 引用了 `ManyToManyField` `<field name>`，但该选项不支持 `ManyToManyField`。
- **models.E014**：`ordering` 必须是元组或列表（即使你只想按一个字段排序）。
- **models.E015**：`ordering` 引用了不存在的字段、关联字段或查找 `<field name>`。
- **models.E016**：`constraints/indexes/unique_together` 引用了字段 `<field_name>`，而该字段不是模型 `<model>` 的本地字段。
- **models.E017**：代理模型 `<model>` 包含模型字段。
- **models.E018**：为字段 `<field>` 自动生成的列名太长。数据库 `<alias>` 的最大长度是 `<maximum length>`。
- **models.E019**：为 M2M 字段 `<M2M field>` 自动生成的列名太长。数据库 `<alias>` 的最大长度是 `<maximum length>`。
- **models.E020**：`<model>.check()` 类方法当前已被重写。
- **models.E021**：`ordering` 和 `order_with_respect_to` 不能一起使用。
- **models.E022**：`<function>` 包含对 `<app label>.<model>` 的延迟引用，但应用 `<app label>` 未安装或未提供模型 `<model>`。
- **models.E023**：模型名 `<model>` 不能以下划线开头或结尾，因为它会与查询查找语法冲突。
- **models.E024**：模型名 `<model>` 不能包含双下划线，因为它会与查询查找语法冲突。
- **models.E025**：属性 `<property name>` 与某个关联字段访问器冲突。
- **models.E026**：模型不能有多个设置 `primary_key=True` 的字段。
- **models.W027**：`<database>` 不支持检查约束。
- **models.E028**：`db_table` `<db_table>` 被多个模型使用：`<model list>`。
- **models.E029**：索引名 `<index>` 对模型 `<model>` 不唯一。
- **models.E030**：索引名 `<index>` 在多个模型之间不唯一：`<model list>`。
- **models.E031**：约束名 `<constraint>` 对模型 `<model>` 不唯一。
- **models.E032**：约束名 `<constraint>` 在多个模型之间不唯一：`<model list>`。
- **models.E033**：索引名 `<index>` 不能以下划线或数字开头。
- **models.E034**：索引名 `<index>` 的长度不能超过 `<max_length>` 个字符。
- **models.W035**：`db_table` `<db_table>` 被多个模型使用：`<model list>`。
- **models.W036**：`<database>` 不支持带条件的唯一约束。
- **models.W037**：`<database>` 不支持带条件的索引。
- **models.W038**：`<database>` 不支持可延迟的唯一约束。
- **models.W039**：`<database>` 不支持带非键列的唯一约束。
- **models.W040**：`<database>` 不支持带非键列的索引。
- **models.E041**：`constraints` 引用了连接字段 `<field name>`。
- **models.E042**：`<field name>` 不能包含在复合主键中。
- **models.W042**：未定义主键类型时使用了自动创建的主键，默认为 `django.db.models.AutoField`。*该检查出现在 Django 3.2 - 5.2 中*。
- **models.W043**：`<database>` 不支持基于表达式的索引。
- **models.W044**：`<database>` 不支持基于表达式的唯一约束。
- **models.W045**：检查约束 `<constraint>` 包含 `RawSQL()` 表达式，在模型 `full_clean()` 期间不会被校验。
- **models.W046**：`<database>` 不支持表注释（`db_table_comment`）。
- **models.W047**：`<database>` 不支持 `UniqueConstraint.nulls_distinct`。
- **models.E048**：`constraints/indexes/unique_together` 引用了 `CompositePrimaryKey` `<field name>`，但该选项不支持 `CompositePrimaryKey`。
- **models.E049**：`constraints/indexes/unique_together` 引用了带多个 `from_fields` 的 `ForeignObject` `<field name>`，而该选项不支持这种做法。
- **models.E050**：模型不能同时拥有数据库级和 Python 级 `on_delete` 变体的关联字段。

### 管理命令

以下检查校验自定义管理命令配置是否正确：

- **commands.E001**：`migrate` 和 `makemigrations` 命令必须拥有相同的 `autodetector`。

### 安全

安全检查并不会让你的站点变安全。它们不审计代码、不做入侵检测，也不做任何特别复杂的事情。它们只是帮助执行一份自动化的、门槛较低的检查清单，可以帮助你改进站点的安全性。

其中一些检查可能不适合你的特定部署配置。例如，如果你在负载均衡器上做 HTTP 到 HTTPS 的重定向，那么不断收到未启用 [`SECURE_SSL_REDIRECT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECURE_SSL_REDIRECT) 的警告会很烦人。可以使用 [`SILENCED_SYSTEM_CHECKS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SILENCED_SYSTEM_CHECKS) 来静默不需要的检查。

如果你使用 [`check --deploy`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#cmdoption-check-deploy) 选项，将运行以下检查：

- **security.W001**：你的 [`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE) 中没有 [`django.middleware.security.SecurityMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.middleware.security.SecurityMiddleware)，因此 [`SECURE_HSTS_SECONDS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECURE_HSTS_SECONDS)、[`SECURE_CONTENT_TYPE_NOSNIFF`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECURE_CONTENT_TYPE_NOSNIFF)、[`SECURE_REFERRER_POLICY`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECURE_REFERRER_POLICY)、[`SECURE_CROSS_ORIGIN_OPENER_POLICY`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECURE_CROSS_ORIGIN_OPENER_POLICY) 和 [`SECURE_SSL_REDIRECT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECURE_SSL_REDIRECT) 配置都不会生效。
- **security.W002**：你的 [`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE) 中没有 [`django.middleware.clickjacking.XFrameOptionsMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.middleware.clickjacking.XFrameOptionsMiddleware)，因此你的页面不会附带 `'x-frame-options'` 响应头。除非你的站点有充分理由需要被嵌入框架中，否则你应当考虑启用该响应头以帮助防止点击劫持攻击。
- **security.W003**：你似乎没有通过中间件使用 Django 内置的跨站请求伪造防护（[`django.middleware.csrf.CsrfViewMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.middleware.csrf.CsrfViewMiddleware) 不在你的 [`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE) 中）。启用该中间件是确保不留漏洞的最安全做法。
- **security.W004**：你尚未为 [`SECURE_HSTS_SECONDS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECURE_HSTS_SECONDS) 配置设置值。如果你的整个站点只通过 SSL 提供服务，你可能需要考虑设置一个值并启用 [HTTP 严格传输安全](https://docs.djangoproject.com/en/6.1/ref/middleware/#http-strict-transport-security)。请务必先阅读文档；草率地启用 HSTS 可能导致严重且不可逆的问题。
- **security.W005**：你尚未把 [`SECURE_HSTS_INCLUDE_SUBDOMAINS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECURE_HSTS_INCLUDE_SUBDOMAINS) 配置设为 `True`。若不设置，你的站点可能因通过不安全连接访问某个子域名而受到攻击。只有在你确定域名的所有子域名都应仅通过 SSL 提供服务时，才把它设为 `True`。
- **security.W006**：你的 [`SECURE_CONTENT_TYPE_NOSNIFF`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECURE_CONTENT_TYPE_NOSNIFF) 配置未设为 `True`，因此你的页面不会附带 `'X-Content-Type-Options: nosniff'` 响应头。你应当考虑启用该响应头，以防止浏览器错误地识别内容类型。
- **security.W007**：你的 `SECURE_BROWSER_XSS_FILTER` 配置未设为 `True`，因此你的页面不会附带 `'X-XSS-Protection: 1; mode=block'` 响应头。你应当考虑启用该响应头以激活浏览器的 XSS 过滤并帮助防止 XSS 攻击。*该检查在 Django 3.0 中移除，因为现代浏览器不再支持* `X-XSS-Protection` *响应头。*
- **security.W008**：你的 [`SECURE_SSL_REDIRECT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECURE_SSL_REDIRECT) 配置未设为 `True`。除非你的站点需要同时通过 SSL 和非 SSL 连接访问，否则你可能想把该配置设为 `True`，或者配置负载均衡器或反向代理服务器把所有连接重定向到 HTTPS。
- **security.W009**：你的 [`SECRET_KEY`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECRET_KEY) 少于 50 个字符、少于 5 个不同字符，或以 `'django-insecure-'` 开头（表明它是由 Django 自动生成的）。请生成一个长且随机的值，否则 Django 的许多安全关键功能都将容易受到攻击。
- **security.W010**：你的 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 中有 [`django.contrib.sessions`](../../topics/http/sessions/index.md#module-django.contrib.sessions)，但你尚未把 [`SESSION_COOKIE_SECURE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_COOKIE_SECURE) 设为 `True`。使用仅限安全连接的会话 cookie 会让网络流量嗅探者更难劫持用户会话。
- **security.W011**：你的 [`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE) 中有 [`django.contrib.sessions.middleware.SessionMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.contrib.sessions.middleware.SessionMiddleware)，但你尚未把 [`SESSION_COOKIE_SECURE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_COOKIE_SECURE) 设为 `True`。使用仅限安全连接的会话 cookie 会让网络流量嗅探者更难劫持用户会话。
- **security.W012**：[`SESSION_COOKIE_SECURE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_COOKIE_SECURE) 未设为 `True`。使用仅限安全连接的会话 cookie 会让网络流量嗅探者更难劫持用户会话。
- **security.W013**：你的 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 中有 [`django.contrib.sessions`](../../topics/http/sessions/index.md#module-django.contrib.sessions)，但你尚未把 [`SESSION_COOKIE_HTTPONLY`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_COOKIE_HTTPONLY) 设为 `True`。使用 `HttpOnly` 会话 cookie 会让跨站脚本攻击更难劫持用户会话。
- **security.W014**：你的 [`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE) 中有 [`django.contrib.sessions.middleware.SessionMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.contrib.sessions.middleware.SessionMiddleware)，但你尚未把 [`SESSION_COOKIE_HTTPONLY`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_COOKIE_HTTPONLY) 设为 `True`。使用 `HttpOnly` 会话 cookie 会让跨站脚本攻击更难劫持用户会话。
- **security.W015**：[`SESSION_COOKIE_HTTPONLY`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SESSION_COOKIE_HTTPONLY) 未设为 `True`。使用 `HttpOnly` 会话 cookie 会让跨站脚本攻击更难劫持用户会话。
- **security.W016**：[`CSRF_COOKIE_SECURE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CSRF_COOKIE_SECURE) 未设为 `True`。使用仅限安全连接的 CSRF cookie 会让网络流量嗅探者更难窃取 CSRF 令牌。
- **security.W017**：[`CSRF_COOKIE_HTTPONLY`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CSRF_COOKIE_HTTPONLY) 未设为 `True`。使用 `HttpOnly` CSRF cookie 会让跨站脚本攻击更难窃取 CSRF 令牌。*该检查在 Django 1.11 中移除，因为* [`CSRF_COOKIE_HTTPONLY`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CSRF_COOKIE_HTTPONLY) *配置没有实际好处。*
- **security.W018**：在部署中你不应把 [`DEBUG`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEBUG) 设为 `True`。
- **security.W019**：你的 [`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE) 中有 [`django.middleware.clickjacking.XFrameOptionsMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.middleware.clickjacking.XFrameOptionsMiddleware)，但 [`X_FRAME_OPTIONS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-X_FRAME_OPTIONS) 未设为 `'DENY'`。除非你的站点有充分理由需要把自身其他部分嵌入框架中，否则应把它改为 `'DENY'`。
- **security.W020**：在部署中 [`ALLOWED_HOSTS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-ALLOWED_HOSTS) 不能为空。
- **security.W021**：你尚未把 [`SECURE_HSTS_PRELOAD`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECURE_HSTS_PRELOAD) 配置设为 `True`。若不设置，你的站点将无法提交到浏览器预加载列表。
- **security.W022**：你尚未设置 [`SECURE_REFERRER_POLICY`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECURE_REFERRER_POLICY) 配置。若不设置，你的站点将不会发送 Referrer-Policy 响应头。你应当考虑启用该响应头以保护用户隐私。
- **security.E023**：你把 [`SECURE_REFERRER_POLICY`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECURE_REFERRER_POLICY) 配置设为了无效值。
- **security.E024**：你把 [`SECURE_CROSS_ORIGIN_OPENER_POLICY`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECURE_CROSS_ORIGIN_OPENER_POLICY) 配置设为了无效值。
- **security.W025**：你的 [`SECRET_KEY_FALLBACKS[n]`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECRET_KEY_FALLBACKS) 少于 50 个字符、少于 5 个不同字符，或以 `'django-insecure-'` 开头（表明它是由 Django 自动生成的）。请生成一个长且随机的值，否则 Django 的许多安全关键功能都将容易受到攻击。

以下检查校验你的安全相关配置是否正确：

- **security.E100**：`DEFAULT_HASHING_ALGORITHM` 必须是 `'sha1'` 或 `'sha256'`。*该检查出现在 Django 3.1 和 3.2 中*。
- **security.E101**：CSRF 失败视图 `'path.to.view'` 没有接受正确数量的参数。
- **security.E102**：CSRF 失败视图 `'path.to.view'` 无法被导入。
- **security.E026**：CSP 配置 `<SETTING_NAME>` 必须是字典（实际得到的是 `<value>`）。
- **security.W027**：你的内容安全策略包含 `CSP.NONCE`，且已启用 [`ContentSecurityPolicyMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.middleware.csp.ContentSecurityPolicyMiddleware)，但未配置 `django.template.context_processors.csp`。

### 信号

- **signals.E001**：`<handler>` 以延迟引用的方式连接到了 `<signal>` 信号，发送者为 `<app label>.<model>`，但应用 `<app label>` 未安装或未提供模型 `<model>`。

### 模板

以下检查校验你的 [`TEMPLATES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES) 配置是否正确：

- **templates.E001**：你的 [`TEMPLATES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES) 中有 `'APP_DIRS': True`，但也在 `OPTIONS` 中指定了 `'loaders'`。要么移除 `APP_DIRS`，要么移除 `'loaders'` 选项。*该检查在 Django 5.1 中移除，因为系统检查现在可能改为抛出* `ImproperlyConfigured`。
- **templates.E002**：[`TEMPLATES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES) 的 [`OPTIONS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES-OPTIONS) 中的 `string_if_invalid` 必须是字符串，但得到的是：`{value}`（`{type}`）。
- **templates.E003**：`<name>` 被多个模板标签模块使用：`<module list>`。*该检查在 Django 4.1.2 中被改为* `templates.W003`。
- **templates.W003**：`<name>` 被多个模板标签模块使用：`<module list>`。

### 翻译

对你的翻译配置执行以下检查：

- **translation.E001**：你为 [`LANGUAGE_CODE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LANGUAGE_CODE) 配置提供了无效值：`<value>`。
- **translation.E002**：你在 [`LANGUAGES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LANGUAGES) 配置中提供了无效的语言代码：`<value>`。
- **translation.E003**：你在 [`LANGUAGES_BIDI`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LANGUAGES_BIDI) 配置中提供了无效的语言代码：`<value>`。
- **translation.E004**：你为 [`LANGUAGE_CODE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LANGUAGE_CODE) 配置提供的值不在 [`LANGUAGES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LANGUAGES) 配置中。

### URL

对你的 URL 配置执行以下检查：

- **urls.W001**：你的 URL 模式 `<pattern>` 使用了 [`include()`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.urls.include)，而其 `route` 以 `$` 结尾。请从 `route` 中移除美元符号，以避免包含 URL 时出现问题。
- **urls.W002**：你的 URL 模式 `<pattern>` 的 `route` 以 `/` 开头。这个斜杠是多余的，请移除它。如果该模式被某个 [`include()`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.urls.include) 指向，请确保该 [`include()`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.urls.include) 模式以 `/` 结尾。
- **urls.W003**：你的 URL 模式 `<pattern>` 的 `name` 包含 `:`。请移除冒号，以避免命名空间引用出现歧义。
- **urls.E004**：你的 URL 模式 `<pattern>` 无效。请确保 `urlpatterns` 是由 [`path()`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.urls.path) 和/或 [`re_path()`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.urls.re_path) 实例组成的列表。
- **urls.W005**：URL 命名空间 `<namespace>` 不唯一。你可能无法反查该命名空间中的所有 URL。
- **urls.E006**：[`MEDIA_URL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MEDIA_URL)/ [`STATIC_URL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STATIC_URL) 配置必须以斜杠结尾。
- **urls.E007**：自定义 `handlerXXX` 视图 `'path.to.view'` 没有接受正确数量的参数（…）。
- **urls.E008**：自定义 `handlerXXX` 视图 `'path.to.view'` 无法被导入。
- **urls.E009**：你的 URL 模式 `<pattern>` 的视图无效，请传入 `<view>.as_view()` 而不是 `<view>`。
- **urls.W010**：你的 URL 模式 `<pattern>` 中有一个不匹配的 `<angle bracket>`。

## `contrib` 应用检查

### `admin`

管理后台检查全部作为 `admin` 标签的一部分执行。

对任何注册到管理站点的 [`ModelAdmin`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin)（或其子类）执行以下检查：

- **admin.E001**：`raw_id_fields` 的值必须是列表或元组。
- **admin.E002**：`raw_id_fields[n]` 的值引用了 `<field name>`，而它不是 `<model>` 的字段。
- **admin.E003**：`raw_id_fields[n]` 的值必须是外键或多对多字段。
- **admin.E004**：`fields` 的值必须是列表或元组。
- **admin.E005**：同时指定了 `fieldsets` 和 `fields`。
- **admin.E006**：`fields` 的值包含重复的字段。
- **admin.E007**：`fieldsets` 的值必须是列表或元组。
- **admin.E008**：`fieldsets[n]` 的值必须是列表或元组。
- **admin.E009**：`fieldsets[n]` 的值长度必须为 2。
- **admin.E010**：`fieldsets[n][1]` 的值必须是字典。
- **admin.E011**：`fieldsets[n][1]` 的值必须包含键 `fields`。
- **admin.E012**：`fieldsets[n][1]` 中存在重复的字段。
- **admin.E013**：`fields[n]/filter_horizontal[n]/filter_vertical[n]/fieldsets[n][m]` 的值不能包含 `ManyToManyField` `<field name>`，因为该字段手动指定了关系模型。
- **admin.E014**：`exclude` 的值必须是列表或元组。
- **admin.E015**：`exclude` 的值包含重复的字段。
- **admin.E016**：`form` 的值必须继承自 `BaseModelForm`。
- **admin.E017**：`filter_vertical` 的值必须是列表或元组。
- **admin.E018**：`filter_horizontal` 的值必须是列表或元组。
- **admin.E019**：`filter_vertical[n]/filter_horizontal[n]` 的值引用了 `<field name>`，而它不是 `<model>` 的字段。
- **admin.E020**：`filter_vertical[n]/filter_horizontal[n]` 的值必须是多对多字段。
- **admin.E021**：`radio_fields` 的值必须是字典。
- **admin.E022**：`radio_fields` 的值引用了 `<field name>`，而它不是 `<model>` 的字段。
- **admin.E023**：`radio_fields` 的值引用了 `<field name>`，而它不是 `ForeignKey` 的实例，也没有定义 `choices`。
- **admin.E024**：`radio_fields[<field name>]` 的值必须是 `admin.HORIZONTAL` 或 `admin.VERTICAL`。
- **admin.E025**：`view_on_site` 的值必须是可调用对象或布尔值。
- **admin.E026**：`prepopulated_fields` 的值必须是字典。
- **admin.E027**：`prepopulated_fields` 的值引用了 `<field name>`，而它不是 `<model>` 的字段。
- **admin.E028**：`prepopulated_fields` 的值引用了 `<field name>`，而它不能是 `DateTimeField`、`ForeignKey`、`OneToOneField` 或 `ManyToManyField` 字段。
- **admin.E029**：`prepopulated_fields[<field name>]` 的值必须是列表或元组。
- **admin.E030**：`prepopulated_fields` 的值引用了 `<field name>`，而它不是 `<model>` 的字段。
- **admin.E031**：`ordering` 的值必须是列表或元组。
- **admin.E032**：`ordering` 的值带有随机排序标记 `?`，但同时包含其他字段。
- **admin.E033**：`ordering` 的值引用了 `<field name>`，而它不是 `<model>` 的字段。
- **admin.E034**：`readonly_fields` 的值必须是列表或元组。
- **admin.E035**：`readonly_fields[n]` 的值引用了 `<field_name>`，而它不是可调用对象、`<ModelAdmin class>` 的属性或 `<model>` 的属性。
- **admin.E036**：`autocomplete_fields` 的值必须是列表或元组。
- **admin.E037**：`autocomplete_fields[n]` 的值引用了 `<field name>`，而它不是 `<model>` 的字段。
- **admin.E038**：`autocomplete_fields[n]` 的值必须是外键或多对多字段。
- **admin.E039**：模型 `<model>` 的管理后台必须已注册，才能被 `<modeladmin>.autocomplete_fields` 引用。
- **admin.E040**：`<modeladmin>` 必须定义 `search_fields`，因为它被 `<other_modeladmin>.autocomplete_fields` 引用。
- **admin.E041**：`delete_confirmation_max_display` 的值必须是非负整数或 `None`。

#### `ModelAdmin`

对任何注册到管理站点的 [`ModelAdmin`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin) 执行以下检查：

- **admin.E101**：`save_as` 的值必须是布尔值。
- **admin.E102**：`save_on_top` 的值必须是布尔值。
- **admin.E103**：`inlines` 的值必须是列表或元组。
- **admin.E104**：`<InlineModelAdmin class>` 必须继承自 `InlineModelAdmin`。
- **admin.E105**：`<InlineModelAdmin class>` 必须有 `model` 属性。
- **admin.E106**：`<InlineModelAdmin class>.model` 的值必须是 `Model`。
- **admin.E107**：`list_display` 的值必须是列表或元组。
- **admin.E108**：`list_display[n]` 的值引用了 `<label>`，而它不是可调用对象、`<ModelAdmin class>` 的属性，也不是 `<model>` 上的属性、方法或字段。
- **admin.E109**：`list_display[n]` 的值不能是多对多字段或反向外键。
- **admin.E110**：`list_display_links` 的值必须是列表、元组或 `None`。
- **admin.E111**：`list_display_links[n]` 的值引用了 `<label>`，而它未在 `list_display` 中定义。
- **admin.E112**：`list_filter` 的值必须是列表或元组。
- **admin.E113**：`list_filter[n]` 的值必须继承自 `ListFilter`。
- **admin.E114**：`list_filter[n]` 的值不能继承自 `FieldListFilter`。
- **admin.E115**：`list_filter[n][1]` 的值必须继承自 `FieldListFilter`。
- **admin.E116**：`list_filter[n]` 的值引用了 `<label>`，而它并不指向某个 Field。
- **admin.E117**：`list_select_related` 的值必须是布尔值、元组或列表。
- **admin.E118**：`list_per_page` 的值必须是整数。
- **admin.E119**：`list_max_show_all` 的值必须是整数。
- **admin.E120**：`list_editable` 的值必须是列表或元组。
- **admin.E121**：`list_editable[n]` 的值引用了 `<label>`，而它不是 `<model>` 的字段。
- **admin.E122**：`list_editable[n]` 的值引用了 `<label>`，而它未包含在 `list_display` 中。
- **admin.E123**：`list_editable[n]` 的值不能同时出现在 `list_editable` 和 `list_display_links` 中。
- **admin.E124**：`list_editable[n]` 的值引用了 `list_display` 中的第一个字段（`<label>`），除非设置了 `list_display_links`，否则不能这样用。
- **admin.E125**：`list_editable[n]` 的值引用了 `<field name>`，而它无法通过管理后台编辑。
- **admin.E126**：`search_fields` 的值必须是列表或元组。
- **admin.E127**：`date_hierarchy` 的值引用了 `<field name>`，而它并不指向某个 Field。
- **admin.E128**：`date_hierarchy` 的值必须是 `DateField` 或 `DateTimeField`。
- **admin.E129**：`<modeladmin>` 必须为 `<action>` 动作定义 `has_<foo>_permission()` 方法。
- **admin.E130**：在 `<modeladmin>` 中定义的动作的 `__name__` 属性必须唯一。名称 `<name>` 不唯一。

#### `InlineModelAdmin`

对任何作为内联注册在某个 [`ModelAdmin`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin) 上的 [`InlineModelAdmin`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.InlineModelAdmin) 执行以下检查。

- **admin.E201**：无法排除字段 `<field name>`，因为它是通往父模型 `<app_label>.<model>` 的外键。
- **admin.E202**：`<model>` 没有指向 `<parent model>` 的 `ForeignKey`。/ `<model>` 有多个指向 `<parent model>` 的 `ForeignKey`。你必须指定 `fk_name` 属性。
- **admin.E203**：`extra` 的值必须是整数。
- **admin.E204**：`max_num` 的值必须是整数。
- **admin.E205**：`min_num` 的值必须是整数。
- **admin.E206**：`formset` 的值必须继承自 `BaseModelFormSet`。

#### `GenericInlineModelAdmin`

对任何作为内联注册在某个 [`ModelAdmin`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin) 上的 [`GenericInlineModelAdmin`](../contrib/contenttypes/index.md#django.contrib.contenttypes.admin.GenericInlineModelAdmin) 执行以下检查。

- **admin.E301**：`<model>` 没有 `GenericForeignKey`。
- **admin.E302**：`'ct_field'` 引用了 `<label>`，而它不是 `<model>` 上的字段。
- **admin.E303**：`'ct_fk_field'` 引用了 `<label>`，而它不是 `<model>` 上的字段。
- **admin.E304**：`<model>` 没有使用内容类型字段 `<field name>` 和对象 ID 字段 `<field name>` 的 `GenericForeignKey`。

#### `AdminSite`

对默认的 [`AdminSite`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.AdminSite) 执行以下检查：

- **admin.E401**：[`django.contrib.contenttypes`](../contrib/contenttypes/index.md#module-django.contrib.contenttypes) 必须在 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 中，才能使用管理后台应用。
- **admin.E402**：如果使用默认的认证后端，则必须在 [`DjangoTemplates`](../../topics/templates/index.md#django.template.backends.django.DjangoTemplates)（[`TEMPLATES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES)）中启用 [`django.contrib.auth.context_processors.auth`](https://docs.djangoproject.com/en/6.1/ref/templates/api/#django.contrib.auth.context_processors.auth)，才能使用管理后台应用。
- **admin.E403**：必须在 [`TEMPLATES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES) 中配置一个 [`django.template.backends.django.DjangoTemplates`](../../topics/templates/index.md#django.template.backends.django.DjangoTemplates) 实例，才能使用管理后台应用。
- **admin.E404**：必须在 [`DjangoTemplates`](../../topics/templates/index.md#django.template.backends.django.DjangoTemplates)（[`TEMPLATES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES)）中启用 `django.contrib.messages.context_processors.messages`，才能使用管理后台应用。
- **admin.E405**：[`django.contrib.auth`](../../topics/auth/index.md#module-django.contrib.auth) 必须在 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 中，才能使用管理后台应用。
- **admin.E406**：[`django.contrib.messages`](https://docs.djangoproject.com/en/6.1/ref/contrib/messages/#module-django.contrib.messages) 必须在 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 中，才能使用管理后台应用。
- **admin.E408**：[`django.contrib.auth.middleware.AuthenticationMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.contrib.auth.middleware.AuthenticationMiddleware) 必须在 [`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE) 中，才能使用管理后台应用。
- **admin.E409**：[`django.contrib.messages.middleware.MessageMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.contrib.messages.middleware.MessageMiddleware) 必须在 [`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE) 中，才能使用管理后台应用。
- **admin.E410**：[`django.contrib.sessions.middleware.SessionMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.contrib.sessions.middleware.SessionMiddleware) 必须在 [`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE) 中，才能使用管理后台应用。
- **admin.W411**：必须在 [`DjangoTemplates`](../../topics/templates/index.md#django.template.backends.django.DjangoTemplates)（[`TEMPLATES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES)）中启用 `django.template.context_processors.request`，才能使用管理后台的导航侧栏。

### `auth`

- **auth.E001**：`REQUIRED_FIELDS` 必须是列表或元组。
- **auth.E002**：自定义用户模型中作为 `USERNAME_FIELD` 的字段不能包含在 `REQUIRED_FIELDS` 中。
- **auth.E003**：`<field>` 必须唯一，因为它被指定为 `USERNAME_FIELD`。
- **auth.W004**：`<field>` 被指定为 `USERNAME_FIELD`，但它不唯一。
- **auth.E005**：代码名为 `<codename>` 的权限与模型 `<model>` 的内置权限冲突。
- **auth.E006**：代码名为 `<codename>` 的权限在模型 `<model>` 中重复。
- **auth.E007**：模型 `<model>` 的 [`verbose_name`](https://docs.djangoproject.com/en/6.1/ref/models/options/#django.db.models.Options.verbose_name) 最多为 244 个字符，才能使其内置权限名称最多为 255 个字符。
- **auth.E008**：模型 `<model>` 中名为 `<name>` 的权限超过 255 个字符。
- **auth.C009**：`<User model>.is_anonymous` 必须是属性或 property，而不是方法。忽视这一点会带来安全问题，因为匿名用户将被当作已认证用户处理！
- **auth.C010**：`<User model>.is_authenticated` 必须是属性或 property，而不是方法。忽视这一点会带来安全问题，因为匿名用户将被当作已认证用户处理！
- **auth.E011**：模型 `<model>` 的名称最多为 93 个字符，才能使其内置权限名称最多为 100 个字符。
- **auth.E012**：模型 `<model>` 中代码名为 `<codename>` 的权限超过 100 个字符。
- **auth.E013**：要使用 [`django.contrib.auth.middleware.LoginRequiredMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.contrib.auth.middleware.LoginRequiredMiddleware)，必须在 MIDDLEWARE 中把它之前的 [`django.contrib.auth.middleware.AuthenticationMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.contrib.auth.middleware.AuthenticationMiddleware) 定义好。

### `contenttypes`

当模型包含 [`GenericForeignKey`](../contrib/contenttypes/index.md#django.contrib.contenttypes.fields.GenericForeignKey) 或 [`GenericRelation`](../contrib/contenttypes/index.md#django.contrib.contenttypes.fields.GenericRelation) 时执行以下检查：

- **contenttypes.E001**：`GenericForeignKey` 的对象 ID 引用了不存在的字段 `<field>`。
- **contenttypes.E002**：`GenericForeignKey` 的内容类型引用了不存在的字段 `<field>`。
- **contenttypes.E003**：`<field>` 不是 `ForeignKey`。
- **contenttypes.E004**：`<field>` 不是指向 `contenttypes.ContentType` 的 `ForeignKey`。
- **contenttypes.E005**：模型名最多为 100 个字符。
- **contenttypes.E006**：`<field>` 不能使用数据库级的 `on_delete` 变体。

### `gis`

使用 [`django.contrib.gis`](../contrib/gis/index.md#module-django.contrib.gis) 时执行以下检查：

- **gis.W001**：已安装的 GDAL 版本不允许阻止文件和网络访问。请升级到 GDAL 3.9 或更高版本，以获得对恶意空间参考的防护。

### `postgres`

对 [`django.contrib.postgres`](https://docs.djangoproject.com/en/6.1/ref/contrib/postgres/#module-django.contrib.postgres) 的模型字段、索引和约束执行以下检查：

- **postgres.E001**：数组的基础字段有错误：…
- **postgres.E002**：数组的基础字段不能是关联字段。
- **postgres.E003**：`<field>` 的默认值应当是 callable 而不是实例，这样它就不会在所有字段实例之间共享。*该检查在 Django 3.1 中被改为* `fields.E010`。
- **postgres.W004**：数组的基础字段有警告：…
- **postgres.E005**：要使用 `<django.contrib.postgres feature>`，`'django.contrib.postgres'` 必须在 `INSTALLED_APPS` 中。

### `sites`

对任何使用 [`CurrentSiteManager`](https://docs.djangoproject.com/en/6.1/ref/contrib/sites/#django.contrib.sites.managers.CurrentSiteManager) 的模型执行以下检查：

- **sites.E001**：`CurrentSiteManager` 找不到名为 `<field name>` 的字段。
- **sites.E002**：`CurrentSiteManager` 不能使用 `<field>`，因为它不是外键或多对多字段。

以下检查校验 [`django.contrib.sites`](https://docs.djangoproject.com/en/6.1/ref/contrib/sites/#module-django.contrib.sites) 配置是否正确：

- **sites.E101**：[`SITE_ID`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SITE_ID) 配置的类型必须是 `<type>`。*或* [`SITE_ID`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SITE_ID) 配置校验失败：`<error>`。

### `staticfiles`

以下检查校验 [`django.contrib.staticfiles`](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/#module-django.contrib.staticfiles) 配置是否正确：

- **staticfiles.E001**：[`STATICFILES_DIRS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STATICFILES_DIRS) 配置不是元组或列表。
- **staticfiles.E002**：[`STATICFILES_DIRS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STATICFILES_DIRS) 配置不应包含 [`STATIC_ROOT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STATIC_ROOT) 配置。
- **staticfiles.E003**：[`STATICFILES_DIRS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STATICFILES_DIRS) 配置中的前缀 `<prefix>` 不能以斜杠结尾。
- **staticfiles.W004**：[`STATICFILES_DIRS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STATICFILES_DIRS) 中的目录 `<directory>` 不存在。
- **staticfiles.E005**：[`STORAGES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STORAGES) 配置必须定义 `staticfiles` 存储。
