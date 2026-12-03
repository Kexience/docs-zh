---
source_url: https://docs.djangoproject.com/en/6.1/topics/cache/
source_hash: sha256:8611942c5ce301b3e7d01322fb31eff68b172e325092ebe3bccbd5df570d4c5c
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# Django 的缓存框架

动态网站有一个根本的取舍，嗯，就在于它们是动态的。每次用户请求一个页面，Web 服务器都要做各种计算——从数据库查询到模板渲染再到业务逻辑——以生成站点访客看到的页面。从处理开销的角度看，这比标准的“从文件系统读取文件”的服务器方式昂贵得多。

对大多数 Web 应用来说，这种开销并不算什么大问题。大多数 Web 应用并不是 `washingtonpost.com` 或 `slashdot.org`；它们是流量平平的中小型站点。但对中等乃至高流量的站点而言，尽可能削减开销至关重要。

这正是缓存登场的地方。

缓存某样东西，就是把一项昂贵计算的结果保存下来，这样下次就不必再执行这项计算。下面是一些伪代码，说明了这在动态生成的网页上如何工作：

```text
given a URL, try finding that page in the cache
if the page is in the cache:
    return the cached page
else:
    generate the page
    save the generated page in the cache (for next time)
    return the generated page
```

Django 自带一个健壮的缓存系统，可以保存动态页面，使其不必在每次请求时重新计算。为了方便，Django 提供了不同粒度的缓存：你可以缓存特定视图的输出，可以只缓存难以生成的部分，也可以缓存整个站点。

Django 同样能与“下游”缓存良好配合，例如 [Squid](http://www.squid-cache.org/) 和基于浏览器的缓存。这些缓存不由你直接控制，但你可以通过 HTTP 头向它们提供提示，说明站点的哪些部分应当被缓存以及如何缓存。

> **参见**
>
> [缓存框架的设计哲学](https://docs.djangoproject.com/en/6.1/misc/design-philosophies/#cache-design-philosophy) 解释了该框架的若干设计决策。

## 配置缓存

缓存系统需要少量配置。也就是说，你必须告诉它缓存数据应该存放在哪里——数据库里、文件系统上，还是直接放在内存中。这是一个会影响缓存性能的重要决定；没错，有些缓存类型比其他类型更快。

你的缓存首选项写在配置文件的 [`CACHES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES) 配置项里。下面解释 [`CACHES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES) 的所有可用取值。

### Memcached

[Memcached](https://memcached.org/) 是一个完全基于内存的缓存服务器，最初是为了应对 LiveJournal.com 的高负载而开发，后来由 Danga Interactive 开源。Facebook 和 Wikipedia 等站点都用它来减少数据库访问，并大幅提升站点性能。

Memcached 以守护进程方式运行，并被分配一定数量的内存。它所做的一切就是提供一个快速接口，用来在缓存中添加、取出和删除数据。所有数据都直接存放在内存中，因此没有使用数据库或文件系统的开销。

安装好 Memcached 本身之后，你还需要安装一个 Memcached 绑定库。Python 可用的 Memcached 绑定库有好几个；Django 支持的两个是 [pylibmc](https://pypi.org/project/pylibmc/) 和 [pymemcache](https://pypi.org/project/pymemcache/)。

要在 Django 中使用 Memcached：

- 把 [`BACKEND`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES-BACKEND) 设为 `django.core.cache.backends.memcached.PyMemcacheCache` 或 `django.core.cache.backends.memcached.PyLibMCCache`（取决于你选的 memcached 绑定库）
- 把 [`LOCATION`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES-LOCATION) 设为 `ip:port` 形式的值，其中 `ip` 是 Memcached 守护进程的 IP 地址，`port` 是 Memcached 运行的端口；或者设为 `unix:path` 形式的值，其中 `path` 是 Memcached 的 Unix socket 文件路径。

在这个例子中，Memcached 运行在 localhost（127.0.0.1）的 11211 端口，使用 `pymemcache` 绑定：

```python
CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.memcached.PyMemcacheCache",
        "LOCATION": "127.0.0.1:11211",
    }
}
```

在这个例子中，Memcached 通过本地 Unix socket 文件 `/tmp/memcached.sock` 提供访问，使用 `pymemcache` 绑定：

```python
CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.memcached.PyMemcacheCache",
        "LOCATION": "unix:/tmp/memcached.sock",
    }
}
```

Memcached 的一个出色特性是可以在多台服务器之间共享缓存。这意味着你可以在多台机器上运行 Memcached 守护进程，而程序会把这一组机器当作*单个*缓存，无需在每台机器上复制缓存值。要利用这一特性，请把所有服务器地址都写进 [`LOCATION`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES-LOCATION)，可以用分号或逗号分隔的字符串，也可以用列表。

在这个例子中，缓存在 IP 地址 172.19.26.240 和 172.19.26.242 上运行的 Memcached 实例之间共享，两者都使用 11211 端口：

```python
CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.memcached.PyMemcacheCache",
        "LOCATION": [
            "172.19.26.240:11211",
            "172.19.26.242:11211",
        ],
    }
}
```

在下面的例子中，缓存在 IP 地址 172.19.26.240（11211 端口）、172.19.26.242（11212 端口）和 172.19.26.244（11213 端口）上运行的 Memcached 实例之间共享：

```python
CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.memcached.PyMemcacheCache",
        "LOCATION": [
            "172.19.26.240:11211",
            "172.19.26.242:11212",
            "172.19.26.244:11213",
        ],
    }
}
```

默认情况下，`PyMemcacheCache` 后端会设置以下选项（你可以在 [`OPTIONS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES-OPTIONS) 中覆盖它们）：

```python
"OPTIONS": {
    "allow_unicode_keys": True,
    "default_noreply": False,
    "serde": pymemcache.serde.pickle_serde,
}
```

关于 Memcached 的最后一点是，基于内存的缓存有一个缺点：由于缓存数据存放在内存中，如果服务器崩溃，数据就会丢失。显然，内存并不是为永久存储数据而设计的，所以不要把基于内存的缓存当作你唯一的数据存储。毫无疑问，Django 的缓存后端*没有一个*应该被用于永久存储——它们全都是缓存方案，而不是存储方案——但我们在这里指出这一点，是因为基于内存的缓存尤其短暂。

### Redis

[Redis](https://redis.io/) 是一个内存数据库，可以用于缓存。开始之前，你需要一个在本地或远程机器上运行的 Redis 服务器。

配置好 Redis 服务器之后，你需要安装 Redis 的 Python 绑定库。[redis-py](https://pypi.org/project/redis/) 是 Django 原生支持的绑定库。另外还推荐安装 [hiredis-py](https://pypi.org/project/hiredis/) 包。

要在 Django 中使用 Redis 作为缓存后端：

- 把 [`BACKEND`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES-BACKEND) 设为 `django.core.cache.backends.redis.RedisCache`。
- 把 [`LOCATION`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES-LOCATION) 设为指向你的 Redis 实例的 URL，并使用合适的 scheme。可用的 scheme 详见 `redis-py` 文档中的[说明](https://redis.readthedocs.io/en/stable/connections.html#redis.connection.ConnectionPool.from_url)。

例如，如果 Redis 运行在 localhost（127.0.0.1）的 6379 端口：

```python
CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.redis.RedisCache",
        "LOCATION": "redis://127.0.0.1:6379",
    }
}
```

Redis 服务器常常用认证来保护。为了提供用户名和密码，请把它们随 URL 一起写进 `LOCATION`：

```python
CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.redis.RedisCache",
        "LOCATION": "redis://username:password@127.0.0.1:6379",
    }
}
```

如果你配置了多台处于复制模式的 Redis 服务器，可以用分号或逗号分隔的字符串来指定这些服务器，也可以用列表。使用多台服务器时，写操作在第一台服务器（leader）上执行。读操作在随机选择的其它服务器（replica）上执行：

```python
CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.redis.RedisCache",
        "LOCATION": [
            "redis://127.0.0.1:6379",  # leader
            "redis://127.0.0.1:6378",  # read-replica 1
            "redis://127.0.0.1:6377",  # read-replica 2
        ],
    }
}
```

### 数据库缓存

Django 可以把缓存数据存到你的数据库里。如果你的数据库服务器速度快、索引良好，这种方式效果最佳。

要把数据库表用作缓存后端：

- 把 [`BACKEND`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES-BACKEND) 设为 `django.core.cache.backends.db.DatabaseCache`
- 把 [`LOCATION`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES-LOCATION) 设为 `tablename`，即数据库表名。这个名称可以随你取，只要它是一个合法的表名，并且没有被数据库中的其它表占用。

在这个例子中，缓存表的名字是 `my_cache_table`：

```python
CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.db.DatabaseCache",
        "LOCATION": "my_cache_table",
    }
}
```

与其它缓存后端不同，数据库缓存在数据库层面不支持自动清理过期条目。取而代之的是，过期的缓存条目在被 `get()` 请求求值时删除。此外，当调用 `add()`、`set()` 或 `touch()` 且条目数超过 `MAX_ENTRIES` 时，过期的缓存条目也会被清理。

#### 创建缓存表

在使用数据库缓存之前，你必须用下面这条命令创建缓存表：

```bash
python manage.py createcachetable
```

这会在你的数据库中创建一张符合 Django 数据库缓存系统所要求格式的表。表名取自 [`LOCATION`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES-LOCATION)。

如果你使用多个数据库缓存，[`createcachetable`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-createcachetable) 会为每个缓存创建一张表。

如果你使用多个数据库，[`createcachetable`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-createcachetable) 会遵循数据库路由的 `allow_migrate()` 方法（见下文）。

和 [`migrate`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-migrate) 一样，[`createcachetable`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-createcachetable) 不会碰已存在的表。它只会创建缺失的表。

如果只想打印将要执行的 SQL 而不实际执行，请使用 [`createcachetable --dry-run`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#cmdoption-createcachetable-dry-run) 选项。

#### 多数据库

如果你在多数据库环境下使用数据库缓存，还需要为缓存表配置路由指令。为了路由的目的，数据库缓存表表现为一个名为 `CacheEntry` 的模型，所在的应用程序名为 `django_cache`。这个模型不会出现在模型缓存中，但模型信息可以用于路由。

例如，下面的路由会把所有缓存读操作指向 `cache_replica`，把所有写操作指向 `cache_primary`。缓存表只会同步到 `cache_primary`：

```python
class CacheRouter:
    """A router to control all database cache operations"""

    def db_for_read(self, model, **hints):
        "All cache read operations go to the replica"
        if model._meta.app_label == "django_cache":
            return "cache_replica"
        return None

    def db_for_write(self, model, **hints):
        "All cache write operations go to primary"
        if model._meta.app_label == "django_cache":
            return "cache_primary"
        return None

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        "Only install the cache model on primary"
        if app_label == "django_cache":
            return db == "cache_primary"
        return None
