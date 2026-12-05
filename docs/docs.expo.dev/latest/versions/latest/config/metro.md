---
source_url: https://docs.expo.dev/versions/latest/config/metro
source_hash: sha256:ba9ac448e26cc9d83b8ad2d6dc3435fbd58f081705095e152b53a64dea6fbc6d
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# metro.config.js

Metro 中可用配置的参考。

关于 **metro.config.js** 的更多信息，请参阅[自定义 Metro 指南](https://docs.expo.dev/guides/customizing-metro.md)。

## 环境变量

Expo CLI 可以从 **.env** 文件加载环境变量。关于如何在 Expo CLI 中使用环境变量，请参阅[环境变量指南](https://docs.expo.dev/guides/environment-variables.md)。

EAS CLI 使用另一套环境变量机制，仅在调用 Expo CLI 进行编译和打包时例外。详情请参阅 [Expo 服务中的环境变量](https://docs.expo.dev/eas/environment-variables.md)。

如果你正在迁移一个旧项目，那么应当通过在 **.gitignore** 中添加以下内容来忽略本地 env 文件：

```sh .gitignore
# local env files
.env*.local
```

### 禁用 dotenv 文件

在调用任何 Expo CLI 命令之前启用 `EXPO_NO_DOTENV` 环境变量，即可在 Expo CLI 中完全禁用 dotenv 文件的加载。

```sh
# All users can run cross-env, followed by the Expo CLI command
npx cross-env EXPO_NO_DOTENV=1 expo start
# Alternatively, macOS and Linux users can define the environment variable, then run npx, followed by the Expo CLI command
EXPO_NO_DOTENV=1 npx expo start
```

### 禁用带 `EXPO_PUBLIC_` 前缀的客户端环境变量

以 `EXPO_PUBLIC_` 为前缀的环境变量会在构建时暴露给应用。例如，`EXPO_PUBLIC_API_KEY` 可以通过 `process.env.EXPO_PUBLIC_API_KEY` 使用。

可以通过环境变量 `EXPO_NO_CLIENT_ENV_VARS=1` 禁用客户端环境变量的内联，该变量必须在执行任何打包之前定义。

```sh
# All users can run cross-env, followed by the Expo CLI command
npx cross-env EXPO_NO_CLIENT_ENV_VARS=1 expo start
# Alternatively, macOS and Linux users can define the environment variable, then run npx, followed by the Expo CLI command
EXPO_NO_CLIENT_ENV_VARS=1 npx expo start
```

## CSS

> CSS 支持仍在开发中，目前仅在 web 上可用。

Expo 支持在项目中使用 CSS。你可以从任何组件导入 CSS 文件。同时也支持 CSS Modules。

CSS 支持默认启用。你可以在 Metro 配置中设置 `isCSSEnabled` 来关闭该功能。

```js metro.config.js
/** @type {import('expo/metro-config').MetroConfig} */
const config = getDefaultConfig(__dirname, {
  // Disable CSS support.
  isCSSEnabled: false,
});
```

### 全局 CSS

> 全局样式仅适用于 web，使用后你的应用在原生平台上的外观会与 web 不一致。

你可以从任何组件导入 CSS 文件。该 CSS 将应用到整个页面。

这里，我们为类名 `.container` 定义一个全局样式：

```css styles.css
.container {
  background-color: red;
}
```

随后我们可以在组件中导入该样式表并使用 `.container` 这个类名：

```jsx App.js
import './styles.css';
import { View } from 'react-native';

export default function App() {
  return (
    <>
      {/* Use `className` to assign the style with React DOM components. */}
      <div className="container">Hello World</div>

      {/* Use `style` with the following syntax to append class names in React Native for web. */}
      <View
        style={{
          $$css: true,
          _: 'container',
        }}>
        Hello World
      </View>
    </>
  );
}
```

你也可以导入库中自带的样式表，就像导入任何 node 模块一样：

```js index.js
// Applies the styles app-wide.
import 'emoji-mart/css/emoji-mart.css';
```

-   在原生平台上，所有全局样式表都会被自动忽略。
-   全局样式表支持热重载，只需保存文件，改动即会生效。

> 使用 Expo Router 时，务必在根 **_layout.tsx** 中导入全局 CSS。Expo Router 会从根布局开始遍历依赖图。在嵌套布局中导入 CSS 会导致 **node_modules** 中的 CSS 先于你的自定义样式加载，从而破坏你预期的样式顺序。

### CSS Modules

> 原生平台的 CSS Modules 仍在开发中，目前仅在 web 上可用。

CSS Modules 是一种将 CSS 作用域限定到特定组件的方式。它有助于避免命名冲突，并确保样式只应用到预期组件。

在 Expo 中，CSS Modules 通过创建扩展名为 `.module.css` 的文件来定义。该文件可以从任何组件导入。导出的值是一个对象，以类名为键，以仅适用于 web 的作用域化名称为值。通过导入 `unstable_styles` 可以访问对 `react-native-web` 安全的样式。

CSS Modules 支持平台扩展，允许你为不同平台定义不同的样式。例如，你可以定义 `module.ios.css` 和 `module.android.css` 文件，分别定义 Android 和 iOS 的样式。导入时则不需要带扩展名，例如：

```diff App.js
- // Importing `./App.module.ios.css`:
- import styles from './App.module.css';
+ // Importing `./App.module.ios.css`:
+ import styles from './App.module';
```

把扩展名换到前面，例如 `App.ios.module.css`，则不会生效，并且会得到一个名为 `App.ios.module` 的通用模块。

> 你不能把样式传给 React Native 或 React Native for web 组件的 `className` 属性。必须改用 `style` 属性。

```jsx App.js
import styles, { unstable_styles } from './App.module.css';

export default function Page() {
  return (
    <>
      <Text
        style={{
          // This is how react-native-web class names are applied
          $$css: true,
          _: styles.text,
        }}>
        Hello World
      </Text>
      <Text style={unstable_styles.text}>Hello World</Text>
      {/* Web-only usage: */}
      <p className={styles.text}>Hello World</p>
    </>
  );
}
```

```css App.module.css
.text {
  color: red;
}
```

-   在 web 上，所有 CSS 值都可用。CSS 不会像 React Native Web 的 `StyleSheet` API 那样被处理或自动添加前缀。你可以使用 `postcss.config.js` 为 CSS 自动加前缀。
-   CSS Modules 底层使用 [lightningcss](https://github.com/parcel-bundler/lightningcss)，关于不支持的特性请查看[相关问题](https://github.com/parcel-bundler/lightningcss/issues)。

### PostCSS

可以通过在项目根目录添加 `postcss.config.json` 文件来自定义 [PostCSS](https://github.com/postcss/postcss)。该文件应导出一个返回 PostCSS 配置对象的函数。例如：

```json postcss.config.json
{
  "plugins": {
    "tailwindcss": {}
  }
}
```

`postcss.config.json` 和 `postcss.config.js` 都受支持，但 `postcss.config.json` 能带来更好的缓存效果。

Expo CLI 通过内置的 [browserslist](https://browsersl.ist/) 支持自动处理 CSS 厂商前缀。请避免添加 `autoprefixer`，因为这会重复该功能并拖慢打包速度。

#### 更新后重置缓存

修改 Post CSS 或 `browserslist` 配置后，你需要清除 Metro 缓存：

```sh
npx expo start --clear
npx expo export --clear
```

### browserslist

Expo 通过基于 Rust 的 CSS 解析器自动支持 [browserslist](https://browsersl.ist/)。你可以在 **package.json** 文件中添加 **browserslist** 字段来自定义 CSS 厂商前缀和浏览器支持范围。例如：

```json package.json
{
  "browserslist": [">0.2%", "not dead", "not op_mini all"]
}
```

### SASS

Expo Metro 对 SCSS/SASS 有_部分_支持。

要启用，请先在项目中安装 `sass` 包：

```sh
yarn add -D sass
```

然后，确保在 **metro.config.js** 文件中[配置好 CSS](./metro.md#css)。

-   安装了 `sass` 之后，不带扩展名的模块将按以下顺序解析：`scss`、`sass`、`css`。
-   请在 `sass` 文件中只使用对应的语法。
-   目前不支持在 scss/sass 文件内部导入其他文件。

### Tailwind

> 标准 Tailwind CSS 只支持 web 平台。若需通用支持，请使用 [NativeWind](https://www.nativewind.dev/) 或 [Uniwind](https://uniwind.dev/) 之类的库，它们允许用 Tailwind CSS 创建带样式的 React Native 组件。

[Tailwind CSS](https://docs.expo.dev/guides/tailwind.md) — 了解如何在 Expo 项目中配置和使用 Tailwind CSS。

## 扩展 Babel transformer

Expo 的 Metro 配置使用自定义的 `transformer.babelTransformerPath` 值，以确保始终使用 `expo-babel-preset`，并支持 web/Node.js 环境。

如果你想扩展 Babel transformer，请从 `@expo/metro-config/babel-transformer` 而不是 `metro-react-native-babel-transformer` 导入上游 transformer。例如：

```js metro.transformer.js
const upstreamTransformer = require('@expo/metro-config/babel-transformer');

module.exports.transform = async ({ src, filename, options }) => {
  // Do something custom for SVG files...
  if (filename.endsWith('.svg')) {
    src = '...';
  }
  // Pass the source through the upstream Expo transformer.
  return upstreamTransformer.transform({ src, filename, options });
};
```

## 自定义解析

Expo CLI 扩展了默认的 Metro 解析器，增加了 Web、服务器以及 tsconfig 别名等特性。同样地，你可以通过串联 `config.resolver.resolveRequest` 函数来自定义 Metro 的默认解析行为。

```tsx metro.config.js
const { getDefaultConfig } = require('expo/metro-config');

/** @type {import('expo/metro-config').MetroConfig} */
const config = getDefaultConfig(__dirname);

config.resolver.resolveRequest = (context, moduleName, platform) => {
  if (moduleName.startsWith('my-custom-resolver:')) {
    // Logic to resolve the module name to a file path...
    // NOTE: Throw an error if there is no resolution.
    return {
      filePath: 'path/to/file',
      type: 'sourceFile',
    };
  }

  // Ensure you call the default resolver.
  return context.resolveRequest(context, moduleName, platform);
};

module.exports = config;
```

与传统打包工具不同，Metro 在所有平台上共享同一个解析函数。因此，你可以借助 `context` 对象在每次请求时动态修改解析设置。

### 模拟模块

如果你希望某个模块在特定平台上为空，可以让解析器返回 `type: 'empty'` 对象。下面的示例会让 `lodash` 在 web 上为空：

```ts metro.config.js
const { getDefaultConfig } = require('expo/metro-config');

/** @type {import('expo/metro-config').MetroConfig} */
const config = getDefaultConfig(__dirname);

config.resolver.resolveRequest = (context, moduleName, platform) => {
  if (platform === 'web' && moduleName === 'lodash') {
    return {
      type: 'empty',
    };
  }

  // Ensure you call the default resolver.
  return context.resolveRequest(context, moduleName, platform);
};

module.exports = config;
```

这一技巧等价于 Webpack 或 Vite 中使用空 external，但额外的好处是可以针对特定平台。

### 虚拟模块

Metro 目前不支持虚拟模块。一种获得类似行为的方式是在 `node_modules/.cache/...` 目录中创建模块，并把解析重定向到该文件。

下面的示例会在 `node_modules/.cache/virtual/virtual-module.js` 创建一个模块，并把 `virtual:my-module` 的解析重定向到该文件：

```ts metro.config.js
const path = require('path');
const fs = require('fs');

const { getDefaultConfig } = require('expo/metro-config');

/** @type {import('expo/metro-config').MetroConfig} */
const config = getDefaultConfig(__dirname);

const virtualPath = path.resolve(__dirname, 'node_modules/.cache/virtual/virtual-module.js');

// Create the virtual module in a generated directory...
fs.mkdirSync(path.dirname(virtualPath), { recursive: true });
fs.writeFileSync(virtualPath, 'export default "Hello World";');

config.resolver.resolveRequest = (context, moduleName, platform) => {
  if (moduleName === 'virtual:my-module') {
    return {
      filePath: virtualPath,
      type: 'sourceFile',
    };
  }

  // Ensure you call the default resolver.
  return context.resolveRequest(context, moduleName, platform);
};

module.exports = config;
```

这可以用来通过自定义导入模拟 `externals`。例如，如果你想把 `require('expo')` 重定向到 `SystemJS.require('expo')` 这样的自定义实现，可以创建一个导出 `SystemJS.require('expo')` 的虚拟模块，并把 `expo` 的解析重定向到该文件。

## 自定义转换

> Metro 中的转换结果会被大量缓存。如果你更新了某些内容，请使用 `--clear` 标志查看更新。例如 `npx expo start --clear`。

Metro 没有十分灵活的插件系统来转换文件，因此建议改用 [**babel.config.js**](./babel.md) 和 caller 对象来自定义转换。

```js babel.config.js
module.exports = function (api) {
  // Get the platform that Expo CLI is transforming for.
  const platform = api.caller(caller => (caller ? caller.platform : 'ios'));

  // Detect if the bundling operation is for Hermes engine or not, e.g. `'hermes'` | `undefined`.
  const engine = api.caller(caller => (caller ? caller.engine : null));

  // Is bundling for a server environment, e.g. API Routes.
  const isServer = api.caller(caller => (caller ? caller.isServer : false));

  // Is bundling for development or production.
  const isDev = api.caller(caller =>
    caller
      ? caller.isDev
      : process.env.BABEL_ENV === 'development' || process.env.NODE_ENV === 'development'
  );

  // Ensure the config is not cached otherwise the platform will not be updated.
  api.cache(false);
  // You can alternatively provide a more robust CONFIG cache invalidation:
  // api.cache.invalidate(() => platform);

  return {
    presets: ['babel-preset-expo'],
    plugins: [
      // Add a plugin based on the platform...
      platform === 'web' && 'my-plugin',

      // Ensure you filter out falsy values.
    ].filter(Boolean),
  };
};
```

如果 caller 中没有 `engine`、`platform`、`bundler` 等内容，请确保为 transformer 使用 `@expo/metro-config/babel-transformer`。如果你使用的是自定义 transformer，它可能需要扩展 Expo 的 transformer。

只要可能，应始终尝试在解析器中实现自定义逻辑，因为缓存更简单、也更好推理。例如，如果你需要重映射某个导入，用解析器解析到静态文件比为 transformer 解析所有可能的导入方式并重映射要简单和快速得多。

请始终使用 `babel-preset-expo` 作为默认的 Babel preset，这样可以确保转换结果始终与 Expo 运行时兼容。`babel-preset-expo` 内部会使用所有 caller 输入，针对给定平台、引擎和环境进行优化。

## 按需文件系统

Expo 使用 `metro-file-map` 的一个分支（[`@expo/metro-file-map`](https://github.com/expo/expo/tree/main/packages/@expo/metro-file-map)）来发现、监听并延迟解析源文件。

Metro 在启动时会预先爬取 `watchFolders` 中列出的每个目录。在[单体仓库](https://docs.expo.dev/guides/monorepos.md)中，这通常意味着每个工作区都会被爬取。启用按需文件系统访问后，文件映射可以在解析器请求时延迟读取 `watchFolders` 之外的文件。这样你就可以安全地减少 `watchFolders` 条目数量，用文件监听覆盖范围换取更快的启动速度，同时不会破坏那些访问项目根目录之外的导入。

按需爬取还允许解析单体仓库根目录之外的符号链接，从而为 Bun 和 pnpm 等包管理器带来[全局虚拟存储支持](https://pnpm.io/global-virtual-store)。

该功能默认启用，可以在[应用配置](./app.md)中把 `experiments.onDemandFilesystem` 设为 `false` 来关闭：

```json app.json
{
  "expo": {
    "experiments": {
      "onDemandFilesystem": false
    }
  }
}
```

## Node.js 内置模块

在为服务器环境打包时，Expo 的 Metro 配置会根据当前 Node.js 版本自动支持把 Node.js 内置模块（`fs`、`path`、`node:crypto` 等）作为外部依赖。如果 CLI 是为浏览器环境打包，那么内置模块会先检查本地是否安装了该模块，然后回退到空的 shim。例如，如果你为浏览器安装了 `path`，就会使用它，否则该模块会被自动跳过。

## 环境设置

> 这些环境变量不会在测试环境中定义。

Expo 的 Metro 配置会注入构建设置，这些设置可以通过环境变量在客户端 bundle 中使用。所有变量都会被内联，不能动态使用。例如 `process.env["EXPO_BASE_URL"]` 不会生效。

-   `process.env.EXPO_BASE_URL` 暴露 `experiments.baseUrl` 中定义的 base URL。Expo Router 使用它来遵循生产环境的 base URL 以完成部署。

## Bundle 拆分

在生产环境中，Expo CLI 会根据异步导入自动把 web bundle 拆分成多个 chunk。该功能要求 `@expo/metro-runtime` 已安装并在入口 bundle 的某处被导入（Expo Router 默认已包含）。

异步 bundle 的共享依赖会被合并到单个 chunk 中，以减少请求数量。例如，如果你有两个异步 bundle 都导入了 `lodash`，那么该库会被合并到一个初始 chunk 中。

chunk 拆分的启发式规则无法自定义。例如：

`math.js`

`index.js`

```js math.js
export function add(a, b) {
  return a + b;
}
```

```js index.js
import '@expo/metro-runtime';

// This will be split into a separate chunk.
import('./math').then(math => {
  console.log(math.add(1, 2));
});
```

运行 `npx expo export -p web` 时，bundle 会被拆分成多个文件，入口 bundle 会被加入主 HTML 文件。`@expo/metro-runtime` 会添加运行时代码来加载并执行这些异步 bundle。

## Source map 调试 ID

如果导出 bundle 时带有外部 source map，文件末尾会添加一个 [**Debug ID**](https://sentry.engineering/blog/the-case-for-debug-ids) 注解，并在 source map 中添加匹配的 `debugId`，以便把对应文件关联起来。如果没有导出 source map，或者使用的是内联 source map，则不会添加该注解。

```js
// <all source code>

//# debugId=<deterministic chunk hash>
```

关联的 `*.js.map` 或 `*.hbc.map` source map 将是一个包含等价 `debugId` 属性的 JSON 文件。`debugId` 会在生成 hermes 字节码之前注入，以确保在任何情况下都能匹配。

`debugId` 是 bundle 内容（不含外部 bundle 拆分引用）的确定性哈希。它与生成 chunk 文件名所用的值相同，但格式化为 UUID。例如 `431b98e2-c997-4975-a3d9-2987710abd44`。

`@expo/metro-config` 会在 `npx expo export` 和 `npx expo export:embed` 期间注入 `debugId`。`npx expo export:embed` 中任何额外的优化步骤（例如生成 Hermes 字节码）都需要手动注入 `debugId`。

## Metro require 运行时

你可以通过环境变量 `EXPO_USE_METRO_REQUIRE=1` 选择启用自定义的 Metro `require` 实现。该运行时具有以下特性：

-   字符串形式的模块 ID，可读性强，便于追踪缺失模块的错误。
-   确定性 ID，在多次运行之间、跨模块之间保持一致（开发模式下 React Server Components 需要此特性）。
-   移除了对旧式 RAM bundle 的支持。

## 魔法导入注释

> 从 SDK 52 起在所有平台上可用。

Workers 等服务器环境以及 Node.js 支持在运行时导入任意文件，因此你可能希望保留 `import` 语法原样，而不使用 Metro 的 require 系统。你可以在 `import()` 语句中用 `/* @metro-ignore */` 注释来选择退出动态导入。

```js
// Manually ensure `./my-module.js` is included in the correct spot relative to the module.
const myModule = await import(/* @metro-ignore */ './my-module.js');
```

Expo CLI 会跳过 `./my-module.js` 依赖，并假定开发者已经手动把它加入输出 bundle。在内部，这用于导出会根据请求动态切换文件的自定义服务器代码。请避免在原生 bundle 中使用该语法，因为启用 Hermes 的 React Native 通常不支持 `import()`。

许多 React 库都提供了 Webpack 的 `/* webpackIgnore: true */` 注释来实现类似行为。为了弥合差异，我们也添加了对 Webpack 注释的支持，但建议在你的应用中使用 Metro 的等价写法。

## ES Module 解析

> 本节从 SDK 53 起在所有平台上适用。

Metro 用不同的解析策略来解析 ES Module 的 `import` 和 CommonJS 的 `require`。

此前，Metro 采用的是经典的 Node.js 模块解析策略（与 v12 之前的 Node.js 版本一致），并做了一些扩展以支持 ES Modules。在该解析策略下，Metro 从 `node_modules` 中解析模块和 JS 文件，可选地省略扩展名（如 `.js`），并使用 `package.json` 中的 `main`、`module` 和 `react-native` 等字段。

而在现代的 ES Modules 解析策略下，Metro 会先从 `node_modules` 解析模块，然后匹配不同的 `package.json` 字段，例如 `exports`（[一个包所暴露子路径的嵌套映射](https://nodejs.org/api/packages.html#conditional-exports)）和 `main`。

根据包的导入方式，会使用这两种解析策略之一。通常，通过 `import` 从 Node 模块导入的文件（而不是 `require`）会使用 ES Modules 解析策略，并回退到经典的 Node.js 解析。未使用 ES Modules 解析、或用 CommonJS `require` 导入的文件会使用经典解析策略。

### `package.json:exports`

执行 ES Modules 解析时，Metro 会查看 `package.json:exports` 条件映射。它是导入子路径和条件到 Node 模块包内文件的映射。

例如，一个总是暴露 **index.js** 文件并符合 Metro 经典 CommonJS 模块解析的包，可以指定一个带 `default` 条件的映射。

```json
{
  "exports": {
    "default": "./index.js"
  }
}
```

而一个同时提供 CommonJS 和 ES Modules 入口的包，则可以提供带 `import` 和 `require` 条件的映射。

```json
{
  "exports": {
    "import": "./index.mjs",
    "require": "./index.cjs"
  }
}
```

默认情况下，Metro 会根据平台以及解析是从 CommonJS 的 `require` 调用还是从 ES Modules 的 `import` 语句开始，匹配不同的条件，并相应地改变这些条件。

对于原生平台，会添加 `react-native` 条件；对于 web 导出，会添加 `browser` 条件；对于服务器导出（例如 API 路由或 React Server functions），会添加 `node`、`react-server` 和 `workerd` 条件。这些条件并不是按定义顺序匹配的，而是按照 `package.json:exports` 映射中属性的顺序进行匹配。

TypeScript 会独立于 Metro 执行 ES Module 解析，当它的 `compilerOptions.moduleResolution` 配置项被设为 `"bundler"`（更接近 Metro 的行为）或 `"node16"` / `"nodenext"` 时，也会遵循 `package.json:exports` 映射。不过 TypeScript 还会匹配 `types` 条件。因此，如果某个包没有把 `types` 条件放在 exports 映射的首位，类型可能无法正确解析。

由于 exports 映射可以包含子路径，包的导入可能不再需要匹配包 modules 目录中的文件，而可能是一个"重定向"的导入。如果 `package.json:exports` 中已有指定，导入 `'package/submodule'` 可能匹配到与 **node_modules/package/submodule.js** 不同的文件。

```json
{
  "exports": {
    ".": "./index.js",
    "./submodule": "./submodule/submodule.js"
  }
}
```

如果你遇到与新 ES Modules 解析策略不兼容或尚未适配的包，可以通过修补它的 `package.json` 文件、添加或修正其 `package.json:exports` 条件映射来解决。不过，你也可以通过禁用 `unstable_enablePackageExports` 选项来阻止 Metro 在解析时使用 `package.json:exports` 映射。

```js metro.config.js
const { getDefaultConfig } = require('expo/metro-config');

/** @type {import('expo/metro-config').MetroConfig} */
const config = getDefaultConfig(__dirname);

config.resolver.unstable_enablePackageExports = false;

module.exports = config;
```

## 资源导入

导入资源时，会创建一个虚拟模块来表示导入该资源所需的数据。

在原生平台上，资源会是一个数字 ID：`1`、`2`、`3` 等，可以通过 `react-native` 的 `AssetRegistry.getAssetByID(<NUMBER>)` 查询。在 web 和服务器平台上，资源会随文件类型而变。如果文件是图片，那么资源会是 `{ uri: string, width?: number, height?: number }`；否则资源会是一个代表该资源远程 URL 的 `string`。从 SDK 55 起，你可以在 web 上使用 `String(asset)` 获取任何资源的公开 URL，但不包括无法包含 `toString` 函数的 React Server Component 环境。

资源可以按如下方式使用：

```jsx
import { Image } from 'react-native';

import asset from './img.png';

function Demo() {
  return <Image source={asset} />;
}
```

在 API 路由中，你始终可以假定资源的类型不是数字：

```js
import asset from './img.png';

export async function GET(req: Request) {
  const ImageData = await fetch(
    new URL(
      // Access the asset URI.
      asset.uri,
      // Append to the current request URL origin.
      req.url
    )
  ).then(res => res.arrayBuffer());

  return new Response(ImageData, {
    headers: {
      'Content-Type': 'image/png',
    },
  });
}
```

## Web workers

> 该功能处于 alpha 阶段，可能会有破坏性变更。

```ts
new Worker(new URL('./worker', window.location.href));
```

Expo Metro 提供了实验性的 web worker 支持。该功能目前仅适用于 web，在原生平台上不起作用，在原生上使用会触发错误 "Property 'Worker' doesn't exist"。

web worker 可用于在 web 上把工作转移到单独的线程，让主线程保持响应。这对于计算密集型的任务很有用，例如图像处理、密码学，或其他会阻塞主线程的任务。

Worker 可以通过 `Blob` 内联生成，但有时你希望利用 TypeScript 或导入其他模块等现代特性。

web worker 依赖 Expo 的 bundle 拆分支持，这意味着你需要么使用 Expo Router，要么安装并导入 `@expo/metro-runtime`。此外，在 web worker 中不能使用环境变量 `EXPO_NO_METRO_LAZY=1`。

考虑下面这个把数字翻倍的 worker 示例：

```ts worker.ts
self.onmessage = ({ data }) => {
  const result = data * 2; // Example: double the number
  self.postMessage(result);
};
```

这个 worker 文件可以在主应用中作为 `Worker` 导入：

```ts
// worker is of type `Worker`
const worker = new Worker(new URL('./worker', window.location.href));

worker.onmessage = ({ data }) => {
  console.log(`Worker responded: ${data}`);
};

worker.postMessage(5);
```

在幕后，Expo CLI 会生成类似这样的代码：

```ts
const worker = new Worker(
  new URL('/worker.bundle?platform=web&dev=true&etc', window.location.href)
);
```

生成的 bundle URL 会根据开发/生产环境而变化，以确保 worker 被正确加载和打包。与传统 bundle 拆分不同，worker 文件需要包含自己所有模块的副本，不能依赖主 bundle 中的公共模块。

原生 API `Worker` 在 React Native 中一直不可用，Expo SDK 也没有提供，因此尽管该打包特性在技术上对所有平台都有效，它只在 web 上有用。如果你也需要支持原生平台，理论上可以编写一个原生 Expo 模块来 polyfill `Worker` API。另一种选择是使用 React Native Reanimated 中的 "worklet" API 在原生平台上把工作转移到单独的线程。

另外，你也可以通过公共路径导入 Worker：先把转换后的 JS 文件放入 **public** 目录，然后在 worker 导入中用变量引用它：

```ts
// Will avoid the transform and use the public path directly.
const worker = new Worker('/worker.js');

// The variable breaks the transform causing the literal path to be used instead of the transformed path.
const path = '/worker.js';

const anotherWorker = new Worker(new URL(path, window.location.href));
```

在 `Worker` 构造函数中使用变量不支持打包。要检查内部 URL，可以使用内部语法 `require.unstable_resolveWorker('./path/to/worker.js')` 获取 URL 片段。

## 现有 React Native 应用

> 本指南有版本对应关系，在升级/降级 Expo 时需要重新查阅。或者，使用 [Expo Prebuild](https://docs.expo.dev/more/glossary-of-terms.md#prebuild) 实现全自动配置。

不使用 [Expo Prebuild](https://docs.expo.dev/more/glossary-of-terms.md#prebuild) 的项目必须配置原生文件，以确保始终使用 Expo 的 Metro 配置来打包项目。

这些修改旨在用 `npx expo export:embed` 和 `npx expo start` 分别替代 `npx react-native bundle` 和 `npx react-native start`。

### metro.config.js

确保 **metro.config.js** 继承 `expo/metro-config`：

```js metro.config.js
const { getDefaultConfig } = require('expo/metro-config');

const config = getDefaultConfig(__dirname);

module.exports = config;
```

### `android/app/build.gradle`

Android 的 **app/build.gradle** 必须配置为使用 Expo CLI 进行生产打包。请修改 `react` 配置对象：

```diff android/app/build.gradle
- react {
-   ...
- }
+ react {
+   // ...
+   // Use Expo CLI to bundle the app, this ensures the Metro config
+   // works correctly with Expo projects.
+   cliFile = new File(["node", "--print", "require.resolve('@expo/cli')"].execute(null, rootDir).text.trim())
+   bundleCommand = "export:embed"
+ }
```

### `ios/<Project>.xcodeproj/project.pbxproj`

在你的 **ios/<Project>.xcodeproj/project.pbxproj** 文件中，替换以下脚本：

#### "Start Packager" 脚本

删除 **"Start Packager"** 脚本。开发服务器必须在运行应用之前或之后用 `npx expo` 启动。

```diff ios/<Project>.xcodeproj/project.pbxproj
-     FD10A7F022414F080027D42C /* Start Packager */ = {
-       isa = PBXShellScriptBuildPhase;
-       alwaysOutOfDate = 1;
-       buildActionMask = 2147483647;
-       files = (
-       );
-       inputFileListPaths = (
-       );
-       inputPaths = (
-       );
-       name = "Start Packager";
-       outputFileListPaths = (
-       );
-       outputPaths = (
-       );
-       runOnlyForDeploymentPostprocessing = 0;
-       shellPath = /bin/sh;
-       shellScript = "if [[ -f \"$PODS_ROOT/../.xcode.env\" ]]; then\n  source \"$PODS_ROOT/../.xcode.env\"\nfi\nif [[ -f \"$PODS_ROOT/../.xcode.env.updates\" ]]; then\n  source \"$PODS_ROOT/../.xcode.env.updates\"\nfi\nif [[ -f \"$PODS_ROOT/../.xcode.env.local\" ]]; then\n  source \"$PODS_ROOT/../.xcode.env.local\"\nfi\n\nexport RCT_METRO_PORT=\"${RCT_METRO_PORT:=8081}\"\necho \"export RCT_METRO_PORT=${RCT_METRO_PORT}\" > `$NODE_BINARY --print \"require('path').dirname(require.resolve('react-native/package.json')) + '/scripts/.packager.env'\"`\nif [ -z \"${RCT_NO_LAUNCH_PACKAGER+xxx}\" ] ; then\n  if nc -w 5 -z localhost ${RCT_METRO_PORT} ; then\n    if ! curl -s \"http://localhost:${RCT_METRO_PORT}/status\" | grep -q \"packager-status:running\" ; then\n      echo \"Port ${RCT_METRO_PORT} already in use, packager is either not running or not running correctly\"\n      exit 2\n    fi\n  else\n    open `$NODE_BINARY --print \"require('path').dirname(require.resolve('expo/package.json')) + '/scripts/launchPackager.command'\"` || echo \"Can't start packager automatically\"\n  fi\nfi\n";
-       showEnvVarsInLog = 0;
-     };
```

#### "Bundle React Native code and images" 脚本

```diff ios/<Project>.xcodeproj/project.pbxproj
+       shellScript = "if [[ -f \"$PODS_ROOT/../.xcode.env\" ]]; then\n  source \"$PODS_ROOT/../.xcode.env\"\nfi\nif [[ -f \"$PODS_ROOT/../.xcode.env.local\" ]]; then\n  source \"$PODS_ROOT/../.xcode.env.local\"\nfi\n\n# The project root by default is one level up from the ios directory\nexport PROJECT_ROOT=\"$PROJECT_DIR\"/..\n\nif [[ \"$CONFIGURATION\" = *Debug* ]]; then\n  export SKIP_BUNDLING=1\nfi\nif [[ -z \"$ENTRY_FILE\" ]]; then\n  # Set the entry JS file using the bundler's entry resolution.\n  export ENTRY_FILE=\"$(\"$NODE_BINARY\" -e \"require('expo/scripts/resolveAppEntry')\" \"$PROJECT_ROOT\" ios absolute | tail -n 1)\"\nfi\n\nif [[ -z \"$CLI_PATH\" ]]; then\n  # Use Expo CLI\n  export CLI_PATH=\"$(\"$NODE_BINARY\" --print \"require.resolve('@expo/cli')\")\"\nfi\nif [[ -z \"$BUNDLE_COMMAND\" ]]; then\n  # Default Expo CLI command for bundling\n  export BUNDLE_COMMAND=\"export:embed\"\nfi\n\n`\"$NODE_BINARY\" --print \"require('path').dirname(require.resolve('react-native/package.json')) + '/scripts/react-native-xcode.sh'\"`\n\n";
```

或者，在 Xcode 项目中选择 **"Bundle React Native code and images"** 构建阶段，然后添加以下修改：

```diff ios/<Project>.xcodeproj/project.pbxproj
  if [[ -f "$PODS_ROOT/../.xcode.env" ]]; then
    source "$PODS_ROOT/../.xcode.env"
  fi
  if [[ -f "$PODS_ROOT/../.xcode.env.local" ]]; then
    source "$PODS_ROOT/../.xcode.env.local"
  fi

  # The project root by default is one level up from the ios directory
  export PROJECT_ROOT="$PROJECT_DIR"/..

  if [[ "$CONFIGURATION" = *Debug* ]]; then
   export SKIP_BUNDLING=1
  fi
+ if [[ -z "$ENTRY_FILE" ]]; then
+   # Set the entry JS file using the bundler's entry resolution.
+   export ENTRY_FILE="$($NODE_BINARY -e \"require('expo/scripts/resolveAppEntry')\" \"$PROJECT_ROOT\" ios absolute | tail -n 1)"
+ fi
+
+ if [[ -z "$CLI_PATH" ]]; then
+   # Use Expo CLI
+   export CLI_PATH="$($NODE_BINARY --print \"require.resolve('@expo/cli')\")"
+ fi
+ if [[ -z "$BUNDLE_COMMAND" ]]; then
+   # Default Expo CLI command for bundling
+   export BUNDLE_COMMAND="export:embed"
+ fi

  `"$NODE_BINARY" --print "require('path').dirname(require.resolve('react-native/package.json')) + '/scripts/react-native-xcode.sh'"`
```

> 你可以设置 `CLI_PATH`、`BUNDLE_COMMAND` 和 `ENTRY_FILE` 环境变量来覆盖这些默认值。

### 自定义入口文件

默认情况下，React Native 只支持使用根目录的 `index.js` 文件作为入口文件（或平台特定变体，如 `index.ios.js`）。Expo 项目允许使用任何入口文件，但这需要在现有 React Native 项目中做额外配置。

#### 开发环境

开发模式下的入口文件可以通过使用 [`expo-dev-client`](../sdk/dev-client.md) 包来启用。或者，你可以添加以下配置：

```diff ios/<Project>/AppDelegate.mm
-  (NSURL *)sourceURLForBridge:(RCTBridge *)bridge
  {
  #if DEBUG
-   return [[RCTBundleURLProvider sharedSettings] jsBundleURLForBundleRoot:@"index"];
+   return [[RCTBundleURLProvider sharedSettings] jsBundleURLForBundleRoot:@".expo/.virtual-metro-entry"];
  #else
    return [[NSBundle mainBundle] URLForResource:@"main" withExtension:@"jsbundle"];
  #endif
  }
```

```diff android/app/src/main/java/<Project>/MainApplication.java
  @Override
  protected String getJSMainModuleName() {
-   return "index";
+   return ".expo/.virtual-metro-entry";
  }
```

#### 生产环境

在你的 **ios/<Project>.xcodeproj/project.pbxproj** 文件中，替换 **"Bundle React Native code and images"** 脚本，以便根据 Metro 设置 `$ENTRY_FILE`：

```diff ios/<Project>.xcodeproj/project.pbxproj
+       shellScript = "if [[ -f \"$PODS_ROOT/../.xcode.env\" ]]; then\n  source \"$PODS_ROOT/../.xcode.env\"\nfi\nif [[ -f \"$PODS_ROOT/../.xcode.env.local\" ]]; then\n  source \"$PODS_ROOT/../.xcode.env.local\"\nfi\n\n# The project root by default is one level up from the ios directory\nexport PROJECT_ROOT=\"$PROJECT_DIR\"/..\n\nif [[ \"$CONFIGURATION\" = *Debug* ]]; then\n  export SKIP_BUNDLING=1\nfi\nif [[ -z \"$ENTRY_FILE\" ]]; then\n  # Set the entry JS file using the bundler's entry resolution.\n  export ENTRY_FILE=\"$(\"$NODE_BINARY\" -e \"require('expo/scripts/resolveAppEntry')\" \"$PROJECT_ROOT\" ios absolute | tail -n 1)\"\nfi\n\nif [[ -z \"$CLI_PATH\" ]]; then\n  # Use Expo CLI\n  export CLI_PATH=\"$(\"$NODE_BINARY\" --print \"require.resolve('@expo/cli')\")\"\nfi\nif [[ -z \"$BUNDLE_COMMAND\" ]]; then\n  # Default Expo CLI command for bundling\n  export BUNDLE_COMMAND=\"export:embed\"\nfi\n\n`\"$NODE_BINARY\" --print \"require('path').dirname(require.resolve('react-native/package.json')) + '/scripts/react-native-xcode.sh'\"`\n\n";
```

Android 的 **app/build.gradle** 必须配置为使用 Metro 模块解析来查找根入口文件。请修改 `react` 配置对象：

```diff android/app/build.gradle
+ def projectRoot = rootDir.getAbsoluteFile().getParentFile().getAbsolutePath()

  react {

+   entryFile = file(["node", "-e", "require('expo/scripts/resolveAppEntry')", projectRoot, "android", "absolute"].execute(null, rootDir).text.trim())
  }
```
