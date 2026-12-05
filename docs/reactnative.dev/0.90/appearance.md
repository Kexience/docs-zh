---
source_url: https://reactnative.dev/docs/appearance
source_hash: sha256:c5655269d6e686888511bec90638f9def92aae8b74023870736452612d4c3306
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# Appearance

```tsx
import {Appearance} from 'react-native';
```

`Appearance` 模块提供关于用户外观偏好的信息，例如偏好的系统配色方案（浅色或深色）。

#### 开发者笔记

#### Web

:::info
`Appearance` API 的灵感来自 W3C 的[媒体查询草案](https://drafts.csswg.org/mediaqueries-5/)。配色方案偏好的建模参考了 [`prefers-color-scheme` CSS 媒体特性](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-color-scheme)。
:::

#### Android

:::info
在 Android 10（API 级别 29）及更高版本的设备上，配色方案偏好会映射到用户的浅色或[深色主题](https://developer.android.com/develop/ui/views/theming/darktheme)偏好。
:::

#### iOS

:::info
在 iOS 13 及更高版本的设备上，配色方案偏好会映射到用户的浅色或[深色模式](https://developer.apple.com/design/human-interface-guidelines/dark-mode)偏好。
:::

:::note
截图时，配色方案默认可能会在浅色和深色模式之间闪烁。这是因为 iOS 会分别在两种配色方案下取快照，而用配色方案更新用户界面是异步的。
:::

## 示例

你可以使用 `Appearance` 模块判断用户是否偏好深色配色方案：

```tsx
const colorScheme = Appearance.getColorScheme();
if (colorScheme === 'dark') {
  // Use dark color scheme
}
```

虽然配色方案可以立即获取，但当它没有被 `setColorScheme()` 覆盖时，这个值可能会变化（例如在日出或日落时按计划切换配色方案）。任何依赖用户偏好配色方案的渲染逻辑或样式，都应该在每次渲染时调用该函数，而不是缓存这个值。

**推荐：** 使用 [`useColorScheme`](./usecolorscheme.md) Hook。

### 应用级覆盖

`setColorScheme()` 在应用级别覆盖配色方案 —— 它不影响系统设置或其他应用。传入 `'auto'` 会移除任何覆盖，恢复系统偏好。

```mermaid
flowchart TD
    USC["useColorScheme()"] --> GCS["getColorScheme()"]
    GCS --> DEC{App override?}
    DEC -- "NO / reset via setColorScheme('auto')" --> SYS["System preference\n'light' or 'dark'"]
    DEC -- "YES — setColorScheme('light' | 'dark')" --> OVR["'light' or 'dark' (static)"]

    classDef fn fill:#dce8f8,stroke:#4a90d9,color:#1a1a1a
    classDef out fill:#f0f4f8,stroke:#8faabb,color:#1a1a1a
    class USC,GCS fn
    class OVR,SYS out
```

# 参考

## 方法

### `getColorScheme()`

```tsx
static getColorScheme(): 'light' | 'dark' | null;
```

返回当前生效的配色方案。该值可能在运行时变化，既可能因为系统层面的变化（例如在日出或日落时按计划切换配色方案），也可能因为通过 `setColorScheme()` 在应用级别覆盖。

返回值：

- `'light'`：应用了浅色配色方案。
- `'dark'`：应用了深色配色方案。
- `null`：如果原生 Appearance 模块不可用，可能会返回该值。

另见：[`useColorScheme`](./usecolorscheme.md)（Hook）。

### `setColorScheme()`

```tsx
static setColorScheme('light' | 'dark' | 'auto' | 'unspecified'): void;
```

强制应用始终采用浅色或深色界面风格。该改动会应用到应用及其内部所有原生元素（Alerts、Pickers 等）。

这是应用级覆盖 —— 它不影响系统选定的界面风格，也不影响其他应用中设置的任何风格。

支持的取值：

- `'light'`：应用浅色配色方案。
- `'dark'`：应用深色配色方案。
- `'auto'`：跟随系统配色方案（移除任何覆盖）。
- `'unspecified'`（**已弃用**）：跟随系统配色方案（移除任何覆盖）。

### `addChangeListener()`

```tsx
static addChangeListener(
  listener: (preferences: {colorScheme: 'light' | 'dark' | null}) => void,
): EventSubscription;
```

添加一个在用户外观偏好变化时触发的事件处理函数。在 iOS 和 Android 上，回调中的 `colorScheme` 值始终是 `'light'` 或 `'dark'`。
