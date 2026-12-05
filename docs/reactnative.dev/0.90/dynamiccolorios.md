---
source_url: https://reactnative.dev/docs/dynamiccolorios
source_hash: sha256:f04d05ccff39e1fc0b7156d055c0222905026fb379fbbab34ab9b3bd21049c8b
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# DynamicColorIOS

`DynamicColorIOS` 函数是 iOS 特有的平台颜色类型。

```tsx
DynamicColorIOS({
  light: color,
  dark: color,
  highContrastLight: color, // (optional) will fallback to "light" if not provided
  highContrastDark: color, // (optional) will fallback to "dark" if not provided
});
```

`DynamicColorIOS` 接受一个参数，它是一个带有两个必填键 `dark` 和 `light` 以及两个可选键 `highContrastLight` 和 `highContrastDark` 的对象。这些对应你想在 iOS 上“浅色模式”和“深色模式”中使用的颜色，以及在启用高对比度无障碍模式时它们的高对比度版本。

在运行时，系统会根据当前系统外观和无障碍设置选择显示哪种颜色。动态颜色对于品牌色或其他仍能自动响应系统设置变更的应用专属颜色很有用。

#### 开发者说明

#### Web

:::info
如果你熟悉 CSS 中的 `@media (prefers-color-scheme: dark)`，这很相似！只是你不必在媒体查询中定义所有颜色，而是在使用颜色的地方直接定义在什么情况下使用哪种颜色。真巧妙！
:::

#### iOS

:::info
`DynamicColorIOS` 函数类似于 iOS 原生方法 [`UIColor colorWithDynamicProvider:`](https://reactnative.dev/docs/<https:/developer.apple.com/documentation/uikit/uicolor/init(dynamicprovider:)>)。
:::

## 示例

```tsx
import {DynamicColorIOS} from 'react-native';

const customDynamicTextColor = DynamicColorIOS({
  dark: 'lightskyblue',
  light: 'midnightblue',
});

const customContrastDynamicTextColor = DynamicColorIOS({
  dark: 'darkgray',
  light: 'lightgray',
  highContrastDark: 'black',
  highContrastLight: 'white',
});
```
