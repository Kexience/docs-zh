---
source_url: https://reactnative.dev/docs/getting-started-without-a-framework
source_hash: sha256:5c1e98fbff6cdda0cce87b9ab4c66a4aa6ad2165409ebd99882c872eb18ef33b
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 不用框架开始开发

如果你的应用有特殊约束，[框架](architecture/glossary.md#react-native-framework)并不适合，或者你更愿意自己写一套框架，那么你可以在不使用框架的情况下创建 React Native 应用。

这样做的话，你需要先[配置好环境](./set-up-your-environment.md)。配置完成后，继续下面的步骤来创建应用并开始开发。

### 第 1 步：创建新应用

:::warning
如果你之前安装过全局的 `react-native-cli` 包，请把它移除，否则可能引起意外问题：

```shell
npm uninstall -g react-native-cli @react-native-community/cli
```

:::

你可以用 [React Native Community CLI](https://github.com/react-native-community/cli) 生成新项目。我们来创建一个名为 "AwesomeProject" 的新 React Native 项目：

```shell
npx @react-native-community/cli@latest init AwesomeProject
```

如果你是往已有应用中集成 React Native，或者已经在项目中安装了 [Expo](https://docs.expo.dev/bare/installing-expo-modules/)，或者是在给已有的 React Native 项目添加 Android 支持（见[与已有应用集成](./integration-with-existing-apps.md)），那这一步就不需要了。你也可以用第三方 CLI 来搭建 React Native 应用，例如 [Ignite CLI](https://github.com/infinitered/ignite)。

:::info

如果你在 iOS 上遇到问题，可以试着重新安装依赖：

1. `cd ios` 进入 `ios` 文件夹。
2. `bundle install` 安装 [Bundler](https://bundler.io/)
3. `bundle exec pod install` 安装由 CocoaPods 管理的 iOS 依赖。

:::

#### [可选] 使用特定版本或模板

如果你想用特定的 React Native 版本开始一个新项目，可以使用 `--version` 参数：

```shell
npx @react-native-community/cli@X.XX.X init AwesomeProject --version X.XX.X
```

你也可以用 `--template` 参数以自定义的 React Native 模板开始项目，更多说明见[这里](https://github.com/react-native-community/cli/blob/main/docs/init.md#initializing-project-with-custom-template)。

### 第 2 步：启动 Metro

[**Metro**](https://metrobundler.dev/) 是 React Native 的 JavaScript 构建工具。要启动 Metro 开发服务器，在项目文件夹中运行：

#### npm

```shell
npm start
```

#### Yarn

```shell
yarn start
```

:::note
如果你熟悉 Web 开发，Metro 类似 Vite、webpack 这样的打包器，但它是端到端为 React Native 设计的。例如，Metro 使用 [Babel](https://babel.dev/) 把 JSX 之类的语法转换成可执行的 JavaScript。
:::

### 第 3 步：启动你的应用

让 Metro Bundler 在它自己的终端里保持运行。在 React Native 项目文件夹里新开一个终端，运行：

#### npm

```shell
npm run android
```

#### Yarn

```shell
yarn android
```

如果一切配置正确，你应该很快就能看到新应用在 Android 模拟器中运行起来。

这只是运行应用的一种方式——你也可以直接在 Android Studio 里运行。

:::tip
如果跑不起来，请参考[故障排查](./troubleshooting.md)页面。
:::

### 第 4 步：修改你的应用

既然应用已经成功跑起来了，我们来改一改它。

- 用你喜欢的文本编辑器打开 `App.tsx`，修改几行。
- 连按两次 `R` 键，或者在开发者菜单（`Ctrl` + `M`）中选择 `Reload`，就能看到改动！

### 就这样！

恭喜！你已经成功运行并修改了第一个最简的 React Native 应用。

### 接下来做什么？

- 如果你想把这些新的 React Native 代码加入已有应用，请看[集成指南](./integration-with-existing-apps.md)。
- 如果你想更深入地了解 React Native，请看 [React Native 简介](./getting-started.md)。
