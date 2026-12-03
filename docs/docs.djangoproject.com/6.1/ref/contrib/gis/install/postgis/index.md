---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/gis/install/postgis/
source_hash: sha256:ea1703d2b3fbb7fc9533738f6f55c4bdc5d45d5e7cc75010f7c2c821ee623de4
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 安装 PostGIS

[PostGIS](https://postgis.net/) 为 PostgreSQL 增加了地理对象支持，把它变成了空间数据库。在构建 PostGIS 之前，应当先安装 [GEOS](../geolibs/index.md#geosbuild)、[PROJ](../geolibs/index.md#proj4) 和 [GDAL](../geolibs/index.md#gdalbuild)。你可能还需要其他库，请参见 [PostGIS 的要求](https://postgis.net/docs/postgis_installation.html#install_requirements)。

在将 GeoDjango 与 PostGIS 一起使用时，需要 [psycopg](https://www.psycopg.org/psycopg3/) 或 [psycopg2](https://www.psycopg.org/) 模块作为数据库适配器。

在 Debian/Ubuntu 上，建议安装以下软件包：`postgresql-x`、`postgresql-x-postgis-3`、`postgresql-server-dev-x` 和 `python3-psycopg3`（x 与你想要安装的 PostgreSQL 版本一致）。或者，你也可以[从源码构建](https://postgis.net/docs/postgis_installation.html#install_short_version)。如果你使用 [macOS](../index.md#macos) 或 [Windows](../index.md#windows)，请查阅对应平台的说明。

## 安装之后

### 创建空间数据库

PostGIS 包含一个用于启用空间功能的 PostgreSQL 扩展：

```bash
$ createdb  <db name>
$ psql <db name>
> CREATE EXTENSION postgis;
```

数据库用户必须是超级用户才能运行 `CREATE EXTENSION postgis;`。该命令会在 [`migrate`](../../../../django-admin/index.md#django-admin-migrate) 过程中运行。另一种做法是在你的项目中使用迁移操作：

```python
from django.contrib.postgres.operations import CreateExtension
from django.db import migrations

class Migration(migrations.Migration):
    operations = [CreateExtension("postgis"), ...]
```

如果你打算使用 PostGIS 的栅格（raster）功能，还应当激活 `postgis_raster` 扩展。你可以使用 [`CreateExtension`](../../../postgres/operations/index.md#django.contrib.postgres.operations.CreateExtension) 迁移操作来安装该扩展，也可以直接运行 `CREATE EXTENSION postgis_raster;`。

GeoDjango 目前并未利用任何 [PostGIS 拓扑功能](https://postgis.net/docs/Topology.html)。如果你打算在将来的某个时候使用这些特性，也可以通过执行 `CREATE EXTENSION
postgis_topology;` 来安装 `postgis_topology` 扩展。

### 管理数据库

要管理数据库，你可以使用 pgAdmin III 程序（开始 ‣ PostgreSQL X ‣ pgAdmin III）或 SQL Shell（开始 ‣ PostgreSQL X ‣ SQL Shell）。例如，要创建一个 `geodjango` 空间数据库和用户，可以以 `postgres` 用户的身份从 SQL Shell 中执行以下内容：

```psql
postgres# CREATE USER geodjango PASSWORD 'my_passwd';
postgres# CREATE DATABASE geodjango OWNER geodjango;
```
