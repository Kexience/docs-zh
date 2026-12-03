---
source_url: https://docs.djangoproject.com/en/6.1/topics/auth/default/
source_hash: sha256:9c0dc3e9ac6b98828fc5f8f85d27206d2c91550aaeae4b7ae722a841ca026b02
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# 使用 Django 认证系统

本文档说明 Django 认证系统在默认配置下的用法。这一配置经过演进，以满足最常见的项目需求，可处理相当广泛的任务，并且对密码和权限有细致的实现。对于认证需求与默认实现不同的项目，Django 支持对认证进行大量[扩展与定制](../customizing/index.md)。

Django 认证同时提供认证与授权，通常被合称为认证系统，因为这些功能在某种程度上是耦合的。

## `User` 对象

[`User`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User) 对象是认证系统的核心。它们通常代表与你的站点交互的人，用于限制访问、注册用户档案、把内容与创建者关联等。Django 认证框架中只存在一种用户类，即 [`'superusers'`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.is_superuser) 或管理后台 [`'staff'`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.is_staff) 用户只是设置了特殊属性的用户对象，而不是不同类别的用户对象。

默认用户的主要属性是：

- [`username`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.username)
- [`password`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.password)
- [`email`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.email)
- [`first_name`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.first_name)
- [`last_name`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.last_name)

完整参考见 [`User`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User) 的 API 文档。后面的文档更面向具体任务。

### 创建用户

创建用户最直接的方式是使用内置的 [`create_user()`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.UserManager.create_user) 辅助函数：

```pycon
>>> from django.contrib.auth.models import User
>>> user = User.objects.create_user("john", "lennon@thebeatles.com", "johnpassword")

# At this point, user is a User object that has already been saved
# to the database. You can continue to change its attributes
# if you want to change other fields.
>>> user.last_name = "Lennon"
>>> user.save()
```

