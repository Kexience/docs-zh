---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/humanize/
source_hash: sha256:7d2b5c78763abe8bcbb845cd15a37db1077aee2886caddb2a8c45a44949ddb0b
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# `django.contrib.humanize`

一组 Django 模板过滤器，用于为数据增添“人情味”。

要激活这些过滤器，请把 `'django.contrib.humanize'` 添加到 [`INSTALLED_APPS`](../../settings/index.md#std-setting-INSTALLED_APPS) 配置中。完成之后，在模板中使用 `{% load humanize %}`，你就可以使用下列过滤器了。

## `apnumber`

对于数字 1-9，返回该数字的英文拼写。其他情况返回数字本身。这遵循美联社（Associated Press）文体。

示例：

- `1` 变成 `one`。
- `2` 变成 `two`。
- `10` 变成 `10`。

你可以传入整数，也可以传入整数的字符串表示。

## `intcomma`

将整数或浮点数（或两者的字符串表示）转换为每三位数字带一个逗号的字符串。

示例：

- `4500` 变成 `4,500`。
- `4500.2` 变成 `4,500.2`。
- `45000` 变成 `45,000`。
- `450000` 变成 `450,000`。
- `4500000` 变成 `4,500,000`。

如果启用了[格式本地化](../../../topics/i18n/formatting/index.md)，也会遵循它，例如使用 `'de'` 语言时：

- `45000` 变成 `'45.000'`。
- `450000` 变成 `'450.000'`。

## `intword`

将大整数（或整数的字符串表示）转换为友好的文本表示。`1.0` 被翻译为单数短语，其他所有数值都被翻译为复数短语，这在某些语言中可能并不正确。对于超过 100 万的数字效果最好。

示例：

- `1000000` 变成 `1.0 million`。
- `1200000` 变成 `1.2 million`。
- `1200000000` 变成 `1.2 billion`。
- `-1200000000` 变成 `-1.2 billion`。

支持最大到 10^100（Googol，古戈尔）的数值。

如果启用了[格式本地化](../../../topics/i18n/formatting/index.md)，也会遵循它，例如使用 `'de'` 语言时：

- `1000000` 变成 `'1,0 Million'`。
- `1200000` 变成 `'1,2 Millionen'`。
- `1200000000` 变成 `'1,2 Milliarden'`。
- `-1200000000` 变成 `'-1,2 Milliarden'`。

## `naturalday`

对于当天或前后一天范围内的日期，视情况返回“today”、“tomorrow”或“yesterday”。否则，使用传入的格式字符串格式化该日期。

**参数：** [`date`](../../templates/builtins/index.md#std-templatefilter-date) 标签中所述的日期格式化字符串。

示例（当“今天”是 2007 年 2 月 17 日时）：

- `16 Feb 2007` 变成 `yesterday`。
- `17 Feb 2007` 变成 `today`。
- `18 Feb 2007` 变成 `tomorrow`。
- 其他任何日期则按给定参数格式化；如果没有给定参数，则按 [`DATE_FORMAT`](../../settings/index.md#std-setting-DATE_FORMAT) 配置格式化。

## `naturaltime`

对于日期时间值，返回表示它是多少秒、多少分钟或多少小时之前的字符串——如果该值距今超过一天，则回退到 [`timesince`](../../templates/builtins/index.md#std-templatefilter-timesince) 格式。如果日期时间值位于未来，返回值会自动使用合适的措辞。

示例（当“现在”是 2007 年 2 月 17 日 16:30:00 时）：

- `17 Feb 2007 16:30:00` 变成 `now`。
- `17 Feb 2007 16:29:31` 变成 `29 seconds ago`。
- `17 Feb 2007 16:29:00` 变成 `a minute ago`。
- `17 Feb 2007 16:25:35` 变成 `4 minutes ago`。
- `17 Feb 2007 15:30:29` 变成 `59 minutes ago`。
- `17 Feb 2007 15:30:01` 变成 `59 minutes ago`。
- `17 Feb 2007 15:30:00` 变成 `an hour ago`。
- `17 Feb 2007 13:31:29` 变成 `2 hours ago`。
- `16 Feb 2007 13:31:29` 变成 `1 day, 2 hours ago`。
- `16 Feb 2007 13:30:01` 变成 `1 day, 2 hours ago`。
- `16 Feb 2007 13:30:00` 变成 `1 day, 3 hours ago`。
- `17 Feb 2007 16:30:30` 变成 `30 seconds from now`。
- `17 Feb 2007 16:30:29` 变成 `29 seconds from now`。
- `17 Feb 2007 16:31:00` 变成 `a minute from now`。
- `17 Feb 2007 16:34:35` 变成 `4 minutes from now`。
- `17 Feb 2007 17:30:29` 变成 `an hour from now`。
- `17 Feb 2007 18:31:29` 变成 `2 hours from now`。
- `18 Feb 2007 16:31:29` 变成 `1 day from now`。
- `26 Feb 2007 18:31:29` 变成 `1 week, 2 days from now`。

## `ordinal`

将整数转换为其序数词的字符串形式。

示例：

- `1` 变成 `1st`。
- `2` 变成 `2nd`。
- `3` 变成 `3rd`。

你可以传入整数，也可以传入整数的字符串表示。负整数原样返回。
