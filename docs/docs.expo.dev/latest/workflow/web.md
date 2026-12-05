---
source_url: https://docs.expo.dev/workflow/web
source_hash: sha256:39f2b701f914d65ec3c0eb9d190a3e115094c48679341f9c72a5de1657ac8722
translated_at: 2026-12-05T10:28:55+08:00
translation_version: 1
---

# 用 Expo 开发网站

了解如何面向 Web 开发应用，从而构建一个通用应用。

Expo 对用 React 构建全栈网站提供一流支持。Expo 网站可以[静态渲染](https://docs.expo.dev/router/web/static-rendering.md)以改善 SEO 和性能，也可以做客户端渲染，在浏览器中提供更接近应用的体验。

#### 通用

借助 [React Native for web](https://github.com/necolas/react-native-web) 的 `<Text>` 组件，在任意平台渲染文本。

```jsx app/index.js
import { Text } from 'react-native';

export default function Page() {
  return <Text>Home page</Text>;
}
```

React Native for web（RNW）是一组组件库，例如 `<View>` 和 `<Text>`，它们封装了 `react-dom` 的基础元素，例如 `<div>`、`<p>` 和 `<img>`。面向 Web 开发时 RNW 是可选的，因为你也可以直接使用 React DOM；不过在跨平台构建时我们常常推荐它，因为它能最大限度提高代码复用。

> React Native for web 驱动了整个 [X](https://x.com/) 网站。

#### 仅 Web

另一种选择是编写仅用于 Web 的 React DOM 组件，例如 `<div>`、`<p>` 等，但这些组件不会在原生平台上渲染。

```jsx app/index.js
export default function Page() {
  return <p>Home page</p>;
}
```

构建仅 Web 组件完全受 Expo 支持，不过你或许希望更好地组织代码，以便同时支持 Web 和原生平台的构建。进一步了解[平台专用模块](https://docs.expo.dev/router/advanced/platform-specific-modules.md)。

Expo SDK 中的所有库都支持浏览器和服务端渲染环境（在适用的情况下）。这些库也针对各自所面向的平台做了优化。

Fast Refresh、调试、环境变量和[打包](https://docs.expo.dev/guides/customizing-metro.md)等开发特性同样是全平台通用的，从而带来统一的开发体验。当你为生产环境构建时，Expo CLI 会使用[平台抖动](https://docs.expo.dev/guides/tree-shaking.md#platform-shaking)等技术**自动为各平台优化代码**。

## 开始使用

### 安装 Web 依赖

```sh
# npm
npx expo install react-dom react-native-web @expo/metro-runtime

# yarn
yarn expo install react-dom react-native-web @expo/metro-runtime

# pnpm
pnpm expo install react-dom react-native-web @expo/metro-runtime

# bun
bun expo install react-dom react-native-web @expo/metro-runtime
```

#### 应用中还没有使用 expo 包？

如果你还没有把 Expo 加入 React Native 应用，可以[安装 Expo 模块](https://docs.expo.dev/bare/installing-expo-modules.md)（推荐），也可以只安装 `expo` 包并配置应用入口文件。后者能让你面向 Web 构建，但不包含对 Expo SDK 的支持。

1.  在项目中安装 [Expo CLI](https://docs.expo.dev/more/expo-cli.md)：

```sh
# npm
npm install expo

# yarn
yarn add expo

# pnpm
pnpm add expo

# bun
bun add expo
```

2.  修改入口文件，改用 [`registerRootComponent`](https://docs.expo.dev/versions/latest/sdk/expo.md#registerrootcomponentcomponent) 替代 `AppRegistry.registerComponent`：

```diff index.js
- import {AppRegistry} from 'react-native';
- import {name as appName} from './app.json';
+ import {registerRootComponent} from 'expo';
  import App from './App';

- AppRegistry.registerComponent(appName, () => App);
+ registerRootComponent(App);
```

### 启动开发服务器

现在你可以启动开发服务器，在浏览器中开发了：

```sh
# npm
npx expo start --web

# yarn
yarn expo start --web

# pnpm
pnpm expo start --web

# bun
bun expo start --web
```

应用也可以导出为生产网站：

```sh
# npm
npx expo export --platform web

# yarn
yarn expo export --platform web

# pnpm
pnpm expo export --platform web

# bun
bun expo export --platform web
```

## 下一步

[基于文件的路由](../router/introduction.md) — 用 Expo Router 构建路由与导航。

[静态渲染与 SEO](https://docs.expo.dev/router/web/static-rendering.md) — 用 Expo Router 把网站渲染为静态 HTML，改善 SEO 和性能。

[用 Expo Hosting 立即部署](https://docs.expo.dev/eas/hosting/get-started.md) — Expo Hosting 是部署 Expo Router 与 React Native Web 应用的最佳方式，支持自定义域名、SSL 等。

[自定义 JavaScript 打包器](https://docs.expo.dev/guides/customizing-metro.md) — 为项目自定义 Metro 打包器。
