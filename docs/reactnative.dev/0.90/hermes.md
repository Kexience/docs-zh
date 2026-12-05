---
source_url: https://reactnative.dev/docs/hermes
source_hash: sha256:695df088ee55c02b8b6eb82f9d9b467f2ded094c652667fafc64c8ca7baf26e0
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 使用 Hermes

[Hermes](https://hermesengine.dev) 是一个为 React Native 优化的开源 JavaScript 引擎。对许多应用来说，与 JavaScriptCore 相比，使用 Hermes 可以缩短启动时间、降低内存占用并减小应用体积。
React Native 默认使用 Hermes，无需任何额外配置即可启用。

## 捆绑版 Hermes

React Native 自带**捆绑版**的 Hermes。
每当我们发布新版本的 React Native 时，都会为你构建对应版本的 Hermes。这能确保你使用的 Hermes 版本与你所用的 React Native 版本完全兼容。

这一改动对 React Native 用户完全透明。你仍然可以用本页介绍的命令禁用 Hermes。
你可以[在本页了解更多技术实现细节](architecture/bundled-hermes.md)。

## 确认 Hermes 已启用

如果你最近从零创建了新应用，可以在欢迎界面看到 Hermes 是否已启用：

![在新项目中哪里查看 JS 引擎状态？](https://reactnative.dev/docs/assets/HermesApp.png)

JavaScript 中会有一个 `HermesInternal` 全局变量，可用来验证当前是否在使用 Hermes：

```jsx
const isHermes = () => !!global.HermesInternal;
```

:::caution
如果你用非标准方式加载 JS bundle，可能会出现 `HermesInternal` 变量存在、但并未使用高度优化的预编译字节码的情况。
请确认你使用的是 `.hbc` 文件，并按下面的说明做前后对比基准测试。
:::

要看到 Hermes 带来的收益，可以试着做一个 release 构建/部署来做对比。例如，在项目根目录下：

#### Android

#### npm

```shell
npm run android -- --mode="release"
```

#### Yarn

```shell
yarn android --mode release
```

#### iOS

#### npm

```shell
npm run ios -- --mode="Release"
```

#### Yarn

```shell
yarn ios --mode Release
```

这会在构建期间把 JavaScript 编译为 Hermes 字节码，从而提升应用在设备上的启动速度。

## 切回 JavaScriptCore

React Native 也支持使用 JavaScriptCore 作为 [JavaScript 引擎](./javascript-environment.md)。按照[社区仓库中的说明](https://github.com/react-native-community/javascriptcore)即可退出 Hermes。