如果你安装了 Django 管理后台，也可以[交互式地创建用户](#auth-admin)。

### 创建超级用户

使用 [`createsuperuser`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-createsuperuser) 命令创建超级用户：

**Linux/macOS**

```console
$ python manage.py createsuperuser --username=joe --email=joe@example.com
```

**Windows**

```text
...\> py manage.py createsuperuser --username=joe --email=joe@example.com
```

系统会提示你输入 password。输入之后，用户会立即被创建。如果你省略了 [`--username`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#cmdoption-createsuperuser-username) 或 [`--email`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#cmdoption-createsuperuser-email) 选项，系统会提示你输入这些值。

### 修改密码

Django 不会在用户模型上存储原始（明文）密码，只存储散列值（完整细节见[密码管理方式的文档](../passwords/index.md)）。因此，不要试图直接操作用户的 password 属性。这也是创建用户时使用辅助函数的原因。

要修改用户的 password，有几种选择：

[`manage.py changepassword *username*`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-changepassword) 提供了一种从命令行修改用户 password 的方法。它会提示你修改给定用户的 password，你需要输入两次。如果两次一致，新 password 会立即生效。如果你没有提供用户，该命令会尝试修改用户名与当前系统用户匹配的那个用户的 password。

你也可以通过编程方式修改 password，使用 [`set_password()`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.set_password)：

```pycon
>>> from django.contrib.auth.models import User
>>> u = User.objects.get(username="john")
>>> u.set_password("new password")
>>> u.save()
```

如果你安装了 Django 管理后台，也可以在[认证系统的管理页面](#auth-admin)中修改用户密码。

Django 还提供[视图](#built-in-auth-views)和[表单](#built-in-auth-forms)，可用于让用户修改自己的密码。

修改用户的 password 会登出该用户的所有会话。详情见[修改 password 时使会话失效](#session-invalidation-on-password-change)。

### 认证用户

**authenticate(*request=None*, ***credentials*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/__init__.py#L124)**

**aauthenticate(*request=None*, ***credentials*)**

*异步版本*：`aauthenticate()`

使用 [`authenticate()`](#django.contrib.auth.authenticate) 验证一组凭据。它以关键字参数接收凭据，在默认情况下是 `username` 和 `password`，逐一与每个[认证后端](../customizing/index.md#authentication-backends)核对，并在凭据对某个后端有效时返回 [`User`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User) 对象。如果凭据对任何后端都无效，或者某个后端抛出 [`PermissionDenied`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.core.exceptions.PermissionDenied)，则返回 `None`。例如：

```python
from django.contrib.auth import authenticate

user = authenticate(username="john", password="secret")
if user is not None:
    # A backend authenticated the credentials
    ...
else:
    # No backend authenticated the credentials
    ...
```

`request` 是一个可选的 [`HttpRequest`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest)，会被传给认证后端的 `authenticate()` 方法。

> **Note**
>
> 这是验证一组凭据的底层方式；例如，[`RemoteUserMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.contrib.auth.middleware.RemoteUserMiddleware) 就使用了它。除非你在编写自己的认证系统，否则多半不会用到它。如果你想要的是让用户登录的方法，请使用 [`LoginView`](#django.contrib.auth.views.LoginView)。

## 权限与授权

Django 自带权限系统。它提供了一种把权限赋予特定用户和用户组的方式。

Django 管理站点使用了它，但你也可以在自己的代码中使用。

Django 管理站点按如下方式使用权限：

- 查看对象的权限仅限于对该类对象拥有“view”或“change”权限的用户。
- 查看“add”表单并添加对象的权限仅限于对该类对象拥有“add”权限的用户。
- 查看修改列表、查看“change”表单并修改对象的权限仅限于对该类对象拥有“change”权限的用户。
- 删除对象的权限仅限于对该类对象拥有“delete”权限的用户。

权限不仅可以按对象类型设置，还可以按具体的对象实例设置。通过使用 [`ModelAdmin`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin) 类提供的 [`has_view_permission()`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin.has_view_permission)、[`has_add_permission()`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin.has_add_permission)、[`has_change_permission()`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin.has_change_permission) 和 [`has_delete_permission()`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin.has_delete_permission) 方法，就可以为同一类型的不同对象实例定制权限。

[`User`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User) 对象有两个多对多字段：`groups` 和 `user_permissions`。[`User`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User) 对象可以像任何其他 [Django 模型](../../db/models/index.md)一样访问其相关对象：

```python
myuser.groups.set([group_list])
myuser.groups.add(group, group, ...)
myuser.groups.remove(group, group, ...)
myuser.groups.clear()
myuser.user_permissions.set([permission_list])
myuser.user_permissions.add(permission, permission, ...)
myuser.user_permissions.remove(permission, permission, ...)
myuser.user_permissions.clear()
```

> **有社区维护的解决方案！**
>
> Django 拥有活跃的生态系统。[社区生态](https://www.djangoproject.com/community/ecosystem/#authentication-authorization)页面重点介绍了认证与授权方面的解决方案。Django Packages 的[授权网格](https://djangopackages.org/grids/g/authorization/)还提供更多选择！

### 默认权限

当 `django.contrib.auth` 列在你的 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 配置中时，它会确保为已安装应用中定义的每个 Django 模型创建四项默认权限——add、change、delete 和 view。

这些权限会在你运行 [`manage.py migrate`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-migrate) 时创建；在把 `django.contrib.auth` 加入 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 后第一次运行 `migrate` 时，会为所有先前已安装的模型以及当时正在安装的任何新模型创建默认权限。此后，每次运行 [`manage.py migrate`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-migrate) 时，它都会为新模型创建默认权限（创建权限的函数连接在 [`post_migrate`](https://docs.djangoproject.com/en/6.1/ref/signals/#django.db.models.signals.post_migrate) 信号上）。

当已安装应用中的模型被重命名时，你运行 [`manage.py migrate`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-migrate)，Django 会自动更新相关的默认权限以匹配新的模型名。

如果具有新 codename 的权限已经存在（例如由于之前迁移遗留的权限），Django 会抛出错误并给出后续步骤。

在 Django 6.1 中更改：

添加了在模型重命名时更新权限的功能。

假设你有一个 [`app_label`](https://docs.djangoproject.com/en/6.1/ref/models/options/#django.db.models.Options.app_label) 为 `foo` 的应用，以及一个名为 `Bar` 的模型，要测试基本权限，你应该使用：

- add：`user.has_perm('foo.add_bar')`
- change：`user.has_perm('foo.change_bar')`
- delete：`user.has_perm('foo.delete_bar')`
- view：`user.has_perm('foo.view_bar')`

[`Permission`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.Permission) 模型很少被直接访问。

[`Permission`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.Permission) 模型提供了一个辅助属性 [`user_perm_str`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.Permission.user_perm_str)，它返回可用于通过 [`has_perm()`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.has_perm) 方法检查权限的字符串表示。

在 Django 6.1 中更改：

添加了 `user_perm_str` 属性。

### 组

[`django.contrib.auth.models.Group`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.Group) 模型是一种对用户进行分类的通用方式，这样你就可以把权限或某种其他标签应用到这些用户上。一个用户可以属于任意数量的组。

组中的用户自动拥有授予该组的权限。例如，如果组 `Site editors` 拥有权限 `can_edit_home_page`，那么该组中的任何用户都拥有该权限。

除权限之外，组还是一种方便的方式，用于对用户进行分类以给他们某种标签或扩展功能。例如，你可以创建一个组 `'Special users'`，然后编写代码，比如说，让他们访问站点的会员专区，或者向他们发送仅限会员的电子邮件。

### 通过编程方式创建权限

虽然[自定义权限](../customizing/index.md#custom-permissions)可以在模型的 `Meta` 类中定义，但你也可以直接创建权限。例如，你可以为 `myapp` 中的 `BlogPost` 模型创建 `can_publish` 权限：

```python
from myapp.models import BlogPost
from django.contrib.auth.models import Permission
from django.contrib.contenttypes.models import ContentType

content_type = ContentType.objects.get_for_model(BlogPost)
permission = Permission.objects.create(
    codename="can_publish",
    name="Can Publish Posts",
    content_type=content_type,
)
```

然后可以通过 `user_permissions` 属性把该权限赋予 [`User`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User)，或通过 `permissions` 属性赋予 [`Group`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.Group)。

> **代理模型需要自己的内容类型**
>
> 如果你想[为代理模型创建权限](#proxy-models-permissions-topic)，请给 [`ContentTypeManager.get_for_model()`](https://docs.djangoproject.com/en/6.1/ref/contrib/contenttypes/#django.contrib.contenttypes.models.ContentTypeManager.get_for_model) 传入 `for_concrete_model=False`，以获取合适的 `ContentType`：
>
> ```python
> content_type = ContentType.objects.get_for_model(
>     BlogPostProxy, for_concrete_model=False
> )
> ```

### 权限缓存

首次为权限检查获取权限之后，[`ModelBackend`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.backends.ModelBackend) 会把权限缓存在用户对象上。对于请求-响应周期来说，这通常没问题，因为权限通常不会在添加后立即被检查（例如在管理后台中）。如果你在添加权限后马上检查它们——例如在测试或视图中——最简单的解决方案是从数据库重新获取用户。例如：

```python
from django.contrib.auth.models import Permission, User
from django.contrib.contenttypes.models import ContentType
from django.shortcuts import get_object_or_404

from myapp.models import BlogPost

def user_gains_perms(request, user_id):
    user = get_object_or_404(User, pk=user_id)
    # any permission check will cache the current set of permissions
    user.has_perm("myapp.change_blogpost")

    content_type = ContentType.objects.get_for_model(BlogPost)
    permission = Permission.objects.get(
        codename="change_blogpost",
        content_type=content_type,
    )
    user.user_permissions.add(permission)

    # Checking the cached permission set
    user.has_perm("myapp.change_blogpost")  # False

    # Request new instance of User
    # Be aware that user.refresh_from_db() won't clear the cache.
    user = get_object_or_404(User, pk=user_id)

    # Permission cache is repopulated from the database
    user.has_perm("myapp.change_blogpost")  # True

    ...
```

### 代理模型

代理模型的工作方式与具体模型完全相同。权限是用代理模型自己的内容类型创建的。代理模型不会继承其子类化的具体模型的权限：

```python
class Person(models.Model):
    class Meta:
        permissions = [("can_eat_pizzas", "Can eat pizzas")]

class Student(Person):
    class Meta:
        proxy = True
        permissions = [("can_deliver_pizzas", "Can deliver pizzas")]
```

```pycon
>>> # Fetch the content type for the proxy model.
>>> content_type = ContentType.objects.get_for_model(Student, for_concrete_model=False)
>>> student_permissions = Permission.objects.filter(content_type=content_type)
>>> [p.codename for p in student_permissions]
['add_student', 'change_student', 'delete_student', 'view_student',
'can_deliver_pizzas']
>>> for permission in student_permissions:
...     user.user_permissions.add(permission)
...
>>> user.has_perm("app.add_person")
False
>>> user.has_perm("app.can_eat_pizzas")
False
>>> user.has_perms(("app.add_student", "app.can_deliver_pizzas"))
True
```

## Web 请求中的认证

Django 使用[会话](../../http/sessions/index.md)和中间件把认证系统挂接到 [`HttpRequest`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest) 对象上。

它们在每个请求上提供一个 [`request.user`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest.user) 属性和一个 [`request.auser`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest.auser) 异步方法，用来表示当前用户。如果当前用户尚未登录，该属性会被设为一个 [`AnonymousUser`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.AnonymousUser) 实例，否则它会是一个 [`User`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User) 实例。

你可以用 [`is_authenticated`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.is_authenticated) 区分它们，像这样：

```python
if request.user.is_authenticated:
    # Do something for authenticated users.
    ...
else:
    # Do something for anonymous users.
    ...
```

或者在异步视图中：

```python
user = await request.auser()
if user.is_authenticated:
    # Do something for authenticated users.
    ...
else:
    # Do something for anonymous users.
    ...
```

### 如何让用户登录

如果你有一个已认证的用户想要附加到当前会话上——这要用 [`login()`](#django.contrib.auth.login) 函数来完成。

**login(*request*, *user*, *backend=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/__init__.py#L169)**

**alogin(*request*, *user*, *backend=None*)**

*异步版本*：`alogin()`

要从视图让用户登录，请使用 [`login()`](#django.contrib.auth.login)。它接受一个 [`HttpRequest`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest) 对象和一个 [`User`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User) 对象。[`login()`](#django.contrib.auth.login) 会借助 Django 的会话框架把用户的 ID 保存在会话中。

注意，在匿名会话期间设置的任何数据，在用户登录之后都会保留在会话中。

这个例子展示了你可以如何使用 [`authenticate()`](#django.contrib.auth.authenticate) 和 [`login()`](#django.contrib.auth.login) 两者：

```python
from django.contrib.auth import authenticate, login

def my_view(request):
    username = request.POST["username"]
    password = request.POST["password"]
    user = authenticate(request, username=username, password=password)
    if user is not None:
        login(request, user)
        # Redirect to a success page.
        ...
    else:
        # Return an 'invalid login' error message.
        ...
```

#### 选择认证后端

当用户登录时，用户的 ID 以及用于认证的后端会被保存在该用户的会话中。这使得同一个[认证后端](../customizing/index.md#authentication-backends)可以在将来的请求中取出用户的详细信息。要保存在会话中的认证后端按如下方式选择：

1. 如果提供了可选的 `backend` 参数，则使用它的值。
2. 如果存在 `user.backend` 属性，则使用它的值。这使得 [`authenticate()`](#django.contrib.auth.authenticate) 和 [`login()`](#django.contrib.auth.login) 可以配对使用：[`authenticate()`](#django.contrib.auth.authenticate) 会在它返回的用户对象上设置 `user.backend` 属性。
3. 如果 [`AUTHENTICATION_BACKENDS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-AUTHENTICATION_BACKENDS) 中只有一个后端，则使用其中的 `backend`。
4. 否则抛出一个异常。

在第 1 和第 2 种情况下，`backend` 参数或 `user.backend` 属性的值应当是一个点分导入路径字符串（就像 [`AUTHENTICATION_BACKENDS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-AUTHENTICATION_BACKENDS) 中的那样），而不是后端类本身。

### 如何让用户登出

**logout(*request*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/__init__.py#L230)**

**alogout(*request*)**

*异步版本*：`alogout()`

要让通过 [`django.contrib.auth.login()`](#django.contrib.auth.login) 登录的用户登出，请在你的视图中使用 [`django.contrib.auth.logout()`](#django.contrib.auth.logout)。它接受一个 [`HttpRequest`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest) 对象，没有返回值。例如：

```python
from django.contrib.auth import logout

def logout_view(request):
    logout(request)
    # Redirect to a success page.
```

注意，如果用户本来就没有登录，[`logout()`](#django.contrib.auth.logout) 不会抛出任何错误。

当你调用 [`logout()`](#django.contrib.auth.logout) 时，当前请求的会话数据会被彻底清除。所有已有数据都会被移除。这是为了防止另一个人使用同一个浏览器登录后访问到前一个用户的会话数据。如果你想在会话中放入任何东西、让用户在登出后立刻可用，请在调用 [`django.contrib.auth.logout()`](#django.contrib.auth.logout) *之后*再做。

### 限制已登录用户的访问

#### 原始方式

限制页面访问的原始方式是检查 [`request.user.is_authenticated`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.is_authenticated)，然后要么重定向到登录页面：

```python
from django.conf import settings
from django.shortcuts import redirect

def my_view(request):
    if not request.user.is_authenticated:
        return redirect(f"{settings.LOGIN_URL}?next={request.path}")
    # ...
```

……要么显示一条错误消息：

```python
from django.shortcuts import render

def my_view(request):
    if not request.user.is_authenticated:
        return render(request, "myapp/login_error.html")
    # ...
```

#### `login_required` 装饰器

**login_required(*redirect_field_name='next'*, *login_url=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/decorators.py#L72)**

作为一种捷径，你可以使用便捷的 [`login_required()`](#django.contrib.auth.decorators.login_required) 装饰器：

```python
from django.contrib.auth.decorators import login_required

@login_required
def my_view(request): ...
```

[`login_required()`](#django.contrib.auth.decorators.login_required) 做的是以下事情：

- 如果用户没有登录，则重定向到 [`settings.LOGIN_URL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LOGIN_URL)，并把当前的绝对路径放在查询字符串中传递。例如：`/accounts/login/?next=/polls/3/`。
- 如果用户已登录，则正常执行视图。视图代码可以放心地假定用户已登录。

默认情况下，用户在认证成功后应被重定向到的路径，会保存在一个名为 `"next"` 的查询字符串参数中。如果你希望为这个参数使用别的名字，[`login_required()`](#django.contrib.auth.decorators.login_required) 接受一个可选的 `redirect_field_name` 参数：

```python
from django.contrib.auth.decorators import login_required

@login_required(redirect_field_name="my_redirect_field")
def my_view(request): ...
```

注意，如果你给 `redirect_field_name` 提供了值，你很可能还需要自定义登录模板，因为保存重定向路径的模板上下文变量会以 `redirect_field_name` 的值作为键，而不是 `"next"`（默认值）。

[`login_required()`](#django.contrib.auth.decorators.login_required) 还接受一个可选的 `login_url` 参数。例如：

```python
from django.contrib.auth.decorators import login_required

@login_required(login_url="/accounts/login/")
def my_view(request): ...
```

注意，如果你不指定 `login_url` 参数，你需要确保 [`settings.LOGIN_URL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LOGIN_URL) 与你的登录视图正确关联。例如，使用默认值时，请把下面几行加到你的 URLconf 中：

```python
from django.contrib.auth import views as auth_views

path("accounts/login/", auth_views.LoginView.as_view()),
```

[`settings.LOGIN_URL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LOGIN_URL) 也接受视图函数名和[命名 URL 模式](../../http/urls/index.md#naming-url-patterns)。这让你可以在 URLconf 中自由地重新映射登录视图，而不必更新该配置。

> **备注**
>
> `login_required` 装饰器不会检查用户的 `is_active` 标志，但默认的 [`AUTHENTICATION_BACKENDS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-AUTHENTICATION_BACKENDS) 会拒绝非活跃用户。

> **参见**
>
> 如果你正在为 Django 的管理后台编写自定义视图（或者需要与内置视图相同的授权检查），你也许会发现 [`django.contrib.admin.views.decorators.staff_member_required()`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.views.decorators.staff_member_required) 装饰器是 `login_required()` 的一个有用替代品。

#### `LoginRequiredMixin` mixin

使用[基于类的视图](../../class-based-views/index.md)时，你可以通过 `LoginRequiredMixin` 获得与使用 `login_required` 相同的行为。这个 mixin 应当放在继承列表的最左边位置。

**class LoginRequiredMixin[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/mixins.py#L68)**

如果某个视图使用了这个 mixin，那么非认证用户的所有请求都会被重定向到登录页面，或者显示一个 HTTP 403 Forbidden 错误，取决于 [`raise_exception`](#django.contrib.auth.mixins.AccessMixin.raise_exception) 参数。

你可以设置 [`AccessMixin`](#django.contrib.auth.mixins.AccessMixin) 的任意参数来自定义对未授权用户的处理：

```python
from django.contrib.auth.mixins import LoginRequiredMixin

class MyView(LoginRequiredMixin, View):
    login_url = "/login/"
    redirect_field_name = "redirect_to"
```

> **备注**
>
> 就像 `login_required` 装饰器一样，这个 mixin 不会检查用户的 `is_active` 标志，但默认的 [`AUTHENTICATION_BACKENDS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-AUTHENTICATION_BACKENDS) 会拒绝非活跃用户。

#### `login_not_required` 装饰器

当安装了 [`LoginRequiredMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.contrib.auth.middleware.LoginRequiredMiddleware) 时，所有视图默认都要求认证。有些视图，例如登录视图，可能需要禁用这一行为。

**login_not_required()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/decorators.py#L89)**

允许未认证的请求访问该视图，即使已安装 [`LoginRequiredMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.contrib.auth.middleware.LoginRequiredMiddleware)。

#### 限制通过测试的已登录用户的访问

要根据特定权限或其它某种测试来限制访问，你基本上要做与上一节所述相同的事。

你可以直接在视图中对 [`request.user`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest.user) 运行你的测试。例如，下面这个视图会检查用户的邮箱是否属于期望的域名，如果不是就重定向到登录页面：

```python
from django.shortcuts import redirect

def my_view(request):
    if not request.user.email.endswith("@example.com"):
        return redirect("/login/?next=%s" % request.path)
    # ...
```

**user_passes_test(*test_func*, *login_url=None*, *redirect_field_name='next'*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/decorators.py#L13)**

作为一种捷径，你可以使用便捷的 `user_passes_test` 装饰器，它会在可调用对象返回 `False` 时执行重定向：

```python
from django.contrib.auth.decorators import user_passes_test

def email_check(user):
    return user.email.endswith("@example.com")

@user_passes_test(email_check)
def my_view(request): ...
```

[`user_passes_test()`](#django.contrib.auth.decorators.user_passes_test) 接受一个必需参数：一个可调用对象，它接受一个 [`User`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User) 对象，并在允许该用户查看页面时返回 `True`。注意，[`user_passes_test()`](#django.contrib.auth.decorators.user_passes_test) 不会自动检查 [`User`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User) 是否为匿名。

[`user_passes_test()`](#django.contrib.auth.decorators.user_passes_test) 接受两个可选参数：

**`login_url`**

让你指定未通过测试的用户将被重定向到的 URL。它可以是一个登录页面，如果你不指定，则默认为 [`settings.LOGIN_URL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LOGIN_URL)。

**`redirect_field_name`**

与 [`login_required()`](#django.contrib.auth.decorators.login_required) 相同。把它设为 `None` 会从 URL 中移除它，如果你把未通过测试的用户重定向到一个没有“下一页”的非登录页面，你可能会想这么做。

例如：

```python
@user_passes_test(email_check, login_url="/login/")
def my_view(request): ...
```

**class UserPassesTestMixin[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/mixins.py#L113)**

使用[基于类的视图](../../class-based-views/index.md)时，你可以用 `UserPassesTestMixin` 来做这件事。

**test_func()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/mixins.py#L119)**

你必须覆盖类的 `test_func()` 方法来提供所执行的测试。此外，你可以设置 [`AccessMixin`](#django.contrib.auth.mixins.AccessMixin) 的任意参数来自定义对未授权用户的处理：

```python
from django.contrib.auth.mixins import UserPassesTestMixin

class MyView(UserPassesTestMixin, View):
    def test_func(self):
        return self.request.user.email.endswith("@example.com")
```

**get_test_func()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/mixins.py#L126)**

你也可以覆盖 `get_test_func()` 方法，让这个 mixin 用它检查时使用另一个名字的函数（而不是 [`test_func()`](#django.contrib.auth.mixins.UserPassesTestMixin.test_func)）。

> **叠加使用 `UserPassesTestMixin`**
>
> 由于 `UserPassesTestMixin` 的实现方式，你不能在继承列表中叠加使用它们。下面这样做*不*可行：
>
> ```python
> class TestMixin1(UserPassesTestMixin):
>     def test_func(self):
>         return self.request.user.email.endswith("@example.com")
>
>
> class TestMixin2(UserPassesTestMixin):
>     def test_func(self):
>         return self.request.user.username.startswith("django")
>
>
> class MyView(TestMixin1, TestMixin2, View): ...
> ```
>
> 如果 `TestMixin1` 会调用 `super()` 并把结果纳入考虑，那么 `TestMixin1` 就再也不能单独使用了。

#### `permission_required` 装饰器

**permission_required(*perm*, *login_url=None*, *raise_exception=False*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/decorators.py#L97)**

检查用户是否拥有某项特定权限是一项相对常见的任务。为此，Django 为这种情况提供了一个捷径：[`permission_required()`](#django.contrib.auth.decorators.permission_required) 装饰器：

```python
from django.contrib.auth.decorators import permission_required

@permission_required("polls.add_choice")
def my_view(request): ...
```

和 [`has_perm()`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.has_perm) 方法一样，权限名称的形式为 `"<app label>.<permission codename>"`（也就是说，`polls` 应用中某个模型上的权限写为 `polls.add_choice`）。

这个装饰器也可以接受一个权限的可迭代对象，这种情况下用户必须拥有其中所有权限才能访问该视图。

注意，[`permission_required()`](#django.contrib.auth.decorators.permission_required) 还接受一个可选的 `login_url` 参数：

```python
from django.contrib.auth.decorators import permission_required

@permission_required("polls.add_choice", login_url="/loginpage/")
def my_view(request): ...
```

和在 [`login_required()`](#django.contrib.auth.decorators.login_required) 装饰器中一样，`login_url` 默认为 [`settings.LOGIN_URL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LOGIN_URL)。

如果给出了 `raise_exception` 参数，装饰器会抛出 [`PermissionDenied`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.core.exceptions.PermissionDenied)，从而触发[403（HTTP Forbidden）视图](https://docs.djangoproject.com/en/6.1/ref/views/#http-forbidden-view)，而不是重定向到登录页面。

如果你想使用 `raise_exception`，同时又想给用户一个先登录的机会，可以再加上 [`login_required()`](#django.contrib.auth.decorators.login_required) 装饰器：

```python
from django.contrib.auth.decorators import login_required, permission_required

@login_required
@permission_required("polls.add_choice", raise_exception=True)
def my_view(request): ...
```

当 [`LoginView`](#django.contrib.auth.views.LoginView) 的 `redirect_authenticated_user=True` 而已登录用户并不具备所有必需权限时，这还能避免重定向循环。

#### `PermissionRequiredMixin` mixin

要对[基于类的视图](https://docs.djangoproject.com/en/6.1/ref/class-based-views/)应用权限检查，你可以使用 `PermissionRequiredMixin`：

**class PermissionRequiredMixin[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/mixins.py#L77)**

这个 mixin 和 `permission_required` 装饰器一样，会检查访问视图的用户是否拥有所有给定权限。你应当用 `permission_required` 参数指定权限（或权限的可迭代对象）：

```python
from django.contrib.auth.mixins import PermissionRequiredMixin

class MyView(PermissionRequiredMixin, View):
    permission_required = "polls.add_choice"
    # Or multiple of permissions:
    permission_required = ["polls.view_choice", "polls.change_choice"]
```

你可以设置 [`AccessMixin`](#django.contrib.auth.mixins.AccessMixin) 的任意参数来自定义对未授权用户的处理。

你还可以覆盖这些方法：

**get_permission_required()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/mixins.py#L82)**

返回该 mixin 所使用的权限名称可迭代对象。默认为 `permission_required` 属性，必要时会转换为元组。

**has_permission()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/mixins.py#L100)**

返回一个布尔值，表示当前用户是否有权执行该视图。默认情况下，它会以 [`get_permission_required()`](#django.contrib.auth.mixins.PermissionRequiredMixin.get_permission_required) 返回的权限列表调用 [`has_perms()`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.has_perms)，并返回其结果。

### 在基于类的视图中重定向未授权请求

为了简化[基于类的视图](https://docs.djangoproject.com/en/6.1/ref/class-based-views/)中的访问限制处理，可以用 `AccessMixin` 来配置视图在访问被拒绝时的行为。已认证用户在访问被拒绝时会收到 HTTP 403 Forbidden 响应。匿名用户则会被重定向到登录页面，或根据 [`raise_exception`](#django.contrib.auth.mixins.AccessMixin.raise_exception) 属性显示一个 HTTP 403 Forbidden 响应。

**class AccessMixin[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/mixins.py#L10)**

**login_url**

[`get_login_url()`](#django.contrib.auth.mixins.AccessMixin.get_login_url) 的默认返回值。默认为 `None`，此时 [`get_login_url()`](#django.contrib.auth.mixins.AccessMixin.get_login_url) 会回退到 [`settings.LOGIN_URL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LOGIN_URL)。

**permission_denied_message**

[`get_permission_denied_message()`](#django.contrib.auth.mixins.AccessMixin.get_permission_denied_message) 的默认返回值。默认为空字符串。

**redirect_field_name**

[`get_redirect_field_name()`](#django.contrib.auth.mixins.AccessMixin.get_redirect_field_name) 的默认返回值。默认为 `"next"`。

**raise_exception**

如果该属性被设为 `True`，当条件不满足时会抛出一个 [`PermissionDenied`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.core.exceptions.PermissionDenied) 异常。当为 `False`（默认值）时，匿名用户会被重定向到登录页面。

**get_login_url()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/mixins.py#L21)**

返回未通过测试的用户将被重定向到的 URL。如果设置了 [`login_url`](#django.contrib.auth.mixins.AccessMixin.login_url) 则返回它，否则返回 [`settings.LOGIN_URL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LOGIN_URL)。

**get_permission_denied_message()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/mixins.py#L34)**

当 [`raise_exception`](#django.contrib.auth.mixins.AccessMixin.raise_exception) 为 `True` 时，该方法可用于控制传给错误处理器、用于向用户显示的错误消息。默认返回 [`permission_denied_message`](#django.contrib.auth.mixins.AccessMixin.permission_denied_message) 属性。

**get_redirect_field_name()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/mixins.py#L41)**

返回查询参数的名字，该参数将包含用户在成功登录后应被重定向到的 URL。如果你把它设为 `None`，就不会添加查询参数。默认返回 [`redirect_field_name`](#django.contrib.auth.mixins.AccessMixin.redirect_field_name) 属性。

**handle_no_permission()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/mixins.py#L47)**

根据 `raise_exception` 的值，该方法要么抛出一个 [`PermissionDenied`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.core.exceptions.PermissionDenied) 异常，要么把用户重定向到 `login_url`，并在设置了 `redirect_field_name` 时视情况把它包含进去。

#### 修改密码时使会话失效

如果你的 [`AUTH_USER_MODEL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-AUTH_USER_MODEL) 继承自 [`AbstractBaseUser`](../customizing/index.md#django.contrib.auth.models.AbstractBaseUser)，或者实现了自己的 [`get_session_auth_hash()`](../customizing/index.md#django.contrib.auth.models.AbstractBaseUser.get_session_auth_hash) 方法，那么已认证的会话中会包含该函数返回的哈希值。在 [`AbstractBaseUser`](../customizing/index.md#django.contrib.auth.models.AbstractBaseUser) 的情况下，这是密码字段的 HMAC。Django 会在每个请求中校验会话中的哈希与请求期间计算出的哈希是否一致。这允许用户通过修改自己的密码来登出所有会话。

Django 内置的默认修改密码视图，即 [`PasswordChangeView`](#django.contrib.auth.views.PasswordChangeView) 和 [`django.contrib.auth`](../index.md#module-django.contrib.auth) 管理后台中的 `user_change_password` 视图，会用新的密码哈希更新会话，这样用户修改自己的密码时就不会把自己登出。如果你有自定义的修改密码视图并希望获得类似行为，请使用 [`update_session_auth_hash()`](#django.contrib.auth.update_session_auth_hash) 函数。

**update_session_auth_hash(*request*, *user*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/__init__.py#L370)**

**aupdate_session_auth_hash(*request*, *user*)**

*异步版本*：`aupdate_session_auth_hash()`

该函数接受当前请求和更新后的用户对象（新的会话哈希将由此派生），并相应地更新会话哈希。它还会轮换会话键，使被盗的会话 cookie 失效。

用法示例：

```python
from django.contrib.auth import update_session_auth_hash

def password_change(request):
    if request.method == "POST":
        form = PasswordChangeForm(user=request.user, data=request.POST)
        if form.is_valid():
            form.save()
            update_session_auth_hash(request, form.user)
    else:
        ...
```

> **备注**
>
> 由于 [`get_session_auth_hash()`](../customizing/index.md#django.contrib.auth.models.AbstractBaseUser.get_session_auth_hash) 基于 [`SECRET_KEY`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECRET_KEY)，在更新站点以使用新的密钥时，必须轮换密钥值，以免使已有会话失效。详情参见 [`SECRET_KEY_FALLBACKS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SECRET_KEY_FALLBACKS)。

### 认证视图

Django 提供了若干视图，你可以用它们来处理登录、登出和密码管理。这些视图使用了[内置认证表单](#built-in-auth-forms)，但你也可以传入自己的表单。

Django 没有为认证视图提供默认模板。你应当为自己想用的视图创建模板。模板上下文在各视图的文档中都有说明，参见[全部认证视图](#all-authentication-views)。

#### 使用视图

在你的项目中有多种实现这些视图的方法。最简单的方式是把 `django.contrib.auth.urls` 提供的 URLconf 包含进你自己的 URLconf 中，例如：

```python
urlpatterns = [
    path("accounts/", include("django.contrib.auth.urls")),
]
```

这会包含以下 URL 模式：

```text
accounts/login/ [name='login']
accounts/logout/ [name='logout']
accounts/password_change/ [name='password_change']
accounts/password_change/done/ [name='password_change_done']
accounts/password_reset/ [name='password_reset']
accounts/password_reset/done/ [name='password_reset_done']
accounts/reset/<uidb64>/<token>/ [name='password_reset_confirm']
accounts/reset/done/ [name='password_reset_complete']
```

这些视图提供了 URL 名称以便引用。使用命名 URL 模式的细节参见 [URL 文档](../../http/urls/index.md)。

如果你想对自己的 URL 有更多控制，可以在 URLconf 中引用特定的视图：

```python
from django.contrib.auth import views as auth_views

urlpatterns = [
    path("change-password/", auth_views.PasswordChangeView.as_view()),
]
```

这些视图都有可选参数，你可以用它们改变视图的行为。例如，如果你想改变某个视图使用的模板名，可以提供 `template_name` 参数。一种做法是在 URLconf 中提供关键字参数，它们会被传给视图。例如：

```python
urlpatterns = [
    path(
        "change-password/",
        auth_views.PasswordChangeView.as_view(template_name="change-password.html"),
    ),
]
```

所有视图都是[基于类的](../../class-based-views/index.md)，这让你可以通过派生子类轻松自定义它们。

#### 全部认证视图

这是 `django.contrib.auth` 提供的所有视图的列表。实现细节参见[使用视图](#using-the-views)。

**class LoginView[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/views.py#L77)**

**URL 名称：** `login`

使用命名 URL 模式的细节参见 [URL 文档](../../http/urls/index.md)。

**方法与属性**

**template_name**

用于显示登录用户所用视图的模板名。默认为 `registration/login.html`。

**next_page**

登录后重定向到的 URL。默认为 [`LOGIN_REDIRECT_URL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LOGIN_REDIRECT_URL)。

**redirect_field_name**

包含登录后重定向到的 URL 的 `GET` 字段名。默认为 `next`。如果传入了给定的 `GET` 参数，它会覆盖 [`get_default_redirect_url()`](#django.contrib.auth.views.LoginView.get_default_redirect_url) 的 URL。

**authentication_form**

用于认证的可调用对象（通常是一个表单类）。默认为 [`AuthenticationForm`](#django.contrib.auth.forms.AuthenticationForm)。

**extra_context**

一个上下文字典，它会被添加到传给模板的默认上下文数据中。

**redirect_authenticated_user**

一个布尔值，控制访问登录页面的已认证用户是否会被重定向，就像他们刚刚成功登录一样。默认为 `False`。

> **警告**
>
> 如果你启用了 `redirect_authenticated_user`，其它网站就可以通过请求指向你站点上图片文件的重定向 URL，来判断它们的访客在你的站点上是否已认证。要避免这种“[社交媒体指纹识别](https://robinlinus.github.io/socialmedia-leak/)”的信息泄露，请把所有图片和 favicon 托管在单独的域名上。
>
> 启用 `redirect_authenticated_user` 还可能导致重定向循环，当使用 [`permission_required()`](#django.contrib.auth.decorators.permission_required) 装饰器时，除非使用了 `raise_exception` 参数。

**success_url_allowed_hosts**

一个主机 [`set`](https://docs.python.org/3/builtins/stdtypes.html#set)，除 [`request.get_host()`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest.get_host) 之外，其中的主机在登录后重定向时是安全的。默认为空 [`set`](https://docs.python.org/3/builtins/stdtypes.html#set)。

**get_default_redirect_url()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/views.py#L99)**

返回登录后重定向到的 URL。默认实现会在设置了 [`next_page`](#django.contrib.auth.views.LoginView.next_page) 时解析并返回它，否则返回 [`LOGIN_REDIRECT_URL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LOGIN_REDIRECT_URL)。

`LoginView` 所做的事情如下：

- 如果通过 `GET` 调用，它会显示一个登录表单，该表单向同一个 URL 发送 POST 请求。稍后会详细说明。
- 如果通过 `POST` 调用并带有用户提交的凭据，它会尝试让用户登录。如果登录成功，视图会重定向到 `next` 中指定的 URL。如果没有提供 `next`，则重定向到 [`settings.LOGIN_REDIRECT_URL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LOGIN_REDIRECT_URL)（默认为 `/accounts/profile/`）。如果登录失败，它会重新显示登录表单。

提供登录模板（默认名为 `registration/login.html`）的 HTML 是你的责任。这个模板会收到四个模板上下文变量：

- `form`：一个表示 [`AuthenticationForm`](#django.contrib.auth.forms.AuthenticationForm) 的 [`Form`](https://docs.djangoproject.com/en/6.1/ref/forms/api/#django.forms.Form) 对象。
- `next`：登录成功后重定向到的 URL。它也可能包含查询字符串。
- `site`：根据 [`SITE_ID`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SITE_ID) 配置得到的当前 [`Site`](https://docs.djangoproject.com/en/6.1/ref/contrib/sites/#django.contrib.sites.models.Site)。如果你没有安装站点框架，它会被设为一个 [`RequestSite`](https://docs.djangoproject.com/en/6.1/ref/contrib/sites/#django.contrib.sites.requests.RequestSite) 实例，该实例从当前 [`HttpRequest`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest) 推导出站点名和域名。
- `site_name`：`site.name` 的别名。如果你没有安装站点框架，它会被设为 [`request.META['SERVER_NAME']`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest.META) 的值。关于站点的更多内容，参见[“sites”框架](https://docs.djangoproject.com/en/6.1/ref/contrib/sites/)。

如果你不想把模板称为 `registration/login.html`，可以在 URLconf 中通过传给 `as_view` 方法的额外参数提供 `template_name` 参数。例如，下面这行 URLconf 会改用 `myapp/login.html`：

```python
path("accounts/login/", auth_views.LoginView.as_view(template_name="myapp/login.html")),
```

你还可以用 `redirect_field_name` 指定包含登录后重定向到的 URL 的 `GET` 字段名。默认情况下，该字段名为 `next`。

下面是一个示例 `registration/login.html` 模板，你可以把它作为起点。它假定你有一个定义了 `content` 块的 `base.html` 模板：

```html+django
{% extends "base.html" %}

{% block content %}

{% if form.errors %}
<p>Your username and password didn't match. Please try again.</p>
{% endif %}

{% if next %}
    {% if user.is_authenticated %}
    <p>Your account doesn't have access to this page. To proceed,
    please login with an account that has access.</p>
    {% else %}
    <p>Please login to see this page.</p>
    {% endif %}
{% endif %}

<form method="post" action="{% url 'login' %}">
{% csrf_token %}
<table>
<tr>
    <td>{{ form.username.label_tag }}</td>
    <td>{{ form.username }}</td>
</tr>
<tr>
    <td>{{ form.password.label_tag }}</td>
    <td>{{ form.password }}</td>
</tr>
</table>

<input type="submit" value="login">
<input type="hidden" name="next" value="{{ next }}">
</form>

{# Assumes you set up the password_reset view in your URLconf #}
<p><a href="{% url 'password_reset' %}">Lost password?</a></p>

{% endblock %}
```

如果你自定义了认证（参见[自定义认证](../customizing/index.md)），可以通过设置 `authentication_form` 属性来使用自定义认证表单。该表单必须在其 `__init__()` 方法中接受一个 `request` 关键字参数，并提供一个 `get_user()` 方法，返回认证后的用户对象（这个方法只会在表单校验成功之后被调用）。

**class LogoutView[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/views.py#L134)**

在 `POST` 请求时让用户登出。

**URL 名称：** `logout`

**属性：**

**next_page**

登出后重定向到的 URL。默认为 [`LOGOUT_REDIRECT_URL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LOGOUT_REDIRECT_URL)。

**template_name**

在让用户登出之后显示的模板的完整名称。默认为 `registration/logged_out.html`。

**redirect_field_name**

包含登出后重定向到的 URL 的 `GET` 字段名。默认为 `'next'`。如果传入了给定的 `GET` 参数，它会覆盖 [`next_page`](#django.contrib.auth.views.LogoutView.next_page) 的 URL。

**extra_context**

一个上下文字典，它会被添加到传给模板的默认上下文数据中。

**success_url_allowed_hosts**

一个主机 [`set`](https://docs.python.org/3/builtins/stdtypes.html#set)，除 [`request.get_host()`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest.get_host) 之外，其中的主机在登出后重定向时是安全的。默认为空 [`set`](https://docs.python.org/3/builtins/stdtypes.html#set)。

**模板上下文：**

- `title`：字符串“Logged out”，已本地化。
- `site`：根据 [`SITE_ID`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-SITE_ID) 配置得到的当前 [`Site`](https://docs.djangoproject.com/en/6.1/ref/contrib/sites/#django.contrib.sites.models.Site)。如果你没有安装站点框架，它会被设为一个 [`RequestSite`](https://docs.djangoproject.com/en/6.1/ref/contrib/sites/#django.contrib.sites.requests.RequestSite) 实例，该实例从当前 [`HttpRequest`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest) 推导出站点名和域名。
- `site_name`：`site.name` 的别名。如果你没有安装站点框架，它会被设为 [`request.META['SERVER_NAME']`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest.META) 的值。关于站点的更多内容，参见[“sites”框架](https://docs.djangoproject.com/en/6.1/ref/contrib/sites/)。

**logout_then_login(*request*, *login_url=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/views.py#L176)**

在 `POST` 请求时让用户登出，然后重定向到登录页面。

**URL 名称：** 未提供默认 URL

**可选参数：**

- `login_url`：要重定向到的登录页面的 URL。如果未提供，默认为 [`settings.LOGIN_URL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LOGIN_URL)。

**class PasswordChangeView[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/views.py#L357)**

**URL 名称：** `password_change`

允许用户修改自己的密码。

**属性：**

**template_name**

用于显示修改密码表单的模板的完整名称。如果未提供，默认为 `registration/password_change_form.html`。

**success_url**

成功修改密码后重定向到的 URL。默认为 `'password_change_done'`。

**form_class**

一个自定义的“修改密码”表单，它必须接受一个 `user` 关键字参数。该表单负责实际修改用户的密码。默认为 [`PasswordChangeForm`](#django.contrib.auth.forms.PasswordChangeForm)。

**extra_context**

一个上下文字典，它会被添加到传给模板的默认上下文数据中。

**模板上下文：**

- `form`：修改密码表单（见上面的 `form_class`）。

**class PasswordChangeDoneView[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/views.py#L377)**

**URL 名称：** `password_change_done`

用户修改密码之后显示的页面。

**属性：**

**template_name**

要使用的模板的完整名称。如果未提供，默认为 `registration/password_change_done.html`。

**extra_context**

一个上下文字典，它会被添加到传给模板的默认上下文数据中。

**class PasswordResetView[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/views.py#L219)**

**URL 名称：** `password_reset`

允许用户通过生成一个可用于重置密码的一次性链接，并把该链接发送到用户注册的邮箱地址，来重置自己的密码。

在满足以下条件时，这个视图会发送一封邮件：

- 所提供的邮箱地址在系统中存在。
- 请求的用户是活跃的（`User.is_active` 为 `True`）。
- 请求的用户有一个可用的密码。被标记为密码不可用的用户（参见 [`set_unusable_password()`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.set_unusable_password)）不允许请求密码重置，以防止在使用 LDAP 之类外部认证源时被滥用。

如果其中任何一个条件*不*满足，就不会发送邮件，但用户也不会收到任何错误消息。这可以防止信息泄露给潜在攻击者。如果你想在这种情况下提供错误消息，可以派生 [`PasswordResetForm`](#django.contrib.auth.forms.PasswordResetForm) 的子类并使用 `form_class` 属性。

> **备注**
>
> 请注意，发送邮件需要额外的时间，因此由于为存在的邮箱地址处理重置请求的耗时与为不存在的邮箱地址处理重置请求的耗时存在差异，你可能会受到邮箱地址枚举计时攻击。为减少这部分开销，你可以使用允许异步发送邮件的第三方包，例如 [django-mailer](https://pypi.org/project/django-mailer/)。

**属性：**

**template_name**

用于显示重置密码表单的模板的完整名称。如果未提供，默认为 `registration/password_reset_form.html`。

**form_class**

用于获取要为其重置密码的用户邮箱的表单。默认为 [`PasswordResetForm`](#django.contrib.auth.forms.PasswordResetForm)。

**email_template_name**

用于生成带有重置密码链接的邮件的模板的完整名称。如果未提供，默认为 `registration/password_reset_email.html`。

**subject_template_name**

用于生成带有重置密码链接的邮件主题的模板的完整名称。如果未提供，默认为 `registration/password_reset_subject.txt`。

**token_generator**

用于校验一次性链接的类的实例。它默认为 `default_token_generator`，即 `django.contrib.auth.tokens.PasswordResetTokenGenerator` 的一个实例。

**success_url**

成功请求重置密码后重定向到的 URL。默认为 `'password_reset_done'`。

**from_email**

一个合法的邮箱地址。默认情况下 Django 使用 [`DEFAULT_FROM_EMAIL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEFAULT_FROM_EMAIL)。

**extra_context**

一个上下文字典，它会被添加到传给模板的默认上下文数据中。

**html_email_template_name**

用于生成带有重置密码链接的 *text/html* 多部分邮件的模板的完整名称。默认情况下不发送 HTML 邮件。

**extra_email_context**

一个上下文字典，它会在邮件模板中可用。可以用它覆盖下面列出的默认模板上下文值，例如 `domain`。

**模板上下文：**

- `form`：用于重置用户密码的表单（见上面的 `form_class`）。

**邮件模板上下文：**

- `email`：`user.email` 的别名
- `user`：根据 `email` 表单字段得到的当前 [`User`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User)。只有活跃用户才能重置自己的密码（`User.is_active is True`）。
- `site_name`：`site.name` 的别名。如果你没有安装站点框架，它会被设为 [`request.META['SERVER_NAME']`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest.META) 的值。关于站点的更多内容，参见[“sites”框架](https://docs.djangoproject.com/en/6.1/ref/contrib/sites/)。
- `domain`：`site.domain` 的别名。如果你没有安装站点框架，它会被设为 `request.get_host()` 的值。
- `protocol`：http 或 https
- `uid`：以 base 64 编码的用户主键。
- `token`：用于校验重置链接是否有效的令牌。

示例 `registration/password_reset_email.html`（邮件正文模板）：

```html+django
Someone asked for password reset for email {{ email }}. Follow the link below:
{{ protocol}}://{{ domain }}{% url 'password_reset_confirm' uidb64=uid token=token %}
```

主题模板使用相同的模板上下文。主题必须是单行纯文本字符串。

**class PasswordResetDoneView[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/views.py#L250)**

**URL 名称：** `password_reset_done`

在把重置密码的链接通过邮件发给用户之后显示的页面。如果 [`PasswordResetView`](#django.contrib.auth.views.PasswordResetView) 没有显式设置 `success_url` URL，默认会调用这个视图。

> **备注**
>
> 如果所提供的邮箱地址在系统中不存在、用户是非活跃的，或者密码不可用，用户仍会被重定向到这个视图，但不会发送任何邮件。

**属性：**

**template_name**

要使用的模板的完整名称。如果未提供，默认为 `registration/password_reset_done.html`。

**extra_context**

一个上下文字典，它会被添加到传给模板的默认上下文数据中。

**class PasswordResetConfirmView[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/views.py#L258)**

**URL 名称：** `password_reset_confirm`

呈现一个用于输入新密码的表单。

**来自 URL 的关键字参数：**

- `uidb64`：以 base 64 编码的用户 id。
- `token`：用于校验密码是否有效的令牌。

**属性：**

**template_name**

用于显示确认密码重置视图的模板的完整名称。默认值为 `registration/password_reset_confirm.html`。

**token_generator**

用于校验密码的类的实例。它默认为 `default_token_generator`，即 `django.contrib.auth.tokens.PasswordResetTokenGenerator` 的一个实例。

**post_reset_login**

一个布尔值，表示在成功重置密码后是否应自动认证该用户。默认为 `False`。

**post_reset_login_backend**

当 `post_reset_login` 为 `True` 时，认证用户所使用的认证后端的点分路径。仅在你配置了多个 [`AUTHENTICATION_BACKENDS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-AUTHENTICATION_BACKENDS) 时才需要。默认为 `None`。

**form_class**

用于设置密码的表单。默认为 [`SetPasswordForm`](#django.contrib.auth.forms.SetPasswordForm)。

**success_url**

密码重置完成后重定向到的 URL。默认为 `'password_reset_complete'`。

**extra_context**

一个上下文字典，它会被添加到传给模板的默认上下文数据中。

**reset_url_token**

作为密码重置 URL 组成部分显示的令牌参数。默认为 `'set-password'`。

**模板上下文：**

- `form`：用于设置用户新密码的表单（见上面的 `form_class`）。
- `validlink`：布尔值，如果该链接（`uidb64` 和 `token` 的组合）有效或尚未被使用，则为 True。

**class PasswordResetCompleteView[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/views.py#L344)**

**URL 名称：** `password_reset_complete`

呈现一个告知用户密码已成功修改的视图。

**属性：**

**template_name**

用于显示该视图的模板的完整名称。默认为 `registration/password_reset_complete.html`。

**extra_context**

一个上下文字典，它会被添加到传给模板的默认上下文数据中。

### 辅助函数

**redirect_to_login(*next*, *login_url=None*, *redirect_field_name='next'*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/views.py#L184)**

重定向到登录页面，然后在成功登录后返回另一个 URL。

**必需参数：**

- `next`：成功登录后重定向到的 URL。

**可选参数：**

- `login_url`：要重定向到的登录页面的 URL。如果未提供，默认为 [`settings.LOGIN_URL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LOGIN_URL)。
- `redirect_field_name`：包含登录后重定向到的 URL 的 `GET` 字段名。如果传入了给定的 `GET` 参数，它会覆盖 `next`。

### 内置表单

如果你不想使用内置视图，又希望省去为这些功能编写表单的麻烦，认证系统提供了一些内置表单，它们位于 [`django.contrib.auth.forms`](#module-django.contrib.auth.forms)：

> **备注**
>
> 内置认证表单对它们所处理的用户模型做了某些假定。如果你使用的是[自定义用户模型](../customizing/index.md#auth-custom-user)，可能就需要为认证系统定义自己的表单。更多信息请参考关于[在自定义用户模型下使用内置认证表单](../customizing/index.md#custom-users-and-the-built-in-auth-forms)的文档。

**class AdminPasswordChangeForm[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/forms.py#L550)**

管理界面中用于修改用户密码的表单，包括设置不可用密码的能力（通过 [`set_unusable_password()`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.set_unusable_password)），这会阻止用户使用基于密码的认证登录。

把 `user` 作为第一个位置参数传入。

**class AdminUserCreationForm[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/forms.py#L592)**

管理界面中用于创建新用户的表单。它继承自 [`UserCreationForm`](#django.contrib.auth.forms.UserCreationForm)。

它包含一个额外的 `usable_password` 字段，默认启用。如果 `usable_password` 启用，它会校验 `password1` 和 `password2` 非空且相同，用 [`validate_password()`](../passwords/index.md#django.contrib.auth.password_validation.validate_password) 校验密码，并用 [`set_password()`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.set_password) 设置用户的密码。如果 `usable_password` 被禁用，就不做密码校验，并通过调用 [`set_unusable_password()`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.set_unusable_password) 为该用户禁用基于密码的认证。

**class AuthenticationForm[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/forms.py#L305)**

用于让用户登录的表单。

把 `request` 作为第一个位置参数传入，它会被保存在表单实例上，供子类使用。

**confirm_login_allowed(*user*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/forms.py#L359)**

默认情况下，`AuthenticationForm` 会拒绝 `is_active` 标志被设为 `False` 的用户。你可以用自定义策略覆盖这一行为，以决定哪些用户可以登录。做法是定义一个继承 `AuthenticationForm` 并覆盖 `confirm_login_allowed()` 方法的自定义表单。如果给定的用户不允许登录，该方法应当抛出 [`ValidationError`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.core.exceptions.ValidationError)。

例如，要允许所有用户登录，不论其是否“活跃”：

```python
from django.contrib.auth.forms import AuthenticationForm

class AuthenticationFormWithInactiveUsersOkay(AuthenticationForm):
    def confirm_login_allowed(self, user):
        pass
```

（在这种情况下，你还需要使用一个允许非活跃用户的认证后端，例如 [`AllowAllUsersModelBackend`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.backends.AllowAllUsersModelBackend)。）

或者只允许部分活跃用户登录：

```python
class PickyAuthenticationForm(AuthenticationForm):
    def confirm_login_allowed(self, user):
        if not user.is_active:
            raise ValidationError(
                _("This account is inactive."),
                code="inactive",
            )
        if user.username.startswith("b"):
            raise ValidationError(
                _("Sorry, accounts starting with 'b' aren't welcome here."),
                code="no_b_users",
            )
```

**class BaseUserCreationForm[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/forms.py#L213)**

用于创建新用户的 [`ModelForm`](../../forms/modelforms/index.md#django.forms.ModelForm)。如果你需要自定义用户创建表单，这是推荐的基类。

它有三个字段：`username`（来自用户模型）、`password1` 和 `password2`。它会校验 `password1` 和 `password2` 是否相同，用 [`validate_password()`](../passwords/index.md#django.contrib.auth.password_validation.validate_password) 校验密码，并用 [`set_password()`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.set_password) 设置用户的密码。

**class PasswordChangeForm[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/forms.py#L514)**

允许用户修改自己密码的表单。

**class PasswordResetForm[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/forms.py#L387)**

用于生成一次性密码重置链接并通过邮件发送的表单。

**send_mail(*subject_template_name*, *email_template_name*, *context*, *from_email*, *to_email*, *html_email_template_name=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/forms.py#L394)**

使用这些参数发送一个 `EmailMultiAlternatives`。可以覆盖它来自定义邮件发送给用户的方式。如果你选择覆盖这个方法，请注意处理发送邮件失败可能引发的异常。

**参数：**

- **subject_template_name** —— 主题模板。
- **email_template_name** —— 邮件正文模板。
- **context** —— 传给 `subject_template`、`email_template` 和 `html_email_template`（如果不是 `None`）的上下文。
- **from_email** —— 发送者的邮箱。
- **to_email** —— 请求者的邮箱。
- **html_email_template_name** —— HTML 正文的模板；默认为 `None`，此时发送纯文本邮件。

默认情况下，`save()` 会用与 [`PasswordResetView`](#django.contrib.auth.views.PasswordResetView) 传给其邮件上下文相同的变量填充 `context`。

**class SetPasswordForm[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/forms.py#L491)**

一个让用户无需输入旧密码即可修改自己密码的表单。

**class UserChangeForm[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/forms.py#L275)**

管理界面中用于修改用户信息和权限的表单。

**class UserCreationForm[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/forms.py#L254)**

继承自 [`BaseUserCreationForm`](#django.contrib.auth.forms.BaseUserCreationForm)。为帮助避免与相似用户名混淆，该表单不允许仅大小写不同的用户名。

### 模板中的认证数据

当你使用 [`RequestContext`](https://docs.djangoproject.com/en/6.1/ref/templates/api/#django.template.RequestContext) 时，当前登录的用户及其权限会在[模板上下文](https://docs.djangoproject.com/en/6.1/ref/templates/api/)中可用。

> **技术细节**
>
> 严格来说，这些变量只有在使用 [`RequestContext`](https://docs.djangoproject.com/en/6.1/ref/templates/api/#django.template.RequestContext) 并且启用了 `'django.contrib.auth.context_processors.auth'` 上下文处理器时才会在模板上下文中可用。它位于默认生成的配置文件中。更多内容参见 [RequestContext 文档](https://docs.djangoproject.com/en/6.1/ref/templates/api/#subclassing-context-requestcontext)。

#### 用户

渲染模板 [`RequestContext`](https://docs.djangoproject.com/en/6.1/ref/templates/api/#django.template.RequestContext) 时，当前登录的用户——要么是 [`User`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User) 实例，要么是 [`AnonymousUser`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.AnonymousUser) 实例——会保存在模板变量 `{{ user }}` 中：

```html+django
{% if user.is_authenticated %}
    <p>Welcome, {{ user.username }}. Thanks for logging in.</p>
{% else %}
    <p>Welcome, new user. Please log in.</p>
{% endif %}
```

如果没有使用 `RequestContext`，这个模板上下文变量就不可用。

#### 权限

当前登录用户的权限保存在模板变量 `{{ perms }}` 中。它是 `django.contrib.auth.context_processors.PermWrapper` 的实例，即一个对模板友好的权限代理对象。

把 `{{ perms }}` 的单层属性查找作为布尔值求值，等同于调用 [`User.has_module_perms()`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.has_module_perms)。例如，要检查已登录用户在 `foo` 应用中是否有任何权限：

```html+django
{% if perms.foo %}
```

把两层属性查找作为布尔值求值，等同于调用 [`User.has_perm()`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.has_perm)。例如，要检查已登录用户是否拥有 `foo.add_vote` 权限：

```html+django
{% if perms.foo.add_vote %}
```

下面是一个在模板中检查权限的更完整示例：

```html+django
{% if perms.foo %}
    <p>You have permission to do something in the foo app.</p>
    {% if perms.foo.add_vote %}
        <p>You can vote!</p>
    {% endif %}
    {% if perms.foo.add_driving %}
        <p>You can drive!</p>
    {% endif %}
{% else %}
    <p>You don't have permission to do anything in the foo app.</p>
{% endif %}
```

也可以通过 `{% if in %}` 语句来查找权限。例如：

```html+django
{% if 'foo' in perms %}
    {% if 'foo.add_vote' in perms %}
        <p>In lookup works, too.</p>
    {% endif %}
{% endif %}
```

## 在管理后台中管理用户

当 `django.contrib.admin` 和 `django.contrib.auth` 都安装好之后，管理后台提供了一种便捷的方式来查看和管理用户、组和权限。用户可以像任何 Django 模型一样被创建和删除。可以创建组，也可以把权限分配给用户或组。管理后台内对模型所做的用户编辑日志也会被保存并显示出来。

### 创建用户

你应该会在管理后台首页的 “Auth” 区域看到一个指向 “Users” 的链接。“Add user” 管理页面与标准管理页面不同，它要求你先选定用户名和密码，然后才允许你编辑该用户的其它字段。此外，在这个页面上，你也可以选定用户名并为该用户禁用基于密码的认证。

另外请注意：如果你希望某个用户账户能使用 Django 管理站点创建用户，你需要授予它添加用户*和*修改用户的权限（即 “Add user” 和 “Change user” 权限）。如果一个账户有添加用户的权限却没有修改用户的权限，那它就无法添加用户。为什么呢？因为如果你有添加用户的权限，你就有能力创建超级用户，而这些超级用户可以再反过来修改其他用户。所以作为一点安全措施，Django 要求同时具备添加*和*修改权限。

对于如何允许用户管理权限，要深思熟虑。如果你给一个非超级用户编辑用户的能力，这最终等同于给它超级用户身份，因为它将能够提升用户的权限，包括它自己的权限！

### 修改密码

用户密码不会在管理后台中显示（也不会存储在数据库里），但会显示[密码存储细节](../passwords/index.md)。在这些信息中还包含一个指向修改密码表单的链接，让管理员可以修改或清除用户密码。