```

如果你没有为数据库缓存模型指定路由方向，缓存后端将使用 `default` 数据库。

而如果你不使用数据库缓存后端，就不必操心为数据库缓存模型提供路由指令。

### 文件系统缓存

基于文件的后端会把每个缓存值序列化后存为单独的文件。要使用这个后端，请把 [`BACKEND`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES-BACKEND) 设为 `"django.core.cache.backends.filebased.FileBasedCache"`，把 [`LOCATION`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES-LOCATION) 设为合适的目录。例如，要把缓存数据存到 `/var/tmp/django_cache`，请使用这个配置：

```python
CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.filebased.FileBasedCache",
        "LOCATION": "/var/tmp/django_cache",
    }
}
```

如果你在 Windows 上，请把盘符放在路径开头，就像这样：

```python
CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.filebased.FileBasedCache",
        "LOCATION": "c:/foo/bar",
    }
}
```

目录路径应当是绝对路径——也就是说，它应当从文件系统的根开始。配置末尾加不加斜杠都没有关系。

请确保该配置指向的目录要么已存在且可读可写，要么可以由运行 Web 服务器的系统用户创建。沿用上面的例子，如果你的服务器以 `apache` 用户运行，请确保 `/var/tmp/django_cache` 目录存在并且 `apache` 用户可读可写，或者 `apache` 用户可以创建它。

> **警告**
>
> 当缓存 [`LOCATION`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES-LOCATION) 位于 [`MEDIA_ROOT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MEDIA_ROOT)、[`STATIC_ROOT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STATIC_ROOT) 或 [`STATICFILES_FINDERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STATICFILES_FINDERS) 之内时，敏感数据可能会被暴露。
>
> 取得缓存文件访问权限的攻击者不仅能伪造你的站点会信任的 HTML 内容，还能远程执行任意代码，因为数据是用 [`pickle`](https://docs.python.org/3/library/pickle.html#module-pickle) 序列化的。

> **警告**
>
> 存储大量文件时，文件系统缓存可能会变慢。如果你遇到这个问题，可以考虑换用别的缓存机制。你也可以继承 [FileBasedCache](https://github.com/django/django/blob/main/django/core/cache/backends/filebased.py) 并改进清理策略。

### 本地内存缓存

如果在配置文件中没有指定其它缓存，这就是默认缓存。如果你想要内存缓存的速度优势，又没有能力运行 Memcached，可以考虑本地内存缓存后端。这种缓存是进程内独立的（见下文）并且线程安全。要使用它，请把 [`BACKEND`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES-BACKEND) 设为 `"django.core.cache.backends.locmem.LocMemCache"`。例如：

```python
CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.locmem.LocMemCache",
        "LOCATION": "unique-snowflake",
    }
}
```

缓存 [`LOCATION`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES-LOCATION) 用于标识各个内存存储。如果你只有一个 `locmem` 缓存，可以省略 [`LOCATION`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES-LOCATION)；不过，如果你有多个本地内存缓存，就需要至少给其中一个命名，以便把它们区分开。

这种缓存使用最近最少使用（LRU）的清理策略。

注意，每个进程都会有自己私有的缓存实例，这意味着无法跨进程缓存。这也意味着本地内存缓存的内存效率并不高，所以它大概不是生产环境的好选择。它很适合开发环境。

### 空缓存（用于开发）

最后，Django 自带一种“空”缓存，它实际上并不缓存——只是实现了缓存接口而什么也不做。

如果你的生产站点在若干地方使用了重量级缓存，而开发/测试环境里你既不想缓存、也不想为了后者去改代码做特殊处理，那么这很有用。要启用空缓存，请这样设置 [`BACKEND`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES-BACKEND)：

```python
CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.dummy.DummyCache",
    }
}
```

### 使用自定义缓存后端

虽然 Django 开箱即支持若干缓存后端，但有时你可能想用定制的缓存后端。要在 Django 中使用外部缓存后端，请把 Python 导入路径用作 [`CACHES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES) 配置的 [`BACKEND`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES-BACKEND)，就像这样：

```python
CACHES = {
    "default": {
        "BACKEND": "path.to.backend",
    }
}
```

如果你要自己编写后端，可以把标准缓存后端当作参考实现。你可以在 Django 源码的 [django/core/cache/backends/](https://github.com/django/django/blob/main/django/core/cache/backends/) 目录里找到这些代码。

注意：除非有非常站得住脚的理由，例如某台主机不支持它们，否则你应当坚持使用 Django 自带的缓存后端。它们经过了充分测试，也有完善的文档。

### 缓存参数

每个缓存后端都可以接受额外的参数来控制缓存行为。这些参数以额外的键的形式写在 [`CACHES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES) 配置中。可用的参数如下：

- [`TIMEOUT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES-TIMEOUT)：缓存使用的默认超时时间，以秒为单位。该参数默认为 `300` 秒（5 分钟）。你可以把 `TIMEOUT` 设为 `None`，这样默认情况下缓存键永不过期。值为 `0` 会使键立即过期（相当于“不缓存”）。
- [`OPTIONS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES-OPTIONS)：应当传给缓存后端的任何选项。可用选项的列表随后端而异，由第三方库支撑的缓存后端会把它们的选项直接传给底层的缓存库。

  自己实现清理策略的缓存后端（即 `locmem`、`filesystem` 和 `database` 后端）会采用以下选项：

  - `MAX_ENTRIES`：在删除旧值之前，缓存中允许的最大条目数。该参数默认为 `300`。
  - `CULL_FREQUENCY`：达到 `MAX_ENTRIES` 时被清理的条目比例。实际比例是 `1 / CULL_FREQUENCY`，所以把 `CULL_FREQUENCY` 设为 `2`，就是在达到 `MAX_ENTRIES` 时清理掉一半条目。该参数应当是整数，默认为 `3`。

    `CULL_FREQUENCY` 的值为 `0` 意味着达到 `MAX_ENTRIES` 时会清空整个缓存。在某些后端上（尤其是 `database`），这会让清理变得*快得多*，代价是更多的缓存未命中。

  Memcached 和 Redis 后端会把 [`OPTIONS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES-OPTIONS) 的内容作为关键字参数传给客户端构造函数，从而可以对客户端行为做更高级的控制。用法示例见下文。
- [`KEY_PREFIX`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES-KEY_PREFIX)：一个字符串，会被自动包含（默认是前置）到 Django 服务器使用的所有缓存键中。

  详情参见[缓存文档](#cache-key-prefixing)。
- [`VERSION`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES-VERSION)：Django 服务器生成的缓存键的默认版本号。

  详情参见[缓存文档](#cache-versioning)。
- [`KEY_FUNCTION`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES-KEY_FUNCTION) 一个字符串，包含指向某个函数的点分路径，该函数定义如何把前缀、版本和键组合成最终的缓存键。

  详情参见[缓存文档](#cache-key-transformation)。

在这个例子中，配置了一个文件系统后端，超时为 60 秒，最大容量为 1000 个条目：

```python
CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.filebased.FileBasedCache",
        "LOCATION": "/var/tmp/django_cache",
        "TIMEOUT": 60,
        "OPTIONS": {"MAX_ENTRIES": 1000},
    }
}
```

下面是基于 `pylibmc` 的后端示例配置，它启用了二进制协议、SASL 认证和 `ketama` 行为模式：

```python
CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.memcached.PyLibMCCache",
        "LOCATION": "127.0.0.1:11211",
        "OPTIONS": {
            "binary": True,
            "username": "user",
            "password": "pass",
            "behaviors": {
                "ketama": True,
            },
        },
    }
}
```

下面是基于 `pymemcache` 的后端示例配置，它启用了客户端池化（通过让客户端保持连接来提升性能），把 memcache/网络错误视为缓存未命中，并在连接的 socket 上设置 `TCP_NODELAY` 标志：

```python
CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.memcached.PyMemcacheCache",
        "LOCATION": "127.0.0.1:11211",
        "OPTIONS": {
            "no_delay": True,
            "ignore_exc": True,
            "max_pool_size": 4,
            "use_pooling": True,
        },
    }
}
```

下面是基于 `redis` 的后端示例配置，它选择数据库 `10`（默认情况下 Redis 自带 16 个逻辑数据库），并设置自定义的[连接池类](https://github.com/redis/redis-py#connection-pools)（默认使用 `redis.ConnectionPool`）：

```python
CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.redis.RedisCache",
        "LOCATION": "redis://127.0.0.1:6379",
        "OPTIONS": {
            "db": "10",
            "pool_class": "redis.BlockingConnectionPool",
        },
    }
}
```

## 每站点缓存

缓存设置好之后，使用缓存最简单的方式就是缓存整个站点。你需要把 `'django.middleware.cache.UpdateCacheMiddleware'` 和 `'django.middleware.cache.FetchFromCacheMiddleware'` 加到 [`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE) 配置里，如下例所示：

