---
source_url: https://reactnative.dev/docs/libraries
source_hash: sha256:84c417e64891054b03a3608b5c893cee0b06d97eda158221bdc8f540e80b4145
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 使用库

React Native 提供了一组内置的[核心组件与 API](./components-and-apis.md)，可直接在应用中使用。但你并不局限于 React Native 自带的组件和 API。React Native 有成千上万的社区开发者。如果核心组件与 API 里没有你要的东西，你也许能找到并安装社区提供的库，为应用补上相应的功能。

## 选择包管理器

React Native 的库通常通过 Node.js 包管理器（如 [npm CLI](https://docs.npmjs.com/cli/npm) 或 [Yarn Classic](https://classic.yarnpkg.com/en/)）从 [npm 仓库](https://www.npmjs.com/)安装。

如果你电脑上装了 Node.js，那就已经自带 npm CLI 了。有些开发者喜欢用 Yarn Classic，因为安装稍快，而且还有 Workspaces 之类的高级功能。两个工具在 React Native 上都能很好地工作。为了讲解简单，本指南余下部分假定使用 npm。

:::note
在 JavaScript 社区里，“库（library）”和“包（package）”这两个词是可以互换使用的。
:::

## 安装库

要在项目中安装库，在终端里进入项目目录并运行安装命令。我们以 `react-native-webview` 为例：

#### npm

```shell
npm install react-native-webview
```

#### Yarn

```shell
yarn add react-native-webview
```

我们安装的这个库包含原生代码，在使用之前需要把它链接到我们的应用。

## 在 iOS 上链接原生代码

React Native 使用 CocoaPods 管理 iOS 工程的依赖，大多数 React Native 库都遵循这一约定。如果你用的库不是这样，请参阅它的 README 以获取额外说明。多数情况下，下面的说明都适用。

在 `ios` 目录中运行 `pod install`，把它链接到原生 iOS 工程。不想切到 `ios` 目录的话，可以运行 `npx pod-install` 作为快捷方式。

```bash
npx pod-install
```

完成后，重新构建应用二进制文件，就可以用上新的库了：

#### npm

```shell
npm run ios
```

#### Yarn

```shell
yarn ios
```

## 在 Android 上链接原生代码

React Native 使用 Gradle 管理 Android 工程的依赖。安装了带原生依赖的库之后，你需要重新构建应用二进制文件才能使用它：

#### npm

```shell
npm run android
```

#### Yarn

```shell
yarn android
```

## 寻找库

[React Native Directory](https://reactnative.directory) 是一个可搜索的数据库，收录了专门为 React Native 构建的库。为你的 React Native 应用找库时，这是第一个该去的地方。

你在这个目录里找到的许多库来自 [React Native Community](https://github.com/react-native-community/) 或 [Expo](https://docs.expo.dev/versions/latest/)。

由 React Native Community 构建的库由志愿者以及依赖 React Native 的公司里的个人推动。它们通常支持 iOS、tvOS、Android、Windows，但各个项目的情况不一。这个组织里的许多库曾经就是 React Native 的核心组件与 API。

由 Expo 构建的库全部用 TypeScript 编写，并尽可能支持 iOS、Android 和 `react-native-web`。

如果在这个目录里找不到专门为 React Native 构建的库，[npm 仓库](https://www.npmjs.com/)就是下一个最值得去的地方。npm 仓库是 JavaScript 库的权威来源，但它列出的库未必都与 React Native 兼容。React Native 只是众多 JavaScript 运行环境之一，还有 Node.js、Web 浏览器、Electron 等等，而 npm 收录了适用于所有这些环境的库。

## 判断库是否兼容

### 它能与 React Native 一起工作吗？

通常，**专门为其他平台**构建的库不能用于 React Native。例如为 Web 构建、专门针对 `react-dom` 的 `react-select`，以及为 Node.js 构建、会与电脑文件系统打交道的 `rimraf`。像 `lodash` 这样的库只使用 JavaScript 语言特性，因此在任何环境下都能工作。时间久了你会对此有感觉，在那之前，最简单的判断方式就是自己试一试。如果某个包在 React Native 中确实不能用，你可以用 `npm uninstall` 把它移除。

### 它适用于我的应用所支持的那些平台吗？

[React Native Directory](https://reactnative.directory) 支持按平台兼容性筛选，例如 iOS、Android、Web 和 Windows。如果你想用的库目前没有列在那里，请参阅该库的 README 了解更多。

### 它与我的应用所用的 React Native 版本兼容吗？

库的最新版本通常与最新版本的 React Native 兼容。如果你用的是较旧的版本，应参阅 README 了解该安装哪个版本的库。你可以通过运行 `npm install <library-name>@<version-number>` 安装库的特定版本，例如：`npm install @react-native-community/netinfo@^2.0.0`。
