---
source_url: https://docs.expo.dev/versions/latest/sdk/system-ui
source_hash: sha256:ce421d86ff48a94e358100683883ce6cff23cdbb0395480dc623d1b97f81204c
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo SystemUI

一个允许与系统 UI 元素交互的库。

Android、iOS、tvOS、Web

推荐版本：~58.0.7

`expo-system-ui` 让你可以与 React 树之外的 UI 元素交互。具体来说，就是根视图的背景色，以及在 Android 上全局锁定用户界面风格。

## 安装

```sh
# npm
npx expo install expo-system-ui

# yarn
yarn expo install expo-system-ui

# pnpm
pnpm expo install expo-system-ui

# bun
bun expo install expo-system-ui
```

如果要在[已有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装，请确保项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 在 app config 中配置

如果你的项目使用了 config plugin（[连续原生生成（CNG）](../../../workflow/continuous-native-generation.md)），你可以通过 `expo-system-ui` 内置的 [config plugin](https://docs.expo.dev/config-plugins/introduction.md) 来配置它。该插件允许你从 [app config](../config/app.md) 配置 Android 上的 [`userInterfaceStyle`](../config/app.md#userinterfacestyle) 和 iOS 上的 [`backgroundColor`](../config/app.md#backgroundcolor) 属性。这些属性无法在运行时设置，需要重新构建应用二进制才会生效。如果你的应用**没有**使用 CNG，则需要手动配置该库。

### 带 config plugin 的 app.json 示例

```json app.json
{
  "expo": {
    "backgroundColor": "#ffffff",
    "userInterfaceStyle": "light",
    "ios": {
      "backgroundColor": "#ffffff"
    },
    "android": {
      "userInterfaceStyle": "light"
    },
    "plugins": ["expo-system-ui"]
  }
}
```

#### 你是在已有的 React Native 应用中使用该库吗？

如果你没有使用连续原生生成（[CNG](../../../workflow/continuous-native-generation.md)），或是手动使用了原生 **android** 和 **ios** 工程，那么你需要向原生工程添加以下配置：

**Android**

要在 Android 上应用 `userInterfaceStyle`，你需要在 **android/app/src/main/res/values/strings.xml** 中添加 `expo_system_ui_user_interface_style` 配置：

```xml
<resources>
  <!-- ... -->
  <string name="expo_system_ui_user_interface_style" translatable="false">light</string> <!-- or dark -->
</resources>
```

**iOS**

要在 iOS 上应用 `backgroundColor`，你需要在 **ios/your-app/Info.plist** 中添加 `UIUserInterfaceStyle` 配置：

```xml
<plist>
  <dict>
    <!-- ... -->
    <key>UIUserInterfaceStyle</key>
    <string>Light</string> <!-- or Dark -->
  </dict>
</plist>
```

## API

```js
import * as SystemUI from 'expo-system-ui';
```

## 方法

### `SystemUI.getBackgroundColorAsync()`

支持的平台：Android、iOS、tvOS、Web。

获取根视图的背景色。

返回：`Promise<ColorValue | null>`

当前根视图的背景色，十六进制格式。如果未设置背景色，则返回 `null`。

示例

```ts
const color = await SystemUI.getBackgroundColorAsync();
```

### `SystemUI.setBackgroundColorAsync(color)`

支持的平台：Android、iOS、tvOS、Web。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `color` | [ColorValue](https://reactnative.dev/docs/colors) \| null | 任意有效的 [CSS 3 (SVG) 颜色](http://www.w3.org/TR/css3-color/#svg-color)。 |

  

更改根视图的背景色。请在根文件中、组件之外调用该函数。

返回：`Promise<void>`

示例

```ts
SystemUI.setBackgroundColorAsync("black");
```
