---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/gis/measure/
source_hash: sha256:7a9fbc92b33efdfda8f332fda9d7b2a7126c3b2226c6cfbfb3368b3e0f40d806
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 度量对象

[`django.contrib.gis.measure`](#module-django.contrib.gis.measure) 模块包含一些对象，可以方便地表示距离和面积的度量单位。[[1]](#id3) 具体来说，它实现了两个对象：[`Distance`](#django.contrib.gis.measure.Distance) 和 [`Area`](#django.contrib.gis.measure.Area)——两者分别可以通过便捷别名 [`D`](#django.contrib.gis.measure.D) 和 [`A`](#django.contrib.gis.measure.A) 访问。

## 示例

[`Distance`](#django.contrib.gis.measure.Distance) 对象可以使用一个表示单位上下文的关键字参数来实例化。在下面的示例中，两个不同的距离对象分别以公里（`km`）和英里（`mi`）为单位实例化：

```pycon
>>> from django.contrib.gis.measure import D, Distance
>>> d1 = Distance(km=5)
>>> print(d1)
5.0 km
>>> d2 = D(mi=5)  # `D` is an alias for `Distance`
>>> print(d2)
5.0 mi
```

要进行换算，访问首选单位的属性即可得到换算后的距离量：

```pycon
>>> print(d1.mi)  # Converting 5 kilometers to miles
3.10685596119
>>> print(d2.km)  # Converting 5 miles to kilometers
8.04672
```

此外，距离对象之间还可以进行算术运算：

```pycon
>>> print(d1 + d2)  # Adding 5 miles to 5 kilometers
13.04672 km
>>> print(d2 - d1)  # Subtracting 5 kilometers from 5 miles
1.89314403881 mi
```

两个 [`Distance`](#django.contrib.gis.measure.Distance) 对象相乘会得到一个 [`Area`](#django.contrib.gis.measure.Area) 对象，它使用平方度量单位：

```pycon
>>> a = d1 * d2  # Returns an Area object.
>>> print(a)
40.2336 sq_km
```

要确定某个单位的属性缩写是什么，可以使用 `unit_attname` 类方法：

```pycon
>>> print(Distance.unit_attname("US Survey Foot"))
survey_ft
>>> print(Distance.unit_attname("centimeter"))
cm
```

## 支持的单位

| 单位属性 | 完整名称或别名 |
|---|---|
| `km` | 公里（Kilometre、Kilometer） |
| `mi` | 英里（Mile） |
| `m` | 米（Meter、Metre） |
| `yd` | 码（Yard） |
| `ft` | 英尺（Foot、Foot (International)） |
| `survey_ft` | 美国测量英尺（U.S. Foot、US survey foot） |
| `inch` | 英寸（Inches） |
| `cm` | 厘米（Centimeter） |
| `mm` | 毫米（Millimetre、Millimeter） |
| `um` | 微米（Micrometer、Micrometre） |
| `british_ft` | 英制英尺（British foot，Sears 1922） |
| `british_yd` | 英制码（British yard，Sears 1922） |
| `british_chain_sears` | 英制链（British chain，Sears 1922） |
| `indian_yd` | 印度码（Indian yard、Yard (Indian)） |
| `sears_yd` | 码（Yard，Sears） |
| `clarke_ft` | 克拉克英尺（Clarke’s Foot） |
| `chain` | 链（Chain） |
| `chain_benoit` | 链（Chain，Benoit） |
| `chain_sears` | 链（Chain，Sears） |
| `british_chain_benoit` | 英制链（British chain，Benoit 1895 B） |
| `british_chain_sears_truncated` | 英制链（British chain，Sears 1922 截断版） |
| `gold_coast_ft` | 黄金海岸英尺（Gold Coast foot） |
| `link` | 令（Link） |
| `link_benoit` | 令（Link，Benoit） |
| `link_sears` | 令（Link，Sears） |
| `clarke_link` | 克拉克令（Clarke’s link） |
| `fathom` | 英寻（Fathom） |
| `rod` | 杆（Rod） |
| `furlong` | 弗隆（Furlong、Furrow Long） |
| `nm` | 海里（Nautical Mile） |
| `nm_uk` | 海里（英国，Nautical Mile (UK)） |
| `german_m` | 德国法定米（German legal metre） |

> **备注**
>
> [`Area`](#django.contrib.gis.measure.Area) 的属性与 [`Distance`](#django.contrib.gis.measure.Distance) 的属性相同，只是前缀为 `sq_`（面积单位本质上是平方的）。例如，`Area(sq_m=2)` 创建一个表示两平方米的 [`Area`](#django.contrib.gis.measure.Area) 对象。

除了带 `sq_` 前缀的单位外，[`Area`](#django.contrib.gis.measure.Area) 还支持以下单位：

| 单位属性 | 完整名称或别名 |
|---|---|
| `ha` | 公顷（Hectare） |

## 度量 API

### `Distance`

**class Distance(***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/measure.py#L250)**

要初始化一个距离对象，请传入一个与所需[单位属性名](#supported-units)对应的关键字，并将其设置为所需的值。例如，下面的代码创建一个表示 5 英里的距离对象：

```pycon
>>> dist = Distance(mi=5)
```

**__getattr__(*unit_att*)**

返回以给定单位属性对应单位表示的距离值。例如：

```pycon
>>> print(dist.km)
8.04672
```

**classmethod unit_attname(*unit_name*)**

返回给定完整单位名称对应的距离单位属性名。例如：

```pycon
>>> Distance.unit_attname("Mile")
'mi'
```

**class D**

[`Distance`](#django.contrib.gis.measure.Distance) 类的别名。

### `Area`

**class Area(***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/gis/measure.py#L349)**

要初始化一个面积对象，请传入一个与所需[单位属性名](#supported-units)对应的关键字，并将其设置为所需的值。例如，下面的代码创建一个表示 5 平方英里的面积对象：

```pycon
>>> a = Area(sq_mi=5)
```

**__getattr__(*unit_att*)**

返回以给定单位属性对应单位表示的面积值。例如：

```pycon
>>> print(a.sq_km)
12.949940551680001
```

**classmethod unit_attname(*unit_name*)**

返回给定完整单位名称对应的面积单位属性名。例如：

```pycon
>>> Area.unit_attname("Kilometer")
'sq_km'
```

**class A**

[`Area`](#django.contrib.gis.measure.Area) 类的别名。

脚注

[[1](#id1)] [Robert Coup](https://koordinates.com/) 是度量对象的最初作者，他的灵感来自 Brian Beck 在 [geopy](https://github.com/geopy/geopy/) 中的工作，以及 Geoff Biggs 关于机器人有量纲单位的博士研究。
