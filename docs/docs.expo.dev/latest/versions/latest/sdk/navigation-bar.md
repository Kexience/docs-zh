---
source_url: https://docs.expo.dev/versions/latest/sdk/navigation-bar
source_hash: sha256:92e0893c187cf6c5c953901d0f7a1d5b51ff7e9b682a4ad4295133d3aa71a62b
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo NavigationBar

一个提供与 Android 上原生导航栏各种交互能力的库。

Android，已包含在 Expo Go 中

推荐版本：~58.0.4

`expo-navigation-bar` 提供了一个组件和一个命令式 API，用于在 Android 设备上控制应用的导航栏，让你可以更改其按钮的颜色或隐藏它。

## 安装

```sh
# npm
npx expo install expo-navigation-bar

# yarn
yarn expo install expo-navigation-bar

# pnpm
pnpm expo install expo-navigation-bar

# bun
bun expo install expo-navigation-bar
```

如果你是在[已有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保先在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 在应用配置中配置

如果你的项目使用了 config plugin（[连续原生生成（CNG）](../../../workflow/continuous-native-generation.md)），可以通过 `expo-navigation-bar` 内置的 [config plugin](https://docs.expo.dev/config-plugins/introduction.md) 来配置它。该 plugin 允许你配置各种无法在运行时设置、且需要构建新的应用二进制才能生效的属性。如果你的应用**不**使用 CNG，则需要手动配置该库。

### 带 config plugin 的 app.json 示例

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-navigation-bar",
        {
          "enforceContrast": true,
          "hidden": false,
          "style": "light"
        }
      ]
    ]
  }
}
```

### 可配置属性

| 名称 | 默认值 | 说明 |
| --- | --- | --- |
| `enforceContrast` | `true` | 仅适用于：Android。决定操作系统是否应让导航栏保持半透明，以在导航按钮与应用内容之间提供对比度。在 Android 7.1 及更低版本上无效。 |
| `hidden` | `undefined` | 仅适用于：Android。决定状态栏是否以隐藏状态启动。接受 `true` 和 `false` 作为值。 |
| `style` | `undefined` | 仅适用于：Android。决定导航栏以哪种样式启动。接受 `light` 和 `dark` 作为值。 |

#### 你是在已有的 React Native 应用中使用该库吗？

如果你没有使用连续原生生成（[CNG](../../../workflow/continuous-native-generation.md)），或者你是在手动使用原生的 **android** 工程，那么你需要在原生工程中添加以下配置：

-   要在 **Android** 上隐藏导航栏，请把 `expoNavigationBarHidden` 添加到 **android/app/src/main/res/values/styles.xml**：
    
    ```xml
    <style name="AppTheme" parent="Theme.AppCompat.DayNight.NoActionBar">
      <!-- ... -->
      <item name="expoNavigationBarHidden">true</item>
    </style>
    ```
    

## 用法

```jsx Example
import { StyleSheet, Text, View } from 'react-native';
import { NavigationBar } from 'expo-navigation-bar';

