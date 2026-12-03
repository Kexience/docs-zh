---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/auth/
source_hash: sha256:49c359c124ac4b941182157a38d476ec76cd666316283c14d8b0bb9d453ffb50
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# `django.contrib.auth`

本文档提供 Django 认证系统各组成部分的 API 参考资料。关于这些组件的用法，或如何自定义认证与授权的更多细节，请参阅[认证主题指南](../../../topics/auth/index.md)。

## `User` 模型

**class models.User**

### 字段

**class models.User**

[`User`](#django.contrib.auth.models.User) 对象有以下字段：

**username**

必填。150 个字符或更少。用户名可以包含字母数字、`_`、`@`、`+`、`.` 和 `-` 字符。

`max_length` 对许多使用场景应该足够。如果你需要更长的长度，请使用[自定义用户模型](../../../topics/auth/customizing/index.md#specifying-custom-user-model)。

**first_name**

可选（[`blank=True`](../../models/fields/index.md#django.db.models.Field.blank)）。150 个字符或更少。

**last_name**

可选（[`blank=True`](../../models/fields/index.md#django.db.models.Field.blank)）。150 个字符或更少。

**email**

可选（[`blank=True`](../../models/fields/index.md#django.db.models.Field.blank)）。电子邮件地址。

**password**

必填。password 的哈希值及相关元数据。（Django 不存储原始的 password。）原始 password 可以任意长，并且可以包含任何字符。该字段中的元数据可以把 password 标记为不可用。参见 [password 文档](../../../topics/auth/passwords/index.md)。

**groups**

与 [`Group`](#django.contrib.auth.models.Group) 的多对多关系

**user_permissions**

与 [`Permission`](#django.contrib.auth.models.Permission) 的多对多关系

**is_staff**

布尔值。允许该用户访问管理站点。

**is_active**

布尔值。把该用户账号标记为活动状态。我们建议把这个标志设为 `False`，而不是删除账号。这样，如果你的应用对用户有外键，这些外键就不会断裂。

这并不一定控制用户能否登录。认证后端并不要求检查 `is_active` 标志，但默认后端（[`ModelBackend`](#django.contrib.auth.backends.ModelBackend)）和 [`RemoteUserBackend`](#django.contrib.auth.backends.RemoteUserBackend) 会检查。如果你希望允许非活动用户登录，可以使用 [`AllowAllUsersModelBackend`](#django.contrib.auth.backends.AllowAllUsersModelBackend) 或 [`AllowAllUsersRemoteUserBackend`](#django.contrib.auth.backends.AllowAllUsersRemoteUserBackend)。在这种情况下，你还需要自定义 [`LoginView`](../../../topics/auth/default/index.md#django.contrib.auth.views.LoginView) 使用的 [`AuthenticationForm`](../../../topics/auth/default/index.md#django.contrib.auth.forms.AuthenticationForm)，因为它会拒绝非活动用户。请注意，像 [`has_perm()`](#django.contrib.auth.models.User.has_perm) 这样的权限检查方法以及 Django 管理后台中的认证，对非活动用户都返回 `False`。

**is_superuser**

布尔值。把该用户视为拥有所有权限，而无需专门为其分配任何权限。

**last_login**

用户上次登录的日期时间。

**date_joined**

账号创建时的日期/时间。

### 属性

**class models.User**

**is_authenticated**

只读属性，始终为 `True`（而 `AnonymousUser.is_authenticated` 始终为 `False`）。这是判断用户是否已通过认证的一种方式。这并不意味着任何权限，也不会检查用户是否处于活动状态或拥有有效会话。尽管通常你会在 `request.user` 上检查该属性，以确认它是否已由 [`AuthenticationMiddleware`](../../middleware/index.md#django.contrib.auth.middleware.AuthenticationMiddleware) 填充（代表当前已登录的用户），但你应该知道，对任何 [`User`](#django.contrib.auth.models.User) 实例来说这个属性都是 `True`。

**is_anonymous**

只读属性，始终为 `False`。这是区分 [`User`](#django.contrib.auth.models.User) 和 [`AnonymousUser`](#django.contrib.auth.models.AnonymousUser) 对象的一种方式。一般来说，你应该优先使用 [`is_authenticated`](#django.contrib.auth.models.User.is_authenticated) 而不是这个属性。

### 方法

**class models.User**

**get_username()**

返回该用户的用户名。由于 `User` 模型可以被替换，你应该使用这个方法，而不是直接引用 username 属性。

**get_full_name()**

返回 [`first_name`](#django.contrib.auth.models.User.first_name) 加上 [`last_name`](#django.contrib.auth.models.User.last_name)，中间用一个空格分隔。

**get_short_name()**

返回 [`first_name`](#django.contrib.auth.models.User.first_name)。

**set_password(*raw_password*)**

把用户的 password 设为给定的原始字符串，并负责 password 的哈希处理。不会保存 [`User`](#django.contrib.auth.models.User) 对象。

当 `raw_password` 为 `None` 时，password 会被设为不可用的 password，就像使用了 [`set_unusable_password()`](#django.contrib.auth.models.User.set_unusable_password) 一样。

**check_password(*raw_password*)**

**acheck_password(*raw_password*)**

*异步版本*：`acheck_password()`

如果给定的原始字符串是该用户正确的 password，则返回 `True`。（它会负责在比较时进行 password 哈希处理。）

**set_unusable_password()**

通过更新 [`password`](#django.contrib.auth.models.User.password) 字段中的元数据，把用户标记为未设置 password。这与把 password 设为空字符串不同。对该用户调用 [`check_password()`](#django.contrib.auth.models.User.check_password) 将永远不会返回 `True`。不会保存 [`User`](#django.contrib.auth.models.User) 对象。

如果你的应用的认证是针对已有的外部来源（例如 LDAP 目录）进行的，你可能需要用到它。

> **密码重置限制**
>
> password 不可用的用户将无法通过 [`PasswordResetView`](../../../topics/auth/default/index.md#django.contrib.auth.views.PasswordResetView) 请求 password 重置邮件。

**has_usable_password()**

如果已对该用户调用过 [`set_unusable_password()`](#django.contrib.auth.models.User.set_unusable_password)，则返回 `False`。

**get_user_permissions(*obj=None*)**

**aget_user_permissions(*obj=None*)**

*异步版本*：`aget_user_permissions()`

返回该用户直接拥有的权限字符串集合。

如果传入了 `obj`，则只返回该特定对象的用户权限。

**get_group_permissions(*obj=None*)**

**aget_group_permissions(*obj=None*)**

*异步版本*：`aget_group_permissions()`

返回该用户通过其所属组拥有的权限字符串集合。

如果传入了 `obj`，则只返回该特定对象的组权限。

**get_all_permissions(*obj=None*)**

**aget_all_permissions(*obj=None*)**

*异步版本*：`aget_all_permissions()`

返回该用户拥有的权限字符串集合，既包括通过组获得的，也包括用户自身的权限。

如果传入了 `obj`，则只返回该特定对象的权限。

**has_perm(*perm*, *obj=None*)**

**ahas_perm(*perm*, *obj=None*)**

*异步版本*：`ahas_perm()`

如果用户拥有指定的权限，则返回 `True`，其中 perm 的格式为 `"<app label>.<permission codename>"`。（参见[权限](../../../topics/auth/default/index.md#topic-authorization)文档）。如果用户处于非活动状态，该方法始终返回 `False`。对于活动的超级用户，该方法始终返回 `True`。

如果传入了 `obj`，该方法检查的就不是模型的权限，而是这个特定对象的权限。

**has_perms(*perm_list*, *obj=None*)**

**ahas_perms(*perm_list*, *obj=None*)**

*异步版本*：`ahas_perms()`

如果用户拥有指定的每一项权限，则返回 `True`，其中每个 perm 的格式为 `"<app label>.<permission codename>"`。如果用户处于非活动状态，该方法始终返回 `False`。对于活动的超级用户，该方法始终返回 `True`。

如果传入了 `obj`，该方法检查的就不是模型的权限，而是这个特定对象的权限。

**has_module_perms(*package_name*)**

**ahas_module_perms(*package_name*)**

*异步版本*：`ahas_module_perms()`

如果用户在给定包（Django 应用标签）中拥有任何权限，则返回 `True`。如果用户处于非活动状态，该方法始终返回 `False`。对于活动的超级用户，该方法始终返回 `True`。

**email_user(*subject*, *message*, *from_email=None*, ***kwargs*)**

向该用户发送电子邮件。如果 `from_email` 为 `None`，Django 会使用 [`DEFAULT_FROM_EMAIL`](../../settings/index.md#std-setting-DEFAULT_FROM_EMAIL)。任何 `**kwargs` 都会传给底层的 [`send_mail()`](../../../topics/email/index.md#django.core.mail.send_mail) 调用。

### 管理器方法

**class models.UserManager**

[`User`](#django.contrib.auth.models.User) 模型有一个自定义管理器，除 [`BaseUserManager`](../../../topics/auth/customizing/index.md#django.contrib.auth.models.BaseUserManager) 提供的方法之外，它还有以下辅助方法：

**create_user(*username*, *email=None*, *password=None*, ***extra_fields*)**

**acreate_user(*username*, *email=None*, *password=None*, ***extra_fields*)**

*异步版本*：`acreate_user()`

创建、保存并返回一个 [`User`](#django.contrib.auth.models.User)。

[`username`](#django.contrib.auth.models.User.username) 和 [`password`](#django.contrib.auth.models.User.password) 按给定值设置。[`email`](#django.contrib.auth.models.User.email) 的域名部分会自动转换为小写，返回的 [`User`](#django.contrib.auth.models.User) 对象的 [`is_active`](#django.contrib.auth.models.User.is_active) 会被设为 `True`。

如果未提供 password，将调用 [`set_unusable_password()`](#django.contrib.auth.models.User.set_unusable_password)。

如果未提供邮箱，[`email`](#django.contrib.auth.models.User.email) 会被设为空字符串。

`extra_fields` 关键字参数会传给 [`User`](#django.contrib.auth.models.User) 的 `__init__` 方法，以便在[自定义用户模型](../../../topics/auth/customizing/index.md#auth-custom-user)上设置任意字段。

用法示例请参阅[创建用户](../../../topics/auth/default/index.md#topics-auth-creating-users)。

**create_superuser(*username*, *email=None*, *password=None*, ***extra_fields*)**

**acreate_superuser(*username*, *email=None*, *password=None*, ***extra_fields*)**

*异步版本*：`acreate_superuser()`

与 [`create_user()`](#django.contrib.auth.models.UserManager.create_user) 相同，但会把 [`is_staff`](#django.contrib.auth.models.User.is_staff) 和 [`is_superuser`](#django.contrib.auth.models.User.is_superuser) 设为 `True`。

**with_perm(*perm*, *is_active=True*, *include_superusers=True*, *backend=None*, *obj=None*)**

返回拥有给定权限 `perm` 的用户，`perm` 可以是 `"<app label>.<permission codename>"` 格式，也可以是 [`Permission`](#django.contrib.auth.models.Permission) 实例。如果找不到拥有 `perm` 的用户，则返回空查询集。

如果 `is_active` 为 `True`（默认值），只返回活动用户；如果为 `False`，只返回非活动用户。使用 `None` 则返回所有用户，不考虑活动状态。

如果 `include_superusers` 为 `True`（默认值），结果将包含超级用户。

如果传入了 `backend` 且它定义在 [`AUTHENTICATION_BACKENDS`](../../settings/index.md#std-setting-AUTHENTICATION_BACKENDS) 中，那么该方法会使用它。否则，如果 [`AUTHENTICATION_BACKENDS`](../../settings/index.md#std-setting-AUTHENTICATION_BACKENDS) 中只有一个后端，则使用该 `backend`，否则抛出异常。

## `AnonymousUser` 对象

**class models.AnonymousUser**

[`django.contrib.auth.models.AnonymousUser`](#django.contrib.auth.models.AnonymousUser) 是一个实现了 [`django.contrib.auth.models.User`](#django.contrib.auth.models.User) 接口的类，区别如下：

- [id](../../../topics/db/models/index.md#automatic-primary-key-fields) 始终为 `None`。
- [`username`](#django.contrib.auth.models.User.username) 始终为空字符串。
- [`get_username()`](#django.contrib.auth.models.User.get_username) 始终返回空字符串。
- [`is_anonymous`](#django.contrib.auth.models.User.is_anonymous) 为 `True` 而不是 `False`。
- [`is_authenticated`](#django.contrib.auth.models.User.is_authenticated) 为 `False` 而不是 `True`。
- [`is_staff`](#django.contrib.auth.models.User.is_staff) 和 [`is_superuser`](#django.contrib.auth.models.User.is_superuser) 始终为 `False`。
- [`is_active`](#django.contrib.auth.models.User.is_active) 始终为 `False`。
- [`groups`](#django.contrib.auth.models.User.groups) 和 [`user_permissions`](#django.contrib.auth.models.User.user_permissions) 始终为空。
- [`set_password()`](#django.contrib.auth.models.User.set_password)、[`check_password()`](#django.contrib.auth.models.User.check_password)、[`save()`](../../models/instances/index.md#django.db.models.Model.save) 和 [`delete()`](../../models/instances/index.md#django.db.models.Model.delete) 会抛出 [`NotImplementedError`](https://docs.python.org/3/builtins/exceptions.html#NotImplementedError)。

实际上，你大概不需要自己使用 [`AnonymousUser`](#django.contrib.auth.models.AnonymousUser) 对象，但 Web 请求会用到它们，下一节会解释。

## `Permission` 模型

**class models.Permission**

### 字段

[`Permission`](#django.contrib.auth.models.Permission) 对象有以下字段：

**class models.Permission**

**name**

必填。255 个字符或更少。例如：`'Can vote'`。

**content_type**

必填。指向 [`ContentType`](../contenttypes/index.md#django.contrib.contenttypes.models.ContentType) 模型的外键。

**codename**

必填。100 个字符或更少。例如：`'can_vote'`。

### 方法

[`Permission`](#django.contrib.auth.models.Permission) 对象与任何其他 [Django 模型](../../models/instances/index.md)一样，具有标准的数据访问方法。

**class models.Permission**

**user_perm_str**

Django 6.1 中的新功能。

返回用于 [`has_perm`](#django.contrib.auth.models.User.has_perm) 的字符串表示。

## `Group` 模型

**class models.Group**

### 字段

[`Group`](#django.contrib.auth.models.Group) 对象有以下字段：

**class models.Group**

**name**

必填。150 个字符或更少。允许任何字符。例如：`'Awesome Users'`。

**permissions**

指向 [`Permission`](#django.contrib.auth.models.Permission) 的多对多字段：

```python
group.permissions.set([permission_list])
group.permissions.add(permission, permission, ...)
group.permissions.remove(permission, permission, ...)
group.permissions.clear()
```

## 校验器

**class validators.ASCIIUsernameValidator**

一个字段校验器，除 `@`、`.`、`+`、`-` 和 `_` 之外，只允许 ASCII 字母和数字。

**class validators.UnicodeUsernameValidator**

一个字段校验器，除 `@`、`.`、`+`、`-` 和 `_` 之外，允许 Unicode 字符。是 `User.username` 的默认校验器。

## 登录与登出信号

认证框架使用以下[信号](../../../topics/signals/index.md)，可在用户登录或登出时用于通知。

**user_logged_in**

当用户成功登录时发送。

随该信号发送的参数：

**`sender`**

刚刚登录的用户的类。

**`request`**

当前的 [`HttpRequest`](../../request-response/index.md#django.http.HttpRequest) 实例。

**`user`**

刚刚登录的用户实例。

**user_logged_out**

当调用登出方法时发送。

**`sender`**

同上：刚刚登出的用户的类；如果用户未通过认证，则为 `None`。

**`request`**

当前的 [`HttpRequest`](../../request-response/index.md#django.http.HttpRequest) 实例。

**`user`**

刚刚登出的用户实例；如果用户未通过认证，则为 `None`。

**user_login_failed**

当用户登录失败时发送

**`sender`**

用于认证的模块名称。

**`credentials`**

一个关键字参数字典，包含传给 [`authenticate()`](../../../topics/auth/default/index.md#django.contrib.auth.authenticate) 或你自己的自定义认证后端的用户凭据。匹配一组“敏感”模式（包括 password）的凭据不会以明文形式随信号发送。

**`request`**

[`HttpRequest`](../../request-response/index.md#django.http.HttpRequest) 对象，前提是向 [`authenticate()`](../../../topics/auth/default/index.md#django.contrib.auth.authenticate) 传入了该对象。

## 认证后端

本节详细介绍 Django 自带的认证后端。有关如何使用它们以及如何编写自己的认证后端，请参阅 [用户认证指南](../../../topics/auth/index.md) 的 [其他认证源部分](../../../topics/auth/customizing/index.md#authentication-backends)。

### 可用的认证后端

以下后端位于 [`django.contrib.auth.backends`](#module-django.contrib.auth.backends) 中：

**class BaseBackend[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/backends.py#L15)**

一个基类，为所有必需的方法提供默认实现。默认情况下，它会拒绝任何用户，也不提供任何权限。

**get_user_permissions(*user_obj*, *obj=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/backends.py#L28)**

**aget_user_permissions(*user_obj*, *obj=None*)**

*异步版本*：`aget_user_permissions()`

返回空集合。

**get_group_permissions(*user_obj*, *obj=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/backends.py#L34)**

**aget_group_permissions(*user_obj*, *obj=None*)**

*异步版本*：`aget_group_permissions()`

返回空集合。

**get_all_permissions(*user_obj*, *obj=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/backends.py#L40)**

**aget_all_permissions(*user_obj*, *obj=None*)**

*异步版本*：`aget_all_permissions()`

使用 [`get_user_permissions()`](#django.contrib.auth.backends.BaseBackend.get_user_permissions) 和 [`get_group_permissions()`](#django.contrib.auth.backends.BaseBackend.get_group_permissions) 获取 `user_obj` 拥有的权限字符串集合。

**has_perm(*user_obj*, *perm*, *obj=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/backends.py#L52)**

**ahas_perm(*user_obj*, *perm*, *obj=None*)**

*异步版本*：`ahas_perm()`

使用 [`get_all_permissions()`](#django.contrib.auth.backends.BaseBackend.get_all_permissions) 检查 `user_obj` 是否具有权限字符串 `perm`。

**class ModelBackend[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/backends.py#L59)**

这是 Django 使用的默认认证后端。它使用由用户标识和 password 组成的凭据进行认证。对于 Django 的默认用户模型，用户标识就是用户名；对于自定义用户模型，则是由 USERNAME_FIELD 指定的字段（参见[自定义用户与认证](../../../topics/auth/customizing/index.md)）。

它还负责处理为 [`User`](#django.contrib.auth.models.User) 和 [`PermissionsMixin`](../../../topics/auth/customizing/index.md#django.contrib.auth.models.PermissionsMixin) 定义的默认权限模型。

[`has_perm()`](#django.contrib.auth.backends.ModelBackend.has_perm)、[`get_all_permissions()`](#django.contrib.auth.backends.ModelBackend.get_all_permissions)、[`get_user_permissions()`](#django.contrib.auth.backends.ModelBackend.get_user_permissions) 和 [`get_group_permissions()`](#django.contrib.auth.backends.ModelBackend.get_group_permissions) 允许传入一个对象作为参数以获取对象特定的权限，但该后端并未实现这些功能，只是在 `obj is not None` 时返回一个空权限集合。

[`with_perm()`](#django.contrib.auth.backends.ModelBackend.with_perm) 也允许传入一个对象作为参数，但与其他方法不同，它在 `obj is not None` 时返回空查询集。

**authenticate(*request*, *username=None*, *password=None*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/backends.py#L65)**

**aauthenticate(*request*, *username=None*, *password=None*, ***kwargs*)**

*异步版本*：`aauthenticate()`

尝试通过调用 [`User.check_password`](#django.contrib.auth.models.User.check_password) 用 `password` 认证 `username`。如果没有提供 `username`，它会尝试使用键 [`CustomUser.USERNAME_FIELD`](../../../topics/auth/customizing/index.md#django.contrib.auth.models.CustomUser.USERNAME_FIELD) 从 `kwargs` 中获取用户名。返回已认证的用户或 `None`。

`request` 是一个 [`HttpRequest`](../../request-response/index.md#django.http.HttpRequest)，如果没有传入 [`authenticate()`](../../../topics/auth/default/index.md#django.contrib.auth.authenticate)（该方法会把它传递给后端），它可以是 `None`。

**get_user_permissions(*user_obj*, *obj=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/backends.py#L149)**

**aget_user_permissions(*user_obj*, *obj=None*)**

*异步版本*：`aget_user_permissions()`

返回 `user_obj` 从其自身的用户权限中获得的权限字符串集合。如果 [`is_anonymous`](../../../topics/auth/customizing/index.md#django.contrib.auth.models.AbstractBaseUser.is_anonymous) 或 [`is_active`](../../../topics/auth/customizing/index.md#django.contrib.auth.models.CustomUser.is_active) 为 `False`，则返回空集合。

**get_group_permissions(*user_obj*, *obj=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/backends.py#L160)**

**aget_group_permissions(*user_obj*, *obj=None*)**

*异步版本*：`aget_group_permissions()`

返回 `user_obj` 从其所属分组的权限中获得的权限字符串集合。如果 [`is_anonymous`](../../../topics/auth/customizing/index.md#django.contrib.auth.models.AbstractBaseUser.is_anonymous) 或 [`is_active`](../../../topics/auth/customizing/index.md#django.contrib.auth.models.CustomUser.is_active) 为 `False`，则返回空集合。

**get_all_permissions(*user_obj*, *obj=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/backends.py#L171)**

**aget_all_permissions(*user_obj*, *obj=None*)**

*异步版本*：`aget_all_permissions()`

返回 `user_obj` 拥有的权限字符串集合，包括用户权限和分组权限。如果 [`is_anonymous`](../../../topics/auth/customizing/index.md#django.contrib.auth.models.AbstractBaseUser.is_anonymous) 或 [`is_active`](../../../topics/auth/customizing/index.md#django.contrib.auth.models.CustomUser.is_active) 为 `False`，则返回空集合。

**has_perm(*user_obj*, *perm*, *obj=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/backends.py#L178)**

**ahas_perm(*user_obj*, *perm*, *obj=None*)**

*异步版本*：`ahas_perm()`

使用 [`get_all_permissions()`](#django.contrib.auth.backends.ModelBackend.get_all_permissions) 检查 `user_obj` 是否具有权限字符串 `perm`。如果用户不是 [`is_active`](../../../topics/auth/customizing/index.md#django.contrib.auth.models.CustomUser.is_active)，则返回 `False`。

**has_module_perms(*user_obj*, *app_label*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/backends.py#L184)**

**ahas_module_perms(*user_obj*, *app_label*)**

*异步版本*：`ahas_module_perms()`

返回 `user_obj` 是否对应用 `app_label` 拥有任何权限。

**user_can_authenticate()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/backends.py#L96)**

返回该用户是否被允许认证。为了与 [`AuthenticationForm.confirm_login_allowed()`](../../../topics/auth/default/index.md#django.contrib.auth.forms.AuthenticationForm.confirm_login_allowed) 的行为保持一致，此方法对 [`is_active=False`](#django.contrib.auth.models.User.is_active) 的用户返回 `False`。没有 [`is_active`](../../../topics/auth/customizing/index.md#django.contrib.auth.models.CustomUser.is_active) 字段的自定义用户模型则被允许。

**with_perm(*perm*, *is_active=True*, *include_superusers=True*, *obj=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/backends.py#L200)**

返回所有拥有权限 `perm` 的活跃用户，`perm` 可以是 `"<app label>.<permission codename>"` 形式，也可以是 [`Permission`](#django.contrib.auth.models.Permission) 实例。如果没有找到拥有 `perm` 的用户，则返回空查询集。

如果 `is_active` 为 `True`（默认值），只返回活跃用户；如果为 `False`，只返回非活跃用户。使用 `None` 则不区分活跃状态，返回所有用户。

如果 `include_superusers` 为 `True`（默认值），结果将包含超级用户。

**class AllowAllUsersModelBackend[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/backends.py#L250)**

与 [`ModelBackend`](#django.contrib.auth.backends.ModelBackend) 相同，只是由于 [`user_can_authenticate()`](#django.contrib.auth.backends.ModelBackend.user_can_authenticate) 始终返回 `True`，它不会拒绝非活跃用户。

使用此后端时，你很可能需要通过重写 [`confirm_login_allowed()`](../../../topics/auth/default/index.md#django.contrib.auth.forms.AuthenticationForm.confirm_login_allowed) 方法来自定义 [`LoginView`](../../../topics/auth/default/index.md#django.contrib.auth.views.LoginView) 所使用的 [`AuthenticationForm`](../../../topics/auth/default/index.md#django.contrib.auth.forms.AuthenticationForm)，因为它会拒绝非活跃用户。

**class RemoteUserBackend[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/backends.py#L255)**

使用此后端可以利用由 Django 之外处理的认证。它使用传入 [`request.META['REMOTE_USER']`](../../request-response/index.md#django.http.HttpRequest.META) 中的用户名进行认证。参见[针对 REMOTE_USER 进行认证](../../../howto/auth-remote-user/index.md)文档。

如果你需要更多控制，可以创建自己的认证后端，继承此类并重写下列属性或方法：

**create_unknown_user**

`True` 或 `False`。决定当数据库中尚不存在该用户时是否创建用户对象。默认为 `True`。

**authenticate(*request*, *remote_user*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/backends.py#L270)**

**aauthenticate(*request*, *remote_user*)**

*异步版本*：`aauthenticate()`

作为 `remote_user` 传入的用户名被视为可信。此方法返回具有给定用户名的用户对象，如果 [`create_unknown_user`](#django.contrib.auth.backends.RemoteUserBackend.create_unknown_user) 为 `True`，则创建新的用户对象。

如果 [`create_unknown_user`](#django.contrib.auth.backends.RemoteUserBackend.create_unknown_user) 为 `False` 且在数据库中找不到具有给定用户名的 `User` 对象，则返回 `None`。

`request` 是一个 [`HttpRequest`](../../request-response/index.md#django.http.HttpRequest)，如果没有传入 [`authenticate()`](../../../topics/auth/default/index.md#django.contrib.auth.authenticate)（该方法会把它传递给后端），它可以是 `None`。

**clean_username(*username*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/backends.py#L323)**

在用于获取或创建用户对象之前，对 `username` 执行清理（例如去除 LDAP DN 信息）。返回清理后的用户名。

**configure_user(*request*, *user*, *created=True*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/backends.py#L332)**

**aconfigure_user(*request*, *user*, *created=True*)**

*异步版本*：`aconfigure_user()`

在每次认证尝试时配置用户。此方法在获取或创建待认证用户之后立即被调用，可用于执行自定义的设置操作，例如根据 LDAP 目录中的属性设置用户所属的分组。返回用户对象。当从同步上下文调用获取或创建用户时，会调用 `configure_user`；从异步上下文调用时，则调用 `aconfigure_user`。

该设置既可以在创建用户时执行一次（`created` 为 `True`），也可以在已有用户上执行（`created` 为 `False`），以此来同步远程系统与本地系统之间的属性。

`request` 是一个 [`HttpRequest`](../../request-response/index.md#django.http.HttpRequest)，如果没有传入 [`authenticate()`](../../../topics/auth/default/index.md#django.contrib.auth.authenticate)（该方法会把它传递给后端），它可以是 `None`。

**user_can_authenticate()**

返回该用户是否被允许认证。此方法对 [`is_active=False`](#django.contrib.auth.models.User.is_active) 的用户返回 `False`。没有 [`is_active`](../../../topics/auth/customizing/index.md#django.contrib.auth.models.CustomUser.is_active) 字段的自定义用户模型则被允许。

**class AllowAllUsersRemoteUserBackend[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/backends.py#L345)**

与 [`RemoteUserBackend`](#django.contrib.auth.backends.RemoteUserBackend) 相同，只是由于 [`user_can_authenticate`](#django.contrib.auth.backends.RemoteUserBackend.user_can_authenticate) 始终返回 `True`，它不会拒绝非活跃用户。

## 实用函数

**get_user(*request*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/__init__.py#L278)**

**aget_user(*request*)**

*异步版本*：`aget_user()`

返回与给定 `request` 的会话关联的用户模型实例。

它会检查会话中存储的认证后端是否存在于 [`AUTHENTICATION_BACKENDS`](../../settings/index.md#std-setting-AUTHENTICATION_BACKENDS) 中。如果是，则使用该后端的 `get_user()` 方法获取用户模型实例，然后调用用户模型的 [`get_session_auth_hash()`](../../../topics/auth/customizing/index.md#django.contrib.auth.models.AbstractBaseUser.get_session_auth_hash) 方法验证会话。如果验证失败并且提供了 [`SECRET_KEY_FALLBACKS`](../../settings/index.md#std-setting-SECRET_KEY_FALLBACKS)，它会使用 [`get_session_auth_fallback_hash()`](../../../topics/auth/customizing/index.md#django.contrib.auth.models.AbstractBaseUser.get_session_auth_fallback_hash) 针对每个后备密钥验证会话。

如果会话中存储的认证后端已不在 [`AUTHENTICATION_BACKENDS`](../../settings/index.md#std-setting-AUTHENTICATION_BACKENDS) 中，或者后端的 `get_user()` 方法没有返回用户，或者会话认证哈希未通过验证，则返回 [`AnonymousUser`](#django.contrib.auth.models.AnonymousUser) 的实例。
