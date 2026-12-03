---
source_url: https://docs.djangoproject.com/en/6.1/ref/databases/
source_hash: sha256:489cd2e1ada87e717332315e0c5015a7ae0b5408621f540450a43741218546cd
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 数据库

Django 官方支持以下数据库：

- [PostgreSQL](#postgresql-notes)
- [MariaDB](#mariadb-notes)
- [MySQL](#mysql-notes)
- [Oracle](#oracle-notes)
- [SQLite](#sqlite-notes)

此外还有一些[由第三方提供的数据库后端](#third-party-notes)。

Django 试图在所有数据库后端上尽可能支持更多的特性。然而，并非所有数据库后端都相同，我们不得不在支持哪些特性、可以安全地做哪些假设上做出设计决策。

本文介绍了其中一些可能与 Django 使用相关的特性。它无意取代服务器特有的文档或参考手册。

## 通用说明

### 持久连接

持久连接避免了在每个 HTTP 请求中重新建立数据库连接的开销。它们由 [`CONN_MAX_AGE`](../settings/index.md#std-setting-CONN_MAX_AGE) 参数控制，该参数定义连接的最长存活时间。它可以为每个数据库单独设置。

默认值是 `0`，保留了在每个请求结束时关闭数据库连接的历史行为。要启用持久连接，请把 [`CONN_MAX_AGE`](../settings/index.md#std-setting-CONN_MAX_AGE) 设为一个正整数的秒数。要使用不限时长的持久连接，请把它设为 `None`。

使用 ASGI 时，应禁用持久连接。请改用数据库后端内置的连接池（如果有），或在需要时研究第三方连接池方案。

#### 连接管理

Django 在第一次执行数据库查询时打开到数据库的连接。它保持这个连接打开，并在后续请求中复用它。一旦连接超过 [`CONN_MAX_AGE`](../settings/index.md#std-setting-CONN_MAX_AGE) 定义的最长存活时间，或当它不再可用时，Django 就关闭该连接。

具体来说，Django 在需要连接而当前又没有可用连接时，会自动打开到数据库的连接——这可能是因为这是第一个连接，也可能是因为之前的连接已被关闭。

在每个请求开始时，如果连接已达到其最长存活时间，Django 就关闭它。如果你的数据库会在一段时间后终止空闲连接，你应该把 [`CONN_MAX_AGE`](../settings/index.md#std-setting-CONN_MAX_AGE) 设为较小的值，以免 Django 试图使用一个已被数据库服务器终止的连接。（这个问题可能只影响流量很低的站点。）

在每个请求结束时，如果连接已达到其最长存活时间，或处于无法恢复的错误状态，Django 就关闭它。如果处理请求期间发生过任何数据库错误，Django 会检查连接是否仍然可用，若不可用则关闭它。因此，数据库错误最多只会影响每个应用工作线程的一个请求；如果连接变得不可用，下一个请求会得到一个新连接。

把 [`CONN_HEALTH_CHECKS`](../settings/index.md#std-setting-CONN_HEALTH_CHECKS) 设为 `True` 可以提高连接复用的健壮性，并在连接已被数据库服务器关闭、而服务器此时已准备好接受并提供新连接（例如数据库服务器重启之后）时避免错误。健康检查每个请求只执行一次，且仅当在处理该请求期间访问了数据库时才执行。

#### 注意事项

由于每个线程维护自己的连接，你的数据库至少必须支持与你拥有的工作线程数一样多的并发连接。

有时你的大多数视图都不会访问某个数据库，例如因为它是外部系统的数据库，或者因为使用了缓存。在这些情况下，你应该把 [`CONN_MAX_AGE`](../settings/index.md#std-setting-CONN_MAX_AGE) 设为较小的值甚至 `0`，因为维护一个不太可能被复用的连接没有意义。这有助于让该数据库的并发连接数保持在较低水平。

开发服务器会为它处理的每个请求创建一个新线程，从而使持久连接失效。不要在开发期间启用它们。

当 Django 建立到数据库的连接时，它会根据所使用的后端设置适当的参数。如果你启用了持久连接，这套设置就不再在每个请求中重复执行。如果你修改了诸如连接的隔离级别或时区这样的参数，你应该在每个请求结束时恢复 Django 的默认值，或在每个请求开始时强制设置适当的值，或禁用持久连接。

如果连接是在长时间运行的进程中、在 Django 的请求-响应循环之外创建的，那么该连接会保持打开，直到被显式关闭或发生超时。你可以用 `django.db.close_old_connections()` 关闭所有旧的或不可用的连接。

### 编码

Django 假定所有数据库都使用 UTF-8 编码。使用其它编码可能导致意外行为，例如数据库对在 Django 中有效的数据报出“value too long”错误。关于如何正确设置数据库的信息，请参阅下面各数据库的专门说明。

## PostgreSQL 说明

Django 支持 PostgreSQL 15 及以上版本。需要 [psycopg](https://www.psycopg.org/psycopg3/) 3.1.12+ 或 [psycopg2](https://www.psycopg.org/) 2.9.9+，不过推荐使用最新的 [psycopg](https://www.psycopg.org/psycopg3/) 3.1.12+。

> **注意**
>
> 对 `psycopg2` 的支持很可能在将来某一时刻被废弃并移除。

### PostgreSQL 连接设置

详见 [`HOST`](../settings/index.md#std-setting-HOST)。

要使用[连接服务文件](https://www.postgresql.org/docs/current/libpq-pgservice.html)中的服务名以及来自 [password 文件](https://www.postgresql.org/docs/current/libpq-pgpass.html)的 password 进行连接，你必须在 [`DATABASES`](../settings/index.md#std-setting-DATABASES) 中数据库配置的 [`OPTIONS`](../settings/index.md#std-setting-OPTIONS) 部分指定它们：

**settings.py**

```python
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "OPTIONS": {
            "service": "my_service",
            "passfile": ".my_pgpass",
        },
    }
}
```

**.pg_service.conf**

```text
[my_service]
host=localhost
user=USER
dbname=NAME
port=5432
```

**.my_pgpass**

```text
localhost:5432:NAME:USER:PASSWORD
```

PostgreSQL 后端会把 [`OPTIONS`](../settings/index.md#std-setting-OPTIONS) 的内容作为关键字参数传给连接构造函数，从而可以对驱动行为进行更高级的控制。所有可用[参数](https://www.postgresql.org/docs/current/libpq-connect.html#LIBPQ-PARAMKEYWORDS)都在 PostgreSQL 文档中有详细说明。

> **警告**
>
> 不支持出于测试目的使用服务名。这[可能会在以后实现](https://code.djangoproject.com/ticket/33685)。

### 优化 PostgreSQL 的配置

Django 需要为其数据库连接使用以下参数：

- `client_encoding`：`'UTF8'`，
- `default_transaction_isolation`：默认为 `'read committed'`，或连接选项中设置的值（见下文），
- **`timezone`：**

  - 当 [`USE_TZ`](../settings/index.md#std-setting-USE_TZ) 为 `True` 时，默认为 `'UTC'`，或该连接设置的 [`TIME_ZONE`](../settings/index.md#std-setting-DATABASE-TIME_ZONE) 值，
  - 当 [`USE_TZ`](../settings/index.md#std-setting-USE_TZ) 为 `False` 时，为全局 [`TIME_ZONE`](../settings/index.md#std-setting-TIME_ZONE) 设置的值。

如果这些参数已经具有正确的值，Django 就不会为每个新连接设置它们，这会略微提升性能。你可以直接在 `postgresql.conf` 中配置它们，或者更方便地，按数据库用户使用 [ALTER ROLE](https://www.postgresql.org/docs/current/sql-alterrole.html) 配置。

没有这项优化，Django 也能正常工作，但每个新连接都会执行一些额外的查询来设置这些参数。

### 隔离级别

与 PostgreSQL 本身一样，Django 默认使用 `READ COMMITTED` [隔离级别](https://www.postgresql.org/docs/current/transaction-iso.html)。如果你需要更高的隔离级别，例如 `REPEATABLE READ` 或 `SERIALIZABLE`，请在 [`DATABASES`](../settings/index.md#std-setting-DATABASES) 中数据库配置的 [`OPTIONS`](../settings/index.md#std-setting-OPTIONS) 部分设置它：

```python
from django.db.backends.postgresql.psycopg_any import IsolationLevel

DATABASES = {
    # ...
    "OPTIONS": {
        "isolation_level": IsolationLevel.SERIALIZABLE,
    },
}
```

> **注意**
>
> 在更高的隔离级别下，你的应用应准备好处理序列化失败时抛出的异常。这个选项是为高级用法设计的。

### 角色

如果你需要为数据库连接使用与建立连接时不同的角色，请在 [`DATABASES`](../settings/index.md#std-setting-DATABASES) 中数据库配置的 [`OPTIONS`](../settings/index.md#std-setting-OPTIONS) 部分设置它：

```python
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        # ...
        "OPTIONS": {
            "assume_role": "my_application_role",
        },
    },
}
```

### 连接池

连接池允许连接在线程之间复用，减少建立连接的开销。启用后，Django 会在每个进程中为每个数据库别名维护一个单独的连接池。关闭 Django 数据库连接会把它归还到连接池中以便复用。

仅 [psycopg](https://www.psycopg.org/psycopg3/) 支持连接池，并且需要 `psycopg[pool]`（它会安装 [psycopg-pool](https://pypi.org/project/psycopg-pool/)）。

要启用连接池，请在 [`DATABASES`](../settings/index.md#std-setting-DATABASES) 中数据库配置的 [`OPTIONS`](../settings/index.md#std-setting-OPTIONS) 部分把 `"pool"` 设为一个选项字典（传给 [`ConnectionPool`](https://www.psycopg.org/psycopg3/docs/api/pool.html#psycopg_pool.ConnectionPool)），或设为 `True` 以使用 [`ConnectionPool`](https://www.psycopg.org/psycopg3/docs/api/pool.html#psycopg_pool.ConnectionPool) 的默认值：

```python
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        # ...
        "OPTIONS": {
            "pool": True,
        },
    },
}
```

启用连接池时，[`CONN_MAX_AGE`](../settings/index.md#std-setting-CONN_MAX_AGE) 设置必须为 `0`。请改用连接池选项 `max_lifetime` 来配置连接的生命周期。

除非在连接池选项中提供了 `check` 回调，否则 [`CONN_HEALTH_CHECKS`](../settings/index.md#std-setting-CONN_HEALTH_CHECKS) 会决定从连接池中取出连接时是否检查连接。

### 服务端参数绑定

使用 [psycopg](https://www.psycopg.org/psycopg3/) 3.1.8+ 时，Django 默认使用[客户端绑定游标](https://www.psycopg.org/psycopg3/docs/advanced/cursors.html#client-side-binding-cursors)。如果你想使用[服务端绑定](https://www.psycopg.org/psycopg3/docs/basic/from_pg2.html#server-side-binding)，请在 [`DATABASES`](../settings/index.md#std-setting-DATABASES) 中数据库配置的 [`OPTIONS`](../settings/index.md#std-setting-OPTIONS) 部分设置它：

```python
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        # ...
        "OPTIONS": {
            "server_side_binding": True,
        },
    },
}
```

这个选项在 `psycopg2` 下会被忽略。

### `varchar` 和 `text` 列的索引

在模型字段上指定 `db_index=True` 时，Django 通常只会输出一条 `CREATE INDEX` 语句。然而，如果该字段的数据库类型是 `varchar` 或 `text`（例如 `CharField`、`FileField` 和 `TextField` 使用的类型），那么 Django 还会为这一列创建一个额外的索引，使用适当的 [PostgreSQL 操作符类](https://www.postgresql.org/docs/current/indexes-opclass.html)。这个额外索引是必需的，以便正确执行在其 SQL 中使用 `LIKE` 操作符的查找，就像 `contains` 和 `startswith` 查找类型所做的那样。

### 用于添加扩展的迁移操作

如果你需要通过迁移添加 PostgreSQL 扩展（例如 `hstore`、`postgis` 等），请使用 [`CreateExtension`](../contrib/postgres/operations/index.md#django.contrib.postgres.operations.CreateExtension) 操作。

### 服务端游标

使用 [`QuerySet.iterator()`](../models/querysets/index.md#django.db.models.query.QuerySet.iterator) 时，Django 会打开一个[服务端游标](https://www.psycopg.org/psycopg3/docs/advanced/cursors.html#server-side-cursors)。默认情况下，PostgreSQL 假定只取回游标查询结果的前 10%。查询规划器花在规划查询上的时间更少，能更快地开始返回结果，但如果要取回超过 10% 的结果，这可能降低性能。PostgreSQL 对游标查询所取回行数的假定由 [cursor_tuple_fraction](https://www.postgresql.org/docs/current/runtime-config-query.html#GUC-CURSOR-TUPLE-FRACTION) 选项控制。

#### 事务池与服务端游标

在事务池模式下使用连接池器（例如 [PgBouncer](https://www.pgbouncer.org/)）时，需要为该连接禁用服务端游标。

服务端游标是连接本地的，当 [`AUTOCOMMIT`](../settings/index.md#std-setting-DATABASE-AUTOCOMMIT) 为 `True` 时，它们在事务结束时仍保持打开。后续事务可能会试图从该服务端游标获取更多结果。在事务池模式下，无法保证后续事务会使用同一连接。如果使用了不同的连接，当事务引用该服务端游标时会抛出错误，因为服务端游标只能在其创建它的连接中访问。

一种解决办法是在 [`DATABASES`](../settings/index.md#std-setting-DATABASES) 中把 [`DISABLE_SERVER_SIDE_CURSORS`](../settings/index.md#std-setting-DATABASE-DISABLE_SERVER_SIDE_CURSORS) 设为 `True`，从而为该连接禁用服务端游标。

要在事务池模式下利用服务端游标，你可以在[数据库中建立另一个连接](../../topics/db/multi-db/index.md)，以便执行使用服务端游标的查询。这个连接需要直接连到数据库，或连到处于会话池模式的连接池器。

另一种选择是把每个使用服务端游标的 `QuerySet` 包在 [`atomic()`](../../topics/db/transactions/index.md#django.db.transaction.atomic) 块中，因为它在事务期间禁用 `autocommit`。这样一来，服务端游标只会在事务期间存活。

### 手动指定自增主键的值

Django 使用 PostgreSQL 的标识列（identity column）来存储自增主键。标识列的值来自一个追踪下一个可用值的[序列](https://www.postgresql.org/docs/current/sql-createsequence.html)。手动给自增字段赋一个值不会更新该字段的序列，这以后可能导致冲突。例如：

```pycon
>>> from django.contrib.auth.models import User
>>> User.objects.create(username="alice", pk=1)
<User: alice>
>>> # The sequence hasn't been updated; its next value is 1.
>>> User.objects.create(username="bob")
IntegrityError: duplicate key value violates unique constraint
"auth_user_pkey" DETAIL:  Key (id)=(1) already exists.
```

如果你需要指定这类值，请在之后重置序列，以避免复用表中已有的值。[`sqlsequencereset`](../django-admin/index.md#django-admin-sqlsequencereset) 管理命令会生成用于完成这件事的 SQL 语句。

### 测试数据库模板

你可以使用 [`TEST['TEMPLATE']`](../settings/index.md#std-setting-TEST_TEMPLATE) 设置来指定用于创建测试数据库的[模板](https://www.postgresql.org/docs/current/sql-createdatabase.html)（例如 `'template0'`）。

### 使用非持久化设置加速测试执行

你可以通过[把 PostgreSQL 配置为非持久化](https://www.postgresql.org/docs/current/non-durability.html)来缩短测试执行时间。

> **警告**
>
> 这很危险：它会让你的数据库在服务器崩溃或断电时更容易发生数据丢失或损坏。只能在可以轻松恢复集群中所有数据库全部内容的开发机器上使用。

## MariaDB 说明

Django 支持 MariaDB 10.11 及以上版本。

要使用 MariaDB，请使用 MySQL 后端，它在两者之间是共用的。更多细节请参阅 [MySQL 说明](#mysql-notes)。

## MySQL 说明

### 版本支持

Django 支持 MySQL 8.4 及以上版本。

Django 的 `inspectdb` 功能使用 `information_schema` 数据库，其中包含所有数据库模式的详细数据。

Django 期望数据库支持 Unicode（UTF-8 编码），并把强制事务和引用完整性的任务委托给它。需要注意的是，在使用 MyISAM 存储引擎时，后两项实际上并不会由 MySQL 强制执行，详见下一节。

### 存储引擎

MySQL 有若干[存储引擎](https://dev.mysql.com/doc/refman/en/storage-engines.html)。你可以在服务器配置中更改默认存储引擎。

MySQL 的默认存储引擎是 [InnoDB](https://dev.mysql.com/doc/refman/en/innodb-storage-engine.html)。该引擎完全支持事务，并支持外键引用。它是推荐的选择。不过，MySQL 重启时 InnoDB 的自增计数器会丢失，因为它不记住 `AUTO_INCREMENT` 的值，而是把它重新创建为“max(id)+1”。这可能导致意外复用 [`AutoField`](../models/fields/index.md#django.db.models.AutoField) 的值。

[MyISAM](https://dev.mysql.com/doc/refman/en/myisam-storage-engine.html) 的主要缺点是它既不支持事务，也不强制外键约束。

### MySQL DB API 驱动

MySQL 有几个实现 [**PEP 249**](https://peps.python.org/pep-0249/) 所述 Python 数据库 API 的驱动：

- [mysqlclient](https://pypi.org/project/mysqlclient/) 是一个原生驱动。它是**推荐的选择**。
- [MySQL Connector/Python](https://dev.mysql.com/downloads/connector/python/) 是 Oracle 提供的纯 Python 驱动，不需要 MySQL 客户端库，也不需要标准库之外的任何 Python 模块。

除了 DB API 驱动之外，Django 还需要一个适配器，以便从其 ORM 访问数据库驱动。Django 为 mysqlclient 提供了适配器，而 MySQL Connector/Python 则包含[它自己的适配器](https://dev.mysql.com/doc/connector-python/en/connector-python-django-backend.html)。

#### mysqlclient

Django 需要 [mysqlclient](#mysqlclient) 2.2.1 或更高版本。

#### MySQL Connector/Python

MySQL Connector/Python 可从[下载页面](https://dev.mysql.com/downloads/connector/python/)获取。Django 适配器在 1.1.X 及更高版本中可用。它可能不支持 Django 的最新发行版。

### 时区定义

如果你打算使用 Django 的[时区支持](../../topics/i18n/timezones/index.md)，请使用 [mysql_tzinfo_to_sql](https://dev.mysql.com/doc/refman/en/mysql-tzinfo-to-sql.html) 把时区表加载到 MySQL 数据库中。这只需为你的 MySQL 服务器做一次，而不是每个数据库都做一次。

### 创建你的数据库

你可以使用命令行工具和下面这条 SQL [创建你的数据库](https://dev.mysql.com/doc/refman/en/create-database.html)：

```sql
CREATE DATABASE <dbname> CHARACTER SET utf8mb4;
```

这确保所有表和列默认使用 UTF-8。

#### 排序规则设置

列的排序规则设置既控制数据排序的顺序，也控制哪些字符串比较为相等。你可以指定 `db_collation` 参数来设置 [`CharField`](../models/fields/index.md#django.db.models.CharField.db_collation) 和 [`TextField`](../models/fields/index.md#django.db.models.TextField.db_collation) 列的排序规则名称。

排序规则也可以在数据库级别和单表级别设置。这[在 MySQL 文档中有详尽说明](https://dev.mysql.com/doc/refman/en/charset.html)。在这些情况下，你必须直接操作数据库设置或表来设置排序规则。Django 不提供更改它们的 API。

默认情况下，使用 UTF-8 数据库时，MySQL 会使用 `utf8mb4_0900_ai_ci` 排序规则。这导致所有字符串相等比较都以*不区分大小写*的方式进行。也就是说，在数据库层面 `"Fred"` 和 `"freD"` 被视为相等。如果某个字段上有唯一约束，那么试图把 `"aa"` 和 `"AA"` 同时插入同一列是非法的，因为在默认排序规则下它们比较为相等（因而非唯一）。如果你希望对特定列或表进行区分大小写的比较，请把该列或表改为使用 `utf8mb4_0900_as_cs` 排序规则。

请注意，根据 [MySQL Unicode 字符集](https://dev.mysql.com/doc/refman/en/charset-unicode-sets.html)的说明，`utf8mb4_general_ci` 排序规则的比较比 `utf8mb4_unicode_ci` 更快，但正确性稍差。如果这对你的应用来说可以接受，你应该使用 `utf8mb4_general_ci`，因为它更快。如果不可接受（例如你需要德语字典序），请使用 `utf8mb4_unicode_ci`，因为它更准确。

> **警告**
>
> 模型表单集会以区分大小写的方式验证唯一字段。因此在使用不区分大小写的排序规则时，一个唯一字段值仅大小写不同的表单集会通过验证，但在调用 `save()` 时会抛出 `IntegrityError`。

### 连接到数据库

请参阅[设置文档](../settings/index.md)。

连接设置按以下顺序使用：

1. [`OPTIONS`](../settings/index.md#std-setting-OPTIONS)。
2. [`NAME`](../settings/index.md#std-setting-NAME)、[`USER`](../settings/index.md#std-setting-USER)、[`PASSWORD`](../settings/index.md#std-setting-PASSWORD)、[`HOST`](../settings/index.md#std-setting-HOST)、[`PORT`](../settings/index.md#std-setting-PORT)
3. MySQL 选项文件。

换句话说，如果你在 [`OPTIONS`](../settings/index.md#std-setting-OPTIONS) 中设置了数据库名称，它将优先于 [`NAME`](../settings/index.md#std-setting-NAME)，而后者又会覆盖 [MySQL 选项文件](https://dev.mysql.com/doc/refman/en/option-files.html)中的任何内容。

下面是一个使用 MySQL 选项文件的示例配置：

```python
# settings.py
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.mysql",
        "OPTIONS": {
            "read_default_file": "/path/to/my.cnf",
        },
    }
}
```

```ini
# my.cnf
[client]
database = NAME
user = USER
password = PASSWORD
default-character-set = utf8mb4
```

其它一些 [MySQLdb 连接选项](https://mysqlclient.readthedocs.io/user_guide.html#functions-and-attributes)可能也有用，例如 `ssl`、`init_command` 和 `sql_mode`。

#### 设置 `sql_mode`

`sql_mode` 选项的默认值包含 `STRICT_TRANS_TABLES`。该选项在插入时数据被截断的情况下把警告升级为错误，因此 Django 强烈建议为 MySQL 激活[严格模式](https://dev.mysql.com/doc/refman/en/sql-mode.html#sql-mode-strict)以防止数据丢失（`STRICT_TRANS_TABLES` 或 `STRICT_ALL_TABLES`）。

如果你需要自定义 SQL 模式，可以像设置其它 MySQL 选项那样设置 `sql_mode` 变量：要么在配置文件中设置，要么在 [`DATABASES`](../settings/index.md#std-setting-DATABASES) 中数据库配置的 [`OPTIONS`](../settings/index.md#std-setting-OPTIONS) 部分加入条目 `'init_command': "SET sql_mode='STRICT_TRANS_TABLES'"`。

#### 隔离级别

在运行并发负载时，来自不同会话（例如处理不同请求的不同线程）的数据库事务可能相互影响。这些相互影响会受到每个会话[事务隔离级别](https://dev.mysql.com/doc/refman/en/innodb-transaction-isolation-levels.html)的影响。你可以在 [`DATABASES`](../settings/index.md#std-setting-DATABASES) 中数据库配置的 [`OPTIONS`](../settings/index.md#std-setting-OPTIONS) 部分用 `'isolation_level'` 条目设置连接的隔离级别。该条目的有效值为四种标准隔离级别：

- `'read uncommitted'`
- `'read committed'`
- `'repeatable read'`
- `'serializable'`

或为 `None`，表示使用服务器配置的隔离级别。不过，Django 与 read committed 配合最好，并且默认使用它，而不是 MySQL 默认的 repeatable read。使用 repeatable read 可能发生数据丢失。特别是，你可能会遇到这样的情况：[`get_or_create()`](../models/querysets/index.md#django.db.models.query.QuerySet.get_or_create) 抛出 [`IntegrityError`](../exceptions/index.md#django.db.IntegrityError)，但该对象不会出现在后续的 [`get()`](../models/querysets/index.md#django.db.models.query.QuerySet.get) 调用中。

### 创建你的表

Django 生成模式时不指定存储引擎，因此表会按你的数据库服务器所配置的默认存储引擎创建。最简单的解决办法是把数据库服务器的默认存储引擎设置为所需的引擎。

如果你使用的是托管服务，无法更改服务器的默认存储引擎，有几种选择。

- 在表创建之后，执行 `ALTER TABLE` 语句把表转换为新的存储引擎（例如 InnoDB）：

  ```sql
  ALTER TABLE <tablename> ENGINE=INNODB;
  ```

  如果你有很多表，这可能很繁琐。
- 另一种选择是在创建表之前为 MySQLdb 使用 `init_command` 选项：

  ```python
  "OPTIONS": {
      "init_command": "SET default_storage_engine=INNODB",
  }
  ```

  这会在连接到数据库时设置默认存储引擎。表创建完成后，你应该移除这个选项，因为它会给每个数据库连接增加一条只在建表期间才需要的查询。

### 表名

即使是 MySQL 的最新版本也存在[已知问题](https://bugs.mysql.com/bug.php?id=48875)：在某些条件下执行某些 SQL 语句时，表名的大小写可能会被改变。建议尽可能使用小写的表名，以避免这种行为可能引发的任何问题。Django 在从模型自动生成表名时使用小写表名，因此这主要是在你通过 [`db_table`](../models/options/index.md#django.db.models.Options.db_table) 参数覆盖表名时需要考虑的问题。

### 保存点

Django ORM 和 MySQL（在使用 InnoDB [存储引擎](#mysql-storage-engines)时）都支持数据库[保存点](../../topics/db/transactions/index.md#topics-db-transactions-savepoints)。

如果你使用 MyISAM 存储引擎，请注意：如果你试图使用[事务 API 中与保存点相关的方法](../../topics/db/transactions/index.md#topics-db-transactions-savepoints)，你会收到数据库生成的错误。原因是检测 MySQL 数据库/表的存储引擎是一项开销很大的操作，因此决定不值得根据检测结果动态地把这些方法转换为空操作。

### 特定字段的说明

#### 字符字段

如果你对字段使用 `unique=True`，则任何以 `VARCHAR` 列类型存储的字段的 `max_length` 可能被限制为 255 个字符。这影响 [`CharField`](../models/fields/index.md#django.db.models.CharField)、[`SlugField`](../models/fields/index.md#django.db.models.SlugField)。更多细节请参阅 [MySQL 文档](https://dev.mysql.com/doc/refman/en/create-index.html#create-index-column-prefixes)。

#### `TextField` 的限制

MySQL 只能为 `BLOB` 或 `TEXT` 列的前 N 个字符建立索引。由于 `TextField` 没有定义长度，你无法把它标记为 `unique=True`。MySQL 会报出：“BLOB/TEXT column ‘<db_column>’ used in key specification without a key length”。

#### Time 和 DateTime 字段的分数秒支持

只要列定义包含小数指示（例如 `DATETIME(6)`），MySQL 就能存储分数秒。

如果数据库服务器支持，Django 不会把现有列升级为包含分数秒。如果你想在现有数据库上启用它们，就需要自己动手：要么在目标数据库上手动更新该列，执行类似下面的命令：

```sql
ALTER TABLE `your_table` MODIFY `your_datetime_column` DATETIME(6)
```

要么在[数据迁移](../../topics/migrations/index.md#data-migrations)中使用 [`RunSQL`](../migration-operations/index.md#django.db.migrations.operations.RunSQL) 操作。

#### `TIMESTAMP` 列

如果你使用的是包含 `TIMESTAMP` 列的遗留数据库，你必须设置 [`USE_TZ = False`](../settings/index.md#std-setting-USE_TZ) 以避免数据损坏。[`inspectdb`](../django-admin/index.md#django-admin-inspectdb) 会把这些列映射为 [`DateTimeField`](../models/fields/index.md#django.db.models.DateTimeField)，如果你启用了时区支持，MySQL 和 Django 都会试图把这些值从 UTC 转换为本地时间。

### 使用 `QuerySet.select_for_update()` 进行行锁定

MySQL 和 MariaDB 不支持 `SELECT ... FOR UPDATE` 语句的某些选项。如果 `select_for_update()` 与不受支持的选项一起使用，就会抛出 [`NotSupportedError`](../exceptions/index.md#django.db.NotSupportedError)。

| 选项 | MariaDB | MySQL |
|---|---|---|
| `SKIP LOCKED` | X | X |
| `NOWAIT` | X | X |
| `OF` |  | X |
| `NO KEY` |  |  |

在 MySQL 上使用 `select_for_update()` 时，请确保针对查询集至少按唯一约束中包含的一组字段进行过滤，或者只按索引覆盖的字段进行过滤。否则，在事务期间会对整张表获取排他写锁。

### 自动类型转换可能导致意外结果

对字符串类型执行查询但使用整数值时，MySQL 会在进行比较之前把表中所有值的类型强制转换为整数。如果你的表中包含 `'abc'`、`'def'` 这些值，而你查询 `WHERE mycolumn=0`，那么两行都会匹配。同样，`WHERE
mycolumn=1` 会匹配值 `'abc1'`。因此，Django 中包含的字符串类型字段在查询中使用该值之前，总会把值转换为字符串。

如果你实现的模型字段直接继承自 [`Field`](../models/fields/index.md#django.db.models.Field)、覆盖了 [`get_prep_value()`](../models/fields/index.md#django.db.models.Field.get_prep_value)，或者使用 [`RawSQL`](../models/expressions/index.md#django.db.models.expressions.RawSQL)、[`extra()`](../models/querysets/index.md#django.db.models.query.QuerySet.extra) 或 [`raw()`](../../topics/db/sql/index.md#django.db.models.Manager.raw)，你应该确保执行了适当的类型转换。

## SQLite 说明

Django 支持 SQLite 3.37.0 及更高版本。

对于以只读为主或需要更小安装体积的应用，[SQLite](https://www.sqlite.org/) 提供了一个极佳的开发替代方案。不过，与所有数据库服务器一样，SQLite 也有一些特有的差异，你应该有所了解。

### 子串匹配与大小写敏感性

对于所有 SQLite 版本，在试图匹配某些类型的字符串时，会出现一些略微反直觉的行为。这些行为在查询集中使用 [`iexact`](../models/querysets/index.md#std-fieldlookup-iexact) 或 [`contains`](../models/querysets/index.md#std-fieldlookup-contains) 过滤器时被触发。该行为分为两种情况：

1. 对于子串匹配，所有匹配都以不区分大小写的方式进行。也就是说，像 `filter(name__contains="aa")` 这样的过滤器会匹配名为 `"Aabb"` 的对象。

2. 对于包含 ASCII 范围之外字符的字符串，所有精确字符串匹配都以区分大小写的方式执行，即使在查询中传入了不区分大小写的选项也是如此。因此在这些情况下，[`iexact`](../models/querysets/index.md#std-fieldlookup-iexact) 过滤器的行为与 [`exact`](../models/querysets/index.md#std-fieldlookup-exact) 过滤器完全相同。

一些可能的变通办法[记录在 sqlite.org 上](https://www.sqlite.org/faq.html#q18)，但 Django 中默认的 SQLite 后端并未采用它们，因为要稳健地整合它们相当困难。因此，Django 暴露的是 SQLite 的默认行为，在进行不区分大小写或子串过滤时你应该注意这一点。

### 十进制数处理

SQLite 没有真正的十进制内部类型。十进制值在内部会被转换为 `REAL` 数据类型（8 字节 IEEE 浮点数），正如 [SQLite 数据类型文档](https://www.sqlite.org/datatype3.html#storage_classes_and_datatypes)所解释的那样，因此它们不支持正确舍入的十进制浮点运算。

### “Database is locked”错误

SQLite 被设计为轻量级数据库，因此无法支持高层次的并发。`OperationalError: database is locked` 错误表明你的应用所经历的并发量超出了 `sqlite` 在默认配置下所能处理的程度。这个错误意味着某个线程或进程对数据库连接持有排他锁，而另一个线程在等待锁释放时超时了。

Python 的 SQLite 包装器有一个默认超时值，它决定第二个线程在超时并抛出 `OperationalError: database is locked` 错误之前允许等待锁的时间。

如果你遇到这个错误，可以通过以下方式解决：

- 切换到另一个数据库后端。在某个点上 SQLite 对于真实世界的应用来说就太“轻”了，这类并发错误表明你已经到达了那个点。
- 重写代码以减少并发，并确保数据库事务是短时存在的。
- 通过设置 `timeout` 数据库选项来增大默认超时值：

  ```python
  "OPTIONS": {
      # ...
      "timeout": 20,
      # ...
  }
  ```

  这会让 SQLite 在抛出“database is locked”错误之前多等一会儿；它并不会真正解决这些问题。

#### 事务行为

SQLite 支持三种事务模式：`DEFERRED`、`IMMEDIATE` 和 `EXCLUSIVE`。

默认是 `DEFERRED`。如果你需要使用其它模式，请在 [`DATABASES`](../settings/index.md#std-setting-DATABASES) 中数据库配置的 [`OPTIONS`](../settings/index.md#std-setting-OPTIONS) 部分设置它，例如：

```python
"OPTIONS": {
    # ...
    "transaction_mode": "IMMEDIATE",
    # ...
}
```

要确保你的事务在抛出“Database is Locked”之前一直等到 `timeout`，请把事务模式改为 `IMMEDIATE`。

为了在使用 `IMMEDIATE` 和 `EXCLUSIVE` 时获得最佳性能，事务应尽可能短。对于你的所有视图来说这可能难以保证，因此在这种情况下不建议使用 [`ATOMIC_REQUESTS`](../settings/index.md#std-setting-DATABASE-ATOMIC_REQUESTS)。

更多信息请参阅 [SQLite 中的事务](https://www.sqlite.org/lang_transaction.html#deferred_immediate_and_exclusive_transactions)。

### 不支持 `QuerySet.select_for_update()`

SQLite 不支持 `SELECT ... FOR UPDATE` 语法。调用它不会有任何效果。

### 使用 `QuerySet.iterator()` 时的隔离性

在[使用 `QuerySet.iterator()`](../models/querysets/index.md#django.db.models.query.QuerySet.iterator) 遍历表的同时修改该表时，需要考虑 [SQLite 中的隔离性](https://www.sqlite.org/isolation.html)中描述的一些特殊事项。如果在循环中添加、更改或删除了某一行，那么该行可能会也可能不会出现，或者可能在后继从迭代器取回的结果中出现两次。你的代码必须处理这种情况。

### 在 SQLite 上启用 JSON1 扩展

要在 SQLite 上使用 [`JSONField`](../models/fields/index.md#django.db.models.JSONField)，你需要在 Python 的 [`sqlite3`](https://docs.python.org/3/library/sqlite3.html#module-sqlite3) 库上启用 [JSON1 扩展](https://www.sqlite.org/json1.html)。如果你的安装没有启用该扩展，就会抛出系统错误（`fields.E180`）。

要启用 JSON1 扩展，你可以按照[维基页面](https://code.djangoproject.com/wiki/JSON1Extension)上的说明操作。

> **注意**
>
> 在 SQLite 3.38+ 上 JSON1 扩展默认启用。

### 设置 pragma 选项

在连接时可以通过在 [`DATABASES`](../settings/index.md#std-setting-DATABASES) 中数据库配置的 [`OPTIONS`](../settings/index.md#std-setting-OPTIONS) 部分使用 `init_command` 来设置 [Pragma 选项](https://www.sqlite.org/pragma.html)。下面的例子展示了如何启用同步写入的额外持久性并更改 `cache_size`：

```python
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        # ...
        "OPTIONS": {
            "init_command": "PRAGMA synchronous=3; PRAGMA cache_size=2000;",
        },
    }
}
```

## Oracle 说明

Django 支持 [Oracle Database Server](https://www.oracle.com/) 19c 及更高版本。需要 [oracledb](https://oracle.github.io/python-oracledb/) Python 驱动 2.3.0 或更高版本。

为了让 `python manage.py migrate` 命令正常工作，你的 Oracle 数据库用户必须具有执行以下命令的权限：

- CREATE TABLE
- CREATE SEQUENCE
- CREATE PROCEDURE
- CREATE TRIGGER

要运行项目的测试套件，用户通常还需要这些*额外*权限：

- CREATE USER
- ALTER USER
- DROP USER
- CREATE TABLESPACE
- DROP TABLESPACE
- CREATE SESSION WITH ADMIN OPTION
- CREATE TABLE WITH ADMIN OPTION
- CREATE SEQUENCE WITH ADMIN OPTION
- CREATE PROCEDURE WITH ADMIN OPTION
- CREATE TRIGGER WITH ADMIN OPTION

虽然 `RESOURCE` 角色具有所需的 `CREATE TABLE`、`CREATE SEQUENCE`、`CREATE PROCEDURE` 和 `CREATE TRIGGER` 权限，而且被授予 `RESOURCE WITH ADMIN OPTION` 的用户可以授予 `RESOURCE`，但这样的用户无法授予各个单独的权限（例如 `CREATE TABLE`），因此 `RESOURCE WITH ADMIN OPTION` 通常不足以运行测试。

有些测试套件还会创建视图或物化视图；要运行这些，用户还需要 `CREATE VIEW WITH ADMIN OPTION` 和 `CREATE MATERIALIZED VIEW WITH ADMIN OPTION` 权限。特别是 Django 自己的测试套件就需要这些权限。

所有这些权限都包含在 DBA 角色中，该角色适合在私人的开发者数据库上使用。

Oracle 数据库后端使用 `SYS.DBMS_LOB` 和 `SYS.DBMS_RANDOM` 包，因此你的用户需要对其有执行权限。默认情况下它通常对所有用户可访问，但如果不可访问，你需要像这样授予权限：

```sql
GRANT EXECUTE ON SYS.DBMS_LOB TO user;
GRANT EXECUTE ON SYS.DBMS_RANDOM TO user;
```

### 连接到数据库

要使用 Oracle 数据库的服务名进行连接，你的 `settings.py` 文件应该类似这样：

```python
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.oracle",
        "NAME": "xe",
        "USER": "a_user",
        "PASSWORD": "a_password",
        "HOST": "",
        "PORT": "",
    }
}
```

在这种情况下，你应该把 [`HOST`](../settings/index.md#std-setting-HOST) 和 [`PORT`](../settings/index.md#std-setting-PORT) 都留空。不过，如果你不使用 `tnsnames.ora` 文件或类似的命名方法，而是想用 SID（本例中为“xe”）连接，那么请像这样填写 [`HOST`](../settings/index.md#std-setting-HOST) 和 [`PORT`](../settings/index.md#std-setting-PORT)：

```python
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.oracle",
        "NAME": "xe",
        "USER": "a_user",
        "PASSWORD": "a_password",
        "HOST": "dbprod01ned.mycompany.com",
        "PORT": "1540",
    }
}
```

你应该同时提供 [`HOST`](../settings/index.md#std-setting-HOST) 和 [`PORT`](../settings/index.md#std-setting-PORT)，或者把两者都留为空字符串。Django 会根据这一选择使用不同的连接描述符。

#### 完整 DSN 与 Easy Connect

如果 [`HOST`](../settings/index.md#std-setting-HOST) 和 [`PORT`](../settings/index.md#std-setting-PORT) 都为空，则可以在 [`NAME`](../settings/index.md#std-setting-NAME) 中使用完整 DSN 或 Easy Connect 字符串。例如，在不使用 `tnsnames.ora` 的情况下使用 RAC 或可插拔数据库时，就需要这种格式。

Easy Connect 字符串示例：

```python
"NAME": "localhost:1521/orclpdb1"
```

完整 DSN 字符串示例：

```python
"NAME": (
    "(DESCRIPTION=(ADDRESS=(PROTOCOL=TCP)(HOST=localhost)(PORT=1521))"
    "(CONNECT_DATA=(SERVICE_NAME=orclpdb1)))"
)
```

### 连接池

要把连接池与 [oracledb](https://oracle.github.io/python-oracledb/) 一起使用，请在数据库配置的 [`OPTIONS`](../settings/index.md#std-setting-OPTIONS) 部分把 `"pool"` 设为 `True`。这会使用驱动的 [create_pool()](https://python-oracledb.readthedocs.io/en/latest/user_guide/connection_handling.html#connection-pooling) 默认值：

```python
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.oracle",
        # ...
        "OPTIONS": {
            "pool": True,
        },
    },
}
```

要向驱动的 [create_pool()](https://python-oracledb.readthedocs.io/en/latest/user_guide/connection_handling.html#connection-pooling) 函数传递自定义参数，你也可以把 `"pool"` 设为一个字典：

```python
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.oracle",
        # ...
        "OPTIONS": {
            "pool": {
                "min": 1,
                "max": 10,
                # ...
            }
        },
    },
}
```

### INSERT … RETURNING INTO

默认情况下，Oracle 后端使用 `RETURNING INTO` 子句，在插入新行时高效地取回 `AutoField` 的值。在某些不寻常的设置中，这种行为可能导致 `DatabaseError`，例如在向远程表插入时，或向带有 `INSTEAD OF` 触发器的视图插入时。可以通过把数据库配置的 `use_returning_into` 选项设为 `False` 来禁用 `RETURNING INTO` 子句：

```python
"OPTIONS": {
    "use_returning_into": False,
}
```

在这种情况下，Oracle 后端会使用一条单独的 `SELECT` 查询来取回 `AutoField` 值。

### 命名问题

Oracle 对名称长度有 30 个字符的限制。为适应这一点，后端会截断数据库标识符以使其符合限制，并把截断后名称的最后四个字符替换为一个可重复的 MD5 哈希值。此外，后端还会把数据库标识符转为全大写。

要阻止这些转换（通常只有在处理遗留数据库或访问属于其他用户的表时才需要这样做），请为 `db_table` 使用带引号的名称作为值：

```python
class LegacyModel(models.Model):
    class Meta:
        db_table = '"name_left_in_lowercase"'

class ForeignModel(models.Model):
    class Meta:
        db_table = '"OTHER_USER"."NAME_ONLY_SEEMS_OVER_30"'
```

带引号的名称也可以用于 Django 支持的其它数据库后端；不过除 Oracle 之外，引号没有实际效果。

运行 `migrate` 时，如果某些 Oracle 关键字被用作模型字段的名称或 `db_column` 选项的值，可能会遇到 `ORA-06552` 错误。Django 会对查询中使用的所有标识符加引号，以预防大多数这类问题，但当 Oracle 数据类型被用作列名时，这个错误仍然可能出现。特别是，要注意避免把 `date`、`timestamp`、`number` 或 `float` 这些名称用作字段名。

### NULL 与空字符串

Django 通常倾向于使用空字符串（`''`）而不是 `NULL`，但 Oracle 把两者视为相同。为绕过这一点，Oracle 后端会忽略那些可能取值为空字符串的字段上的显式 `null` 选项，并像 `null=True` 那样生成 DDL。从数据库取回数据时，它假定这些字段中的 `NULL` 值实际上表示空字符串，并会静默地转换数据以反映这一假定。

### `TextField` 的限制

Oracle 后端把每个 `TextField` 存储为 `NCLOB` 列。Oracle 总体上对此类 LOB 列的使用施加了一些限制：

- LOB 列不能用作主键。
- LOB 列不能用于索引。
- LOB 列不能用于 `SELECT DISTINCT` 列表中。这意味着试图在包含 `TextField` 列的模型上使用 `QuerySet.distinct` 方法时，在 Oracle 上运行会得到 `ORA-00932` 错误。作为变通办法，请把 `QuerySet.defer` 方法与 `distinct()` 配合使用，以避免 `TextField` 列被包含在 `SELECT DISTINCT` 列表中。

## 子类化内置数据库后端

Django 自带内置数据库后端。你可以子类化已有的数据库后端，以修改其行为、特性或配置。

例如，假设你需要更改某一个数据库特性。首先，你必须创建一个新目录，其中包含一个 `base` 模块。例如：

```text
mysite/
    ...
    mydbengine/
        __init__.py
        base.py
```

`base.py` 模块必须包含一个名为 `DatabaseWrapper` 的类，它子类化 `django.db.backends` 模块中已有的引擎。下面是一个子类化 PostgreSQL 引擎以更改特性类 `allows_group_by_selected_pks_on_model` 的例子：

**mysite/mydbengine/base.py**

```python
from django.db.backends.postgresql import base, features

class DatabaseFeatures(features.DatabaseFeatures):
    def allows_group_by_selected_pks_on_model(self, model):
        return True

class DatabaseWrapper(base.DatabaseWrapper):
    features_class = DatabaseFeatures
```

最后，你必须在 `settings.py` 文件中指定 [`DATABASE-ENGINE`](../settings/index.md#std-setting-DATABASE-ENGINE)：

```python
DATABASES = {
    "default": {
        "ENGINE": "mydbengine",
        # ...
    },
}
```

你可以在 [django/db/backends](https://github.com/django/django/blob/main/django/db/backends) 中查看当前的数据库引擎列表。

## 使用第三方数据库后端

除了官方支持的数据库之外，还有第三方提供的后端，允许你在 Django 中使用其它数据库：

- [CockroachDB](https://pypi.org/project/django-cockroachdb/)
- [Firebird](https://pypi.org/project/django-firebird/)
- [Google Cloud Spanner](https://pypi.org/project/django-google-spanner/)
- [Microsoft SQL Server](https://pypi.org/project/mssql-django/)
- [MongoDB](https://pypi.org/project/django-mongodb-backend/)
- [Snowflake](https://pypi.org/project/django-snowflake/)
- [TiDB](https://pypi.org/project/django-tidb/)
- [YugabyteDB](https://pypi.org/project/django-yugabytedb/)

这些非官方后端所支持的 Django 版本和 ORM 特性差异很大。关于这些非官方后端具体能力的问题，以及任何支持相关的询问，都应提交给各第三方项目提供的支持渠道。
