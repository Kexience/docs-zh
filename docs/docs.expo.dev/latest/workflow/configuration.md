---
source_url: https://docs.expo.dev/workflow/configuration
source_hash: sha256:038cfb0eb35c82c586206f74e4b3aa8dc7d93ad2e912a05c28947a5e8edb2603
translated_at: 2026-12-05T10:28:55+08:00
translation_version: 1
---

# 用应用配置进行配置

了解 app.json/app.config.js/app.config.ts 文件是什么，以及如何自定义并动态使用它们。

应用配置（**app.json**、**app.config.js**、**app.config.ts**）用于配置 [Expo Prebuild](https://docs.expo.dev/more/glossary-of-terms.md#prebuild) 的生成、项目在 [Expo Go](../get-started/set-up-your-environment.md) 中的加载方式，以及 OTA 更新的 manifest。

它必须位于项目的根目录，与 **package.json** 同级。下面是一个最小示例：

```json app.json
{
  "name": "My app",
  "slug": "my-app"
}
```

如果你的 Expo 配置有顶层的 `expo: {}` 对象，那么将用它代替根对象，其余所有键都会被忽略。

[应用配置 schema 参考](https://docs.expo.dev/versions/latest/config/app.md) — 查看应用配置（app.json/app.config.js）的完整 schema。

## 属性

应用配置可以配置许多内容，例如应用名称、图标、启动画面、深度链接 scheme、某些服务使用的 API 密钥等等。可用属性的完整列表见 [app.json/app.config.js/app.config.ts 参考](https://docs.expo.dev/versions/latest/config/app.md)。

> 你在使用 Visual Studio Code 吗？如果是，建议你安装 [Expo Tools](https://marketplace.visualstudio.com/items?itemName=expo.vscode-expo-tools) 扩展，以便在 **app.json** 文件中获得属性自动补全。

## 在应用中读取配置值

应用配置中的大部分配置都可以在运行时通过 JavaScript 代码读取，使用 [`Constants.expoConfig`](https://docs.expo.dev/versions/latest/sdk/constants.md#nativeconstants)。你**不应该**在应用配置中放入任何敏感信息（少数会被过滤掉的字段除外，详见下文）。

你可以运行 `npx expo config --type public` 来查看哪些配置会被嵌入构建/更新并在运行时可用。

#### 哪些字段会从公开的应用配置中过滤掉？

以下字段会从公开的应用配置中过滤掉（无法通过 `Constants.expoConfig` 对象访问）：

-   [`ios.config`](https://docs.expo.dev/versions/latest/config/app.md#config)
-   [`android.config`](https://docs.expo.dev/versions/latest/config/app.md#config-1)
-   [`updates.codeSigningCertificate`](https://docs.expo.dev/versions/latest/config/app.md#codesigningcertificate)
-   [`updates.codeSigningMetadata`](https://docs.expo.dev/versions/latest/config/app.md#codesigningmetadata)

> 你还应避免在 JavaScript 代码中直接导入 **app.json** 或 **app.config.js**，因为那会导入整个文件，而不是处理后的版本。请改用 [`Constants.expoConfig`](https://docs.expo.dev/versions/latest/sdk/constants.md#nativeconstants) 来访问配置。

## 扩展配置

库作者可以使用 [Expo 配置插件](https://docs.expo.dev/config-plugins/introduction.md)来扩展应用配置。

> 配置插件主要用于配置 [`npx expo prebuild`](https://docs.expo.dev/more/glossary-of-terms.md#prebuild) 命令。

## 动态配置

如果需要更多自定义能力，你可以使用 JavaScript（**app.config.js**）或 [TypeScript](./configuration.md#using-typescript-for-configuration-appconfigts-instead-of-appconfigjs)（**app.config.ts**）。这类配置具有以下特性：

-   支持注释、变量和单引号。
-   在 **app.config.js** 和 **app.config.ts** 中均支持 ESM `import` 语法，包括导入其他 JavaScript 文件。
-   支持 TypeScript（**app.config.ts**），可使用空值合并和可选链。导入其他 TypeScript 文件或自定义语言特性需要 [`tsx`](https://docs.expo.dev/guides/typescript.md#app-config)。
-   每当 Metro bundler 重新加载时自动更新。
-   可以向应用提供环境信息。
-   不支持 Promise。

> **注意**：**app.config.mts**、**app.config.cts**、**app.config.mjs** 和 **app.config.cjs** 文件同样会被识别。默认情况下，配置会被转译为 CommonJS，`.js` 和 `.ts` 文件都可以混用 ESM 与 CommonJS 语法。当这种混用导致 import 或 require 出错时，请使用上述显式扩展名之一，把配置锁定为单一模块格式。

例如，你可以导出一个对象来定义自定义配置：

```js app.config.js
const myValue = 'My App';

module.exports = {
  name: myValue,
  version: process.env.MY_CUSTOM_PROJECT_VERSION || '1.0.0',
  // All values in extra will be passed to your app.
  extra: {
    fact: 'kittens are cool',
  },
};
```

`"extra"` 键允许向应用传递任意配置数据。该键的值通过 [`expo-constants`](https://docs.expo.dev/versions/latest/sdk/constants.md)读取：

```js App.js
import Constants from 'expo-constants';

Constants.expoConfig.extra.fact === 'kittens are cool';
```

你可以通过导出返回对象的函数来访问并修改传入的配置值。如果你的项目同时有 **app.json**，这会很有用：默认情况下 Expo CLI 会先读取 **app.json**，并把规范化后的结果发送给 **app.config.js**。

例如，你的 **app.json** 可以是这样：

```json app.json
{
  "name": "My App"
}
```

而在 **app.config.js** 中，导出函数的参数里就会带上这份配置：

```js app.config.js
module.exports = ({ config }) => {
  console.log(config.name); // prints 'My App'
  return {
    ...config,
  };
};
```

### 根据环境切换配置

在开发、预发布和生产环境中使用不同的配置，或者整体替换配置来实现应用白标，都是很常见的需求。要做到这一点，你可以结合环境变量使用 **app.config.js**。

```js app.config.js
module.exports = () => {
  if (process.env.MY_ENVIRONMENT === 'production') {
    return {
      /* your production config */
    };
  } else {
    return {
      /* your development config */
    };
  }
};
```

要在 Expo CLI 命令中使用这套配置，可以为特定命令设置环境变量，也可以写入 shell 配置文件。要为特定命令设置环境变量，按示例所示在命令前加上变量和值：

```sh
MY_ENVIRONMENT=production eas update
```

这并不是 Expo CLI 特有的用法。在 Windows 上，可以用下面的命令近似实现上面的效果：

```sh
# npm
npx cross-env MY_ENVIRONMENT=production eas update

# yarn
yarn dlx cross-env MY_ENVIRONMENT=production eas update

# pnpm
pnpm dlx cross-env MY_ENVIRONMENT=production eas update

# bun
bunx cross-env MY_ENVIRONMENT=production eas update
```

或者你也可以使用任何自己熟悉的环境变量机制。

### 用 TypeScript 做配置：用 app.config.ts 代替 app.config.js

在 TypeScript 中使用 Expo 配置，你可以获得自动补全和文档注释。创建内容如下的 **app.config.ts**：

```ts app.config.ts
import { ExpoConfig, ConfigContext } from 'expo/config';

export default ({ config }: ConfigContext): ExpoConfig => ({
  ...config,
  slug: 'my-app',
  name: 'My App',
});
```

要在 **app.config.ts** 中导入其他 TypeScript 文件或自定义语言特性，我们建议使用 [`tsx`](https://docs.expo.dev/guides/typescript.md#app-config)。`tsx` 还能让 **app.config.ts** 导入的任何文件使用 `import` 语法，这意味着你可以用 TypeScript 编写本地[配置插件](https://docs.expo.dev/config-plugins/introduction.md)，并获得完整的语言特性支持。

### 配置解析规则

配置分为两种类型：静态配置（**app.config.json**、**app.json**）和动态配置（**app.config.js**、**app.config.ts**）。静态配置可以由 CLI 工具自动更新，而动态配置必须由开发者手动更新。

1.  如果 **app.config.json** 存在，则读取静态配置（否则回退到 **app.json**）。如果不存在任何静态配置，则从 **package.json** 和你的依赖中推断默认值。
2.  如果 **app.config.ts** 或 **app.config.js** 存在，则读取动态配置。如果两者都存在，则使用 TypeScript 配置。
3.  如果动态配置返回一个函数，则静态配置会以 `({ config }) => ({})` 的形式传给该函数。该函数随后可以修改静态配置的值，可以把它理解为静态配置的中间件。
4.  动态配置的返回值即为最终配置，其中不能包含任何 Promise。
5.  配置中的所有函数都会在 Expo 生态的任何工具使用它之前被求值并序列化。配置被托管时必须是 JSON manifest。
6.  如果最终的配置对象有顶层 `expo: {}` 对象，那么将用它代替根对象，其余所有键都会被忽略。

运行 `npx expo config` 会显示解析完成后、Expo CLI 最终使用的配置。
