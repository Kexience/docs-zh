---
source_url: https://docs.expo.dev/router/installation
source_hash: sha256:f9b0c6084d4664558885a381bb7f122e83e78c74acb31276f71b9a51459979de
translated_at: 2026-12-05T10:28:55+08:00
translation_version: 1
---

# 手动安装

通过下面的详细步骤了解如何为现有项目添加 Expo Router。

如果你已有项目并想添加 Expo Router，请按以下步骤操作。新项目请参阅简介指南中的[快速开始](./introduction.md#quick-start)。

#### 前提条件

##### 配置开发环境

确保你的电脑已[配置好以运行 Expo 应用](../get-started/create-a-project.md)。

### 安装依赖

你需要安装以下依赖：

```sh
# npm
npx expo install expo-router react-native-safe-area-context react-native-screens expo-linking expo-constants expo-status-bar

# yarn
yarn expo install expo-router react-native-safe-area-context react-native-screens expo-linking expo-constants expo-status-bar

# pnpm
pnpm expo install expo-router react-native-safe-area-context react-native-screens expo-linking expo-constants expo-status-bar

# bun
bun expo install expo-router react-native-safe-area-context react-native-screens expo-linking expo-constants expo-status-bar
```

上面的命令会安装与项目所用 Expo SDK 版本兼容的这些库版本。

如果你要面向 Web 开发应用，请再安装以下依赖：

```sh
# npm
npx expo install react-native-web react-dom

# yarn
yarn expo install react-native-web react-dom

# pnpm
pnpm expo install react-native-web react-dom

# bun
bun expo install react-native-web react-dom
```

从 SDK 58 起，`expo-symbols` 和 `@expo/ui` 是 Expo Router 的可选 peer 依赖。只安装你的应用所用 API 需要的依赖即可：

```sh
# npm
# Android md icons in native tabs
npx expo install expo-symbols
# Android Stack.Toolbar
npx expo install @expo/ui

# yarn
# Android md icons in native tabs
yarn expo install expo-symbols
# Android Stack.Toolbar
yarn expo install @expo/ui

# pnpm
# Android md icons in native tabs
pnpm expo install expo-symbols
# Android Stack.Toolbar
pnpm expo install @expo/ui

# bun
# Android md icons in native tabs
bun expo install expo-symbols
# Android Stack.Toolbar
bun expo install @expo/ui
```

### 配置入口

在 **package.json** 中把 `main` 属性的值设为 `expo-router/entry`。初始的客户端文件是 [**src/app/_layout.tsx**](https://docs.expo.dev/router/reference/src-directory.md)（如果不使用 **src** 目录，则是 [**app/_layout.tsx**](basics/navigation-layouts.md#root-layout)）。

```json package.json
{
  "main": "expo-router/entry"
}
```

#### 用自定义入口初始化并加载副作用

你可以在 Expo Router 项目中创建自定义入口，在应用加载根布局（**src/app/_layout.tsx**）之前完成初始化并加载副作用。以下是自定义入口的几个常见场景：

-   初始化分析、错误上报等全局服务。
-   设置 polyfill。
-   用 `react-native` 的 `LogBox` 忽略特定日志。

1.  在项目根目录新建文件，例如 **index.js**。创建后项目结构应如下所示：
    
    `src`
    
     `app`
    
      `_layout.tsx`
    
    `index.js`
    
    `package.json`
    
    `Other project files`
    
2.  在该文件中导入或加入你的自定义配置，然后导入 `expo-router/entry` 以注册应用入口。请记住始终把它放在最后导入，以确保应用渲染前所有配置都已就绪。
    
    ```js index.js
    // Import side effects first and services
    
    // Initialize services
    
    // Register app entry through Expo Router
    import 'expo-router/entry';
    ```
    
3.  更新 **package.json** 中的 `main` 属性，指向新的入口文件。
    
    ```json package.json
    {
      "main": "index.js"
    }
    ```
    

### 修改项目配置

在[应用配置](../workflow/configuration.md)中加入深度链接的 `scheme`，添加 [`expo-router` 配置插件](https://docs.expo.dev/versions/latest/sdk/router.md#configuration-in-app-config)，并启用[类型化路由](https://docs.expo.dev/router/reference/typed-routes.md)：

```json app.json
{
  "expo": {
    "scheme": "your-app-scheme",
    "plugins": ["expo-router"],
    "experiments": {
      "typedRoutes": true
    }
  }
}
```

### 修改 babel.config.js

如果你的项目有 **babel.config.js** 文件，确保把 `babel-preset-expo` 用作 `preset`。如果你不需要任何自定义 Babel 配置，可以直接删除该文件：

```js babel.config.js
module.exports = function (api) {
  api.cache(true);
  return {
    presets: ['babel-preset-expo'],
  };
};
```

### 配置路径别名

如果你使用 [`src` 目录](https://docs.expo.dev/router/reference/src-directory.md)，请在 **tsconfig.json** 中添加路径别名，这样就可以使用 `@/components/button` 这样的短导入路径，而不用相对路径：

```json tsconfig.json
{
  "extends": "expo/tsconfig.base",
  "compilerOptions": {
    "strict": true,
    "paths": {
      "@/*": ["./src/*"]
    }
  },
  "include": ["**/*.ts", "**/*.tsx", ".expo/types/**/*.ts", "expo-env.d.ts"]
}
```

上例中 `@/*` 别名映射到 **src** 目录。

### 清除打包器缓存

修改配置后，运行以下命令清除打包器缓存：

```sh
# npm
npx expo start --clear

# yarn
yarn expo start --clear

# pnpm
pnpm expo start --clear

# bun
bun expo start --clear
```
