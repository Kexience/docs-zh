---
source_url: https://docs.expo.dev/develop/user-interface/color-themes
source_hash: sha256:4a22239b66379ddf12d81fc378c527a647bc8af24787e7f615db18ec5343450f
translated_at: 2026-12-05T10:28:55+08:00
translation_version: 1
---

# 配色主题

了解如何在应用中支持浅色与深色模式。

应用支持浅色和深色配色方案非常常见。下面是一个 Expo 项目同时支持两种模式的效果示例：

## 配置

> 对 Android 和 iOS 项目，要支持浅色/深色模式切换需要额外配置；Web 则无需额外配置。

要配置支持的界面外观样式，可以在项目的[应用配置](https://docs.expo.dev/versions/latest/config/app.md)中使用 [`userInterfaceStyle`](https://docs.expo.dev/versions/latest/config/app.md#userinterfacestyle) 属性。用[默认模板](../../get-started/create-a-project.md)创建新项目时，该属性默认被设为 `automatic`。

下面是配置示例：

```json app.json
{
  "expo": {
    "userInterfaceStyle": "automatic"
  }
}
```

你也可以把 [`android.userInterfaceStyle`](https://docs.expo.dev/versions/latest/config/app.md#userinterfacestyle-2) 或 [`ios.userInterfaceStyle`](https://docs.expo.dev/versions/latest/config/app.md#userinterfacestyle-1) 设为所需值，从而为特定平台单独配置 `userInterfaceStyle` 属性。

> 如果缺少该属性，应用会默认使用 `light` 样式。

创建开发构建时，你必须安装 [`expo-system-ui`](https://docs.expo.dev/versions/latest/sdk/system-ui.md#installation)，Android 上才支持界面外观样式；否则 `userInterfaceStyle` 属性会被忽略。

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

如果项目配置有误、没有安装 `expo-system-ui`，终端中会显示如下警告：

```sh
» android: userInterfaceStyle: Install expo-system-ui in your project to enable this feature.
```

你也可以用下面的命令检查项目是否配置有误：

```sh
# npm
npx expo config --type introspect

# yarn
yarn expo config --type introspect

# pnpm
pnpm expo config --type introspect

# bun
bun expo config --type introspect
```

#### 你使用的是现有 React Native 项目？

### Android

确认 **AndroidManifest.xml** 中 `MainActivity`（以及任何希望具有该行为的其他 activity）上存在 `uiMode` 标志：

```xml
<activity android:configChanges="keyboard|keyboardHidden|orientation|screenSize|uiMode">
```

在 **MainActivity.java** 中实现 `onConfigurationChanged` 方法：

```java
import android.content.Intent;
import android.content.res.Configuration;
public class MainActivity extends ReactActivity {
  ... 

  @Override
  public void onConfigurationChanged(Configuration newConfig) {
    super.onConfigurationChanged(newConfig);
    Intent intent = new Intent("onConfigurationChanged");
    intent.putExtra("newConfig", newConfig);
    sendBroadcast(intent);
  }
  ... 
}
```

### iOS

你可以在应用的 **Info.plist** 中用 [`UIUserInterfaceStyle`](https://developer.apple.com/documentation/bundleresources/information_property_list/uiuserinterfacestyle) 键配置支持的样式。使用 `Automatic` 即可同时支持浅色和深色模式。

### 支持的界面外观样式

`userInterfaceStyle` 属性支持以下取值：

-   `automatic`：跟随系统外观设置，并在用户做出任何更改时得到通知。
-   `light`：应用只支持浅色主题。
-   `dark`：应用只支持深色主题。

## 检测配色方案

要检测项目中的配色方案，请使用 `react-native` 中的 `Appearance` 或 `useColorScheme`：

```tsx src/app/index.tsx
import { Appearance, useColorScheme } from 'react-native';
```

然后就可以像下面这样使用 `useColorScheme()` hook：

```tsx src/app/index.tsx
function MyComponent() {
  let colorScheme = useColorScheme();

  if (colorScheme === 'dark') {
    // render some dark thing
  } else {
    // render some light thing
  }
}
```

在某些情况下，以命令式方式获取当前配色方案会更有用：[`Appearance.getColorScheme()`，或用 `Appearance.addChangeListener()` 监听变化](https://reactnative.dev/docs/appearance)。

## 补充信息

### 最小示例

```tsx useColorScheme example
import { Text, StyleSheet, View, useColorScheme } from 'react-native';
import { StatusBar } from 'expo-status-bar';

export default function App() {
  const colorScheme = useColorScheme();

  const themeTextStyle = colorScheme === 'light' ? styles.lightThemeText : styles.darkThemeText;
  const themeContainerStyle =
    colorScheme === 'light' ? styles.lightContainer : styles.darkContainer;

  return (
    <View style={[styles.container, themeContainerStyle]}>
      <Text style={[styles.text, themeTextStyle]}>Color scheme: {colorScheme}</Text>
      <StatusBar />
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    alignItems: 'center',
    justifyContent: 'center',
  },
  text: {
    fontSize: 20,
  },
  lightContainer: {
    backgroundColor: '#d0d0c0',
  },
  darkContainer: {
    backgroundColor: '#242c40',
  },
  lightThemeText: {
    color: '#242c40',
  },
  darkThemeText: {
    color: '#d0d0c0',
  },
});
```

### 小技巧

开发项目时，你可以用以下快捷键改变模拟器或设备的外观：

-   如果使用 Android Emulator，可以运行 `adb shell "cmd uimode night yes"` 启用深色模式，运行 `adb shell "cmd uimode night no"` 关闭深色模式。
-   如果使用实体 Android 设备或 Android Emulator，可以在设备设置中切换系统深色模式开关。
-   如果在本地使用 iOS 模拟器，可以用 Cmd ⌘ + Shift + A 快捷键在浅色与深色模式之间切换。