export default function App() {
  return (
    <View style={styles.container}>
      <Text style={styles.text}>Notice that the navigation bar has light buttons!</Text>
      <NavigationBar style="light" />
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#000',
    alignItems: 'center',
    justifyContent: 'center',
  },
  text: {
    color: '#fff',
  },
});
```

## API

```js
import { NavigationBar } from 'expo-navigation-bar';
```

## 组件

### `NavigationBar`

支持的平台：Android。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[NavigationBarProps](./navigation-bar.md#navigationbarprops)\>

一个让你可以以声明式方式配置导航栏的组件。

同一个应用中很可能同时挂载多个 `NavigationBar` 组件。例如，如果你的应用有多个屏幕，你可能每个屏幕都会用一个。各个 `NavigationBar` 组件的 props 会按挂载顺序合并。

NavigationBarProps

### `hidden`

支持的平台：Android。

可选 • 类型：`boolean`

导航栏是否隐藏。

### `style`

支持的平台：Android。

可选 • 类型：[NavigationBarStyle](./navigation-bar.md#navigationbarstyle) • 默认：`'auto'`

设置导航栏按钮的颜色。默认值 `"auto"` 会根据当前配色方案选择合适的值，例如你的应用是深色模式时，样式会是 `"light"`。

> 在以下条件满足时才会生效：
> 
> -   设备导航栏使用按钮形式。
> -   `expo-navigation-bar` plugin 的 `enforceContrast` 选项设为 `false`。

> 由于 Android 15 模拟器中的缺陷，该函数可能不产生任何效果。请尝试使用真机或不同 Android 版本的模拟器。

## 组件方法

### `setHidden(hidden)`

支持的平台：Android。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `hidden` | `boolean` | 导航栏是否应隐藏。 |

  

设置导航栏的可见性。

返回：`void`

示例

```ts
NavigationBar.setHidden(true);
```

### `setStyle(style)`

支持的平台：Android。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `style` | [NavigationBarStyle](./navigation-bar.md#navigationbarstyle) | 导航栏按钮的颜色。 |

  

设置导航栏的样式。

> 在以下条件满足时才会生效：
> 
> -   设备导航栏使用按钮形式。
> -   `expo-navigation-bar` plugin 的 `enforceContrast` 选项设为 `false`。

> 由于 Android 15 模拟器中的缺陷，该函数可能不产生任何效果。请尝试使用真机或不同 Android 版本的模拟器。

返回：`void`

示例

```ts
NavigationBar.setStyle("dark");
```

## Hooks

> **已弃用：** 该 API 将在未来的版本中移除。

### `useVisibility()`

支持的平台：Android。

一个 React hook，会随系统导航栏的可见性以状态形式更新。

返回：`NavigationBarVisibility | null`

导航栏的可见性，在异步初始化期间为 `null`。

## 方法

> **已弃用：** 该 API 将在未来的版本中移除。

### `NavigationBar.getVisibilityAsync()`

支持的平台：Android。

获取导航栏的可见性。

返回：`Promise<NavigationBarVisibility>`

导航栏当前的可见性状态。在不支持的平台（iOS、web）上返回 `hidden`。

> **已弃用：** 请改用 `NavigationBar.setStyle`。该 API 将在未来的版本中移除。

### `NavigationBar.setStyle(style)`

支持的平台：Android。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `style` | [NavigationBarStyle](./navigation-bar.md#navigationbarstyle) | 导航栏按钮的颜色。 |

  

返回：`void`

> **已弃用：** 请改用 `NavigationBar.setHidden`。该 API 将在未来的版本中移除。

### `NavigationBar.setVisibilityAsync(visibility)`

支持的平台：Android。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `visibility` | [NavigationBarVisibility](./navigation-bar.md#navigationbarvisibility) | 基于 CSS 的 visibility 属性。 |

  

设置导航栏的可见性。

返回：`Promise<void>`

## 事件订阅

> **已弃用：** 该 API 将在未来的版本中移除。

### `NavigationBar.addVisibilityListener(listener)`

支持的平台：Android。

| 参数 | 类型 |
| --- | --- |
| `listener` | (event: [NavigationBarVisibilityEvent](./navigation-bar.md#navigationbarvisibilityevent)) => void |

  

观察系统导航栏的变化。由于平台限制，状态栏可见性变化时该回调也会被触发。

返回：`EventSubscription`

## 类型

### `NavigationBarStyle`

支持的平台：Android。

字面量类型：`string`

导航栏样式。

-   `auto` 会根据当前主题自动调整。
-   `light` 浅色导航栏配深色内容。
-   `dark` 深色导航栏配浅色内容。
-   `inverted` 相对于当前主题反转的导航栏配色。

可接受的值为：`'auto'` | `'inverted'` | `'light'` | `'dark'`

> **已弃用：** 该 API 将在未来的版本中移除。

### `NavigationBarVisibility`

支持的平台：Android。

字面量类型：`string`

导航栏的可见性。

可接受的值为：`'visible'` | `'hidden'`

> **已弃用：** 该 API 将在未来的版本中移除。

### `NavigationBarVisibilityEvent`

支持的平台：Android。

当前系统 UI 可见性状态。由于平台限制，状态栏可见性变化时它也会返回，与导航栏变化一样。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| rawVisibility | `number` | 原生 Android 系统 UI 可见性状态，来自原生 Android 的 `setOnSystemUiVisibilityChangeListener` API。 |
| visibility | [NavigationBarVisibility](./navigation-bar.md#navigationbarvisibility) | 当前导航栏可见性。 |