```python
MIDDLEWARE = [
    "django.middleware.cache.UpdateCacheMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.cache.FetchFromCacheMiddleware",
]
```

> **注意**
>
> 不，这不是笔误：“update”中间件必须放在列表的第一个位置，而“fetch”中间件必须放在最后一个位置。具体细节有点晦涩，想了解完整来龙去脉请参阅下面的 [MIDDLEWARE 的顺序](#order-of-middleware)。

接下来，把下面这几个必需的配置项加进你的 Django 配置文件：

- [`CACHE_MIDDLEWARE_ALIAS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHE_MIDDLEWARE_ALIAS) – 用于存储的缓存别名。
- [`CACHE_MIDDLEWARE_SECONDS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHE_MIDDLEWARE_SECONDS) – 每个页面应被缓存的秒数，为整数。
- [`CACHE_MIDDLEWARE_KEY_PREFIX`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHE_MIDDLEWARE_KEY_PREFIX) – 如果多个站点共用同一个 Django 安装的同一份缓存，请把它设为站点名称，或任何对这个 Django 实例唯一、能避免键冲突的字符串。不在意的话就用空字符串。

`FetchFromCacheMiddleware` 会在请求头和响应头允许的情况下，缓存状态码为 200 的 GET 和 HEAD 响应。对同一 URL 带不同查询参数的请求会被视为不同的页面，分别缓存。这个中间件假定 HEAD 请求返回的响应头与对应的 GET 请求相同；在这种情况下，它可以为 HEAD 请求返回缓存的 GET 响应。

此外，`UpdateCacheMiddleware` 会自动在每个 [`HttpResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse) 里设置几个会影响[下游缓存](#downstream-caches)的响应头：

- 把 `Expires` 头设置为当前日期/时间加上已定义的 [`CACHE_MIDDLEWARE_SECONDS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHE_MIDDLEWARE_SECONDS)。
- 设置 `Cache-Control` 头，为页面给出 max age——同样取自 [`CACHE_MIDDLEWARE_SECONDS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHE_MIDDLEWARE_SECONDS) 配置项。

关于中间件的更多内容，参见[中间件](../http/middleware/index.md)。

如果某个视图设置了自己的缓存过期时间（也就是它的 `Cache-Control` 头里带有 `max-age` 部分），那么页面会被缓存到该过期时间，而不是 [`CACHE_MIDDLEWARE_SECONDS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHE_MIDDLEWARE_SECONDS)。借助 `django.views.decorators.cache` 里的装饰器，你可以轻松设置视图的过期时间（使用 [`cache_control()`](../http/decorators/index.md#django.views.decorators.cache.cache_control) 装饰器），或者对某个视图禁用缓存（使用 [`never_cache()`](../http/decorators/index.md#django.views.decorators.cache.never_cache) 装饰器）。关于这些装饰器的更多内容，参见[使用其他响应头](#controlling-cache-using-other-headers)一节。

如果把 [`USE_I18N`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-USE_I18N) 设为 `True`，生成的缓存键会包含当前激活的[语言](../i18n/index.md#term-language-code)名称（另见 [Django 如何发现语言偏好](../i18n/translation/index.md#how-django-discovers-language-preference)）。这样你就能轻松地缓存多语言站点，而不必自己创建缓存键。

当 [`USE_TZ`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-USE_TZ) 设为 `True` 时，缓存键还会包含[当前时区](../i18n/timezones/index.md#default-current-time-zone)。

## 每视图缓存

**django.views.decorators.cache.cache_page(*timeout*, ***, *cache=None*, *key_prefix=None*)**

使用缓存框架更精细的方式是缓存各个视图的输出。`django.views.decorators.cache` 定义了一个 `cache_page` 装饰器，它会自动为你缓存视图的响应：

```python
from django.views.decorators.cache import cache_page

@cache_page(60 * 15)
def my_view(request): ...
```

`cache_page` 只接受一个参数：缓存超时时间，以秒为单位。在上面的例子里，`my_view()` 视图的结果会被缓存 15 分钟。（注意我们为了可读性把它写成了 `60 * 15`。`60 * 15` 会被求值为 `900`——也就是 15 分钟乘以每分钟 60 秒。）

`cache_page` 设置的缓存超时优先于 `Cache-Control` 头中的 `max-age` 指令。

和每站点缓存一样，每视图缓存也是按 URL 来生成键的。如果多个 URL 指向同一个视图，每个 URL 会被分别缓存。继续用 `my_view` 的例子，如果你的 URLconf 长这样：

```python
urlpatterns = [
    path("foo/<int:code>/", my_view),
]
```

那么对 `/foo/1/` 和 `/foo/23/` 的请求会被分别缓存，这正如你所料。但一旦某个特定 URL（例如 `/foo/23/`）被请求过，之后对该 URL 的请求就会使用缓存。

`cache_page` 还可以接受一个可选的关键字参数 `cache`，用来指示装饰器在缓存视图结果时使用某个特定的缓存（来自你的 [`CACHES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES) 配置）。默认会使用 `default` 缓存，但你可以指定任何想要的缓存：

```python
@cache_page(60 * 15, cache="special_cache")
def my_view(request): ...
```

你也可以针对单个视图覆盖缓存前缀。`cache_page` 接受一个可选的关键字参数 `key_prefix`，它的工作方式与中间件的 [`CACHE_MIDDLEWARE_KEY_PREFIX`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHE_MIDDLEWARE_KEY_PREFIX) 配置相同。可以这样使用：

```python
@cache_page(60 * 15, key_prefix="site1")
def my_view(request): ...
```

`key_prefix` 和 `cache` 参数可以一起指定。`key_prefix` 参数与 [`CACHES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES) 下指定的 [`KEY_PREFIX`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES-KEY_PREFIX) 会被连接起来。

此外，`cache_page` 会自动在响应中设置 `Cache-Control` 和 `Expires` 头，它们会影响[下游缓存](#downstream-caches)。

> **响应在响应中间件运行之前就被缓存**
>
> `cache_page` 面向的是可以安全地对同一 URL 的请求重复使用的内容。它不会自动根据认证、会话、cookie 或其他与请求相关的状态来区分。
>
> 由于它是直接包装视图的装饰器，响应会在响应中间件运行之前被缓存。如果缓存的区分取决于响应中间件，请确保它在响应被缓存之前运行。例如，在缓存包含受 CSRF 保护表单的视图时，请遵循[将 CSRF 保护与缓存一起使用](https://docs.djangoproject.com/en/6.1/howto/csrf/#csrf-cache-page)的说明，以确保先设置好 `Vary` 头。

### 在 URLconf 中指定每视图缓存

上一节里的例子把“视图已被缓存”这件事写死了，因为 `cache_page` 会就地修改 `my_view` 函数。这种做法把你的视图与缓存系统耦合在一起，出于几个原因并不理想。例如，你可能想在另一个不带缓存的站点上复用这些视图函数，或者你可能想把视图分发给那些希望在不被缓存的情况下使用它们的人。这些问题的解决方案是在 URLconf 中指定每视图缓存，而不是写在视图函数旁边。

你可以在 URLconf 中引用视图函数时用 `cache_page` 把它包起来。下面是前面的那份旧 URLconf：

```python
urlpatterns = [
    path("foo/<int:code>/", my_view),
]
```

下面是把 `my_view` 包进 `cache_page` 的同一份代码：

```python
from django.views.decorators.cache import cache_page

urlpatterns = [
    path("foo/<int:code>/", cache_page(60 * 15)(my_view)),
]
```

## 模板片段缓存

如果你想要更多的控制，还可以用 `cache` 模板标签来缓存模板片段。为了让模板能使用这个标签，请在模板顶部附近写上 `{% load cache %}`。

`{% cache %}` 模板标签会在给定时间内缓存该块的内容。它至少接受两个参数：缓存超时时间（秒），以及给这个缓存片段起的名字。如果超时时间为 `None`，片段会被永久缓存。名字会按原样使用，不要用变量。例如：

```html+django
{% load cache %}
{% cache 500 sidebar %}
    .. sidebar ..
{% endcache %}
```

有时你可能想根据片段内部出现的某些动态数据来缓存片段的多份副本。例如，你可能希望上一例中用到的侧边栏为站点的每个用户各缓存一份。为此，可以给 `{% cache %}` 模板标签额外传一个或多个参数——它们可以是带或不带过滤器的变量——当这些值被转换成字符串时，就能唯一标识这个缓存片段：

```html+django
{% load cache %}
{% cache 500 sidebar request.user.username %}
    .. sidebar for logged-in user ..
{% endcache %}
```

> **参数值会被转换成字符串**
>
> 由于参数值在创建缓存键时会被转换成字符串，请仔细考虑唯一性，避免把同一个片段返回给共享同一字符串表示的两个不同值，例如 `None` 和 `"None"`。避免传入模型实例，因为它的 `__str__()` 不保证唯一。方便的是，在上面的例子里，对于默认的 `User` 模型，`request.user.username` 是唯一的。

如果把 [`USE_I18N`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-USE_I18N) 设为 `True`，每站点中间件缓存会[遵循当前激活的语言](#i18n-cache-key)。对于 `cache` 模板标签，你可以使用模板中可用的[翻译专用变量](../i18n/translation/index.md#template-translation-vars)之一来达到同样的效果：

```html+django
{% load i18n %}
{% load cache %}

{% get_current_language as LANGUAGE_CODE %}

{% cache 600 welcome LANGUAGE_CODE %}
    {% translate "Welcome to example.com" %}
{% endcache %}
```

缓存超时时间可以是模板变量，只要该模板变量求值为整数值。例如，如果模板变量 `my_timeout` 的值是 `600`，那么下面两个例子是等价的：

```html+django
{% cache 600 sidebar %} ... {% endcache %}
{% cache my_timeout sidebar %} ... {% endcache %}
```

这个特性在避免模板中的重复时很有用。你可以在一个地方把超时时间设置到变量里，然后复用这个值。

默认情况下，cache 标签会尝试使用名为“template_fragments”的缓存。如果不存在这样的缓存，它会回退到使用默认缓存。你可以用 `using` 关键字参数选择要使用的其他缓存后端，它必须是该标签的最后一个参数。

```html+django
{% cache 300 local-thing ...  using="localcache" %}
```

指定的缓存名称若未配置，会被视为错误。

**django.core.cache.utils.make_template_fragment_key(*fragment_name*, *vary_on=None*)**

如果你想获得某个被缓存片段所用的缓存键，可以使用 `make_template_fragment_key`。`fragment_name` 与 `cache` 模板标签的第二个参数相同；`vary_on` 是传给该标签的所有额外参数的列表。这个函数在使缓存项失效或覆盖缓存项时很有用，例如：

```pycon
>>> from django.core.cache import cache
>>> from django.core.cache.utils import make_template_fragment_key
# cache key for {% cache 500 sidebar username %}
>>> key = make_template_fragment_key("sidebar", [username])
>>> cache.delete(key)  # invalidates cached template fragment
True
```

## 底层缓存 API

有时候，缓存整个渲染好的页面并不能带来多少好处，事实上反而是一种不方便的过度设计。

譬如说，你的站点里有一个视图，它的结果取决于几个开销很大的查询，而这些查询的结果会以不同的间隔变化。这种情况下，使用每站点缓存或每视图缓存策略所提供的全页面缓存并不理想，因为你不希望缓存整个结果（有些数据变化频繁），但仍然希望缓存那些很少变化的结果。

针对这类情况，Django 提供了底层缓存 API。你可以用这个 API 以任意粒度把对象存入缓存。任何能安全 pickle 的 Python 对象都可以缓存：字符串、字典、模型对象列表等等。（大多数常见的 Python 对象都能 pickle；关于 pickle 的更多信息请参阅 [`Python 文档`](https://docs.python.org/3/library/pickle.html#module-pickle)。）

### 访问缓存

**django.core.cache.caches**

你可以通过一个类似字典的对象 `django.core.cache.caches` 访问 [`CACHES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES) 配置中定义的各种缓存。在同一线程中重复请求同一个别名会返回同一个对象。

```pycon
>>> from django.core.cache import caches
>>> cache1 = caches["myalias"]
>>> cache2 = caches["myalias"]
>>> cache1 is cache2
True
```

如果指定的键不存在，会抛出 `InvalidCacheBackendError`。

为了提供线程安全性，每个线程会得到缓存后端的不同实例。

**django.core.cache.cache**

作为快捷方式，默认缓存以 `django.core.cache.cache` 的形式提供：

```pycon
>>> from django.core.cache import cache
```

这个对象等价于 `caches['default']`。

### 基本用法

基本接口是：

**cache.set(*key*, *value*, *timeout=DEFAULT_TIMEOUT*, *version=None*)**

```pycon
>>> cache.set("my_key", "hello, world!", 30)
```

**cache.get(*key*, *default=None*, *version=None*)**

```pycon
>>> cache.get("my_key")
'hello, world!'
```

`key` 应该是一个 `str`，`value` 可以是任何可 pickle 的 Python 对象。

`timeout` 参数是可选的，默认取 [`CACHES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES) 配置中相应后端的 `timeout` 参数（上面已解释）。它是值应被存储在缓存中的秒数。给 `timeout` 传入 `None` 会让值被永久缓存。`timeout` 为 `0` 则不会缓存该值。

如果对象不在缓存中，`cache.get()` 返回 `None`：

```pycon
>>> # Wait 30 seconds for 'my_key' to expire...
>>> cache.get("my_key")
None
```

如果你需要判断对象是否存在于缓存中，而你又存了一个字面值 `None`，那就用一个哨兵对象作为默认值：

```pycon
>>> sentinel = object()
>>> cache.get("my_key", sentinel) is sentinel
False
>>> # Wait 30 seconds for 'my_key' to expire...
>>> cache.get("my_key", sentinel) is sentinel
True
```

`cache.get()` 可以接受一个 `default` 参数。它指定当对象不在缓存中时应返回哪个值：

```pycon
>>> cache.get("my_key", "has expired")
'has expired'
```

**cache.add(*key*, *value*, *timeout=DEFAULT_TIMEOUT*, *version=None*)**

如果只想在键不存在时才添加，请使用 `add()` 方法。它接受与 `set()` 相同的参数，但如果指定的键已存在，它不会尝试更新缓存：

```pycon
>>> cache.set("add_key", "Initial value")
>>> cache.add("add_key", "New value")
>>> cache.get("add_key")
'Initial value'
```

如果你需要知道 `add()` 是否把值存进了缓存，可以检查它的返回值。如果值被存储，它返回 `True`，否则返回 `False`。

**cache.get_or_set(*key*, *default*, *timeout=DEFAULT_TIMEOUT*, *version=None*)**

如果你想获取某个键的值，或者在键不在缓存中时设置一个值，可以用 `get_or_set()` 方法。它接受与 `get()` 相同的参数，但默认值会被设为该键的新缓存值，而不是被返回：

```pycon
>>> cache.get("my_new_key")  # returns None
>>> cache.get_or_set("my_new_key", "my new value", 100)
'my new value'
```

你也可以把任何可调用对象作为 *default* 传入：

```pycon
>>> import datetime
>>> cache.get_or_set("some-timestamp-key", datetime.datetime.now)
datetime.datetime(2014, 12, 11, 0, 15, 49, 457920)
```

**cache.get_many(*keys*, *version=None*)**

还有一个只访问一次缓存的 `get_many()` 接口。`get_many()` 返回一个字典，里面包含你请求的、且确实存在于缓存中（尚未过期）的所有键：

```pycon
>>> cache.set("a", 1)
>>> cache.set("b", 2)
>>> cache.set("c", 3)
>>> cache.get_many(["a", "b", "c"])
{'a': 1, 'b': 2, 'c': 3}
```

**cache.set_many(*dict*, *timeout*)**

为了更高效地设置多个值，可以用 `set_many()` 传入一个键值对字典：

```pycon
>>> cache.set_many({"a": 1, "b": 2, "c": 3})
>>> cache.get_many(["a", "b", "c"])
{'a': 1, 'b': 2, 'c': 3}
```

和 `cache.set()` 一样，`set_many()` 接受一个可选的 `timeout` 参数。

在受支持的后端（memcached）上，`set_many()` 会返回一个插入失败的键列表。

**cache.delete(*key*, *version=None*)**

你可以用 `delete()` 显式删除键，以清除某个特定对象的缓存：

```pycon
>>> cache.delete("a")
True
```

如果键被成功删除，`delete()` 返回 `True`，否则返回 `False`。

**cache.delete_many(*keys*, *version=None*)**

如果你想一次清除一批键，`delete_many()` 可以接受一个待清除的键列表：

```pycon
>>> cache.delete_many(["a", "b", "c"])
```

**cache.clear()**

最后，如果你想删除缓存中的所有键，请使用 `cache.clear()`。要小心：`clear()` 会从缓存中移除*所有内容*，而不只是你的应用设置的键：

```pycon
>>> cache.clear()
```

**cache.touch(*key*, *timeout=DEFAULT_TIMEOUT*, *version=None*)**

`cache.touch()` 为某个键设置新的过期时间。例如，要把某个键的过期时间更新为从现在起 10 秒后：

```pycon
>>> cache.touch("a", 10)
True
```

和其他方法一样，`timeout` 参数是可选的，默认取 [`CACHES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES) 配置中相应后端的 `TIMEOUT` 选项。

如果键被成功 touch，`touch()` 返回 `True`，否则返回 `False`。

**cache.incr(*key*, *delta=1*, *version=None*)**

**cache.decr(*key*, *delta=1*, *version=None*)**

你也可以分别用 `incr()` 或 `decr()` 方法对已存在的键进行递增或递减。默认情况下，现有的缓存值会被加 1 或减 1。通过给递增/递减调用提供参数，可以指定其他递增/递减量。如果你试图对不存在的缓存键执行递增或递减，会抛出 ValueError：

```pycon
>>> cache.set("num", 1)
>>> cache.incr("num")
2
>>> cache.incr("num", 10)
12
>>> cache.decr("num")
11
>>> cache.decr("num", 5)
6
```

> **注意**
>
> `incr()`/`decr()` 方法并不保证是原子的。在那些支持原子递增/递减的后端（最值得注意的是 memcached 后端）上，递增和递减操作会是原子的。但如果后端本身不提供递增/递减操作，它就会用“先取出再更新”的两步方式实现。

**cache.close()**

如果缓存后端有实现，你可以用 `close()` 关闭与缓存的连接。

```pycon
>>> cache.close()
```

> **注意**
>
> 对于没有实现 `close` 方法的缓存，这是一个空操作。

> **注意**
>
> 基础方法的异步版本带有 `a` 前缀，例如 `cache.aadd()` 或 `cache.adelete_many()`。更多细节参见[异步支持](#id16)。

### 缓存键前缀

如果你在多台服务器之间，或在生产环境与开发环境之间共享一个缓存实例，那么一台服务器缓存的数据有可能被另一台服务器使用。如果不同服务器上缓存数据的格式不同，这会导致一些非常难以诊断的问题。

为了防止这种情况，Django 提供了为一台服务器所用的所有缓存键加上前缀的能力。当某个缓存键被保存或读取时，Django 会自动用 [`KEY_PREFIX`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES-KEY_PREFIX) 缓存配置的值给缓存键加前缀。

通过确保每个 Django 实例都有不同的 [`KEY_PREFIX`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES-KEY_PREFIX)，你可以确保缓存值之间不会发生冲突。

### 缓存版本管理

当你修改使用缓存值的运行中代码时，可能需要清除已有的缓存值。最简单的做法是清空整个缓存，但这可能导致那些仍然有效且有用的缓存值丢失。

Django 提供了更好的方式来针对单个缓存值。Django 的缓存框架有一个系统范围的版本标识符，通过 [`VERSION`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES-VERSION) 缓存配置指定。这个配置的值会自动与缓存前缀以及用户提供的缓存键组合起来，得到最终的缓存键。

默认情况下，任何键请求都会自动包含站点的默认缓存键版本。不过，底层缓存函数都带有 `version` 参数，所以你可以指定特定的缓存键版本来设置或获取。例如：

```pycon
>>> # Set version 2 of a cache key
>>> cache.set("my_key", "hello world!", version=2)
>>> # Get the default version (assuming version=1)
>>> cache.get("my_key")
None
>>> # Get version 2 of the same key
>>> cache.get("my_key", version=2)
'hello world!'
```

特定键的版本可以用 `incr_version()` 和 `decr_version()` 方法递增和递减。这样就能把特定的键提升到新版本，而不影响其他键。继续前面的例子：

```pycon
>>> # Increment the version of 'my_key'
>>> cache.incr_version("my_key")
>>> # The default version still isn't available
>>> cache.get("my_key")
None
# Version 2 isn't available, either
>>> cache.get("my_key", version=2)
None
>>> # But version 3 *is* available
>>> cache.get("my_key", version=3)
'hello world!'
```

### 缓存键转换

如前面两节所述，用户提供的缓存键不会被原样使用——它会与缓存前缀和键版本组合起来，产生最终的缓存键。默认情况下，这三部分用冒号连接，生成最终的字符串：

```python
def make_key(key, key_prefix, version):
    return "%s:%s:%s" % (key_prefix, version, key)
```

如果你想用不同的方式组合这些部分，或者对最终的键做其他处理（例如对键的各部分取哈希摘要），可以提供自定义的键函数。

[`KEY_FUNCTION`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES-KEY_FUNCTION) 缓存配置指定了一个指向函数的点分路径，该函数与上面 `make_key()` 的原型匹配。如果提供了这个配置，就会用这个自定义键函数代替默认的键组合函数。

### 缓存键警告

memcached 是最常用的生产缓存后端，它不允许缓存键超过 250 个字符，也不允许包含空白字符或控制字符，使用这样的键会导致异常。为了鼓励编写可移植的缓存代码并尽量减少意外，其他内置缓存后端在使用了会在 memcached 上出错的键时，会发出警告（`django.core.cache.backends.base.CacheKeyWarning`）。

如果你使用的生产后端可以接受更宽范围的键（自定义后端，或者某个非 memcached 的内置后端），并且想在不产生警告的情况下使用更宽的范围，可以在你某个 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 的 `management` 模块里用下面这段代码让 `CacheKeyWarning` 静默：

```python
import warnings

from django.core.cache import CacheKeyWarning

warnings.simplefilter("ignore", CacheKeyWarning)
```

如果你反而想为某个内置后端提供自定义的键校验逻辑，可以继承它，只覆盖 `validate_key` 方法，并按照[使用自定义缓存后端](#id9)的说明操作。例如，要为 `locmem` 后端这样做，请把这段代码放到一个模块里：

```python
from django.core.cache.backends.locmem import LocMemCache

class CustomLocMemCache(LocMemCache):
    def validate_key(self, key):
        """Custom validation, raising exceptions or warnings as needed."""
        ...
```

……然后在 [`CACHES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES) 配置的 [`BACKEND`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHES-BACKEND) 部分使用指向这个类的 Python 点分路径。

## 异步支持

Django 对异步缓存后端的支持还在发展中，但尚不支持异步缓存。这会在未来的版本中提供。

`django.core.cache.backends.base.BaseCache` 拥有[所有基础方法](#cache-basic-interface)的异步版本。按照约定，所有方法的异步版本都带有 `a` 前缀。默认情况下，两种版本的参数相同：

```pycon
>>> await cache.aset("num", 1)
>>> await cache.ahas_key("num")
True
```

## 下游缓存

到目前为止，本文档关注的是缓存你自己的数据。但另一种缓存类型也与 Web 开发相关：由“下游”缓存执行的缓存。这些系统甚至在请求到达你的网站之前就为用户缓存页面。

下面是下游缓存的几个例子：

- 使用 HTTP 时，你的 ISP 可能会缓存某些页面，所以如果你从 `http://example.com/` 请求一个页面，你的 ISP 会在不直接访问 example.com 的情况下把页面发给你。example.com 的维护者对这种缓存一无所知；ISP 位于 example.com 和你的 Web 浏览器之间，透明地处理所有缓存。这种缓存在 HTTPS 下是不可能的，因为那会构成中间人攻击。
- 你的 Django 网站可能位于一个*代理缓存*之后，例如 Squid Web Proxy Cache（[http://www.squid-cache.org/](http://www.squid-cache.org/)），它为了提升性能而缓存页面。在这种情况下，每个请求会先由代理处理，只有在需要时才会传给你的应用。
- 你的 Web 浏览器也会缓存页面。如果某个网页发出了相应的响应头，浏览器在后续请求该页面时会使用本地缓存的副本，甚至不会再联系该网页来检查它是否变化。

下游缓存能很好地提升效率，但它也有危险：许多网页的内容会因认证以及一系列其他变量而不同，而单纯基于 URL 盲目保存页面的缓存系统，可能会把不正确或敏感的数据暴露给之后访问这些页面的访客。

例如，如果你运营一个 Web 邮件系统，那么“收件箱”页面的内容取决于哪个用户登录。如果某个 ISP 盲目缓存了你的站点，那么第一个通过该 ISP 登录的用户，其用户专属的收件箱页面会被缓存下来，供之后访问该站点的访客使用。这可不太妙。

幸运的是，HTTP 为这个问题提供了解决方案。有一些 HTTP 头可以指示下游缓存根据指定的变量来区分缓存内容，并告诉缓存机制不要缓存特定页面。我们将在后续章节中了解其中一些响应头。

## 使用 `Vary` 头

`Vary` 头定义了缓存机制在构建其缓存键时应考虑哪些请求头。例如，如果某个网页的内容取决于用户的语言偏好，就说这个页面“按语言变化”（vary on language）。

默认情况下，Django 的缓存系统使用请求的完整 URL 来创建缓存键——例如 `"https://www.example.com/stories/2005/?order_by=author"`。这意味着对该 URL 的每个请求都会使用同一个缓存版本，而不管诸如 cookie 或语言偏好之类的 user-agent 差异。不过，如果这个页面根据不同请求头（例如 cookie、语言或 user-agent）产生不同的内容，你就需要用 `Vary` 头告诉缓存机制，页面输出取决于这些内容。

要在 Django 中做到这一点，请使用方便的 [`django.views.decorators.vary.vary_on_headers()`](../http/decorators/index.md#django.views.decorators.vary.vary_on_headers) 视图装饰器，像这样：

```python
from django.views.decorators.vary import vary_on_headers

@vary_on_headers("User-Agent")
def my_view(request): ...
```

在这种情况下，缓存机制（例如 Django 自带的缓存中间件）会为每个唯一的 user-agent 分别缓存该页面的一个版本。

使用 `vary_on_headers` 装饰器而不是手动设置 `Vary` 头（比如用 `response.headers['Vary'] =
'user-agent'`）的好处是，装饰器是向 `Vary` 头*追加*内容（这个头可能已经存在），而不是从头设置它、并可能覆盖掉原本已在其中的内容。

你可以给 `vary_on_headers()` 传多个头：

```python
@vary_on_headers("User-Agent", "Cookie")
def my_view(request): ...
```

这告诉下游缓存要按*两者*变化，这意味着 user-agent 和 cookie 的每种组合都会有各自的缓存值。例如，user-agent 为 `Mozilla`、cookie 值为 `foo=bar` 的请求，会被视为与 user-agent 为 `Mozilla`、cookie 值为 `foo=ham` 的请求不同。

因为按 cookie 变化太常见了，所以有一个 [`django.views.decorators.vary.vary_on_cookie()`](../http/decorators/index.md#django.views.decorators.vary.vary_on_cookie) 装饰器。下面这两个视图是等价的：

```python
@vary_on_cookie
def my_view(request): ...

@vary_on_headers("Cookie")
def my_view(request): ...
```

传给 `vary_on_headers` 的头名大小写不敏感；`"User-Agent"` 和 `"user-agent"` 是同一回事。

你也可以直接使用辅助函数 [`django.utils.cache.patch_vary_headers()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.cache.patch_vary_headers)。这个函数会设置或追加 `Vary` 头。例如：

```python
from django.shortcuts import render
from django.utils.cache import patch_vary_headers

def my_view(request):
    ...
    response = render(request, "template_name", context)
    patch_vary_headers(response, ["Cookie"])
    return response
```

`patch_vary_headers` 的第一个参数是一个 [`HttpResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse) 实例，第二个参数是由大小写不敏感的头名组成的列表/元组。

关于 Vary 头的更多内容，参见[**Vary 官方规范**](https://datatracker.ietf.org/doc/html/rfc9110.html#section-12.5.5)。

> **`CacheMiddleware` 会自动按 `Authorization` 变化**
>
> 尽管考虑到 [**RFC 9111 第 3.5 节**](https://datatracker.ietf.org/doc/html/rfc9111.html#section-3.5) 允许缓存避免重用已认证的响应，按 `Authorization` 变化并非严格必需，但 Django 的 `CacheMiddleware` 还是会将 `Authorization` 加入 `Vary` 头，以简化缓存键的构造。

Django 6.0.6 中的变化：

以前，`UpdateCacheMiddleware` 对于带有 `Authorization` 头的请求不会按它变化。

## 控制缓存：使用其他响应头

缓存的其他问题涉及数据的隐私性，以及在一层层缓存中数据应该存储在何处。

用户通常面临两类缓存：自己的浏览器缓存（私有缓存）和服务提供商的缓存（公共缓存）。公共缓存由多个用户共用，并由别人控制。这在敏感数据上会带来问题——比如说，你并不希望自己的银行账号被存储在公共缓存里。所以 Web 应用需要一种方式来告诉缓存哪些数据是私有的、哪些是公共的。

解决方案是声明某个页面的缓存应该是“私有”的。要在 Django 中做到这一点，请使用 [`cache_control()`](../http/decorators/index.md#django.views.decorators.cache.cache_control) 视图装饰器。示例：

```python
from django.views.decorators.cache import cache_control

@cache_control(private=True)
def my_view(request): ...
```

这个装饰器会在背后负责发送相应的 HTTP 头。

注意，缓存控制设置“private”和“public”是互斥的。如果应当设置“private”，装饰器会确保“public”指令被移除（反之亦然）。这两个指令的一个示例用法是同时提供私有和公共条目的博客站点。公共条目可以被任何共享缓存缓存。下面的代码使用了 [`patch_cache_control()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.cache.patch_cache_control)，这是手动修改缓存控制头的方式（[`cache_control()`](../http/decorators/index.md#django.views.decorators.cache.cache_control) 装饰器内部会调用它）：

```python
from django.views.decorators.cache import patch_cache_control
from django.views.decorators.vary import vary_on_cookie

@vary_on_cookie
def list_blog_entries_view(request):
    if request.user.is_anonymous:
        response = render_only_public_entries()
        patch_cache_control(response, public=True)
    else:
        response = render_private_and_public_entries(request.user)
        patch_cache_control(response, private=True)

    return response
```

你也可以用其他方式控制下游缓存（关于 HTTP 缓存的细节参见 [**RFC 9111**](https://datatracker.ietf.org/doc/html/rfc9111.html)）。例如，即使你不使用 Django 的服务端缓存框架，仍然可以用 [**max-age**](https://datatracker.ietf.org/doc/html/rfc9111.html#section-5.2.2.1) 指令告诉客户端把某个视图缓存一段时间：

```python
from django.views.decorators.cache import cache_control

@cache_control(max_age=3600)
def my_view(request): ...
```

（如果你*确实*使用了缓存中间件，它已经会用 [`CACHE_MIDDLEWARE_SECONDS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CACHE_MIDDLEWARE_SECONDS) 配置的值设置 `max-age`。在这种情况下，[`cache_control()`](../http/decorators/index.md#django.views.decorators.cache.cache_control) 装饰器中自定义的 `max_age` 会优先，并且各个头的值会被正确地合并。）

任何合法的 `Cache-Control` 响应指令在 `cache_control()` 中都是合法的。这里还有一些例子：

- `no_transform=True`
- `must_revalidate=True`
- `stale_while_revalidate=num_seconds`
- `no_cache=True`

已知指令的完整列表可以在 [IANA 注册表](https://www.iana.org/assignments/http-cache-directives/http-cache-directives.xhtml)中找到（注意并非所有指令都适用于响应）。

如果你想用响应头彻底禁用缓存，[`never_cache()`](../http/decorators/index.md#django.views.decorators.cache.never_cache) 是一个视图装饰器，它会添加响应头以确保响应不会被浏览器或其他缓存缓存。示例：

```python
from django.views.decorators.cache import never_cache

@never_cache
def myview(request): ...
```

## `MIDDLEWARE` 的顺序

如果你使用缓存中间件，把每一半放在 [`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE) 配置中正确的位置很重要。这是因为缓存中间件需要知道按哪些头来变化缓存存储。中间件在可以的时候总会向 `Vary` 响应头添加一些内容。

`UpdateCacheMiddleware` 在响应阶段运行，而响应阶段中间件是按相反顺序运行的，所以列表顶部的项在响应阶段会*最后*运行。因此，你需要确保 `UpdateCacheMiddleware` 出现在任何可能向 `Vary` 头添加内容的其他中间件*之前*。下面这些中间件模块会这样做：

- `SessionMiddleware` 添加 `Cookie`
- `GZipMiddleware` 添加 `Accept-Encoding`
- `LocaleMiddleware` 添加 `Accept-Language`

另一方面，`FetchFromCacheMiddleware` 在请求阶段运行，而请求阶段中间件是从前到后应用的，所以列表顶部的项在请求阶段会*最先*运行。`FetchFromCacheMiddleware` 也需要在其他中间件更新 `Vary` 头之后运行，所以 `FetchFromCacheMiddleware` 必须放在任何会这样做的项*之后*。
