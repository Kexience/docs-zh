---
source_url: https://nextjs.org/docs/architecture/nextjs-compiler
source_hash: sha256:566331ee59e0804b557149ce1e374939ade4760c74cb29960cba8ce9450fb5d5
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# Next.js 编译器

Next.js 编译器使用 Rust 编写，基于 [SWC](https://swc.rs/)，让 Next.js 能够为生产环境转换和压缩你的 JavaScript 代码。它取代了用于处理单个文件的 Babel，以及用于压缩输出包的 Terser。

使用 Next.js 编译器进行编译比 Babel 快 17 倍，并且自 Next.js 12 起默认启用。如果你已有 Babel 配置，或正在使用[尚不支持的特性](#unsupported-features)，你的应用将退出 Next.js 编译器，继续使用 Babel。

## 为什么选择 SWC？

[SWC](https://swc.rs/) 是一个可扩展的、基于 Rust 的平台，面向下一代快速开发者工具。

SWC 可用于编译、压缩、打包等——并且被设计为可扩展的。你可以调用它来执行代码转换（内置或自定义）。这些转换的实际运行通过 Next.js 这类更高层的工具完成。

我们选择基于 SWC 构建，原因有以下几点：

- **可扩展性：** SWC 可以作为 crate 在 Next.js 内部使用，无需 fork 该库，也无需为其设计约束做变通。
- **性能：** 通过切换到 SWC，我们在 Next.js 中实现了约 3 倍更快的 Fast Refresh 和约 5 倍更快的构建，而且仍有优化空间正在推进。
- **WebAssembly：** Rust 对 WASM 的支持对于覆盖所有可能的平台、让 Next.js 开发走向各处至关重要。
- **社区：** Rust 社区和生态非常出色，并且仍在成长。

## 支持的特性

### Styled Components

我们正在努力将 `babel-plugin-styled-components` 移植到 Next.js 编译器。

首先，更新到 Next.js 的最新版本：`npm install next@latest`。然后更新你的 `next.config.js` 文件：

```js title="next.config.js"
module.exports = {
  compiler: {
    styledComponents: true,
  },
}
```

对于更高级的用例，你可以为 styled-components 编译配置各个属性。

> 注意：`ssr` 和 `displayName` 转换是在 Next.js 中使用 `styled-components` 的主要要求。

```js title="next.config.js"
module.exports = {
  compiler: {
    // see https://styled-components.com/docs/tooling#babel-plugin for more info on the options.
    styledComponents: {
      // Enabled by default in development, disabled in production to reduce file size,
      // setting this will override the default for all environments.
      displayName?: boolean,
      // Enabled by default.
      ssr?: boolean,
      // Enabled by default.
      fileName?: boolean,
      // Empty by default.
      topLevelImportPaths?: string[],
      // Defaults to ["index"].
      meaninglessFileNames?: string[],
      // Enabled by default.
      minify?: boolean,
      // Enabled by default.
      transpileTemplateLiterals?: boolean,
      // Empty by default.
      namespace?: string,
      // Disabled by default.
      pure?: boolean,
      // Enabled by default.
      cssProp?: boolean,
    },
  },
}
```

### Jest

Next.js 编译器会转换你的测试，并简化 Jest 与 Next.js 的联合配置，包括：

- 自动模拟 `.css`、`.module.css`（以及它们的 `.scss` 变体）和图片导入
- 自动使用 SWC 设置 `transform`
- 将 `.env`（及所有变体）加载到 `process.env`
- 在测试解析和转换中忽略 `node_modules`
- 在测试解析中忽略 `.next`
- 加载 `next.config.js`，以获取启用实验性 SWC 转换的开关

首先，更新到 Next.js 的最新版本：`npm install next@latest`。然后更新你的 `jest.config.js` 文件：

```js title="jest.config.js"
const nextJest = require('next/jest')

// Providing the path to your Next.js app which will enable loading next.config.js and .env files
const createJestConfig = nextJest({ dir: './' })

// Any custom config you want to pass to Jest
const customJestConfig = {
  setupFilesAfterEnv: ['<rootDir>/jest.setup.js'],
}

// createJestConfig is exported in this way to ensure that next/jest can load the Next.js configuration, which is async
module.exports = createJestConfig(customJestConfig)
```

### Relay

要启用 [Relay](https://relay.dev/) 支持：

```js title="next.config.js"
module.exports = {
  compiler: {
    relay: {
      // This should match relay.config.js
      src: './',
      artifactDirectory: './__generated__',
      language: 'typescript',
      eagerEsModules: false,
    },
  },
}
```

> **Good to know:**
>
> 在 Next.js 中，`pages` 目录下的所有 JavaScript 文件都被视为路由。因此，对于 `relay-compiler`，你需要在 `pages` 之外指定 `artifactDirectory` 配置，否则 `relay-compiler` 会在源文件旁的 `__generated__` 目录中生成文件，而该文件会被视为路由，从而导致生产构建失败。

### 移除 React 属性

允许移除 JSX 属性。这常用于测试。类似于 `babel-plugin-react-remove-properties`。

要移除匹配默认正则 `^data-test` 的属性：

```js title="next.config.js"
module.exports = {
  compiler: {
    reactRemoveProperties: true,
  },
}
```

要移除自定义属性：

```js title="next.config.js"
module.exports = {
  compiler: {
    // The regexes defined here are processed in Rust so the syntax is different from
    // JavaScript `RegExp`s. See https://docs.rs/regex.
    reactRemoveProperties: { properties: ['^data-custom$'] },
  },
}
```

### 移除 Console

该转换允许移除应用代码（不包括 `node_modules`）中所有 `console.*` 调用。类似于 `babel-plugin-transform-remove-console`。

移除所有 `console.*` 调用：

```js title="next.config.js"
module.exports = {
  compiler: {
    removeConsole: true,
  },
}
```

移除除 `console.error` 之外的 `console.*` 输出：

```js title="next.config.js"
module.exports = {
  compiler: {
    removeConsole: {
      exclude: ['error'],
    },
  },
}
```

### 旧版装饰器

Next.js 会自动检测 `jsconfig.json` 或 `tsconfig.json` 中的 `experimentalDecorators`。旧版装饰器通常与 `mobx` 等较老版本的库配合使用。

该标志仅出于与现有应用的兼容性而支持。我们不建议在新应用中使用旧版装饰器。

首先，更新到 Next.js 的最新版本：`npm install next@latest`。然后更新你的 `jsconfig.json` 或 `tsconfig.json` 文件：

```js
{
  "compilerOptions": {
    "experimentalDecorators": true
  }
}
```

### importSource

Next.js 会自动检测 `jsconfig.json` 或 `tsconfig.json` 中的 `jsxImportSource` 并应用它。这通常与 [Theme UI](https://theme-ui.com) 等库配合使用。

首先，更新到 Next.js 的最新版本：`npm install next@latest`。然后更新你的 `jsconfig.json` 或 `tsconfig.json` 文件：

```js
{
  "compilerOptions": {
    "jsxImportSource": "theme-ui"
  }
}
```

### Emotion

我们正在努力将 `@emotion/babel-plugin` 移植到 Next.js 编译器。

首先，更新到 Next.js 的最新版本：`npm install next@latest`。然后更新你的 `next.config.js` 文件：

```js title="next.config.js"

module.exports = {
  compiler: {
    emotion: boolean | {
      // default is true. It will be disabled when build type is production.
      sourceMap?: boolean,
      // default is 'dev-only'.
      autoLabel?: 'never' | 'dev-only' | 'always',
      // default is '[local]'.
      // Allowed values: `[local]` `[filename]` and `[dirname]`
      // This option only works when autoLabel is set to 'dev-only' or 'always'.
      // It allows you to define the format of the resulting label.
      // The format is defined via string where variable parts are enclosed in square brackets [].
      // For example labelFormat: "my-classname--[local]", where [local] will be replaced with the name of the variable the result is assigned to.
      labelFormat?: string,
      // default is undefined.
      // This option allows you to tell the compiler what imports it should
      // look at to determine what it should transform so if you re-export
      // Emotion's exports, you can still use transforms.
      importMap?: {
        [packageName: string]: {
          [exportName: string]: {
            canonicalImport?: [string, string],
            styledBaseImport?: [string, string],
          }
        }
      },
    },
  },
}
```

### 压缩

自 v13 起，Next.js 默认使用其 SWC 编译器进行压缩。这比 Terser 快 7 倍。

> **Good to know:**
>
> 从 v15 开始，无法再通过 `next.config.js` 自定义压缩。对 `swcMinify` 标志的支持已被移除。

### 模块转译

Next.js 可以自动转译并打包来自本地包（例如 monorepo）或外部依赖（`node_modules`）的依赖。这取代了 `next-transpile-modules` 包。

```js title="next.config.js"
module.exports = {
  transpilePackages: ['@acme/ui', 'lodash-es'],
}
```

### 模块化导入

该选项已在 Next.js 13.5 中被 [`optimizePackageImports`](../app/api-reference/config/next-config-js/optimizePackageImports.md) 取代。我们建议升级并使用这个新选项，它无需手动配置导入路径。

### Define（在构建期间替换变量）

`define` 选项允许你在构建时静态替换代码中的变量。该选项接收一个对象作为键值对，其中键是应被替换的变量，值是对应的替换内容。

使用 `next.config.js` 中的 `compiler.define` 字段为所有环境（服务器、边缘和客户端）定义变量。或者使用 `compiler.defineServer` 仅为服务端（服务器和边缘）代码定义变量：

```js title="next.config.js"
module.exports = {
  compiler: {
    define: {
      MY_VARIABLE: 'my-string',
      'process.env.MY_ENV_VAR': 'my-env-var',
    },
    defineServer: {
      MY_SERVER_VARIABLE: 'my-server-var',
    },
  },
}
```

### 构建生命周期钩子

Next.js 编译器支持生命周期钩子，允许你在构建过程中的特定时点运行自定义代码。目前支持以下钩子：

#### runAfterProductionCompile

这是一个在生生产构建编译完成后、但在执行类型检查和静态页面生成等编译后任务之前执行的钩子函数。该钩子可访问项目元数据，包括项目目录和构建输出目录，因此很适合第三方工具收集构建产物（如 sourcemap）。

```js title="next.config.js"
module.exports = {
  compiler: {
    runAfterProductionCompile: async ({ distDir, projectDir }) => {
      // Your custom code here
    },
  },
}
```

该钩子接收一个包含以下属性的对象：

- `distDir`：构建输出目录（默认为 `.next`）
- `projectDir`：项目的根目录

## 实验性特性

### SWC Trace 剖析

你可以将 SWC 的内部转换跟踪信息生成为 Chromium 的[跟踪事件格式](https://docs.google.com/document/d/1CvAClvFfyA5R-PhYUmn5OOQtYMH4h6I0nSsKchNAySU/preview?mode=html#%21=)。

```js title="next.config.js"
module.exports = {
  experimental: {
    swcTraceProfiling: true,
  },
}
```

启用后，SWC 会在 `.next/` 下生成名为 `swc-trace-profile-${timestamp}.json` 的跟踪文件。Chromium 的跟踪查看器（chrome://tracing/、[https://ui.perfetto.dev/](https://ui.perfetto.dev/)）或兼容的火焰图查看器（[https://www.speedscope.app/](https://www.speedscope.app/)）可以加载并可视化生成的跟踪信息。

### SWC 插件（实验性）

你可以配置 SWC 的转换，使用以 wasm 编写的 SWC 实验性插件支持来自定义转换行为。

```js title="next.config.js"
module.exports = {
  experimental: {
    swcPlugins: [
      [
        'plugin',
        {
          ...pluginOptions,
        },
      ],
    ],
  },
}
```

`swcPlugins` 接收一个由元组组成的数组来配置插件。插件的元组包含插件路径和插件配置对象。插件路径可以是 npm 模块包名，也可以是 `.wasm` 二进制文件本身的绝对路径。

## 不支持的特性

当你的应用存在 `.babelrc` 文件时，Next.js 会自动退回到使用 Babel 转换单个文件。这确保了对使用自定义 Babel 插件的现有应用的向后兼容性。

如果你使用的是自定义 Babel 设置，[请分享你的配置](https://github.com/vercel/next.js/discussions/30174)。我们正在努力移植尽可能多的常用 Babel 转换，并在未来支持插件。

## 版本历史

| 版本      | 变更                                                                                                                                                                                                   |
| --------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `v13.1.0` | [模块转译](https://nextjs.org/blog/next-13-1#built-in-module-transpilation-stable)和[模块化导入](https://nextjs.org/blog/next-13-1#import-resolution-for-smaller-bundles)稳定。 |
| `v13.0.0` | 默认启用 SWC 压缩器。                                                                                                                                                                         |
| `v12.3.0` | SWC 压缩器[稳定](https://nextjs.org/blog/next-12-3#swc-minifier-stable)。                                                                                                                            |
| `v12.2.0` | 新增[SWC 插件](#swc-plugins-experimental)实验性支持。                                                                                                                                     |
| `v12.1.0` | 新增对 Styled Components、Jest、Relay、移除 React 属性、旧版装饰器、移除 Console 和 jsxImportSource 的支持。                                                                       |
| `v12.0.0` | [引入](https://nextjs.org/blog/next-12) Next.js 编译器。                                                                                                                                          |
