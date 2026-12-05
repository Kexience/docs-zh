---
source_url: https://docs.expo.dev/versions/latest/sdk/status-bar
source_hash: sha256:2fa2c5307e492d5789fd54e6280c1166125ac8b5b35db514013768900ce23206
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo StatusBar

一个提供与 React Native StatusBar API 相同接口的库，但默认值略有不同，以便在 Expo 环境中良好工作。

Android、iOS、tvOS、Web，已包含在 Expo Go 中

推荐版本：~58.0.5

`expo-status-bar` 提供组件和命令式接口来控制应用状态栏，可改变其文字颜色、隐藏它，并为这些变化添加动画。你通过 `StatusBar` 组件能做到什么，取决于所使用的平台。

> **tvOS 和 web 支持**
> 
> 对于 **tvOS**，`expo-status-bar` 的代码可以编译并运行，但不会显示状态栏。
> 
> 对于 **web**，没有可用于控制操作系统状态栏的 API，因此 `expo-status-bar` 什么也不做，也不会抛出错误。

## 安装

```sh
# npm
npx expo install expo-status-bar

# yarn
yarn expo install expo-status-bar

# pnpm
pnpm expo install expo-status-bar

# bun
bun expo install expo-status-bar
```

如果你要在[现有 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 在应用配置中配置

如果你的项目使用配置插件（[持续原生生成（CNG）](../../../workflow/continuous-native-generation.md)），你可以用 `expo-status-bar` 内置的[配置插件](https://docs.expo.dev/config-plugins/introduction.md)来配置它。该插件允许你配置各种无法在运行时设置、需要重新构建应用二进制文件才能生效的属性。如果你的应用**不**使用 CNG，则需要手动配置此库。

### 带配置插件的 app.json 示例

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-status-bar",
        {
          "hidden": false,
          "style": "dark"
        }
      ]
    ]
  }
}
```

### 可配置属性

| 名称 | 默认值 | 说明 |
| --- | --- | --- |
| `hidden` | `undefined` | 决定状态栏初始是否隐藏。接受 `true` 和 `false`。 |
| `style` | `undefined` | 决定状态栏初始使用的样式。接受 `light` 和 `dark`。 |

#### 你是否在现有 React Native 应用中使用此库？

如果你没有使用持续原生生成（[CNG](../../../workflow/continuous-native-generation.md)），或者你在手动使用原生项目，那么需要把以下配置添加到原生项目：

-   要在 **Android** 上隐藏状态栏，请把 `expoStatusBarHidden` 添加到 **android/app/src/main/res/values/styles.xml**：
    
    ```xml
    <style name="AppTheme" parent="Theme.AppCompat.DayNight.NoActionBar">
      <!-- ... -->
      <item name="expoStatusBarHidden">true</item>
    </style>
    ```
    
-   要在 **iOS** 上隐藏状态栏，请在 **ios/<project>/Info.plist** 中设置以下键：
    
    ```xml
    <key>UIStatusBarHidden</key>
    <true/>
    ```
    

## 用法

```jsx Example
import { StyleSheet, Text, View } from 'react-native';
import { StatusBar } from 'expo-status-bar';

export default function App() {
  return (
    <View style={styles.container}>
      <Text style={styles.text}>Notice that the status bar has light text!</Text>
      <StatusBar style="light" />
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
import { StatusBar } from 'expo-status-bar';
```

## 组件

### `StatusBar`

支持的平台：Android、iOS、tvOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[StatusBarProps](./status-bar.md#statusbarprops)\>

一个让你以声明式方式配置状态栏的组件。

你的应用里很可能会同时挂载多个 `StatusBar` 组件。例如，如果应用中有多个屏幕，你可能会每个屏幕用一个。每个 `StatusBar` 组件的属性会按挂载顺序合并。此组件构建在 React Native 导出的 [StatusBar](https://reactnative.dev/docs/statusbar) 组件之上，并提供更适合 Expo 用户的默认值。

StatusBarProps

### `animated`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：`boolean`

状态栏属性变化之间的过渡是否应带动画。`style` 和 `hidden` 支持此选项。

### `hidden`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：`boolean`

状态栏是否隐藏。

### `hideTransitionAnimation`

支持的平台：iOS。

可选 • 类型：[StatusBarAnimation](./status-bar.md#statusbaranimation) • 默认值：`'fade'`

使用 hidden 属性显示和隐藏状态栏时的过渡效果。

### `style`

支持的平台：Android、iOS、tvOS、Web。

可选 • 类型：[StatusBarStyle](./status-bar.md#statusbarstyle) • 默认值：`'auto'`

设置状态栏文字的颜色。默认值为 `"auto"`，它会根据当前配色方案挑选合适的值，例如：如果你的应用是深色模式，样式将为 `"light"`。

## 组件方法

### `setHidden(hidden, animation)`

支持的平台：Android、iOS、tvOS、Web。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `hidden` | `boolean` | 状态栏是否应隐藏。 |
| `animation`(optional) | [StatusBarAnimation](./status-bar.md#statusbaranimation) | 切换隐藏状态时使用的动画，默认为 `'none'`。 |

  

切换状态栏的可见性。

返回：`void`

示例

```ts
StatusBar.setHidden(true, 'slide');
```

### `setStyle(style, animated)`

支持的平台：Android、iOS、tvOS、Web。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `style` | [StatusBarStyle](./status-bar.md#statusbarstyle) | 状态栏文字的颜色。 |
| `animated`(optional) | `boolean` | 过渡是否应带动画。 |

  

设置状态栏的条样式。

返回：`void`

示例

```ts
StatusBar.setStyle('dark', true);
```

## 方法

> **已废弃：** 请改用 `StatusBar.setHidden`。它将在未来版本中移除。

### `StatusBar.setStatusBarHidden(hidden, animation)`

支持的平台：Android、iOS、tvOS、Web。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `hidden` | `boolean` | 状态栏是否应隐藏。 |
| `animation`(optional) | [StatusBarAnimation](./status-bar.md#statusbaranimation) | 切换隐藏状态时使用的动画，默认为 `'none'`。 |

  

返回：`void`

> **已废弃：** 请改用 `StatusBar.setStyle`。它将在未来版本中移除。

### `StatusBar.setStatusBarStyle(style, animated)`

支持的平台：Android、iOS、tvOS、Web。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `style` | [StatusBarStyle](./status-bar.md#statusbarstyle) | 状态栏文字的颜色。 |
| `animated`(optional) | `boolean` | 过渡是否应带动画。 |

  

返回：`void`

## 类型

### `StatusBarAnimation`

支持的平台：Android、iOS、tvOS、Web。

字面量类型：`string`

可接受的值为：`'none'` | `'fade'` | `'slide'`

### `StatusBarStyle`

支持的平台：Android、iOS、tvOS、Web。

字面量类型：`string`

可接受的值为：`'auto'` | `'inverted'` | `'light'` | `'dark'`
