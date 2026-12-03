---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/gis/geoip2/
source_hash: sha256:6f2ebe139d142bc3c44d2020cdf9a5c1ff99b70d1e569e943bb001c21af8fa85
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 使用 GeoIP2 进行地理定位

## 概述

[`GeoIP2`](#django.contrib.gis.geoip2.GeoIP2) 对象是 [MaxMind geoip2 Python 库](https://pypi.org/project/geoip2/)的封装。[[1]](#id5)

要执行基于 IP 的地理定位，[`GeoIP2`](#django.contrib.gis.geoip2.GeoIP2) 对象需要 [geoip2](https://pypi.org/project/geoip2/) Python 软件包，以及二进制格式的 GeoIP `Country` 和/或 `City` 数据集（CSV 文件不能用！），这些数据集可以从比如 [MaxMind](https://dev.maxmind.com/geoip/geolite2-free-geolocation-data) 或 [DB-IP](https://db-ip.com/db/lite.php) 网站下载。获取 `GeoLite2-Country.mmdb.gz` 和 `GeoLite2-City.mmdb.gz` 文件，并把它们解压到与 [`GEOIP_PATH`](#std-setting-GEOIP_PATH) 配置对应的目录中。

此外，建议安装 [libmaxminddb C 库](https://github.com/maxmind/libmaxminddb/)，这样 `geoip2` 就可以利用 C 库更快的速度。

## 示例

下面是它的一个用法示例：

```pycon
>>> from django.contrib.gis.geoip2 import GeoIP2
>>> g = GeoIP2()
>>> g.country("google.com")
{'continent_code': 'NA',
 'continent_name': 'North America',
 'country_code': 'US',
 'country_name': 'United States',
 'is_in_european_union': False}
>>> g.city("72.14.207.99")
{'accuracy_radius': 1000,
 'city': 'Mountain View',
 'continent_code': 'NA',
 'continent_name': 'North America',
 'country_code': 'US',
 'country_name': 'United States',
 'is_in_european_union': False,
 'latitude': 37.419200897216797,
 'longitude': -122.05740356445312,
 'metro_code': 807,
 'postal_code': '94043',
 'region_code': 'CA',
 'region_name': 'California',
 'time_zone': 'America/Los_Angeles',
 'dma_code': 807,
 'region': 'CA'}
>>> g.lat_lon("salon.com")
(39.0437, -77.4875)
>>> g.lon_lat("uh.edu")
(-95.4342, 29.834)
>>> g.geos("24.124.1.80").wkt
'POINT (-97 38)'
```

## API 参考

**class GeoIP2(*path=None*, *cache=0*, *country=None*, *city=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/geoip2.py#L51)**

`GeoIP` 对象不需要任何参数即可使用默认设置。不过，至少应当把 [`GEOIP_PATH`](#std-setting-GEOIP_PATH) 配置设置为你的 GeoIP 数据集所在位置的路径。可以使用以下初始化关键字来定制任何默认值。

| 关键字参数 | 描述 |
|---|---|
| `path` | GeoIP 数据所在的基础目录，或者城市或国家数据文件（`.mmdb`）所在的完整路径。假定城市和国家数据集都位于该目录中；会覆盖 [`GEOIP_PATH`](#std-setting-GEOIP_PATH) 配置。 |
| `cache` | 打开 GeoIP 数据集时的缓存设置。可以是一个处于 (0, 1, 2, 4, 8) 中的整数，分别对应 `MODE_AUTO`、`MODE_MMAP_EXT`、`MODE_MMAP` 和 `GEOIP_INDEX_CACHE` `MODE_MEMORY` C API 设置。默认为 0（`MODE_AUTO`）。 |
| `country` | GeoIP 国家数据文件的名称。默认为 `GeoLite2-Country.mmdb`。设置该关键字会覆盖 [`GEOIP_COUNTRY`](#std-setting-GEOIP_COUNTRY) 配置。 |
| `city` | GeoIP 城市数据文件的名称。默认为 `GeoLite2-City.mmdb`。设置该关键字会覆盖 [`GEOIP_CITY`](#std-setting-GEOIP_CITY) 配置。 |

## 方法

### 查询

以下所有查询例程都可以接受 [`IPv4Address`](https://docs.python.org/3/library/ipaddress.html#ipaddress.IPv4Address) 或 [`IPv6Address`](https://docs.python.org/3/library/ipaddress.html#ipaddress.IPv6Address) 实例、字符串形式的 IP 地址，或完全限定域名（FQDN）。例如，`IPv4Address("205.186.163.125")`、`"205.186.163.125"` 和 `"djangoproject.com"` 都是合法的查询参数。

**GeoIP2.city(*query*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/geoip2.py#L164)**

返回给定查询的城市信息字典。字典中的某些值可能是未定义的（`None`）。

**GeoIP2.country(*query*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/geoip2.py#L200)**

返回给定查询的国家代码和国家名称组成的字典。

**GeoIP2.country_code(*query*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/geoip2.py#L192)**

返回与查询对应的国家代码。

**GeoIP2.country_name(*query*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/geoip2.py#L196)**

返回与查询对应的国家名称。

### 坐标获取

**GeoIP2.lon_lat(*query*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/geoip2.py#L215)**

返回 (经度, 纬度) 的坐标元组。

**GeoIP2.lat_lon(*query*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/geoip2.py#L220)**

返回 (纬度, 经度) 的坐标元组，

**GeoIP2.geos(*query*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/geoip2.py#L225)**

返回与查询对应的 [`Point`](../geos/index.md#django.contrib.gis.geos.Point) 对象。

## 配置

### `GEOIP_PATH`

一个字符串或 [`pathlib.Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path)，指定 GeoIP 数据文件所在的目录。除非在初始化 [`GeoIP2`](#django.contrib.gis.geoip2.GeoIP2) 对象时用 `path` 关键字手动指定，否则该配置是*必需的*。

### `GEOIP_COUNTRY`

用于 GeoIP 国家数据文件的基本文件名。默认为 `'GeoLite2-Country.mmdb'`。

### `GEOIP_CITY`

用于 GeoIP 城市数据文件的基本文件名。默认为 `'GeoLite2-City.mmdb'`。

## 异常

**exception GeoIP2Exception[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/geoip2.py#L47)**

当 [`GeoIP2`](#django.contrib.gis.geoip2.GeoIP2) 封装中出现错误时抛出的异常。来自底层 `geoip2` 库的异常会原样传递。

脚注

[[1](#id1)] GeoIP(R) 是 MaxMind, Inc. 的注册商标。
