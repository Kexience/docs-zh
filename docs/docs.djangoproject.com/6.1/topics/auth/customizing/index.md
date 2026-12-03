---
source_url: https://docs.djangoproject.com/en/6.1/topics/auth/customizing/
source_hash: sha256:a3d921bd363851f50df04d7ab2bfbbbcb132a0785027fb62cd9623d21a84f1fe
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# 定制 Django 中的认证

Django 自带的认证足以应对大多数常见情况，但你可能有一些开箱即用的默认实现无法满足的需求。在项目中定制认证，需要了解所提供系统中哪些部分是可扩展或可替换的。本文档详细说明如何定制认证系统。

当你需要把与用户模型一起存储的用户名和 password 拿到 Django 默认之外的其他服务上认证时，[认证后端](#authentication-backends)提供了一个可扩展的系统。

你可以为模型提供[自定义权限](#custom-permissions)，并通过 Django 的授权系统进行检查。

你可以[扩展](#extending-user)默认的 `User` 模型，或者[替换](#auth-custom-user)为一个完全定制的模型。

> **有社区维护的解决方案！**
>
> Django 拥有活跃的生态系统。[社区生态](https://www.djangoproject.com/community/ecosystem/#authentication-authorization)页面重点介绍了认证与授权方面的解决方案。Django Packages 的[认证网格](https://djangopackages.org/grids/g/authentication/)还提供更多选择！

## 其他认证来源

有时你可能需要接入另一个认证来源——也就是另一处用户名和密码或认证方法的来源。

例如，你的公司可能已经有一套 LDAP 配置，为每位员工存储用户名和 password。如果用户在 LDAP 和基于 Django 的应用中分别拥有独立账户，那么无论对网络管理员还是对用户本人都是件麻烦事。

因此，为了处理这类情况，Django 认证系统允许你接入其他认证来源。你可以覆盖 Django 默认的基于数据库的方案，也可以让默认系统与其他系统协同工作。

有关 Django 自带认证后端的信息，请参阅[认证后端参考](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#authentication-backends-reference)。

### 指定认证后端

在幕后，Django 维护一个“认证后端”列表，用于在认证时逐一检查。当有人调用 [`django.contrib.auth.authenticate()`](../default/index.md#django.contrib.auth.authenticate) 时——如[如何让用户登录](../default/index.md#how-to-log-a-user-in)所述——Django 会尝试通过所有认证后端进行认证。如果第一种认证方法失败，Django 就尝试第二种，依此类推，直到所有后端都尝试过。

要使用的认证后端列表在 [`AUTHENTICATION_BACKENDS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-AUTHENTICATION_BACKENDS) 配置中指定。它应该是一个 Python 路径名列表，指向知道如何进行认证的 Python 类。这些类可以位于 Python 路径上的任何位置。

默认情况下，[`AUTHENTICATION_BACKENDS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-AUTHENTICATION_BACKENDS) 设置为：

```python
["django.contrib.auth.backends.ModelBackend"]
```

这就是基本的认证后端，它会检查 Django 用户数据库并查询内置权限。它不提供任何通过限流机制防御暴力破解的保护。你可以在自定义认证后端中实现自己的限流机制，或者使用大多数 Web 服务器提供的机制。

[`AUTHENTICATION_BACKENDS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-AUTHENTICATION_BACKENDS) 的顺序很重要，因此如果相同的用户名和 password 在多个后端中都有效，Django 会在第一个匹配成功处停止处理。

如果某个后端抛出 [`PermissionDenied`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.core.exceptions.PermissionDenied) 异常，认证将立即失败。Django 不会检查后面的后端。

> **Note**
>
> 用户一旦通过认证，Django 就会把该用户是用哪个后端认证的信息存入用户的会话中，并在该会话期间需要访问当前已认证用户时复用同一个后端。这实际上意味着认证来源是按会话缓存的，所以如果你修改了 [`AUTHENTICATION_BACKENDS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-AUTHENTICATION_BACKENDS)，并且需要强制用户用其他方法重新认证，就得清除会话数据。一个简单的做法是执行 `Session.objects.all().delete()`。

### 编写认证后端

认证后端是一个实现了两个必需方法的类：`get_user(user_id)` 和 `authenticate(request, **credentials)`，此外还可以实现一组可选的、与权限相关的[授权方法](#authorization-methods)。

`get_user` 方法接收一个 `user_id`——它可以是用户名、数据库 ID 或其他任何东西，但必须是用户对象的主键——并返回一个用户对象或 `None`。

`authenticate` 方法接收一个 `request` 参数，以及作为关键字参数传入的凭据。大多数时候，它看起来是这样：

```python
from django.contrib.auth.backends import BaseBackend

class MyBackend(BaseBackend):
    def authenticate(self, request, username=None, password=None):
        # Check the username/password and return a user.
        ...
```

但它也可以认证一个令牌，如下所示：

```python
from django.contrib.auth.backends import BaseBackend

class MyBackend(BaseBackend):
    def authenticate(self, request, token=None):
        # Check the token and return a user.
        ...
```

无论哪种方式，`authenticate()` 都应检查它收到的凭据，并在凭据有效时返回与这些凭据匹配的用户对象。如果凭据无效，它应返回 `None`。

`request` 是一个 [`HttpRequest`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest)，如果没有传给 [`authenticate()`](../default/index.md#django.contrib.auth.authenticate)（该方法会把它继续传给后端），它可以是 `None`。

Django 管理后台与 Django 的 [User 对象](../default/index.md#user-objects)紧密耦合。例如，用户要访问管理后台，[`User.is_staff`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.is_staff) 和 [`User.is_active`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.is_active) 必须为 `True`（详情见 [`AdminSite.has_permission()`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.AdminSite.has_permission)）。

处理这件事最好的办法是为后端中存在的每个用户（例如你的 LDAP 目录、外部 SQL 数据库等中的用户）创建一个 Django `User` 对象。你可以写一个脚本预先完成，也可以让 `authenticate` 方法在用户首次登录时完成。

下面这个后端示例会针对 `settings.py` 文件中定义的变量做认证，并在用户首次认证时创建一个 Django `User` 对象。在这个例子中，创建的 Django `User` 对象是一个超级用户，拥有对管理后台的完全访问权限：

```python
from django.conf import settings
from django.contrib.auth.backends import BaseBackend
from django.contrib.auth.hashers import check_password
from django.contrib.auth.models import User

class SettingsBackend(BaseBackend):
    """
    Authenticate against the settings ADMIN_LOGIN and ADMIN_PASSWORD.

    Use the login name and a hash of the password. For example:

    ADMIN_LOGIN = 'admin'
    ADMIN_PASSWORD = 'pbkdf2_sha256$30000$Vo0VlMnkR4Bk$qEvtdyZRWTcOsCnI/oQ7fVOu1XAURIZYoOZ3iq8Dr4M='
    """

    def authenticate(self, request, username=None, password=None):
        login_valid = settings.ADMIN_LOGIN == username
        pwd_valid = check_password(password, settings.ADMIN_PASSWORD)
        if login_valid and pwd_valid:
            try:
                user = User.objects.get(username=username)
            except User.DoesNotExist:
                # Create a new user. There's no need to set a password
                # because only the password from settings.py is checked.
                user = User(username=username)  # is_active defaults to True.
                user.is_staff = True
                user.is_superuser = True
                user.save()
            return user
        return None

    def get_user(self, user_id):
        try:
            return User.objects.get(pk=user_id)
        except User.DoesNotExist:
            return None
```

### 在自定义后端中处理授权

自定义认证后端可以提供自己的权限。

用户模型及其管理器会把权限查找函数（[`get_user_permissions()`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.get_user_permissions)、[`get_group_permissions()`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.get_group_permissions)、[`get_all_permissions()`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.get_all_permissions)、[`has_perm()`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.has_perm)、[`has_module_perms()`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.has_module_perms) 和 [`with_perm()`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.UserManager.with_perm)）委托给任何实现了这些函数的认证后端。

授予用户的权限是所有后端返回权限的超集。也就是说，只要有任何一个后端授予某项权限，Django 就会授予该用户这项权限。

如果某个后端在 [`has_perm()`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.has_perm) 或 [`has_module_perms()`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.has_module_perms) 中抛出 [`PermissionDenied`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.core.exceptions.PermissionDenied) 异常，授权将立即失败，Django 不会检查后面的后端。

后端可以像这样为那个神奇的 admin 用户实现权限：

```python
from django.contrib.auth.backends import BaseBackend

class MagicAdminBackend(BaseBackend):
    def has_perm(self, user_obj, perm, obj=None):
        return user_obj.username == settings.ADMIN_LOGIN
```

这样，上面例子中被授予访问权限的用户就获得了全部权限。注意，除了与对应的 [`django.contrib.auth.models.User`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User) 函数相同的参数之外，后端认证函数都还会收到一个用户对象（可能是一个匿名用户）作为参数。

完整的授权实现可以在 [django/contrib/auth/backends.py](https://github.com/django/django/blob/main/django/contrib/auth/backends.py) 的 `ModelBackend` 类中找到，它就是默认后端，大多数时候查询 `auth_permission` 表。

#### 匿名用户的授权

匿名用户是未通过认证的用户，也就是没有提供任何有效认证信息的用户。但这并不一定意味着他们无权做任何事。在最基本的层面上，大多数网站都授权匿名用户浏览站点的大部分内容，许多网站还允许匿名发表评论等等。

Django 的权限框架没有为匿名用户存储权限的地方。不过，传给认证后端的用户对象可能是一个 [`django.contrib.auth.models.AnonymousUser`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.AnonymousUser) 对象，这允许后端为匿名用户指定自定义的授权行为。这对可复用应用的作者尤其有用：他们可以把所有授权问题都委托给认证后端，而不需要借助配置来控制匿名访问之类的事情。

#### 未激活用户的授权

未激活用户是把 [`is_active`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.is_active) 字段设为 `False` 的用户。[`ModelBackend`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.backends.ModelBackend) 和 [`RemoteUserBackend`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.backends.RemoteUserBackend) 认证后端禁止这些用户进行认证。如果自定义用户模型没有 [`is_active`](#django.contrib.auth.models.CustomUser.is_active) 字段，那么所有用户都将被允许认证。

如果你想让未激活用户也能认证，可以使用 [`AllowAllUsersModelBackend`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.backends.AllowAllUsersModelBackend) 或 [`AllowAllUsersRemoteUserBackend`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.backends.AllowAllUsersRemoteUserBackend)。

权限系统对匿名用户的支持，使得这样一种场景成为可能：匿名用户拥有做某事的权限，而未激活的已认证用户却没有。

不要忘记在你自己的后端权限方法中检查用户的 `is_active` 属性。

#### 处理对象权限

Django 的权限框架为对象权限提供了基础，但核心中并没有实现。这意味着检查对象权限将总是返回 `False` 或空列表（取决于所执行的检查）。对于每个与对象相关的授权方法，认证后端都会收到关键字参数 `obj` 和 `user_obj`，并可以视情况返回对象级权限。

## 自定义权限

要为给定的模型对象创建自定义权限，请使用 `permissions` [模型 Meta 属性](../../db/models/index.md#meta-options)。

下面这个示例 `Task` 模型创建了两项自定义权限，即用户能或不能对 `Task` 实例执行的、特定于你的应用的操作：

```python
class Task(models.Model):
    ...

    class Meta:
        permissions = [
            ("change_task_status", "Can change the status of tasks"),
            ("close_task", "Can remove a task by setting its status as closed"),
        ]
```

它所做的只是在运行 [`manage.py migrate`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-migrate) 时创建这些额外权限（创建权限的函数连接在 [`post_migrate`](https://docs.djangoproject.com/en/6.1/ref/signals/#django.db.models.signals.post_migrate) 信号上）。你的代码负责在用户尝试使用应用提供的功能（修改任务状态或关闭任务）时检查这些权限的值。延续上面的例子，下面的代码检查用户是否可以关闭任务：

```python
user.has_perm("app.close_task")
```

## 扩展现有的 `User` 模型

有两种方式可以在不替换自有模型的前提下扩展默认的 [`User`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User) 模型。如果你需要的改动纯粹是行为上的，不需要改变数据库中存储的内容，可以基于 [`User`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User) 创建一个[代理模型](../../db/models/index.md#proxy-models)。这样就能使用代理模型提供的任何特性，包括默认排序、自定义管理器或自定义模型方法。

如果你希望存储与 `User` 相关的信息，可以把 [`OneToOneField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.OneToOneField) 指向一个包含附加信息字段的模型。这种一对一模型通常被称为档案模型（profile model），因为它可能存储与站点用户相关的非认证信息。例如，你可以创建一个 Employee 模型：

```python
from django.contrib.auth.models import User

class Employee(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    department = models.CharField(max_length=100)
```

假设已经存在一个 Employee 记录 Fred Smith，他同时有 User 和 Employee 模型，你可以使用 Django 标准的关联模型约定来访问相关信息：

```pycon
>>> u = User.objects.get(username="fsmith")
>>> freds_department = u.employee.department
```

要把档案模型的字段添加到管理后台的用户页面，请在你的应用的 `admin.py` 中定义一个 [`InlineModelAdmin`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.InlineModelAdmin)（本例中我们使用 [`StackedInline`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.StackedInline)），并把它加入一个注册到 [`User`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User) 类的 `UserAdmin` 类：

```python
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User

from my_user_profile_app.models import Employee

# Define an inline admin descriptor for Employee model
# which acts a bit like a singleton
class EmployeeInline(admin.StackedInline):
    model = Employee
    can_delete = False
    verbose_name_plural = "employee"

# Define a new User admin
class UserAdmin(BaseUserAdmin):
    inlines = [EmployeeInline]

# Re-register UserAdmin
admin.site.unregister(User)
admin.site.register(User, UserAdmin)
```

这些档案模型没有任何特殊之处——它们只是碰巧与用户模型有一对一关联的 Django 模型。因此，它们不会在创建用户时自动创建，但可以使用 [`django.db.models.signals.post_save`](https://docs.djangoproject.com/en/6.1/ref/signals/#django.db.models.signals.post_save) 视情况创建或更新相关模型。

使用关联模型会导致额外的查询或联结来获取相关数据。视需求而定，包含相关字段的自定义用户模型可能是更好的选择；不过，项目应用中已有的到默认用户模型的关系，可能足以证明额外的数据库负载是值得的。

## 替换自定义的 `User` 模型

某些类型的项目可能有这样的认证需求：Django 内置的 [`User`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User) 模型并不总是合适。例如，在某些站点上，用电子邮件地址而不是用户名作为身份标识更有道理。

Django 允许你覆盖默认用户模型，方法是为 [`AUTH_USER_MODEL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-AUTH_USER_MODEL) 配置提供一个引用自定义模型的值：

```python
AUTH_USER_MODEL = "myapp.MyUser"
```

这个点分对描述了 Django 应用的 [`label`](https://docs.djangoproject.com/en/6.1/ref/applications/#django.apps.AppConfig.label)（该应用必须位于你的 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 中），以及你希望用作用户模型的 Django 模型的名称。

### 在启动项目时使用自定义用户模型

如果你要开始一个新项目，可以通过子类化 [`AbstractUser`](#django.contrib.auth.models.AbstractUser) 来设置一个行为与默认用户模型完全相同的自定义用户模型：

```python
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    pass
```

别忘了让 [`AUTH_USER_MODEL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-AUTH_USER_MODEL) 指向它。请在创建任何迁移或首次运行 `manage.py migrate` 之前完成这件事。

另外，还要在应用的 `admin.py` 中注册该模型：

```python
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

admin.site.register(User, UserAdmin)
```

### 在项目中途改为使用自定义用户模型

在创建数据库表之后修改 [`AUTH_USER_MODEL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-AUTH_USER_MODEL) 是可行的，但可能相当复杂，因为它会影响外键和多对多关系等。

这一改动无法自动完成，需要手工修复 schema、把数据从旧用户表迁移出来，可能还需要手动重新应用某些迁移。步骤概述见 [#25313](https://code.djangoproject.com/ticket/25313)。

由于 Django 可交换模型的动态依赖特性存在限制，[`AUTH_USER_MODEL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-AUTH_USER_MODEL) 引用的模型必须在其应用的第一个迁移中创建（通常叫 `0001_initial`）；否则你会遇到依赖问题。

此外，在运行迁移时你可能遇到 `CircularDependencyError`，因为由于动态依赖，Django 无法自动打破依赖环。如果你看到这个错误，应该把用户模型所依赖的模型移入第二个迁移来打破这个环。（如果你想知道通常是怎么做的，可以试着创建两个相互有 `ForeignKey` 的普通模型，看看 `makemigrations` 如何解决这个循环依赖。）

### 可复用应用与 `AUTH_USER_MODEL`

可复用应用不应该实现自定义用户模型。一个项目可能使用许多应用，而两个都实现了自定义用户模型的可复用应用无法一起使用。如果你需要在应用中存储按用户划分的信息，请按下文所述，使用指向 `settings.AUTH_USER_MODEL` 的 [`ForeignKey`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ForeignKey) 或 [`OneToOneField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.OneToOneField)。

### 引用 `User` 模型

如果你直接引用 [`User`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User)（例如在外键中引用它），那么你的代码在把 [`AUTH_USER_MODEL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-AUTH_USER_MODEL) 配置改成其他用户模型的项目中将无法工作。

**get_user_model()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/__init__.py#L261)**

不要直接引用 [`User`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User)，而应使用 `django.contrib.auth.get_user_model()` 来引用用户模型。该方法返回当前活跃的用户模型——如果指定了自定义用户模型就返回它，否则返回 [`User`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User)。

当你为用户模型定义外键或多对多关系时，应使用 [`AUTH_USER_MODEL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-AUTH_USER_MODEL) 配置指定自定义模型。例如：

```python
from django.conf import settings
from django.db import models

class Article(models.Model):
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
    )
```

当连接用户模型发出的信号时，应使用 [`AUTH_USER_MODEL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-AUTH_USER_MODEL) 配置指定自定义模型。例如：

```python
from django.conf import settings
from django.db.models.signals import post_save

def post_save_receiver(sender, instance, created, **kwargs):
    pass

post_save.connect(post_save_receiver, sender=settings.AUTH_USER_MODEL)
```

一般来说，在导入时执行的代码中用 [`AUTH_USER_MODEL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-AUTH_USER_MODEL) 配置引用用户模型是最简单的，不过也可以在 Django 导入模型的过程中调用 `get_user_model()`，因此你可以使用 `models.ForeignKey(get_user_model(), ...)`。

如果你的应用要用多个用户模型测试（例如使用 `@override_settings(AUTH_USER_MODEL=...)`），并且你把 `get_user_model()` 的结果缓存在模块级变量中，那么你可能需要监听 [`setting_changed`](https://docs.djangoproject.com/en/6.1/ref/signals/#django.test.signals.setting_changed) 信号来清除缓存。例如：

```python
from django.apps import apps
from django.contrib.auth import get_user_model
from django.core.signals import setting_changed
from django.dispatch import receiver

@receiver(setting_changed)
def user_model_swapped(*, setting, **kwargs):
    if setting == "AUTH_USER_MODEL":
        apps.clear_cache()
        from myapp import some_module

        some_module.UserModel = get_user_model()
```

### 指定自定义用户模型

当你用自定义用户模型启动项目时，先停下来考虑一下这对你的项目是否是正确选择。

把所有与用户相关的信息放在一个模型中，就不需要为获取相关模型而额外或更复杂地查询数据库。另一方面，把应用特有的用户信息存放在与你自定义用户模型有关系的模型中可能更合适。这样每个应用都能指定自己的用户数据需求，而不会与其他应用的假设相冲突或破坏它们。这也意味着你应让用户模型尽可能简单，专注于认证，并遵循 Django 对自定义用户模型的最低要求。

如果你使用默认认证后端，那么你的模型必须有一个可用于标识目的的唯一字段。它可以是用户名、电子邮件地址或任何其他唯一属性。如果你使用能够支持非唯一用户名的自定义认证后端，那么允许使用非唯一的用户名字段。

构建一个合规的自定义用户模型最简单的方式是继承 [`AbstractBaseUser`](#django.contrib.auth.models.AbstractBaseUser)。[`AbstractBaseUser`](#django.contrib.auth.models.AbstractBaseUser) 提供了用户模型的核心实现，包括散列密码和基于令牌的 password 重置。你还需要提供一些关键实现细节：

**class models.CustomUser**

**USERNAME_FIELD**

一个字符串，描述用户模型上用作唯一标识的字段名。这通常是某种用户名，但也可以是电子邮件地址或任何其他唯一标识符。该字段*必须*唯一（例如在定义中设置 `unique=True`），除非你使用能够支持非唯一用户名的自定义认证后端。

在下面的示例中，字段 `identifier` 被用作标识字段：

```python
class MyUser(AbstractBaseUser):
    identifier = models.CharField(max_length=40, unique=True)
    ...
    USERNAME_FIELD = "identifier"
```

**EMAIL_FIELD**

一个字符串，描述 `User` 模型上电子邮件字段的名称。该值由 [`get_email_field_name()`](#django.contrib.auth.models.AbstractBaseUser.get_email_field_name) 返回。

**REQUIRED_FIELDS**

一个字段名列表，在使用 [`createsuperuser`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-createsuperuser) 管理命令创建用户时会提示输入这些字段。用户会被提示为其中每个字段提供值。它必须包含所有 [`blank`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.blank) 为 `False` 或未定义的字段，也可以包含你希望在交互式创建用户时提示输入的其他字段。`REQUIRED_FIELDS` 在 Django 的其他部分（例如在管理后台中创建用户）没有效果。

例如，下面是一个用户模型的部分定义，它定义了两个必填字段——出生日期和身高：

```python
class MyUser(AbstractBaseUser):
    ...
    date_of_birth = models.DateField()
    height = models.FloatField()
    ...
    REQUIRED_FIELDS = ["date_of_birth", "height"]
```

> **Note**
>
> `REQUIRED_FIELDS` 必须包含你用户模型上的所有必填字段，但*不应*包含 `USERNAME_FIELD` 或 `password`，因为这些字段始终会被提示输入。

**is_active**

一个布尔属性，表明该用户是否被视为“活跃”。该属性作为 `AbstractBaseUser` 的属性提供，默认为 `True`。如何实现它取决于你所选认证后端的细节。详情见[内置用户模型上的
is_active 属性](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.is_active)的文档。

**get_full_name()**

可选。用户的一个更长的正式标识，例如完整姓名。如果实现，它会在 [`django.contrib.admin`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#module-django.contrib.admin) 中对象的历史记录里显示在用户名旁边。

**get_short_name()**

可选。用户的一个简短的、非正式的标识，例如名字。如果实现，它会在 [`django.contrib.admin`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#module-django.contrib.admin) 头部对用户的问候语中替换用户名。

> **导入 `AbstractBaseUser`**
>
> `AbstractBaseUser` 和 `BaseUserManager` 可以从 `django.contrib.auth.base_user` 导入，这样即使 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 中没有 `django.contrib.auth` 也能导入它们。

[`AbstractBaseUser`](#django.contrib.auth.models.AbstractBaseUser) 的任何子类都可以使用以下属性和方法：

**class models.AbstractBaseUser**

**get_username()**

返回由 `USERNAME_FIELD` 指定的字段的值。

**clean()**

通过调用 [`normalize_username()`](#django.contrib.auth.models.AbstractBaseUser.normalize_username) 来规范化用户名。如果你重写此方法，请务必调用 `super()` 以保留规范化。

**classmethod get_email_field_name()**

返回由 [`EMAIL_FIELD`](#django.contrib.auth.models.CustomUser.EMAIL_FIELD) 属性指定的电子邮件字段的名称。如果未指定 `EMAIL_FIELD`，默认为 `'email'`。

**classmethod normalize_username(*username*)**

对用户名应用 NFKC Unicode 规范化，使 Unicode 码位不同但外观相同的字符被视为相同。

**is_authenticated**

只读属性，始终为 `True`（与始终为 `False` 的 `AnonymousUser.is_authenticated` 相对）。这是判断用户是否已通过认证的一种方式。它不意味着任何权限，也不检查用户是否活跃或是否有有效会话。尽管你通常会在 `request.user` 上检查该属性，以确定它是否已由 [`AuthenticationMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.contrib.auth.middleware.AuthenticationMiddleware) 填充（代表当前登录的用户），但你应该知道，对于任何 [`User`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User) 实例，该属性都是 `True`。

**is_anonymous**

只读属性，始终为 `False`。这是区分 [`User`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User) 与 [`AnonymousUser`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.AnonymousUser) 对象的一种方式。一般来说，你应该优先使用 [`is_authenticated`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.is_authenticated) 而不是这个属性。

**set_password(*raw_password*)**

把用户的 password 设为给定的原始字符串，并处理 password 散列。不保存 [`AbstractBaseUser`](#django.contrib.auth.models.AbstractBaseUser) 对象。

当 raw_password 为 `None` 时，password 会被设为一个不可用的 password，就像使用了 [`set_unusable_password()`](#django.contrib.auth.models.AbstractBaseUser.set_unusable_password) 一样。

**check_password(*raw_password*)**

**acheck_password(*raw_password*)**

*异步版本*：`acheck_password()`

如果给定的原始字符串是该用户正确的 password，则返回 `True`。（这会在比较时处理 password 散列。）

**set_unusable_password()**

把用户标记为未设置 password。这与把 password 设为空字符串不同。该用户的 [`check_password()`](#django.contrib.auth.models.AbstractBaseUser.check_password) 将永远不会返回 `True`。不保存 [`AbstractBaseUser`](#django.contrib.auth.models.AbstractBaseUser) 对象。

如果你的应用是针对已有的外部来源（例如 LDAP 目录）进行认证，你可能需要这个。

**has_usable_password()**

如果已为该用户调用过 [`set_unusable_password()`](#django.contrib.auth.models.AbstractBaseUser.set_unusable_password)，则返回 `False`。

**get_session_auth_hash()**

返回 password 字段的 HMAC。用于[修改 password 时使会话失效](../default/index.md#session-invalidation-on-password-change)。

**get_session_auth_fallback_hash()**

使用 [`SECRET_KEY_FALLBACKS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECRET_KEY_FALLBACKS) 生成 password 字段的 HMAC。由 `get_user()` 使用。

[`AbstractUser`](#django.contrib.auth.models.AbstractUser) 是 [`AbstractBaseUser`](#django.contrib.auth.models.AbstractBaseUser) 的子类：

**class models.AbstractUser**

**clean()**

通过调用 [`BaseUserManager.normalize_email()`](#django.contrib.auth.models.BaseUserManager.normalize_email) 来规范化电子邮件。如果你重写此方法，请务必调用 `super()` 以保留规范化。

### 为自定义用户模型编写管理器

你还应该为用户模型定义一个自定义管理器。如果你的用户模型像 Django 默认用户那样定义了 `username`、`email`、`is_staff`、`is_active`、`is_superuser`、`last_login` 和 `date_joined` 字段，你可以直接使用 Django 的 [`UserManager`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.UserManager)；但如果你的用户模型定义了不同的字段，你就需要定义一个扩展 [`BaseUserManager`](#django.contrib.auth.models.BaseUserManager) 的自定义管理器，并提供两个额外的方法：

**class models.CustomUserManager**

**create_user(*username_field*, *password=None*, ***other_fields*)**

`create_user()` 的原型应接受用户名字段以及所有必填字段作为参数。例如，如果你的用户模型使用 `email` 作为用户名字段，并把 `date_of_birth` 作为必填字段，那么 `create_user` 应定义为：

```python
def create_user(self, email, date_of_birth, password=None):
    # create user here
    ...
```

**create_superuser(*username_field*, *password=None*, ***other_fields*)**

`create_superuser()` 的原型应接受用户名字段以及所有必填字段作为参数。例如，如果你的用户模型使用 `email` 作为用户名字段，并把 `date_of_birth` 作为必填字段，那么 `create_superuser` 应定义为：

```python
def create_superuser(self, email, date_of_birth, password=None):
    # create superuser here
    ...
```

对于 [`USERNAME_FIELD`](#django.contrib.auth.models.CustomUser.USERNAME_FIELD) 或 [`REQUIRED_FIELDS`](#django.contrib.auth.models.CustomUser.REQUIRED_FIELDS) 中的 [`ForeignKey`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ForeignKey)，这些方法接收现有实例的 [`to_field`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ForeignKey.to_field)（默认是 [`primary_key`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.primary_key)）的值。

[`BaseUserManager`](#django.contrib.auth.models.BaseUserManager) 提供以下实用方法：

**class models.BaseUserManager**

**classmethod normalize_email(*email*)**

通过把电子邮件地址的域名部分转为小写来规范化电子邮件地址。

**get_by_natural_key(*username*)**

**aget_by_natural_key(*username*)**

*异步版本*：`aget_by_natural_key()`

使用由 `USERNAME_FIELD` 指定的字段内容取回一个用户实例。

### 扩展 Django 默认的 `User`

如果你对 Django 的 [`User`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User) 模型完全满意，但想添加一些额外的档案信息，你可以子类化 [`django.contrib.auth.models.AbstractUser`](#django.contrib.auth.models.AbstractUser) 并添加自定义的档案字段，不过我们建议按[指定自定义用户模型](#specifying-custom-user-model)中所述使用单独的模型。`AbstractUser` 以[抽象模型](../../db/models/index.md#abstract-base-classes)的形式提供了默认 [`User`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User) 的完整实现。

### 自定义用户与内置认证表单

Django 内置的[表单](../default/index.md#built-in-auth-forms)和[视图](../default/index.md#built-in-auth-views)对它们所处理的用户模型做了某些假设。

以下表单与 [`AbstractBaseUser`](#django.contrib.auth.models.AbstractBaseUser) 的任何子类兼容：

- [`AuthenticationForm`](../default/index.md#django.contrib.auth.forms.AuthenticationForm)：使用由 [`USERNAME_FIELD`](#django.contrib.auth.models.CustomUser.USERNAME_FIELD) 指定的用户名字段。
- [`SetPasswordForm`](../default/index.md#django.contrib.auth.forms.SetPasswordForm)
- [`PasswordChangeForm`](../default/index.md#django.contrib.auth.forms.PasswordChangeForm)
- [`AdminPasswordChangeForm`](../default/index.md#django.contrib.auth.forms.AdminPasswordChangeForm)

以下表单对用户模型做了假设，如果这些假设成立，可以直接使用：

- [`PasswordResetForm`](../default/index.md#django.contrib.auth.forms.PasswordResetForm)：假定用户模型有一个存储用户电子邮件地址的字段，其名称由 [`get_email_field_name()`](#django.contrib.auth.models.AbstractBaseUser.get_email_field_name) 返回（默认为 `email`），可用于标识用户；另有一个名为 `is_active` 的布尔字段，用于防止未激活用户重置 password。

最后，以下表单与 [`User`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User) 绑定，需要重写或扩展才能与自定义用户模型配合使用：

- [`UserCreationForm`](../default/index.md#django.contrib.auth.forms.UserCreationForm)
- [`UserChangeForm`](../default/index.md#django.contrib.auth.forms.UserChangeForm)

如果你的自定义用户模型是 `AbstractUser` 的子类，那么你可以用这种方式扩展这些表单：

```python
from django.contrib.auth.forms import UserCreationForm
from myapp.models import CustomUser

class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = CustomUser
        fields = UserCreationForm.Meta.fields + ("custom_field",)
```

### 自定义用户与 [`django.contrib.admin`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#module-django.contrib.admin)

如果你希望自定义用户模型也能与管理后台配合工作，你的用户模型必须定义一些额外的属性和方法。这些方法让管理后台能够控制用户对管理内容的访问：

**class models.CustomUser**

**is_staff**

如果允许该用户访问管理站点，则返回 `True`。

**is_active**

如果该用户账户当前处于活跃状态，则返回 `True`。

**has_perm(perm, obj=None):**

如果用户拥有指定名称的权限，则返回 `True`。如果提供了 `obj`，则需要针对特定对象实例检查权限。

**has_module_perms(app_label):**

如果用户有权访问给定应用中的模型，则返回 `True`。

你还需要把自定义用户模型注册到管理后台。如果你的自定义用户模型继承 `django.contrib.auth.models.AbstractUser`，可以使用 Django 已有的 `django.contrib.auth.admin.UserAdmin` 类。但如果你的用户模型继承 [`AbstractBaseUser`](#django.contrib.auth.models.AbstractBaseUser)，你就需要定义一个自定义的 `ModelAdmin` 类。可以尝试子类化默认的 `django.contrib.auth.admin.UserAdmin`；不过，你需要重写其中引用了 `django.contrib.auth.models.AbstractUser` 上、而你的自定义用户类上没有的字段的所有定义。

> **Note**
>
> 如果你使用的是 `django.contrib.auth.admin.UserAdmin` 的自定义 `ModelAdmin` 子类，那么你需要把自定义字段加入 `fieldsets`（用于编辑用户时的字段）以及 `add_fieldsets`（用于创建用户时的字段）。例如：
>
> ```python
> from django.contrib.auth.admin import UserAdmin
>
>
> class CustomUserAdmin(UserAdmin):
>     ...
>     fieldsets = UserAdmin.fieldsets + ((None, {"fields": ["custom_field"]}),)
>     add_fieldsets = UserAdmin.add_fieldsets + ((None, {"fields": ["custom_field"]}),)
> ```
>
> 详情见[完整示例](#custom-users-admin-full-example)。

### 自定义用户与权限

为了让你轻松地把 Django 的权限框架纳入自己的用户类，Django 提供了 [`PermissionsMixin`](#django.contrib.auth.models.PermissionsMixin)。这是一个抽象模型，你可以把它加入用户模型的类层次结构中，从而获得支持 Django 权限模型所需的全部方法和数据库字段。

[`PermissionsMixin`](#django.contrib.auth.models.PermissionsMixin) 提供以下方法和属性：

**class models.PermissionsMixin**

**is_superuser**

布尔值。表示该用户拥有所有权限，而无需显式赋予。

**get_user_permissions(*obj=None*)**

返回该用户直接拥有的权限字符串集合。

如果传入 `obj`，则只返回该特定对象的用户权限。

**get_group_permissions(*obj=None*)**

返回该用户通过其组拥有的权限字符串集合。

如果传入 `obj`，则只返回该特定对象的组权限。

**get_all_permissions(*obj=None*)**

返回该用户同时通过组权限和用户权限拥有的权限字符串集合。

如果传入 `obj`，则只返回该特定对象的权限。

**has_perm(*perm*, *obj=None*)**

如果用户拥有指定权限，则返回 `True`，其中 `perm` 的格式为 `"<app label>.<permission codename>"`（见[权限](../default/index.md#topic-authorization)）。如果 [`User.is_active`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.is_active) 和 [`is_superuser`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.is_superuser) 都为 `True`，该方法总是返回 `True`。

如果传入 `obj`，该方法检查的不是模型的权限，而是该特定对象的权限。

**has_perms(*perm_list*, *obj=None*)**

如果用户拥有指定的每一项权限，则返回 `True`，其中每项 perm 的格式为 `"<app label>.<permission codename>"`。如果 [`User.is_active`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.is_active) 和 [`is_superuser`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.is_superuser) 都为 `True`，该方法总是返回 `True`。

如果传入 `obj`，该方法检查的不是模型的权限，而是该特定对象的权限。

**has_module_perms(*package_name*)**

如果用户拥有给定包（Django 应用 label）中的任何权限，则返回 `True`。如果 [`User.is_active`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.is_active) 和 [`is_superuser`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.is_superuser) 都为 `True`，该方法总是返回 `True`。

> **`PermissionsMixin` 与 `ModelBackend`**
>
> 如果你没有包含 [`PermissionsMixin`](#django.contrib.auth.models.PermissionsMixin)，就必须确保不调用 `ModelBackend` 上的权限方法。`ModelBackend` 假定你的用户模型上存在某些字段。如果你的用户模型不提供这些字段，检查权限时就会收到数据库错误。

### 自定义用户与代理模型

自定义用户模型的一个限制是：安装自定义用户模型会破坏任何扩展 [`User`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User) 的代理模型。代理模型必须基于一个具体基类；通过定义自定义用户模型，你就使 Django 无法可靠地识别该基类。

如果你的项目使用代理模型，你必须修改代理以扩展项目中正在使用的用户模型，或者把代理的行为合并到你的 [`User`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User) 子类中。

### 完整示例

下面是一个符合管理后台要求的自定义用户应用示例。这个用户模型使用电子邮件地址作为用户名，并有一个必填的出生日期；除了用户账户上的 `admin` 标志之外，它不提供任何权限检查。除用户创建表单之外，该模型与所有内置认证表单和视图兼容。这个示例展示了大多数组件如何协同工作，但不打算直接复制到生产项目的使用中。

这些代码都会放在自定义认证应用的 `models.py` 文件中：

```python
from django.db import models
from django.contrib.auth.models import BaseUserManager, AbstractBaseUser

class MyUserManager(BaseUserManager):
    def create_user(self, email, date_of_birth, password=None):
        """
        Creates and saves a User with the given email, date of
        birth and password.
        """
        if not email:
            raise ValueError("Users must have an email address")

        user = self.model(
            email=self.normalize_email(email),
            date_of_birth=date_of_birth,
        )

        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, date_of_birth, password=None):
        """
        Creates and saves a superuser with the given email, date of
        birth and password.
        """
        user = self.create_user(
            email,
            password=password,
            date_of_birth=date_of_birth,
        )
        user.is_admin = True
        user.save(using=self._db)
        return user

class MyUser(AbstractBaseUser):
    email = models.EmailField(
        verbose_name="email address",
        max_length=255,
        unique=True,
    )
    date_of_birth = models.DateField()
    is_active = models.BooleanField(default=True)
    is_admin = models.BooleanField(default=False)

    objects = MyUserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["date_of_birth"]

    def __str__(self):
        return self.email

    def has_perm(self, perm, obj=None):
        "Does the user have a specific permission?"
        # Simplest possible answer: Yes, always
        return True

    def has_module_perms(self, app_label):
        "Does the user have permissions to view the app `app_label`?"
        # Simplest possible answer: Yes, always
        return True

    @property
    def is_staff(self):
        "Is the user a member of staff?"
        # Simplest possible answer: All admins are staff
        return self.is_admin
```

然后，要把这个自定义用户模型注册到 Django 的管理后台，需要在应用的 `admin.py` 文件中写以下代码：

```python
from django import forms
from django.contrib import admin
from django.contrib.auth.models import Group
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.forms import ReadOnlyPasswordHashField
from django.core.exceptions import ValidationError

from customauth.models import MyUser

class UserCreationForm(forms.ModelForm):
    """A form for creating new users. Includes all the required
    fields, plus a repeated password."""

    password1 = forms.CharField(label="Password", widget=forms.PasswordInput)
    password2 = forms.CharField(
        label="Password confirmation", widget=forms.PasswordInput
    )

    class Meta:
        model = MyUser
        fields = ["email", "date_of_birth"]

    def clean_password2(self):
        # Check that the two password entries match
        password1 = self.cleaned_data.get("password1")
        password2 = self.cleaned_data.get("password2")
        if password1 and password2 and password1 != password2:
            raise ValidationError("Passwords don't match")
        return password2

    def save(self, commit=True):
        # Save the provided password in hashed format
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password1"])
        if commit:
            user.save()
        return user

class UserChangeForm(forms.ModelForm):
    """A form for updating users. Includes all the fields on
    the user, but replaces the password field with admin's
    disabled password hash display field.
    """

    password = ReadOnlyPasswordHashField()

    class Meta:
        model = MyUser
        fields = ["email", "password", "date_of_birth", "is_active", "is_admin"]

class UserAdmin(BaseUserAdmin):
    # The forms to add and change user instances
    form = UserChangeForm
    add_form = UserCreationForm

    # The fields to be used in displaying the User model.
    # These override the definitions on the base UserAdmin
    # that reference specific fields on auth.User.
    list_display = ["email", "date_of_birth", "is_admin"]
    list_filter = ["is_admin"]
    fieldsets = [
        (None, {"fields": ["email", "password"]}),
        ("Personal info", {"fields": ["date_of_birth"]}),
        ("Permissions", {"fields": ["is_admin"]}),
    ]
    # add_fieldsets is not a standard ModelAdmin attribute. UserAdmin
    # overrides get_fieldsets to use this attribute when creating a user.
    add_fieldsets = [
        (
            None,
            {
                "classes": ["wide"],
                "fields": ["email", "date_of_birth", "password1", "password2"],
            },
        ),
    ]
    search_fields = ["email"]
    ordering = ["email"]
    filter_horizontal = []

# Now register the new UserAdmin...
admin.site.register(MyUser, UserAdmin)
# ... and, since we're not using Django's built-in permissions,
# unregister the Group model from admin.
admin.site.unregister(Group)
```

最后，在 `settings.py` 中使用 [`AUTH_USER_MODEL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-AUTH_USER_MODEL) 配置，把这个自定义模型指定为项目的默认用户模型：

```python
AUTH_USER_MODEL = "customauth.MyUser"
```

#### 添加异步接口

为了优化从异步上下文调用认证时的性能，后端可以为每个函数实现异步版本——`aget_user(user_id)` 和 `aauthenticate(request, **credentials)`。当认证后端继承 `BaseBackend` 且未提供这些函数的异步版本时，它们会被自动用 `sync_to_async` 合成。这会带来[性能损失](../../async/index.md#async-performance)。

异步接口是可选的，但同步接口始终是必需的。如果实现了异步接口，同步接口不会被自动合成。

Django 开箱即用的认证后端原生支持异步。如果要扩展这些原生后端，请特别注意确保修改过的函数的异步版本也被相应修改。
