---
source_url: https://docs.djangoproject.com/en/6.1/topics/auth/passwords/
source_hash: sha256:1912abb9f5e13f10d96f7271b9d0d39ab566c51e6b86524e30e584e3a2a0e9a7
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# Django 中的密码管理

密码管理通常不该被不必要地重新发明，Django 也力求提供一套安全而灵活的密码管理工具。本文档介绍 Django 如何存储密码、如何配置存储哈希，以及一些处理哈希后密码的实用工具。

> **参见**
>
> 即使用户使用了强密码，攻击者也可能窃听他们的连接。请使用 [HTTPS](../../security/index.md#security-recommendation-ssl)，避免通过明文 HTTP 连接发送密码（或任何其它敏感数据），因为这类连接容易遭到密码嗅探。

## Django 如何存储密码

Django 提供了一套灵活的密码存储系统，并默认使用 PBKDF2。

[`User`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User) 对象的 [`password`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.password) 属性是一个这种格式的字符串：

```text
<algorithm>$<iterations>$<salt>$<hash>
```

这些就是存储用户密码所用的组成部分，以美元符号分隔，包括：哈希算法、算法迭代次数（工作量因子）、随机盐，以及得到的密码哈希。算法是 Django 可以使用的众多单向哈希或密码存储算法之一；见下文。迭代次数描述了算法在哈希上运行的次数。盐是所使用的随机种子，哈希则是单向函数的结果。

默认情况下，Django 使用带 SHA256 哈希的 [PBKDF2](https://en.wikipedia.org/wiki/PBKDF2) 算法，这是一种被 [NIST](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-132.pdf) 推荐的密码拉伸机制。对于大多数用户来说这应当足够了：它相当安全，破解它需要海量的计算时间。

不过，取决于你的需求，你可能会选择别的算法，甚至使用自定义算法来匹配你特定的安全状况。再强调一次，大多数用户并不需要这样做——如果你不确定，那你大概不需要。如果你确实需要，请继续读下去：

Django 通过查询 [`PASSWORD_HASHERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-PASSWORD_HASHERS) 配置来选择要使用的算法。这是一个哈希算法类列表，即这个 Django 安装所支持的算法。

为了存储密码，Django 会使用 [`PASSWORD_HASHERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-PASSWORD_HASHERS) 中的第一个哈希器。要用不同的算法存储新密码，请把你偏好的算法放在 [`PASSWORD_HASHERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-PASSWORD_HASHERS) 的首位。

为了验证密码，Django 会在列表中找出与所存储密码中的算法名相匹配的哈希器。如果某个已存储的密码指定的算法在 [`PASSWORD_HASHERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-PASSWORD_HASHERS) 中找不到，尝试验证它会抛出 `ValueError`。

[`PASSWORD_HASHERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-PASSWORD_HASHERS) 的默认值为：

```python
PASSWORD_HASHERS = [
    "django.contrib.auth.hashers.PBKDF2PasswordHasher",
    "django.contrib.auth.hashers.PBKDF2SHA1PasswordHasher",
    "django.contrib.auth.hashers.Argon2PasswordHasher",
    "django.contrib.auth.hashers.BCryptSHA256PasswordHasher",
    "django.contrib.auth.hashers.ScryptPasswordHasher",
]
```

这意味着 Django 会用 [PBKDF2](https://en.wikipedia.org/wiki/PBKDF2) 存储所有密码，但会支持校验用 PBKDF2SHA1、[argon2](https://en.wikipedia.org/wiki/Argon2) 和 [bcrypt](https://en.wikipedia.org/wiki/Bcrypt) 存储的密码。

接下来几节介绍高级用户可能想要修改这一配置的几种常见方式。

### 在 Django 中使用 Argon2

[Argon2](https://en.wikipedia.org/wiki/Argon2) 是 2015 年[密码哈希竞赛](https://www.password-hashing.net/)的获胜者，该竞赛是一个由社区组织的公开竞赛，目的是选出下一代哈希算法。它的设计目标是：在定制硬件上计算它，并不比在普通 CPU 上计算更容易。Argon2 密码哈希器的默认变体是 Argon2id。

[Argon2](https://en.wikipedia.org/wiki/Argon2) 不是 Django 的默认选择，因为它需要第三方库。不过，密码哈希竞赛的评审小组建议立即使用 Argon2，而不是 Django 支持的其它算法。

要使用 Argon2id 作为默认存储算法，请这样做：

1. 安装 [argon2-cffi](https://pypi.org/project/argon2-cffi/) 包。可以运行 `python -m pip install django[argon2]` 来完成，这等价于 `python -m pip install argon2-cffi`（同时带上 Django 的 `pyproject.toml` 中的版本要求）。
2. 修改 [`PASSWORD_HASHERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-PASSWORD_HASHERS)，把 `Argon2PasswordHasher` 列在首位。也就是说，在你的配置文件中写入：

   ```python
   PASSWORD_HASHERS = [
       "django.contrib.auth.hashers.Argon2PasswordHasher",
       "django.contrib.auth.hashers.PBKDF2PasswordHasher",
       "django.contrib.auth.hashers.PBKDF2SHA1PasswordHasher",
       "django.contrib.auth.hashers.BCryptSHA256PasswordHasher",
       "django.contrib.auth.hashers.ScryptPasswordHasher",
   ]
   ```

   如果你需要 Django [升级密码](#password-upgrades)，请保留和/或添加此列表中的任何条目。

### 在 Django 中使用 `bcrypt`

[Bcrypt](https://en.wikipedia.org/wiki/Bcrypt) 是一种流行的密码存储算法，专门为长期存储密码而设计。它不是 Django 的默认选择，因为它需要使用第三方库，但由于很多人可能想用它，Django 以极小的代价支持 bcrypt。

要使用 Bcrypt 作为默认存储算法，请这样做：

1. 安装 [bcrypt](https://pypi.org/project/bcrypt/) 包。可以运行 `python -m pip install django[bcrypt]` 来完成，这等价于 `python -m pip install bcrypt`（同时带上 Django 的 `pyproject.toml` 中的版本要求）。
2. 修改 [`PASSWORD_HASHERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-PASSWORD_HASHERS)，把 `BCryptSHA256PasswordHasher` 列在首位。也就是说，在你的配置文件中写入：

   ```python
   PASSWORD_HASHERS = [
       "django.contrib.auth.hashers.BCryptSHA256PasswordHasher",
       "django.contrib.auth.hashers.PBKDF2PasswordHasher",
       "django.contrib.auth.hashers.PBKDF2SHA1PasswordHasher",
       "django.contrib.auth.hashers.Argon2PasswordHasher",
       "django.contrib.auth.hashers.ScryptPasswordHasher",
   ]
   ```

   如果你需要 Django [升级密码](#password-upgrades)，请保留和/或添加此列表中的任何条目。

就是这样——现在你的 Django 安装会使用 Bcrypt 作为默认存储算法。

### 在 Django 中使用 `scrypt`

[scrypt](https://en.wikipedia.org/wiki/Scrypt) 与 PBKDF2 和 bcrypt 类似，都利用固定的迭代次数来拖慢暴力破解攻击。不过，由于 PBKDF2 和 bcrypt 不需要大量内存，资源充足的攻击者可以发起大规模并行攻击来加速攻击过程。[scrypt](https://en.wikipedia.org/wiki/Scrypt) 专门设计为比其它基于密码的密钥派生函数使用更多内存，以限制攻击者能使用的并行度，详情参见 [**RFC 7914**](https://datatracker.ietf.org/doc/html/rfc7914.html)。

要使用 [scrypt](https://en.wikipedia.org/wiki/Scrypt) 作为默认存储算法，请这样做：

1. 修改 [`PASSWORD_HASHERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-PASSWORD_HASHERS)，把 `ScryptPasswordHasher` 列在首位。也就是说，在你的配置文件中：

   ```python
   PASSWORD_HASHERS = [
       "django.contrib.auth.hashers.ScryptPasswordHasher",
       "django.contrib.auth.hashers.PBKDF2PasswordHasher",
       "django.contrib.auth.hashers.PBKDF2SHA1PasswordHasher",
       "django.contrib.auth.hashers.Argon2PasswordHasher",
       "django.contrib.auth.hashers.BCryptSHA256PasswordHasher",
   ]
   ```

   如果你需要 Django [升级密码](#password-upgrades)，请保留和/或添加此列表中的任何条目。

> **备注**
>
> `scrypt` 需要 OpenSSL 1.1+。

### 提高盐的熵

大多数密码哈希都会把盐和密码哈希一起包含进来，以防御彩虹表攻击。盐本身是一个随机值，它增加了彩虹表的大小，从而增加其成本，目前在 `BasePasswordHasher` 中通过 `salt_entropy` 值设为 128 位。随着计算和存储成本的下降，这个值应当被提高。在实现你自己的密码哈希器时，你可以自由地覆盖这个值，以便为你的密码哈希使用期望的熵水平。`salt_entropy` 以位为单位计量。

> **实现细节**
>
> 由于盐值的存储方式，`salt_entropy` 值实际上是一个最小值。例如，值为 128 会提供一个实际含有 131 位熵的盐。

### 提高工作量因子

#### PBKDF2 和 bcrypt

PBKDF2 和 bcrypt 算法使用一定次数的迭代或哈希轮次。这会有意拖慢攻击者，使针对哈希后密码的攻击更难进行。不过，随着计算能力的提升，迭代次数也需要提高。我们选择了一个合理的默认值（并且会在每个 Django 版本中提高它），但你可能希望根据你的安全需求和可用的处理能力把它调高或调低。为此，你需要继承相应的算法并覆盖 `iterations` 参数（在继承 bcrypt 哈希器时使用 `rounds` 参数）。例如，要提高默认 PBKDF2 算法使用的迭代次数：

1. 创建 `django.contrib.auth.hashers.PBKDF2PasswordHasher` 的子类

   ```python
   from django.contrib.auth.hashers import PBKDF2PasswordHasher

   class MyPBKDF2PasswordHasher(PBKDF2PasswordHasher):
       """
       A subclass of PBKDF2PasswordHasher that uses 100 times more iterations.
       """

       iterations = PBKDF2PasswordHasher.iterations * 100
   ```

   把它保存在你项目中的某个地方。例如，你可能会把它放在像 `myproject/hashers.py` 这样的文件里。
2. 把你的新哈希器添加为 [`PASSWORD_HASHERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-PASSWORD_HASHERS) 的第一个条目：

   ```python
   PASSWORD_HASHERS = [
       "myproject.hashers.MyPBKDF2PasswordHasher",
       "django.contrib.auth.hashers.PBKDF2PasswordHasher",
       "django.contrib.auth.hashers.PBKDF2SHA1PasswordHasher",
       "django.contrib.auth.hashers.Argon2PasswordHasher",
       "django.contrib.auth.hashers.BCryptSHA256PasswordHasher",
       "django.contrib.auth.hashers.ScryptPasswordHasher",
   ]
   ```

就是这样——现在你的 Django 安装在使用 PBKDF2 存储密码时会使用更多迭代次数。

> **备注**
>
> bcrypt 的 `rounds` 是对数式的工作量因子，例如 12 轮意味着 `2 ** 12` 次迭代。

#### Argon2

Argon2 有以下可自定义的属性：

1. `time_cost` 控制哈希内部的迭代次数。
2. `memory_cost` 控制计算哈希期间必须使用的内存大小。
3. `parallelism` 控制计算哈希时可以并行使用多少个 CPU。

这些属性的默认值对你来说大概够用了。如果你判断密码哈希太快或太慢，可以这样调整：

1. 把 `parallelism` 选为你能够腾出来计算哈希的线程数。
2. 把 `memory_cost` 选为你能够腾出来的内存 KiB 数。
3. 调整 `time_cost` 并测量哈希一个密码所花的时间。选一个对你来说耗时可以接受的 `time_cost`。如果 `time_cost` 设为 1 都慢得无法接受，就降低 `memory_cost`。

> **`memory_cost` 的解释**
>
> argon2 命令行工具和其它一些库对 `memory_cost` 参数的解释与 Django 使用的值不同。换算关系为 `memory_cost == 2 ** memory_cost_commandline`。

#### `scrypt`

[scrypt](https://en.wikipedia.org/wiki/Scrypt) 有以下可自定义的属性：

1. `work_factor` 控制哈希内部的迭代次数和计算所需的内存大小（*N*）。它必须是 2 的幂。
2. `block_size` 控制内部块大小（*r*），把算法调整到适合内存延迟。
3. `parallelism` 控制可以并行运行多少个独立的计算（*p*）。
4. `maxmem` 限制计算哈希期间可使用的内存上限。默认为 `0`，表示使用 OpenSSL 库的默认限制。

我们选择了合理的默认值，但你可能希望根据你的安全需求以及可用的处理能力和内存把它调高或调低。

> **估算内存用量**
>
> [scrypt](https://en.wikipedia.org/wiki/Scrypt) 的最小内存需求是：
>
> ```python
> work_factor * 2 * block_size * 64
> ```
>
> 所以在改变 `work_factor` 或 `block_size` 值时，你可能需要调整 `maxmem`。
>
> 如果 [scrypt](https://en.wikipedia.org/wiki/Scrypt) 的底层实现是完全多线程的，内存需求还要乘以 `parallelism` 的值。

### 密码升级

当用户登录时，如果他们的密码是用非首选算法存储的，Django 会自动把算法升级为首选算法。这意味着旧的 Django 安装会在用户登录的过程中自动变得更安全，也意味着当新的（更好的）存储算法被发明出来时，你可以切换到它们。

不过，Django 只能升级使用 [`PASSWORD_HASHERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-PASSWORD_HASHERS) 中提到的算法的密码，所以当你升级到新系统时，务必永远不要从这个列表中*删除*条目。如果删除了，使用未提及算法的用户将无法升级。在提高（或降低）PBKDF2 迭代次数、bcrypt 轮次或 argon2 属性时，哈希后的密码会被更新。

请注意，如果你数据库中的所有密码并非都用默认哈希器的算法编码，你可能容易受到用户枚举计时攻击，因为为使用非默认算法编码密码的用户处理登录请求的耗时，与为不存在的用户处理登录请求（会运行默认哈希器）的耗时不同。你可以通过[升级旧的密码哈希](#wrapping-password-hashers)来缓解这个问题。

### 无需登录即可升级密码

如果你有一个已有数据库，里面是 MD5 之类较弱的旧哈希，你可能希望自己升级这些哈希，而不是等用户登录时才升级（如果用户不回访你的站点，这可能永远不会发生）。这种情况下，你可以使用“包装式”密码哈希器。

在这个例子中，我们会把一批 MD5 哈希迁移为使用 PBKDF2(MD5(password))，并为它添加对应的密码哈希器，用来在登录时校验用户输入的密码是否正确。我们假设使用的是内置的 `User` 模型，并且项目里有一个 `accounts` 应用。你可以修改这个模式，使其适用于任何算法或自定义用户模型。

首先，我们添加自定义哈希器：

**accounts/hashers.py**

```python
from django.contrib.auth.hashers import (
    PBKDF2PasswordHasher,
    MD5PasswordHasher,
)

class PBKDF2WrappedMD5PasswordHasher(PBKDF2PasswordHasher):
    algorithm = "pbkdf2_wrapped_md5"

    def encode_md5_hash(self, md5_hash, salt, iterations=None):
        return super().encode(md5_hash, salt, iterations)

    def encode(self, password, salt, iterations=None):
        _, _, md5_hash = MD5PasswordHasher().encode(password, salt).split("$", 2)
        return self.encode_md5_hash(md5_hash, salt, iterations)
```

数据迁移大概会是这个样子：

**accounts/migrations/0002_migrate_md5_passwords.py**

```python
from django.db import migrations

from ..hashers import PBKDF2WrappedMD5PasswordHasher

def forwards_func(apps, schema_editor):
    User = apps.get_model("auth", "User")
    users = User.objects.filter(password__startswith="md5$")
    hasher = PBKDF2WrappedMD5PasswordHasher()
    for user in users:
        algorithm, salt, md5_hash = user.password.split("$", 2)
        user.password = hasher.encode_md5_hash(md5_hash, salt)
        user.save(update_fields=["password"])

class Migration(migrations.Migration):
    dependencies = [
        ("accounts", "0001_initial"),
        # replace this with the latest migration in contrib.auth
        ("auth", "####_migration_name"),
    ]

    operations = [
        migrations.RunPython(forwards_func),
    ]
```

请注意，这个迁移对于几千个用户会花上几分钟的量级，具体取决于你硬件的速度。

最后，我们添加 [`PASSWORD_HASHERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-PASSWORD_HASHERS) 配置：

**mysite/settings.py**

```python
PASSWORD_HASHERS = [
    "django.contrib.auth.hashers.PBKDF2PasswordHasher",
    "accounts.hashers.PBKDF2WrappedMD5PasswordHasher",
]
```

请把你的站点使用的其它哈希器也包含进这个列表。

### 内置的哈希器

Django 内置的哈希器完整列表如下：

```python
[
    "django.contrib.auth.hashers.PBKDF2PasswordHasher",
    "django.contrib.auth.hashers.PBKDF2SHA1PasswordHasher",
    "django.contrib.auth.hashers.Argon2PasswordHasher",
    "django.contrib.auth.hashers.BCryptSHA256PasswordHasher",
    "django.contrib.auth.hashers.BCryptPasswordHasher",
    "django.contrib.auth.hashers.ScryptPasswordHasher",
    "django.contrib.auth.hashers.MD5PasswordHasher",
]
```

对应的算法名称为：

- `pbkdf2_sha256`
- `pbkdf2_sha1`
- `argon2`
- `bcrypt_sha256`
- `bcrypt`
- `scrypt`
- `md5`

### 编写自己的哈希器

如果你编写的密码哈希器包含工作量因子（例如迭代次数），你应当实现一个 `harden_runtime(self, password, encoded)` 方法，以弥补 `encoded` 密码所提供的工作量因子与该哈希器默认工作量因子之间的运行时差距。这可以防止用户枚举计时攻击，因为为使用较旧迭代次数编码密码的用户处理登录请求，与为不存在的用户处理请求（会运行默认哈希器默认迭代次数）的耗时不同。

以 PBKDF2 为例，如果 `encoded` 包含 20,000 次迭代，而该哈希器的默认 `iterations` 是 30,000，那么该方法应当把 `password` 再经过 10,000 次 PBKDF2 迭代。

如果你的哈希器没有工作量因子，就把该方法实现为空操作（`pass`）。

## 手动管理用户的密码

[`django.contrib.auth.hashers`](#module-django.contrib.auth.hashers) 模块提供了一组用于创建和校验哈希后密码的函数。你可以脱离 `User` 模型独立使用它们。

**check_password(*password*, *encoded*, *setter=None*, *preferred='default'*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/hashers.py#L75)**

**acheck_password(*password*, *encoded*, *setter=None*, *preferred='default'*)**

*异步版本*：`acheck_password()`

如果你想通过把明文密码与数据库中的哈希密码作比较来手动认证用户，可以使用便捷函数 [`check_password()`](#django.contrib.auth.hashers.check_password)。它接受两个必需参数：要检查的明文密码，以及数据库中用户 `password` 字段的完整值，用于对照检查。如果它们匹配则返回 `True`，否则返回 `False`。你也可以选择传入一个可调用的 `setter`，它接受密码，并会在你需要重新生成密码时被调用。如果你不想使用默认算法（`PASSWORD_HASHERS` 配置的第一个条目），还可以传入 `preferred` 来更换哈希算法。每个哈希器对应的算法名参见[内置的哈希器](#auth-included-hashers)。

**make_password(*password*, *salt=None*, *hasher='default'*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/hashers.py#L100)**

创建这一应用所使用的格式的哈希后密码。它接受一个必需参数：明文密码（字符串或字节串）。此外，如果你不想使用默认值（`PASSWORD_HASHERS` 配置的第一个条目），可以选择提供盐和要使用的哈希算法。每个哈希器对应的算法名参见[内置的哈希器](#auth-included-hashers)。如果密码参数为 `None`，则返回一个不可用的密码（即 [`check_password()`](#django.contrib.auth.hashers.check_password) 永远不会接受的那种）。

**is_password_usable(*encoded*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/hashers.py#L31)**

如果 `encoded` 是由 [`User.set_unusable_password()`](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/#django.contrib.auth.models.User.set_unusable_password) 设置的不可用密码值，则返回 `False`。

## 密码校验

用户经常会选择很差的密码。为帮助缓解这个问题，Django 提供了可插拔的密码校验。你可以同时配置多个密码校验器。Django 内置了几个校验器，但你也可以自己编写。

每个密码校验器都必须提供帮助文本，向用户解释相关要求；校验给定的密码，并在不满足要求时返回错误消息；还可以选择定义一个回调，在用户的密码被修改时收到通知。校验器也可以有可选配置来微调其行为。

校验由 [`AUTH_PASSWORD_VALIDATORS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-AUTH_PASSWORD_VALIDATORS) 配置控制。该配置的默认值是一个空列表，意味着不应用任何校验器。在使用默认 [`startproject`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-startproject) 模板创建的新项目中，会默认启用一组校验器。

默认情况下，校验器用于重置或修改密码的表单，以及 [`createsuperuser`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-createsuperuser) 和 [`changepassword`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-changepassword) 管理命令。校验器不会在模型层面应用，例如在 `User.objects.create_user()` 和 `create_superuser()` 中，因为我们假定在那一层面与 Django 交互的是开发者而不是用户，也因为创建模型时并不会自动运行模型校验。

> **备注**
>
> 密码校验可以阻止使用许多类型的弱密码。不过，某个密码通过了所有校验器，并不能保证它就是强密码。有很多因素会削弱密码，而这些因素是即使最先进的密码校验器也无法检测出来的。

### 启用密码校验

密码校验在 [`AUTH_PASSWORD_VALIDATORS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-AUTH_PASSWORD_VALIDATORS) 配置中进行配置：

```python
AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
        "OPTIONS": {
            "min_length": 9,
        },
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]
```

这个例子启用了全部四个内置校验器：

- `UserAttributeSimilarityValidator`，它检查密码与用户的一组属性之间的相似度。
- `MinimumLengthValidator`，它检查密码是否满足最小长度。这个校验器配置了一个自定义选项：它现在要求最小长度为九个字符，而不是默认的八个。
- `CommonPasswordValidator`，它检查密码是否出现在常见密码列表中。默认情况下，它会与一个包含 20,000 个常见密码的内置列表进行比较。
- `NumericPasswordValidator`，它检查密码是否并非全为数字。

对于 `UserAttributeSimilarityValidator` 和 `CommonPasswordValidator`，在这个例子中我们使用的是默认配置。`NumericPasswordValidator` 没有配置项。

帮助文本以及密码校验器产生的任何错误，始终按它们在 [`AUTH_PASSWORD_VALIDATORS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-AUTH_PASSWORD_VALIDATORS) 中列出的顺序返回。

### 内置的校验器

Django 内置四个校验器：

**class MinimumLengthValidator(*min_length=8*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/password_validation.py#L99)**

校验密码是否达到最小长度。最小长度可以通过 `min_length` 参数自定义。

**get_error_message()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/password_validation.py#L115)**

用于自定义 `ValidationError` 错误消息的钩子。默认为 `"This password is too short. It must contain at least <min_length>
characters."`。

**get_help_text()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/password_validation.py#L125)**

用于自定义校验器帮助文本的钩子。默认为 `"Your
password must contain at least <min_length> characters."`。

**class UserAttributeSimilarityValidator(*user_attributes=DEFAULT_USER_ATTRIBUTES*, *max_similarity=0.7*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/password_validation.py#L163)**

校验密码是否与用户的某些属性有足够的差异。

`user_attributes` 参数应当是一个可迭代的用户属性名集合，用于比较。如果没有提供这个参数，则使用默认值：`'username', 'first_name', 'last_name', 'email'`。不存在的属性会被忽略。

密码允许的最大相似度可以通过 `max_similarity` 参数按 0.1 到 1.0 的尺度设置。它会与 [`difflib.SequenceMatcher.quick_ratio()`](https://docs.python.org/3/library/difflib.html#difflib.SequenceMatcher.quick_ratio) 的结果相比较。值为 0.1 时，除非密码与 `user_attributes` 有实质差异，否则会被拒绝；而值为 1.0 时，只有与某个属性值完全相同的密码才会被拒绝。

**get_error_message()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/password_validation.py#L215)**

用于自定义 `ValidationError` 错误消息的钩子。默认为 `"The password is too similar to the <user_attribute>."`。

**get_help_text()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/password_validation.py#L218)**

用于自定义校验器帮助文本的钩子。默认为 `"Your
password can’t be too similar to your other personal information."`。

**class CommonPasswordValidator(*password_list_path=DEFAULT_PASSWORD_LIST_PATH*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/password_validation.py#L224)**

校验密码不是常见密码。它会把密码转换为小写（以便进行大小写不敏感的比对），并与一个由 [Royce Williams](https://gist.github.com/roycewilliams/226886fd01572964e1431ac8afc999ce) 创建的、包含 20,000 个常见密码的列表进行比对。

`password_list_path` 可以设为一个自定义常见密码文件的路径。该文件应当每行一个小写密码，可以是纯文本或 gzip 压缩的。

**get_error_message()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/password_validation.py#L257)**

用于自定义 `ValidationError` 错误消息的钩子。默认为 `"This password is too common."`。

**get_help_text()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/password_validation.py#L260)**

用于自定义校验器帮助文本的钩子。默认为 `"Your
password can’t be a commonly used password."`。

**class NumericPasswordValidator[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/password_validation.py#L264)**

校验密码不是全为数字。

**get_error_message()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/password_validation.py#L276)**

用于自定义 `ValidationError` 错误消息的钩子。默认为 `"This password is entirely numeric."`。

**get_help_text()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/password_validation.py#L279)**

用于自定义校验器帮助文本的钩子。默认为 `"Your
password can’t be entirely numeric."`。

### 集成校验

`django.contrib.auth.password_validation` 中有几个函数，你可以在自己的表单或其它代码中调用，以集成密码校验。如果你对密码设置使用自定义表单，或者有允许设置密码的 API 调用，这会很有用。

**validate_password(*password*, *user=None*, *password_validators=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/password_validation.py#L41)**

校验一个密码。如果所有校验器都认为该密码有效，返回 `None`。如果一个或多个校验器拒绝该密码，则抛出一个带有这些校验器全部错误消息的 [`ValidationError`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.core.exceptions.ValidationError)。

`user` 对象是可选的：如果不提供它，某些校验器可能无法进行任何校验，会接受任何密码。

**password_changed(*password*, *user=None*, *password_validators=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/password_validation.py#L60)**

通知所有校验器密码已被修改。这可以被诸如防止密码重复使用的校验器使用。应当在密码成功修改之后调用它。

对于 [`AbstractBaseUser`](../customizing/index.md#django.contrib.auth.models.AbstractBaseUser) 的子类，调用 [`set_password()`](../customizing/index.md#django.contrib.auth.models.AbstractBaseUser.set_password) 时密码字段会被标记为“脏”，这会在用户保存之后触发对 `password_changed()` 的调用。

**password_validators_help_texts(*password_validators=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/password_validation.py#L72)**

返回所有校验器的帮助文本列表。这些文本向用户解释密码要求。

**password_validators_help_text_html(*password_validators=None*)**

返回一个 HTML 字符串，其中所有帮助文本都放在 `<ul>` 里。在给表单添加密码校验时这很有帮助，因为你可以把输出直接传给表单字段的 `help_text` 参数。

**get_password_validators(*validator_config*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/auth/password_validation.py#L25)**

根据 `validator_config` 参数返回一组校验器对象。默认情况下，所有函数都使用 [`AUTH_PASSWORD_VALIDATORS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-AUTH_PASSWORD_VALIDATORS) 中定义的校验器，但如果你用另一组校验器调用这个函数，再把结果传入其它函数的 `password_validators` 参数，就会改用你自定义的校验器集合。当你有大多数场景都用的一套典型校验器、同时又有需要自定义集合的特殊情况时，这很有用。如果你始终使用同一套校验器，就无需使用这个函数，因为默认会使用 [`AUTH_PASSWORD_VALIDATORS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-AUTH_PASSWORD_VALIDATORS) 中的配置。

`validator_config` 的结构与 [`AUTH_PASSWORD_VALIDATORS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-AUTH_PASSWORD_VALIDATORS) 的结构相同。这个函数的返回值可以传入上面列出的那些函数的 `password_validators` 参数。

注意，在把密码传给这些函数时，始终应当是明文密码——而不是哈希后的密码。

### 编写自己的校验器

如果 Django 内置的校验器不够用，你可以编写自己的密码校验器。校验器的接口相当小。它们必须实现两个方法：

- `validate(self, password, user=None)`：校验一个密码。如果密码有效则返回 `None`，如果密码无效则抛出一个带有错误消息的 [`ValidationError`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.core.exceptions.ValidationError)。你必须能够处理 `user` 为 `None` 的情况——如果这意味着你的校验器无法运行，就返回 `None` 表示没有错误。
- `get_help_text()`：提供帮助文本，向用户解释相关要求。

你的校验器在 [`AUTH_PASSWORD_VALIDATORS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-AUTH_PASSWORD_VALIDATORS) 的 `OPTIONS` 中的任何条目都会被传给构造函数。所有构造函数参数都应当有默认值。

下面是一个校验器的基本示例，带有一个可选配置：

```python
from django.core.exceptions import ValidationError
from django.utils.translation import gettext as _

class MinimumLengthValidator:
    def __init__(self, min_length=8):
        self.min_length = min_length

    def validate(self, password, user=None):
        if len(password) < self.min_length:
            raise ValidationError(
                _("This password must contain at least %(min_length)d characters."),
                code="password_too_short",
                params={"min_length": self.min_length},
            )

    def get_help_text(self):
        return _(
            "Your password must contain at least %(min_length)d characters."
            % {"min_length": self.min_length}
        )
```

你还可以实现 `password_changed(password, user=None`)，它会在密码成功修改之后被调用。例如，这可以用来防止密码重复使用。不过，如果你决定保存用户以前的密码，千万不要以明文形式保存。
