---
source_url: https://docs.expo.dev/versions/latest/sdk/localization
source_hash: sha256:7a9a1b83d63b06226dcc615ad478736288889a3d6afb053b2eb2bc6e4df30371
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Localization

一个提供原生用户语言环境信息接口的库。

Android、iOS、tvOS、Web，已包含在 Expo Go 中

推荐版本：~58.0.5

`expo-localization` 让你可以本地化应用，针对特定地区、语言或文化定制体验。它还提供对原生设备上语言环境数据的访问。把 [`lingui-js`](https://lingui.dev/introduction)、[`react-i18next`](https://react.i18next.com/)、[`react-intl`](https://formatjs.io/docs/getting-started/installation/)、[`i18n-js`](https://github.com/fnando/i18n-js) 或 [`react-native-intlayer`](https://intlayer.org/doc/environment/react-native-and-expo) 这类本地化库与 `expo-localization` 一起使用，能让你为用户打造非常友好的无障碍体验。

## 安装

```sh
# npm
npx expo install expo-localization

# yarn
yarn expo install expo-localization

# pnpm
pnpm expo install expo-localization

# bun
bun expo install expo-localization
```

如果你是在[已有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装本库，请确保在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 在 app config 中配置

如果你的项目使用了 config plugin（[连续原生生成（CNG）](../../../workflow/continuous-native-generation.md)），可以通过 `expo-localization` 内置的 [config plugin](https://docs.expo.dev/config-plugins/introduction.md) 来配置它。该插件允许你配置那些无法在运行时设置、需要重新构建应用二进制才能生效的属性。如果你的应用**不**使用 CNG，则需要手动配置该库。

### 使用 config plugin 的 app.json 示例

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-localization",
        {
          "supportsRTL": true,
          "forcesRTL": false,
          "supportedLocales": ["en", "ja"]
        }
      ]
    ]
  }
}
```

### 可配置的属性

| 名称 | 默认值 | 说明 |
| --- | --- | --- |
| `supportsRTL` | `true` | 应用是否允许 RTL 布局。启用后，对使用 RTL 的设备语言，应用会按 React Native 的 `I18nManager` 以 RTL 渲染。 |
| `forcesRTL` | `false` | 是否强制使用 RTL 布局，而不论设备语言。这对测试或仅针对 RTL 语言环境本地化的应用很有用。 |
| `supportedLocales` | `undefined` | 你的应用支持的语言环境，用于在系统设置中启用按应用选择语言。可提供一个由两个平台共用的数组，或分别提供 `ios` 和 `android` 的平台专属数组。 |

## 用法

关于使用 `expo-localization` 以及添加从右到左语言支持的更多信息，参见[本地化](https://docs.expo.dev/guides/localization.md)指南。

## API

```jsx
import { getLocales, getCalendars } from 'expo-localization';
```

### 行为

你可以使用同步的 `getLocales()` 和 `getCalendars()` 方法获取用户设备的语言环境设置。在 iOS 上，应用运行期间结果会保持不变。

在 Android 上，用户可以在"设置"中更改语言环境偏好而无需重启应用。为保持语言环境数据是最新的，可在每次应用回到前台时重新运行 `getLocales()` 和 `getCalendars()` 方法。使用 `AppState` 检测这一时机。

## Hooks

### `useCalendars()`

支持的平台：Android、iOS、tvOS、Web。

一个 hook，提供用户偏好的日历列表，以 `Calendar` 类型对象数组的形式返回。保证至少包含 1 个元素。目前始终返回单个元素，但将来在某些平台上很可能会返回用户的偏好列表。如果操作系统设置发生变化，该 hook 会以新的日历列表重新渲染。

返回：`[Calendar, ...Calendar[]]`

示例

```js
[{
  "calendar": "gregory",
  "timeZone": "Europe/Warsaw",
  "uses24hourClock": true,
  "firstWeekday": 1
}]
```

### `useLocales()`

支持的平台：Android、iOS、tvOS、Web。

一个 hook，提供用户的语言环境列表，以 `Locale` 类型对象数组的形式返回。保证至少包含 1 个元素。返回顺序与用户在设备设置中定义的顺序一致。在 Web 上不提供货币与度量系统，而是返回 null。如有需要，你可以用查找表从当前地区推断它们。如果操作系统设置发生变化，该 hook 会以新的语言环境列表重新渲染。

返回：`[Locale, ...Locale[]]`

示例

```js
[{
  "languageTag": "pl-PL",
  "languageCode": "pl",
  "textDirection": "ltr",
  "digitGroupingSeparator": " ",
  "decimalSeparator": ",",
  "measurementSystem": "metric",
  "currencyCode": "PLN",
  "currencySymbol": "zł",
  "regionCode": "PL",
  "temperatureUnit": "celsius"
}]
```

## 方法

### `Localization.getCalendars()`

支持的平台：Android、iOS、tvOS、Web。

用户偏好的日历列表，以 `Calendar` 类型对象数组的形式返回。保证至少包含 1 个元素。目前始终返回单个元素，但将来在某些平台上很可能会返回用户的偏好列表。

返回：`[Calendar, ...Calendar[]]`

示例

```js
[{
  "calendar": "gregory",
  "timeZone": "Europe/Warsaw",
  "uses24hourClock": true,
  "firstWeekday": 1
}]
```

### `Localization.getLocales()`

支持的平台：Android、iOS、tvOS、Web。

用户的语言环境列表，以 `Locale` 类型对象数组的形式返回。保证至少包含 1 个元素。返回顺序与用户在设备设置中定义的顺序一致。在 Web 上不提供货币与度量系统，而是返回 null。如有需要，你可以用查找表从当前地区推断它们。

返回：`[Locale, ...Locale[]]`

示例

```js
[{
  "languageTag": "pl-PL",
  "languageCode": "pl",
  "textDirection": "ltr",
  "digitGroupingSeparator": " ",
  "decimalSeparator": ",",
  "measurementSystem": "metric",
  "currencyCode": "PLN",
  "currencySymbol": "zł",
  "regionCode": "PL",
  "temperatureUnit": "celsius"
}]
```

## 类型

### `Calendar`

支持的平台：Android、iOS、tvOS、Web。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| calendar | [CalendarIdentifier](./localization.md#calendaridentifier) \| null | 日历标识符，取值为 [Unicode 日历类型](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Locale/calendar)之一。在 Android 上限于设备[可用日历类型](https://developer.android.com/reference/java/util/Calendar#getAvailableCalendarTypes\(\))之一。在 iOS 上使用[日历标识符](https://developer.apple.com/documentation/foundation/calendar/identifier)，但会映射到对应的 Unicode 类型，并且由于 iOS 未实现，永远不包含 `'dangi'` 或 `'islamic-rgsa'`。 |
| firstWeekday | [Weekday](./localization.md#weekday) \| null | 一周的第一天。对大多数日历而言，星期日编号为 `1`，星期六编号为 `7`。在某些不支持 [Intl](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl) API 中 [weekInfo](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Locale/weekInfo) 属性的浏览器上可能为 null。示例：`1`、`7`。 |
| timeZone | `string \| null` | 日历的时区。在 Web 上可能为 `null`。示例：`'America/Los_Angeles'`、`'Europe/Warsaw'`、`'GMT+1'`。 |
| uses24hourClock | `boolean \| null` | 当当前设备设置使用 24 小时制时为 true。在某些不支持 [Intl](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl) API 中 [hourCycle](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Locale/hourCycle) 属性的浏览器上可能为 null。 |

### `Locale`

支持的平台：Android、iOS、tvOS、Web。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| currencyCode | `string \| null` | 语言环境的货币代码。在 iOS 上，它是"语言与地区"下 `Region` 设置中的货币代码，而不是当前语言环境的货币代码。在 Android 上，它是列表中该语言环境对应的货币，因为没有单独的地区选择设置。在 Web 上为 `null`，请改用基于地区的查找表。示例：`'USD'`、`'EUR'`、`'PLN'`。 |
| currencySymbol | `string \| null` | `currencyCode` 所指定货币的货币符号。示例：`'$'`、`'€'`、`'zł'`。 |
| decimalSeparator | `string \| null` | 格式化带小数部分的数字时使用的小数分隔符。示例：`'.'`、`','`。 |
| digitGroupingSeparator | `string \| null` | 格式化大数字时使用的数字分组分隔符。示例：`'.'`、`','`。 |
| languageCode | `string \| null` | 不带地区代码的 [IETF BCP 47 语言标签](https://en.wikipedia.org/wiki/IETF_language_tag)。示例：`'en'`、`'es'`、`'pl'`。 |
| languageCurrencyCode | `string \| null` | 语言环境的货币代码。在 iOS 上，它是列表中当前语言环境的货币代码，而不是设备地区的货币代码。在 Android 上它等于 `currencyCode`。在 Web 上为 `null`。任何国际化用途都应优先使用 `currencyCode`。示例：`'USD'`、`'EUR'`、`'PLN'`。 |
| languageCurrencySymbol | `string \| null` | `languageCurrencyCode` 所指定货币的货币符号。任何国际化用途都应优先使用 `currencySymbol`。示例：`'$'`、`'€'`、`'zł'`。 |
| languageRegionCode | `string \| null` | 首选语言的地区代码。当语言不区分地区时，它返回与 `regionCode` 相同的值。当语言区分地区时，它返回该语言的地区代码（`en-CA` -> `CA`）。任何国际化用途都应优先使用 `regionCode`。示例：`'US'`。 |
| languageScriptCode | `string \| null` | 一个 [ISO 15924](https://en.wikipedia.org/wiki/ISO_15924) 四位字母的文字代码。在 Android 和 Web 上，如果未定义则可能为 `null`。示例：`'Latn'`、`'Hans'`、`'Hebr'`。 |
| languageTag | `string` | 带地区代码的 [IETF BCP 47 语言标签](https://en.wikipedia.org/wiki/IETF_language_tag)。示例：`'en-US'`、`'es-419'`、`'pl-PL'`。 |
| measurementSystem | `'metric' \| 'us' \| 'uk' \| null` | 该语言环境使用的度量系统。在 Web 上为 `null`，因为 Web 不暴露用户选择的度量系统，而用语言环境来判断度量系统并不可靠。如有可能，请询问用户偏好。 |
| regionCode | `string \| null` | 设备所属的地区代码，来自 iOS"语言与地区"下的 Region 设置、Android 的地区设置，在 Web 上则从语言环境解析（在 Web 上可能为 `null`）。示例：`'US'`。 |
| temperatureUnit | `'celsius' \| 'fahrenheit' \| null` | 该语言环境使用的温度单位。如果地区代码未知则返回 `null`。 |
| textDirection | `'ltr' \| 'rtl'` | 该语言环境的文字方向。取值为：`'ltr'`、`'rtl'`。 |

## 枚举

### `CalendarIdentifier`

支持的平台：Android、iOS、tvOS、Web。

日历标识符，取值为 [Unicode 日历类型](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Locale/calendar)之一。公历有别名，可同时用 `CalendarIdentifier.GREGORIAN` 和 `CalendarIdentifier.GREGORY` 指代。

#### `BUDDHIST`

`CalendarIdentifier.BUDDHIST = "buddhist"`

泰国佛历

#### `CHINESE`

`CalendarIdentifier.CHINESE = "chinese"`

传统中国农历

#### `COPTIC`

`CalendarIdentifier.COPTIC = "coptic"`

科普特历

#### `DANGI`

`CalendarIdentifier.DANGI = "dangi"`

传统韩国历

#### `ETHIOAA`

`CalendarIdentifier.ETHIOAA = "ethioaa"`

埃塞俄比亚历，Amete Alem（纪元约为公元前 5493 年）

#### `ETHIOPIC`

`CalendarIdentifier.ETHIOPIC = "ethiopic"`

埃塞俄比亚历，Amete Mihret（纪元约为公元 8 年）

#### `GREGORIAN`

`CalendarIdentifier.GREGORIAN = "gregory"`

公历（别名）

#### `GREGORY`

`CalendarIdentifier.GREGORY = "gregory"`

公历

#### `HEBREW`

`CalendarIdentifier.HEBREW = "hebrew"`

传统希伯来历

#### `INDIAN`

`CalendarIdentifier.INDIAN = "indian"`

印度历

#### `ISLAMIC`

`CalendarIdentifier.ISLAMIC = "islamic"`

伊斯兰历

#### `ISLAMIC_CIVIL`

`CalendarIdentifier.ISLAMIC_CIVIL = "islamic-civil"`

伊斯兰历，表格式（闰年 [2,5,7,10,13,16,18,21,24,26,29] - 民用纪元）

#### `ISLAMIC_RGSA`

`CalendarIdentifier.ISLAMIC_RGSA = "islamic-rgsa"`

伊斯兰历，沙特阿拉伯观月法

#### `ISLAMIC_TBLA`

`CalendarIdentifier.ISLAMIC_TBLA = "islamic-tbla"`

伊斯兰历，表格式（闰年 [2,5,7,10,13,16,18,21,24,26,29] - 天文纪元）

#### `ISLAMIC_UMALQURA`

`CalendarIdentifier.ISLAMIC_UMALQURA = "islamic-umalqura"`

伊斯兰历，Umm al-Qura

#### `ISO8601`

`CalendarIdentifier.ISO8601 = "iso8601"`

ISO 历（使用 ISO 8601 周规则的公历）

#### `JAPANESE`

`CalendarIdentifier.JAPANESE = "japanese"`

日本皇历

#### `PERSIAN`

`CalendarIdentifier.PERSIAN = "persian"`

波斯历

#### `ROC`

`CalendarIdentifier.ROC = "roc"`

民用（算法）阿拉伯历

### `Weekday`

支持的平台：Android、iOS、tvOS、Web。

一个枚举，把公历中的星期各天映射到 `firstWeekday` 属性所返回的索引。

#### `SUNDAY`

`Weekday.SUNDAY = 1`

#### `MONDAY`

`Weekday.MONDAY = 2`

#### `TUESDAY`

`Weekday.TUESDAY = 3`

#### `WEDNESDAY`

`Weekday.WEDNESDAY = 4`

#### `THURSDAY`

`Weekday.THURSDAY = 5`

#### `FRIDAY`

`Weekday.FRIDAY = 6`

#### `SATURDAY`

`Weekday.SATURDAY = 7`
