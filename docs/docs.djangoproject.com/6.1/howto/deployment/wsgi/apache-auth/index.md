---
source_url: https://docs.djangoproject.com/en/6.1/howto/deployment/wsgi/apache-auth/
source_hash: sha256:9c05cda0c073fac27d3abcd53b68f6229295a550c8fbc9074a2bad3a5d888635
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 如何从 Apache 对 Django 的用户数据库进行认证

由于在涉及 Apache 时，让多个认证数据库保持同步是一个常见问题，你可以配置 Apache 直接对 Django 的[认证系统](../../../../topics/auth/index.md)进行认证。这需要 Apache 版本 >= 2.2 以及 `mod_wsgi` >= 2.0。例如，你可以：

- 只向已认证用户直接从 Apache 提供静态／媒体文件。
- 用拥有某项特定权限的 Django 用户来认证对 [Subversion](https://subversion.apache.org/) 仓库的访问。
- 允许特定用户连接到用 [mod_dav](https://httpd.apache.org/docs/current/mod/mod_dav.html) 创建的 WebDAV 共享。

> **注意**
>
> 如果你安装了[自定义用户模型](../../../../topics/auth/customizing/index.md#auth-custom-user)并想使用这个默认的认证处理器，它必须支持 `is_active` 属性。如果你想使用基于组的授权，你的自定义用户必须有一个名为 ‘groups’ 的关系，指向一个带有 ‘name’ 字段的关联对象。如果你的自定义用户无法满足这些要求，你也可以指定自己的自定义 mod_wsgi 认证处理器。

## 用 `mod_wsgi` 进行认证

> **注意**
>
> 下面配置中使用 `WSGIApplicationGroup %{GLOBAL}` 的前提是，你的 Apache 实例只运行一个 Django 应用。如果你运行多个 Django 应用，请参阅 mod_wsgi 文档中的[定义应用组](https://modwsgi.readthedocs.io/en/develop/user-guides/configuration-guidelines.html#defining-application-groups)一节，了解有关此设置的更多信息。

确保 mod_wsgi 已安装并启用，并且你已经按照步骤设置了[带 mod_wsgi 的 Apache](../modwsgi/index.md)。

接下来，编辑你的 Apache 配置，添加一个你希望只有已认证用户才能查看的位置：

```apache
WSGIScriptAlias / /path/to/mysite.com/mysite/wsgi.py
WSGIPythonPath /path/to/mysite.com

WSGIProcessGroup %{GLOBAL}
WSGIApplicationGroup %{GLOBAL}

<Location "/secret">
    AuthType Basic
    AuthName "Top Secret"
    Require valid-user
    AuthBasicProvider wsgi
    WSGIAuthUserScript /path/to/mysite.com/mysite/wsgi.py
</Location>
```

`WSGIAuthUserScript` 指令告诉 mod_wsgi 在指定的 wsgi 脚本中执行 `check_password` 函数，并传入它从提示中收到的用户名和 password。在这个例子中，`WSGIAuthUserScript` 与定义你的应用的 [`WSGIScriptAlias`（该应用由 django-admin startproject 创建）](../index.md)相同。

> **在 Apache 2.2+ 中使用认证**
>
> 确保已加载 `mod_auth_basic` 和 `mod_authz_user`。
>
> 这些模块可能被静态编译进 Apache，或者你可能需要在 `httpd.conf` 中用 LoadModule 动态加载它们：
>
> ```apache
> LoadModule auth_basic_module modules/mod_auth_basic.so
> LoadModule authz_user_module modules/mod_authz_user.so
> ```

最后，编辑你的 WSGI 脚本 `mysite.wsgi`，通过导入 `check_password` 函数，把 Apache 的认证与站点的认证机制联系起来：

```python
import os

os.environ["DJANGO_SETTINGS_MODULE"] = "mysite.settings"

from django.contrib.auth.handlers.modwsgi import check_password

from django.core.handlers.wsgi import WSGIHandler

application = WSGIHandler()
```

现在，以 `/secret/` 开头的请求将要求用户进行认证。

mod_wsgi 的[访问控制机制文档](https://modwsgi.readthedocs.io/en/develop/user-guides/access-control-mechanisms.html)提供了关于其他认证方法的更多细节和信息。

### 用 `mod_wsgi` 和 Django 组进行授权

mod_wsgi 还提供了把某个特定位置限制为组内成员的功能。

在这种情况下，Apache 配置应当像这样：

```apache
WSGIScriptAlias / /path/to/mysite.com/mysite/wsgi.py

WSGIProcessGroup %{GLOBAL}
WSGIApplicationGroup %{GLOBAL}

<Location "/secret">
    AuthType Basic
    AuthName "Top Secret"
    AuthBasicProvider wsgi
    WSGIAuthUserScript /path/to/mysite.com/mysite/wsgi.py
    WSGIAuthGroupScript /path/to/mysite.com/mysite/wsgi.py
    Require group secret-agents
    Require valid-user
</Location>
```

为支持 `WSGIAuthGroupScript` 指令，同一个 WSGI 脚本 `mysite.wsgi` 还必须导入 `groups_for_user` 函数，它返回给定用户所属组的列表。

```python
from django.contrib.auth.handlers.modwsgi import check_password, groups_for_user
```

现在，对 `/secret/` 的请求还将要求用户是 “secret-agents” 组的成员。
