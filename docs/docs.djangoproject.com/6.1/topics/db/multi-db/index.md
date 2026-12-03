---
source_url: https://docs.djangoproject.com/en/6.1/topics/db/multi-db/
source_hash: sha256:80646260f094c8b3532eea8a0959fabe4b102b43114f1eadba310637ec8cda05
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# 多数据库

本主题指南介绍 Django 对与多个数据库交互的支持。Django 文档的其余大部分内容都假定你在与单个数据库交互。如果你想与多个数据库交互，就需要采取一些额外的步骤。

> **另见**
>
> 关于使用多个数据库进行测试的信息，请参阅[多数据库支持](../../testing/tools/index.md#testing-multi-db)。

## 定义你的数据库

使用多个数据库的第一步，是告诉 Django 你将使用哪些数据库服务器。这是通过 [`DATABASES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATABASES) 配置完成的。该配置把数据库别名（一种在 Django 各处引用特定数据库的方式）映射到该特定连接的配置字典。内层字典中的配置在 [`DATABASES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATABASES) 文档中有完整说明。

数据库可以使用你选定的任何别名。不过，别名 `default` 有特殊意义。当没有选择其他数据库时，Django 会使用别名为 `default` 的数据库。

下面是一个 `settings.py` 片段示例，定义了两个数据库 —— 一个默认的 PostgreSQL 数据库和一个名为 `users` 的 MySQL 数据库：

```python
DATABASES = {
    "default": {
        "NAME": "app_data",
        "ENGINE": "django.db.backends.postgresql",
        "USER": "postgres_user",
        "PASSWORD": "s3krit",
    },
    "users": {
        "NAME": "user_data",
        "ENGINE": "django.db.backends.mysql",
        "USER": "mysql_user",
        "PASSWORD": "priv4te",
    },
}
```

如果 `default` 数据库这一概念在你的项目语境中说不通，那么你需要小心地始终指定要使用的数据库。Django 要求必须定义一个 `default` 数据库条目，但如果它不会被使用，参数字典可以留空。要做到这一点，你必须为所有应用的模型（包括你使用的任何 contrib 和第三方应用中的模型）设置 [`DATABASE_ROUTERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATABASE_ROUTERS)，以确保没有查询被路由到默认数据库。下面是一个 `settings.py` 片段示例，定义了两个非默认数据库，并故意把 `default` 条目留空：

```python
DATABASES = {
    "default": {},
    "users": {
        "NAME": "user_data",
        "ENGINE": "django.db.backends.mysql",
        "USER": "mysql_user",
        "PASSWORD": "superS3cret",
    },
    "customers": {
        "NAME": "customer_data",
        "ENGINE": "django.db.backends.mysql",
        "USER": "mysql_cust",
        "PASSWORD": "veryPriv@ate",
    },
}
```

如果你试图访问一个没有在 [`DATABASES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATABASES) 配置中定义的数据库，Django 会抛出 `django.utils.connection.ConnectionDoesNotExist` 异常。

## 同步你的数据库

[`migrate`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-migrate) 管理命令一次只操作一个数据库。默认情况下，它操作 `default` 数据库，但通过提供 [`--database`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#cmdoption-migrate-database) 选项，你可以让它同步另一个数据库。因此，要把上面第一个例子中的所有模型同步到所有数据库，你需要调用：

```bash
$ ./manage.py migrate
$ ./manage.py migrate --database=users
```

如果你不希望每个应用都被同步到某个特定数据库，可以定义一个[数据库路由器](#topics-db-multi-db-routing)，实现限制特定模型可用性的策略。

如果像上面第二个例子那样把 `default` 数据库留空，那么每次运行 [`migrate`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-migrate) 时都必须提供数据库名。省略数据库名会引发错误。对于第二个例子：

```bash
$ ./manage.py migrate --database=users
$ ./manage.py migrate --database=customers
```

### 使用其他管理命令

其他大多数与数据库交互的 `django-admin` 命令与 [`migrate`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-migrate) 的工作方式相同 —— 它们一次只操作一个数据库，用 `--database` 控制所使用的数据库。

这条规则的一个例外是 [`makemigrations`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-makemigrations) 命令。它在创建新迁移之前，会校验数据库中的迁移历史，以捕获现有迁移文件的问题（可能是由编辑它们造成的）。默认情况下，它只检查 `default` 数据库，但如果安装了[路由器](#topics-db-multi-db-routing)，它会查询路由器的 [`allow_migrate()`](#allow_migrate) 方法。

## 自动数据库路由

使用多个数据库最简单的方式是设置一套数据库路由方案。默认的路由方案确保对象保持“粘”在它们原来的数据库上（即从 `foo` 数据库获取的对象会保存到同一个数据库）。默认的路由方案确保在未指定数据库时，所有查询都回退到 `default` 数据库。

你不需要做任何事来启用默认路由方案 —— 每个 Django 项目都“开箱即用”地提供它。不过，如果你想实现更有意思的数据库分配行为，可以定义并安装你自己的数据库路由器。

### 数据库路由器

数据库路由器是一个类，它最多提供四个方法：

**db_for_read(*model*, ***hints*)**

建议 `model` 类型的对象的读操作应使用哪个数据库。

如果某个数据库操作能够提供任何有助于选择数据库的附加信息，它会通过 `hints` 字典提供。关于有效提示的细节见[下文](#topics-db-multi-db-hints)。

如果没有建议，返回 `None`。

**db_for_write(*model*, ***hints*)**

建议 Model 类型的对象的写操作应使用哪个数据库。

如果某个数据库操作能够提供任何有助于选择数据库的附加信息，它会通过 `hints` 字典提供。关于有效提示的细节见[下文](#topics-db-multi-db-hints)。

如果没有建议，返回 `None`。

**allow_relation(*obj1*, *obj2*, ***hints*)**

如果应允许 `obj1` 与 `obj2` 之间的关系，返回 `True`；如果应阻止该关系，返回 `False`；如果路由器没有意见，返回 `None`。这纯粹是一个校验操作，由外键和多对多操作用来判断两个对象之间是否应允许关系。

如果没有路由器有意见（即所有路由器都返回 `None`），则只允许同一数据库内的关系。

**allow_migrate(*db*, *app_label*, *model_name=None*, ***hints*)**

判断是否允许迁移操作在别名为 `db` 的数据库上运行。如果该操作应运行，返回 `True`；如果不应运行，返回 `False`；如果路由器没有意见，返回 `None`。

位置参数 `app_label` 是被迁移应用的标签。

大多数迁移操作会把 `model_name` 设为被迁移模型的 `model._meta.model_name`（模型 `__name__` 的小写版本）的值。对于 [`RunPython`](https://docs.djangoproject.com/en/6.1/ref/migration-operations/#django.db.migrations.operations.RunPython) 和 [`RunSQL`](https://docs.djangoproject.com/en/6.1/ref/migration-operations/#django.db.migrations.operations.RunSQL) 操作，除非它们通过提示提供该值，否则其值为 `None`。

`hints` 被某些操作用来向路由器传达附加信息。

当设置了 `model_name` 时，`hints` 通常在键 `'model'` 下包含模型类。注意它可能是一个[历史模型](../../migrations/index.md#historical-models)，因而没有任何自定义属性、方法或管理器。你只应依赖 `_meta`。

这个方法也可以用来判断某个模型在给定数据库上的可用性。

[`makemigrations`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-makemigrations) 总是为模型变更创建迁移，但如果 `allow_migrate()` 返回 `False`，那么在 `db` 上运行 [`migrate`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-migrate) 时，针对 `model_name` 的任何迁移操作都会被静默跳过。对于已有迁移的模型改变 `allow_migrate()` 的行为，可能导致外键损坏、多出表或缺少表。当 [`makemigrations`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-makemigrations) 校验迁移历史时，它会跳过那些不允许任何应用迁移的数据库。

路由器不必提供*全部*这些方法 —— 它可以省略其中一个或多个。如果省略了某个方法，Django 在执行相关检查时会跳过该路由器。

#### 提示

数据库路由器收到的提示可用于决定某个给定请求应交给哪个数据库。

目前唯一会提供的提示是 `instance`，即一个与正在进行的读或写操作相关的对象实例。它可能是正在被保存的实例，也可能是正在被添加到多对多关系中的实例。在某些情况下，根本不会提供实例提示。路由器会检查是否存在实例提示，并判断该提示是否应用于改变路由行为。

如果存在 `instance` 提示，它被获取时所在的数据库会记录在它的 [`instance._state.db`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model._state) 上。路由器需要先查询该属性，然后才回退到任何固定别名，以匹配 Django 从同一数据库获取关联实例的默认行为。

### 使用路由器

数据库路由器通过 [`DATABASE_ROUTERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATABASE_ROUTERS) 配置安装。该配置定义了一个类名列表，每个类名指定一个应由基础路由器（`django.db.router`）使用的路由器。

Django 的数据库操作使用基础路由器来分配数据库使用。每当查询需要知道使用哪个数据库时，它就调用基础路由器，并提供一个模型和一个提示（如果有的话）。基础路由器依次尝试每个路由器类，直到有一个返回数据库建议。如果没有路由器返回建议，基础路由器会尝试提示实例当前的 [`instance._state.db`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model._state)。如果没有提供提示实例，或者 [`instance._state.db`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model._state) 为 `None`，基础路由器会分配 `default` 数据库。

### 一个例子

> **仅用于示例！**
>
> 这个例子旨在演示路由器基础设施如何被用来改变数据库使用方式。它故意忽略了一些复杂问题，以便演示路由器的用法。
>
> 如果 `myapp` 中任何模型与 `other` 数据库之外的模型之间存在关系，这个例子就无法工作。[跨数据库关系](#no-cross-database-relations)会引入 Django 目前无法处理的引用完整性问题。
>
> 所描述的主/副本（某些数据库称之为 master/slave）配置也有缺陷 —— 它没有提供处理复制延迟（即因为写入传播到副本所需时间而引入的查询不一致）的任何方案。它也没有考虑事务与数据库使用策略之间的相互影响。

那么 —— 这在实践中意味着什么？让我们考虑另一个示例配置。这个配置会使用多个数据库：一个用于 `auth` 应用，其他所有应用使用一个带两个只读副本的主/副本设置。下面是定义这些数据库的配置：

```python
DATABASES = {
    "default": {},
    "auth_db": {
        "NAME": "auth_db_name",
        "ENGINE": "django.db.backends.mysql",
        "USER": "mysql_user",
        "PASSWORD": "swordfish",
    },
    "primary": {
        "NAME": "primary_name",
        "ENGINE": "django.db.backends.mysql",
        "USER": "mysql_user",
        "PASSWORD": "spam",
    },
    "replica1": {
        "NAME": "replica1_name",
        "ENGINE": "django.db.backends.mysql",
        "USER": "mysql_user",
        "PASSWORD": "eggs",
    },
    "replica2": {
        "NAME": "replica2_name",
        "ENGINE": "django.db.backends.mysql",
        "USER": "mysql_user",
        "PASSWORD": "bacon",
    },
}
```

现在我们需要处理路由。首先，我们想要一个路由器，它知道把 `auth` 和 `contenttypes` 应用的查询发送到 `auth_db`（`auth` 模型链接到 `ContentType`，所以它们必须存储在同一个数据库中）：

```python
class AuthRouter:
    """
    A router to control all database operations on models in the
    auth and contenttypes applications.
    """

    route_app_labels = {"auth", "contenttypes"}

    def db_for_read(self, model, **hints):
        """
        Attempts to read auth and contenttypes models go to auth_db.
        """
        if model._meta.app_label in self.route_app_labels:
            return "auth_db"
        return None

    def db_for_write(self, model, **hints):
        """
        Attempts to write auth and contenttypes models go to auth_db.
        """
        if model._meta.app_label in self.route_app_labels:
            return "auth_db"
        return None

    def allow_relation(self, obj1, obj2, **hints):
        """
        Allow relations if a model in the auth or contenttypes apps is
        involved.
        """
        if (
            obj1._meta.app_label in self.route_app_labels
            or obj2._meta.app_label in self.route_app_labels
        ):
            return True
        return None

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        """
        Make sure the auth and contenttypes apps only appear in the
        'auth_db' database.
        """
        if app_label in self.route_app_labels:
            return db == "auth_db"
        return None
```

我们还想要一个路由器，把其他所有应用都发送到主/副本配置，并随机选择一个副本进行读取：

```python
import random

class PrimaryReplicaRouter:
    def db_for_read(self, model, **hints):
        """
        Reads go to a randomly-chosen replica.
        """
        return random.choice(["replica1", "replica2"])

    def db_for_write(self, model, **hints):
        """
        Writes always go to primary.
        """
        return "primary"

    def allow_relation(self, obj1, obj2, **hints):
        """
        Relations between objects are allowed if both objects are
        in the primary/replica pool.
        """
        db_set = {"primary", "replica1", "replica2"}
        if obj1._state.db in db_set and obj2._state.db in db_set:
            return True
        return None

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        """
        All non-auth models end up in this pool.
        """
        return True
```

最后，在配置文件中，我们添加以下内容（把 `path.to.` 替换为路由器所在模块的实际 Python 路径）：

```python
DATABASE_ROUTERS = ["path.to.AuthRouter", "path.to.PrimaryReplicaRouter"]
```

路由器被处理的顺序很重要。路由器会按照它们在 [`DATABASE_ROUTERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATABASE_ROUTERS) 配置中列出的顺序被查询。在这个例子中，`AuthRouter` 在 `PrimaryReplicaRouter` 之前被处理，因此有关 `auth` 中模型的决策会在做出任何其他决策之前被处理。如果 [`DATABASE_ROUTERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATABASE_ROUTERS) 配置以另一个顺序列出这两个路由器，那么 `PrimaryReplicaRouter.allow_migrate()` 会先被处理。PrimaryReplicaRouter 实现的全捕获性质意味着所有模型在所有数据库上都可用。

安装好这套设置，并按[同步你的数据库](#synchronizing-multiple-databases)迁移了所有数据库之后，让我们运行一些 Django 代码：

```pycon
>>> # This retrieval will be performed on the 'auth_db' database
>>> fred = User.objects.get(username="fred")
>>> fred.first_name = "Frederick"

>>> # This save will also be directed to 'auth_db'
>>> fred.save()

>>> # These retrieval will be randomly allocated to a replica database
>>> dna = Person.objects.get(name="Douglas Adams")

>>> # A new object has no database allocation when created
>>> mh = Book(title="Mostly Harmless")

>>> # This assignment will consult the router, and set mh onto
>>> # the same database as the author object
>>> mh.author = dna

>>> # This save will force the 'mh' instance onto the primary database...
>>> mh.save()

>>> # ... but if we re-retrieve the object, it will come back on a replica
>>> mh = Book.objects.get(title="Mostly Harmless")
```

这个例子定义了一个路由器来处理与来自 `auth` 应用的模型的交互，以及另一个路由器来处理与所有其他应用的交互。如果你把 `default` 数据库留空，并且不想定义一个全捕获的数据库路由器来处理所有未另行指定的应用，那么你的路由器必须在迁移之前处理 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 中所有应用的名称。关于必须放在同一个数据库中的 contrib 应用的信息，请参阅[contrib 应用的行为](#contrib-app-multiple-databases)。

## 手动选择数据库

Django 还提供了一个 API，允许你在代码中完全控制数据库使用。手动指定的数据库分配会优先于路由器分配的数据库。

### 为 `QuerySet` 手动选择数据库

你可以在 `QuerySet`“链”的任何位置为 `QuerySet` 选择数据库。在 `QuerySet` 上调用 `using()`，得到另一个使用指定数据库的 `QuerySet`。

`using()` 接受一个参数：你想在其上运行查询的数据库的别名。例如：

```pycon
>>> # This will run on the 'default' database.
>>> Author.objects.all()

>>> # So will this.
>>> Author.objects.using("default")

>>> # This will run on the 'other' database.
>>> Author.objects.using("other")
```

### 为 `save()` 选择数据库

使用 `Model.save()` 的 `using` 关键字来指定数据应保存到哪个数据库。

例如，要把一个对象保存到 `legacy_users` 数据库，你会这样写：

```pycon
>>> my_object.save(using="legacy_users")
```

如果你不指定 `using`，`save()` 方法会保存到由路由器分配的默认数据库。

#### 把对象从一个数据库移动到另一个数据库

如果你已经把某个实例保存到一个数据库，那么用 `save(using=...)` 把该实例迁移到新数据库可能很诱人。然而，如果你不采取适当的步骤，这可能会带来一些意想不到的后果。

考虑下面这个例子：

```pycon
>>> p = Person(name="Fred")
>>> p.save(using="first")  # (statement 1)
>>> p.save(using="second")  # (statement 2)
```

在语句 1 中，一个新的 `Person` 对象被保存到 `first` 数据库。此时 `p` 还没有主键，所以 Django 发出了一条 SQL `INSERT` 语句。这会创建一个主键，Django 把该主键赋给 `p`。

当语句 2 中的保存发生时，`p` 已经有了主键值，Django 会尝试在新数据库上使用该主键。如果该主键值在 `second` 数据库中没有被占用，那么你不会有任何问题 —— 对象会被复制到新数据库。

然而，如果 `p` 的主键在 `second` 数据库上已经被占用，那么在保存 `p` 时，`second` 数据库中已存在的对象会被覆盖。

你可以通过两种方式避免这一点。第一，可以清除该实例的主键。如果对象没有主键，Django 会把它当作新对象处理，从而避免 `second` 数据库中的任何数据丢失：

```pycon
>>> p = Person(name="Fred")
>>> p.save(using="first")
>>> p.pk = None  # Clear the primary key.
>>> p.save(using="second")  # Write a completely new object.
```

第二个选择是使用 `save()` 的 `force_insert` 选项，以确保 Django 执行一条 SQL `INSERT`：

```pycon
>>> p = Person(name="Fred")
>>> p.save(using="first")
>>> p.save(using="second", force_insert=True)
```

这会确保名为 `Fred` 的人在两个数据库上拥有相同的主键。如果你尝试保存到 `second` 数据库时该主键已被占用，则会引发错误。

### 选择要从哪个数据库删除

默认情况下，删除现有对象的调用会在最初用于获取该对象的同一个数据库上执行：

```pycon
>>> u = User.objects.using("legacy_users").get(username="fred")
>>> u.delete()  # will delete from the `legacy_users` database
```

要指定某个模型将从哪个数据库删除，请向 `Model.delete()` 方法传入 `using` 关键字参数。这个参数的工作方式与 `save()` 的 `using` 关键字参数完全一样。

例如，如果你要把一个用户从 `legacy_users` 数据库迁移到 `new_users` 数据库，可能会使用这些命令：

```pycon
>>> user_obj.save(using="new_users")
>>> user_obj.delete(using="legacy_users")
```

### 在多个数据库中使用管理器

使用管理器上的 `db_manager()` 方法，让管理器能够访问非默认数据库。

例如，假设你有一个会访问数据库的自定义管理器方法 —— `User.objects.create_user()`。因为 `create_user()` 是一个管理器方法，而不是 `QuerySet` 方法，所以你不能做 `User.objects.using('new_users').create_user()`。（`create_user()` 方法只在管理器 `User.objects` 上可用，在由该管理器派生出的 `QuerySet` 对象上不可用。）解决办法是使用 `db_manager()`，像这样：

```python
User.objects.db_manager("new_users").create_user(...)
```

`db_manager()` 返回一个绑定到你指定数据库的管理器副本。

#### 在多个数据库中使用 `get_queryset()`

如果你在管理器上重写 `get_queryset()`，请务必要么在父类上调用该方法（使用 `super()`），要么对管理器上的 `_db` 属性（一个包含要使用的数据库名的字符串）做适当处理。

例如，如果你想让 `get_queryset` 方法返回一个自定义的 `QuerySet` 类，可以这样做：

```python
class MyManager(models.Manager):
    def get_queryset(self):
        qs = CustomQuerySet(self.model)
        if self._db is not None:
            qs = qs.using(self._db)
        return qs
```

## 在 Django 管理后台中暴露多个数据库

Django 的 admin 并没有对多个数据库的任何显式支持。如果你想为某个位于路由器链所指定数据库之外的数据库上的模型提供管理界面，就需要编写自定义的 [`ModelAdmin`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin) 类，指示 admin 为内容使用特定的数据库。

`ModelAdmin` 对象有以下方法，需要为支持多数据库而进行定制：

```python
class MultiDBModelAdmin(admin.ModelAdmin):
    # A handy constant for the name of the alternate database.
    using = "other"

    def save_model(self, request, obj, form, change):
        # Tell Django to save objects to the 'other' database.
        obj.save(using=self.using)

    def delete_model(self, request, obj):
        # Tell Django to delete objects from the 'other' database
        obj.delete(using=self.using)

    def get_queryset(self, request):
        # Tell Django to look for objects on the 'other' database.
        return super().get_queryset(request).using(self.using)

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        # Tell Django to populate ForeignKey widgets using a query
        # on the 'other' database.
        return super().formfield_for_foreignkey(
            db_field, request, using=self.using, **kwargs
        )

    def formfield_for_manytomany(self, db_field, request, **kwargs):
        # Tell Django to populate ManyToMany widgets using a query
        # on the 'other' database.
        return super().formfield_for_manytomany(
            db_field, request, using=self.using, **kwargs
        )
```

这里给出的实现采用了一种多数据库策略：某一类型的所有对象都存储在特定数据库上（例如所有 `User` 对象都在 `other` 数据库中）。如果你对多数据库的使用更复杂，你的 `ModelAdmin` 就需要反映那种策略。

[`InlineModelAdmin`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.InlineModelAdmin) 对象可以用类似方式处理。它们需要三个定制方法：

```python
class MultiDBTabularInline(admin.TabularInline):
    using = "other"

    def get_queryset(self, request):
        # Tell Django to look for inline objects on the 'other' database.
        return super().get_queryset(request).using(self.using)

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        # Tell Django to populate ForeignKey widgets using a query
        # on the 'other' database.
        return super().formfield_for_foreignkey(
            db_field, request, using=self.using, **kwargs
        )

    def formfield_for_manytomany(self, db_field, request, **kwargs):
        # Tell Django to populate ManyToMany widgets using a query
        # on the 'other' database.
        return super().formfield_for_manytomany(
            db_field, request, using=self.using, **kwargs
        )
```

写好模型 admin 定义之后，就可以把它们注册到任何 `Admin` 实例上：

```python
from django.contrib import admin
from myapp.models import Author, Book, Publisher

# Import our custom ModelAdmin and TabularInline from where they're defined.
from myproject.admin import MultiDBModelAdmin, MultiDBTabularInline

# Specialize the multi-db admin objects for use with specific models.
class BookInline(MultiDBTabularInline):
    model = Book

class PublisherAdmin(MultiDBModelAdmin):
    inlines = [BookInline]

admin.site.register(Author, MultiDBModelAdmin)
admin.site.register(Publisher, PublisherAdmin)

othersite = admin.AdminSite("othersite")
othersite.register(Publisher, MultiDBModelAdmin)
```

这个例子设置了两个管理站点。在第一个站点上，暴露了 `Author` 和 `Publisher` 对象；`Publisher` 对象有一个表格内联，显示该出版商出版的书籍。第二个站点只暴露出版商，不带内联。

## 在多个数据库中使用原始游标

如果你使用多个数据库，可以用 `django.db.connections` 获取特定数据库的连接（和游标）。`django.db.connections` 是一个类似字典的对象，允许你用别名获取特定的连接：

```python
from django.db import connections

with connections["my_db_alias"].cursor() as cursor:
    ...
```

## 多数据库的限制

### 跨数据库关系

Django 目前不为跨多个数据库的外键或多对多关系提供任何支持。如果你用路由器把模型划分到不同数据库，那么这些模型定义的任何外键和多对多关系都必须位于单个数据库内部。

这是出于引用完整性的考虑。为了维护两个对象之间的关系，Django 需要知道关联对象的主键是有效的。如果主键存储在另一个数据库中，就无法轻易评估主键的有效性。

如果你使用的是 Postgres、SQLite、Oracle 或带 InnoDB 的 MySQL，这一点会在数据库完整性层面强制执行 —— 数据库级别的键约束会阻止创建无法校验的关系。

不过，如果你使用的是带 MyISAM 表的 MySQL，则没有强制执行的引用完整性；因此，你可能可以“伪造”跨数据库外键。然而，Django 并不官方支持这种配置。

### contrib 应用的行为

有几个 contrib 应用包含模型，而且有些应用依赖其他应用。由于跨数据库关系是不可能的，这给如何把这些模型拆分到不同数据库带来了一些限制：

- `contenttypes.ContentType`、`sessions.Session` 和 `sites.Site` 中的每一个都可以存储在任意数据库中，只要有合适的路由器。
- `auth` 模型 —— `User`、`Group` 和 `Permission` —— 相互链接，并且链接到 `ContentType`，所以它们必须与 `ContentType` 存储在同一个数据库中。
- `admin` 依赖 `auth`，所以它的模型必须与 `auth` 在同一个数据库中。
- `flatpages` 和 `redirects` 依赖 `sites`，所以它们的模型必须与 `sites` 在同一个数据库中。

此外，有些对象会在 [`migrate`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-migrate) 于某个数据库中创建表以容纳它们之后自动创建：

- 一个默认的 `Site`，
- 每个模型（包括那些不存储在该数据库中的模型）的一个 `ContentType`，
- 每个模型（包括那些不存储在该数据库中的模型）的 `Permission`。

对于常见的多数据库设置，把这些对象放在不止一个数据库中并没有用。常见设置包括主/副本以及连接外部数据库。因此，建议编写一个[数据库路由器](#topics-db-multi-db-routing)，只允许把这三个模型同步到一个数据库。对于不需要在多个数据库中有表的 contrib 和第三方应用，也采用同样的做法。

> **警告**
>
> 如果你把 content type 同步到多个数据库，请注意它们的主键在不同数据库之间可能并不一致。这可能导致数据损坏或数据丢失。
