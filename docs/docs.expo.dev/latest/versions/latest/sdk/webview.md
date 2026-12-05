---
source_url: https://docs.expo.dev/versions/latest/sdk/webview
source_hash: sha256:e5f8743753ef507fd517debffd18474f915a844fa983d3d55046c9938acab196
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# react-native-webview

一个提供 WebView 组件的库。

Android、iOS，包含在 Expo Go 中

推荐版本：14.0.1

`react-native-webview` 提供一个 `WebView` 组件，可在原生视图中渲染 Web 内容。

## 安装

```sh
# npm
npx expo install react-native-webview

# yarn
yarn expo install react-native-webview

# pnpm
pnpm expo install react-native-webview

# bun
bun expo install react-native-webview
```

如果要在[已有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装，请确保项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。然后按照该库的 README 或文档中提供的[安装说明](https://github.com/react-native-webview/react-native-webview/blob/master/docs/Getting-Started.md#react-native-webview-getting-started-guide)操作。

## 用法

```jsx Basic Webview usage
import { WebView } from 'react-native-webview';
import Constants from 'expo-constants';
import { StyleSheet } from 'react-native';

export default function App() {
  return (
    <WebView
      style={styles.container}
      source={{ uri: 'https://expo.dev' }}
    />
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    marginTop: Constants.statusBarHeight,
  },
});
```

### 使用内联 HTML

```jsx Webview inline HTML
import { WebView } from 'react-native-webview';
import Constants from 'expo-constants';
import { StyleSheet } from 'react-native';

export default function App() {
  return (
    <WebView
      style={styles.container}
      originWhitelist={['*']}
      source={{ html: '<h1><center>Hello world</center></h1>' }}
    />
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    marginTop: Constants.statusBarHeight,
  },
});
```

## 了解更多

[访问官方文档](https://github.com/react-native-webview/react-native-webview/blob/master/docs/Guide.md) — 获取 API 及其用法的完整信息。
