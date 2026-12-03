---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/gis/testing/
source_hash: sha256:1ca23b83df333bb3d3708cf615e51edf38b180023652fa5a99c4b6df27a7d552
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 测试 GeoDjango 应用

本文档中还包含一些针对 [PostGIS](#testing-postgis) 用户的额外说明和配置。

## PostGIS

### 配置

> **备注**
>
> 下面的配置都有合理的默认值，并不需要手动设置。

#### `POSTGIS_VERSION`

当 GeoDjango 的空间后端在 PostGIS 上初始化时，它必须执行一条 SQL 查询来确定版本，以便判断有哪些可用的特性。希望避免这次额外查询的高级用户可以使用一个由整数组成的三元组来手动设置版本，分别指定 PostGIS 的主版本号、次版本号和微版本号。例如，要为 PostGIS X.Y.Z 进行配置，你可以使用：

```python
POSTGIS_VERSION = (X, Y, Z)
```

### 获取足够的权限

视你的配置而定，本节介绍了几种为数据库用户配置足够权限的方法，以便在 PostgreSQL 上运行 GeoDjango 应用的测试。如果你的[空间数据库模板](../install/postgis/index.md#spatialdb-template)是按照说明创建的，那么你的测试数据库用户只需要具备创建数据库的能力。在其他配置下，你可能需要使用数据库超级用户。

#### 创建数据库用户

要创建一个能够创建数据库的数据库用户，请使用以下命令：

```bash
$ createuser --createdb -R -S <user_name>
```

`-R -S` 标志分别表示我们不希望该用户具备创建其他用户（角色）的能力，也不希望它是超级用户。

另一种做法是，你可以从 SQL shell 中修改现有用户的角色（假定是以现有的超级用户账户执行）：

```psql
postgres# ALTER ROLE <user_name> CREATEDB NOSUPERUSER NOCREATEROLE;
```

#### 创建数据库超级用户

这可以在创建用户时完成，例如：

```bash
$ createuser --superuser <user_name>
```

或者你可以从 SQL shell 中修改用户的角色（假定是以现有的超级用户账户执行）：

```psql
postgres# ALTER ROLE <user_name> SUPERUSER;
```

### Windows

在 Windows 平台上，你可以使用 pgAdmin III 工具为数据库用户添加超级用户权限。

默认情况下，Windows 上的 PostGIS 安装程序会包含一个名为 `template_postgis` 的空间数据库模板。

## GeoDjango 测试

要想在使用 `runtests.py` [运行 Django 测试套件](../../../../internals/contributing/writing-code/unit-tests/index.md#running-unit-tests)时执行 GeoDjango 测试，配置文件中的所有数据库都必须使用[空间数据库后端](../db-api/index.md#spatial-backends)之一。

### 示例

下面是一个使用空间后端的最小配置文件的示例，可用它运行整个 Django 测试套件，包括 [`django.contrib.gis`](../index.md#module-django.contrib.gis) 中的测试：

```python
DATABASES = {
    "default": {
        "ENGINE": "django.contrib.gis.db.backends.postgis",
        "NAME": "geodjango",
        "USER": "geodjango",
    },
    "other": {
        "ENGINE": "django.contrib.gis.db.backends.postgis",
        "NAME": "other",
        "USER": "geodjango",
    },
}

SECRET_KEY = "django_tests_secret_key"
```

假设上面的配置位于与 `runtests.py` 同目录的 `postgis.py` 文件中，那么在执行以下命令时，所有 Django 和 GeoDjango 测试都会被执行：

```bash
$ ./runtests.py --settings=postgis
```

要只运行 GeoDjango 测试套件，请指定 `gis_tests`：

```bash
$ ./runtests.py --settings=postgis gis_tests
```
