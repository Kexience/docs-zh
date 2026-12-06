---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/turbopack
source_hash: sha256:3426959c7589b57b519a46600b3860d6180ae69ac6eed4221c63ffdb47745ee0
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# turbopack

`turbopack` 选项让你可以自定义 [Turbopack](../../turbopack.md)，以转换不同文件并改变模块的解析方式。

> **Good to know:**
>
> 在 Next.js 13.0.0 到 15.2.x 版本中，`turbopack` 选项曾名为 `experimental.turbo`，该选项作为别名仍然可用，但新的配置应使用顶层的 `turbopack` 选项。
>
> 如果你使用的是较旧版本的 Next.js，请运行 `npx @next/codemod@latest next-experimental-turbo-to-turbopack .` 自动迁移你的配置。

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  turbopack: {
    // ...
  },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  turbopack: {
    // ...
  },
}

module.exports = nextConfig
```

> **Good to know:**
>
> - 用于 Next.js 的 Turbopack 在内置功能上不需要 loader 或 loader 配置。Turbopack 内置支持 CSS 和编译现代 JavaScript，因此如果你使用 `@babel/preset-env`，就不需要 `css-loader`、`postcss-loader` 或 `babel-loader`。

## 参考

### 选项

`turbopack` 配置提供以下选项：

| 选项                | 说明                                                                                                                                     |
| ------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| `root`              | 设置应用根目录。应为绝对路径。                                                                                                           |
| `rules`             | 在使用 Turbopack 运行时应用的受支持 webpack loader 列表。                                                                                 |
| `resolveAlias`      | 将别名导入映射到要替代加载的模块。                                                                                                       |
| `resolveExtensions` | 导入文件时要解析的扩展名列表。                                                                                                           |
| `debugIds`          | 启用在 JavaScript 打包产物和 source map 中生成 [debug ID](https://github.com/tc39/ecma426/blob/main/proposals/debug-id.md)。            |

### 受支持的 loader

以下 loader 已测试可与 Turbopack 的 webpack loader 实现配合工作，但许多其他 webpack loader 即使未列在这里也应当可用：

- [`babel-loader`](https://www.npmjs.com/package/babel-loader) [*（如果找到 Babel 配置文件则自动配置）*](../../turbopack.md#language-features)
- [`@svgr/webpack`](https://www.npmjs.com/package/@svgr/webpack)
- [`svg-inline-loader`](https://www.npmjs.com/package/svg-inline-loader)
- [`yaml-loader`](https://www.npmjs.com/package/yaml-loader)
- [`string-replace-loader`](https://www.npmjs.com/package/string-replace-loader)
- [`raw-loader`](https://www.npmjs.com/package/raw-loader)
- [`sass-loader`](https://www.npmjs.com/package/sass-loader) [*（自动配置）*](../../turbopack.md#css-and-styling)
- [`graphql-tag/loader`](https://www.npmjs.com/package/graphql-tag)

#### 缺失的 webpack loader 功能

Turbopack 使用 [`loader-runner`](https://github.com/webpack/loader-runner) 库来执行 webpack loader，它提供了大部分标准 loader API。不过，有些功能尚不支持：

**模块加载：**

- [`importModule`](https://webpack.js.org/api/loaders/#thisimportmodule) —— 部分支持：`options` 参数会被忽略。
- [`loadModule`](https://webpack.js.org/api/loaders/#thisloadmodule) —— 不支持

**文件系统与输出：**

- [`fs`](https://webpack.js.org/api/loaders/#thisfs) —— 部分支持：已实现异步的 `fs.readFile` 和 `fs.stat`。其他方法（包括同步文件系统方法）不受支持。
- [`emitFile`](https://webpack.js.org/api/loaders/#thisemitfile) —— 不支持

如果你的 loader 严重依赖上述某项功能，请提交 issue。

## 示例

### 根目录

Turbopack 使用根目录来解析模块。项目根目录之外的文件不会被解析。

不在项目根目录之外解析文件，是为了提升缓存验证效率、减少文件系统监听的额外开销，并减少所需的[解析步骤](https://nodejs.org/api/esm.html#resolution-algorithm)数量。

Next.js 会自动检测项目的根目录，方法是查找以下文件之一：

- `pnpm-lock.yaml`
- `package-lock.json`
- `yarn.lock`
- `bun.lock`
- `bun.lockb`

如果你的项目结构不同，例如不使用 workspaces，可以手动设置 `root` 选项：

```js title="next.config.js"
const path = require('path')
module.exports = {
  turbopack: {
    root: path.join(__dirname, '..'),
  },
}
```

要从项目根目录之外的链接依赖（例如 [`npm link`]）解析文件，你必须把 `turbopack.root` 配置为项目与链接依赖的共同父目录，或配置一个额外的根。

在 monorepo 中工作时可以使用该选项配置根。不要把根目录设置得过于宽泛（例如设为你的主目录）。Turbopack 可能会监听根目录内的所有文件，配置过于宽泛的根目录可能导致严重的性能问题。

[`npm link`]: https://docs.npmjs.com/cli/commands/npm-link
### 额外的根（实验性）

`experimental.turbopackAdditionalRoots` 允许 Turbopack 跟随目标位于 `turbopack.root` 之外的符号链接。

它对位于项目之外的链接包很有用（例如 [`npm link`](https://docs.npmjs.com/cli/commands/npm-link) 或[全局虚拟存储](https://pnpm.io/global-virtual-store)）。

额外的根只能在符号链接边界处跨越。直接使用相对路径导入并逃逸出根的情况不受支持。

```js title="next.config.js"
const path = require('path')

module.exports = {
  experimental: {
    turbopackAdditionalRoots: {
      linkedPackages: { path: path.join(__dirname, '../packages') },
    },
  },
}
```

每个键标识一个根。`path` 可以是绝对路径，也可以是相对于运行 Next.js 的目录的路径。

> **Good to know:**
>
> - 符号链接及其目标都必须在 `next dev` 或 `next build` 启动之前存在于构建机器上。
> - 部署工具和 CI 系统可能会把你的仓库复制到单独的构建机器上。这些工具可能不知道额外的根，因而可能无法复制所需文件。
> - 在 Windows 上，构建[需要开发者模式或提升权限才能创建符号链接](https://blogs.windows.com/windowsdeveloper/2016/12/02/symlinks-windows-10/)。创建输出产物可能需要创建符号链接。在某些情况下，当不允许创建符号链接时，Turbopack 可以回退到[目录联接](https://learn.microsoft.com/en-us/windows/win32/fileio/hard-links-and-junctions#junctions)，但这些联接使用绝对路径，因此生成的输出可能无法重定位。

如果在 `next build` 或 `next dev` 启动时找不到某个根路径，就会发出警告，除非将 `ignoreIfMissing` 设为 `true`（默认 `false`）。

为确保你的配置能跨包括 Windows 在内的各种平台移植，根名称必须满足以下所有要求：

- 包含 1 到 40 个字符。
- 每个字符必须是 ASCII 字母（`a-z` 或 `A-Z`）、数字（`0-9`）、下划线（`_`）或连字符（`-`）。
- 不是 Windows 设备名。
- 在 ASCII 大小写不敏感比较下不与更早的名称重复。

为避免对文件的引用产生歧义，额外的根不能与 `turbopack.root` 或其他额外的根重叠。这意味着额外的根不能位于 `turbopack.root` 内，也不能包含它。例如，同时把 `foo/` 和 `foo/bar/` 配置为额外的根会产生警告，重叠的额外根会被忽略。

额外的根会改变 Next.js 的[跟踪格式](./output.md#turbopack-nft-extensions)。

使用 [`output: "standalone"`](./output.md#automatically-copying-traced-files) 时，存储在这些额外根中的未打包文件会被复制到输出目录下以根命名的子目录中。对于在 `next.config.js` 中配置的根，该名称带 `@` 前缀（例如 `next_additional_roots/@linkedPackages`）。

#### 全局虚拟存储

有些包管理器可以把包安装到项目之外的全局虚拟存储中。将 `experimental.turbopackDetectGlobalVirtualStore` 设为 `true` 可检测该存储，并把它作为一个名为 `gvs` 的额外根添加进来。目前仅支持启用了[全局虚拟存储](https://pnpm.io/global-virtual-store)的 pnpm 11 或更高版本。

```js title="next.config.js"
module.exports = {
  experimental: {
    turbopackDetectGlobalVirtualStore: true,
  },
}
```

Next.js 会从项目目录向上搜索到 `turbopack.root`，读取 `node_modules/.modules.yaml` 中的 `virtualStoreDir`。仅当该存储在 `turbopack.root` 之外时才会添加这个根。

### 配置 webpack loader

如果你需要内置功能之外的 loader 支持，许多 webpack loader 已经可以与 Turbopack 配合工作。目前还有一些限制：

- 只实现了 webpack loader API 的核心子集。目前对一些流行的 loader 已有足够的覆盖，我们未来会扩展 API 支持。
- 传给 webpack loader 的选项必须是纯 JavaScript 原始值、对象和数组。例如，无法把 `require()` 的插件模块作为选项值传入。

要配置 loader，请在 `next.config.js` 中添加已安装 loader 的名称以及任何选项，把文件扩展名映射到 loader 列表。规则按顺序求值。

下面是使用 [`@svgr/webpack`](https://www.npmjs.com/package/@svgr/webpack) loader 的示例，它支持导入 `.svg` 文件并将其渲染为 React 组件。

```js title="next.config.js"
module.exports = {
  turbopack: {
    rules: {
      '*.svg': {
        loaders: ['@svgr/webpack'],
        as: '*.js',
      },
    },
  },
}
```

> **Good to know:**
>
> `rules` 对象中使用的 glob 基于文件名匹配，除非 glob 中包含 `/` 字符，此时会基于完整的项目相对文件路径匹配。Windows 文件路径会被规范化为使用 unix 风格的 `/` 路径分隔符。
>
> Turbopack 使用 [Rust `globset` 库](https://docs.rs/globset/latest/globset/)的修改版本。
>
> `as` 会重命名 loader 输出，使其按新的扩展名处理。`*` 代表原始文件名，因此 `as: '*.js'` 会让 `icon.svg` 被当作 `icon.svg.js` 处理。当 `as` 带有一个前导 `*` 并跟有文件名本身已具备的后缀时，名称保持不变。例如，在 `'*.css'` 规则上使用 `as: '*.css'` 时，`styles.module.css` 保持不变，仍作为 [CSS 模块](../../../getting-started/css.md#css-modules)处理。

对于需要配置选项的 loader，你可以使用对象格式而不是字符串：

```js title="next.config.js"
module.exports = {
  turbopack: {
    rules: {
      '*.svg': {
        loaders: [
          {
            loader: '@svgr/webpack',
            options: {
              icon: true,
            },
          },
        ],
        as: '*.js',
      },
    },
  },
}
```

> **Good to know:**
>
> 在 Next.js 13.4.4 版本之前，`turbopack.rules` 名为 `turbo.loaders`，并且只接受像 `.mdx` 这样的文件扩展名，而不是 `*.mdx`。

### 高级 webpack loader 条件

你可以使用高级的 `condition` 语法进一步限制 loader 的运行位置：

```js title="next.config.js"
module.exports = {
  turbopack: {
    rules: {
      // '*' will match all file paths, but we restrict where our
      // rule runs with a condition.
      '*': {
        condition: {
          all: [
            // 'foreign' is a built-in condition.
            { not: 'foreign' },
            // 'path' can be a RegExp or a glob string. A RegExp matches
            // anywhere in the full project-relative file path.
            { path: /^img\/[0-9]{3}\// },
            {
              any: [
                { path: '*.svg' },
                // 'query' matches anywhere in the full query string,
                // which can be empty, or start with `?`.
                { query: /[?&]svgr(?=&|$)/ },
                // 'content' is always a RegExp, and can match
                // anywhere in the file.
                { content: /\<svg\W/ },
              ],
            },
          ],
        },
        loaders: ['@svgr/webpack'],
        as: '*.js',
      },
    },
  },
}
```

- 支持的布尔运算符有 `{all: [...]}`、`{any: [...]}` 和 `{not: ...}`。
- 支持的可自定义运算符有 `{path: string | RegExp}`、`{content: RegExp}`、`{query: string | RegExp}` 和 `{contentType: string | RegExp}`。如果在同一个对象中指定多个运算符，则视为隐式的 `and`。
  - `path` 与项目相对文件路径匹配。字符串会被当作 glob 模式，而 RegExp 可用于部分匹配路径。
  - `content` 匹配文件内容中的任意位置。
  - `query` 匹配导入的查询字符串（例如 `import './file?foo'` 中的 `?foo`）。字符串必须完全匹配，而 RegExp 可用于部分匹配查询字符串。
  - `contentType` 匹配资源的 MIME 内容类型（例如来自 `data:text/plain,...` 这样的 data URL）。字符串会被当作 glob 模式（例如 `text/*`、`image/*`），而 RegExp 可用于部分匹配内容类型。

此外，还支持一些内置条件：

- `browser`：匹配将在客户端执行的代码。服务器代码可以用 `{not: 'browser'}` 匹配。
- `foreign`：匹配 `node_modules` 中的代码以及一些 Next.js 内部代码。通常你会希望把 loader 限制为 `{not: 'foreign'}`。这可以通过减少调用 loader 的文件数量来提升性能。
- `development`：在使用 `next dev` 时匹配。
- `production`：在使用 `next build` 时匹配。
- `node`：匹配将在默认 Node.js 运行时上运行的代码。
- `edge-light`：匹配将在[边缘运行时](../../edge.md)上运行的代码（已弃用）。

规则可以是一个对象，也可以是对象数组。数组常用于建模互斥的条件：

```js title="next.config.js"
module.exports = {
  turbopack: {
    rules: {
      '*.svg': [
        {
          condition: 'browser',
          loaders: ['@svgr/webpack'],
          as: '*.js',
        },
        {
          condition: { not: 'browser' },
          loaders: [require.resolve('./custom-svg-loader.js')],
          as: '*.js',
        },
      ],
    },
  },
}
```

> **Good to know:**
>
> 所有匹配的规则都会按顺序执行。

### 模块类型

你可以直接设置模块类型，而无需使用 loader。这对于改变文件的处理方式很有用，类似 webpack 的 [`type`](https://webpack.js.org/configuration/module/#ruletype) 选项。

```js title="next.config.js"
module.exports = {
  turbopack: {
    rules: {
      '*.svg': {
        type: 'asset',
      },
    },
  },
}
```

使用 `type: 'asset'` 时，导入该文件会返回其 URL：

```tsx title="app/page.tsx"
import svgUrl from './icon.svg'

export default function Page() {
  return <img src={svgUrl} alt="Icon" />
}
```

`type` 选项可以与 `loaders` 组合使用 —— loader 先运行，然后结果按指定的类型处理。

可用的模块类型：

| 类型         | 说明                                                     |
| ------------ | -------------------------------------------------------- |
| `asset`      | 输出文件并返回 URL（类似 webpack 的 `asset/resource`）   |
| `ecmascript` | 作为 JavaScript 处理                                     |
| `typescript` | 作为 TypeScript 处理                                     |
| `css`        | 作为 CSS 处理                                            |
| `css-module` | 作为 CSS 模块处理                                        |
| `json`       | 解析为 JSON 并导出                                       |
| `wasm`       | 作为 WebAssembly 处理                                    |
| `node`       | 作为原生 Node.js 插件处理                                |
| `raw`        | 将内容作为字符串导出（`text` 的别名）                    |
| `text`       | 将内容作为字符串导出                                     |
| `bytes`      | 将内容作为 `Uint8Array` 导出                             |

### 通过导入属性进行行内 loader 配置

你可以使用 `with` 子句（导入属性）将 Turbopack loader 应用于单个导入。它是按导入指定的，而不是通过 `turbopack.rules` 全局指定。

当你只想对特定导入应用 loader、而不影响该类型的所有文件时，这很有用。

```tsx title="app/page.tsx"
// Apply a raw loader to import a .txt file as a JavaScript module
import rawText from '../data.txt' with { turbopackLoader: 'raw-loader', turbopackAs: '*.js' }

export default function Page() {
  return <p>{rawText}</p>
}
```

支持以下导入属性：

| 属性                     | 说明                                                                                                                          |
| ------------------------ | ----------------------------------------------------------------------------------------------------------------------------- |
| `turbopackLoader`        | 要应用的 loader（例如 `'raw-loader'`）。                                                                                      |
| `turbopackLoaderOptions` | loader 选项的 JSON 字符串（例如 `'{"search":"X","replace":"Y"}'`）。                                                          |
| `turbopackAs`            | 输出的重命名模式（与 `turbopack.rules[].as` 相同）。例如 `'*.js'` 会把 loader 输出当作 JavaScript 处理。                     |
| `turbopackModuleType`    | 设置输出的模块类型（与 `turbopack.rules[].type` 相同）。                                                                      |

带选项的 loader 通过 `turbopackLoaderOptions` 传入 JSON 编码的字符串：

```tsx title="app/page.tsx"
import value from '../data.js' with { turbopackLoader: 'string-replace-loader', turbopackLoaderOptions: '{"search":"PLACEHOLDER","replace":"replaced value"}' }
```

> **Good to know:**
>
> 使用 `turbopackLoader` 的导入属性是 Turbopack 特有的，webpack 不支持。该功能要求导入语句中使用 `with` 关键字（而不是 `assert`）。

### 解析别名

可以把 Turbopack 配置为通过别名修改模块解析，类似 webpack 的 [`resolve.alias`](https://webpack.js.org/configuration/resolve/#resolvealias) 配置。

要配置解析别名，请在 `next.config.js` 中把导入的模式映射到新的目标：

```js title="next.config.js"
module.exports = {
  turbopack: {
    resolveAlias: {
      underscore: 'lodash',
      mocha: { browser: 'mocha/browser-entry.js' },
    },
  },
}
```

这会把 `underscore` 包的导入别名到 `lodash` 包。换句话说，`import underscore from 'underscore'` 会加载 `lodash` 模块而不是 `underscore`。

Turbopack 还通过该字段支持条件别名，类似 Node.js 的[条件导出](https://nodejs.org/docs/latest-v18.x/api/packages.html#conditional-exports)。目前仅支持 `browser` 条件。在上面的例子中，当 Turbopack 面向浏览器环境时，`mocha` 模块的导入会被别名到 `mocha/browser-entry.js`。

### 解析自定义扩展名

可以把 Turbopack 配置为解析带自定义扩展名的模块，类似 webpack 的 [`resolve.extensions`](https://webpack.js.org/configuration/resolve/#resolveextensions) 配置。

要配置解析扩展名，请在 `next.config.js` 中使用 `resolveExtensions` 字段：

```js title="next.config.js"
module.exports = {
  turbopack: {
    resolveExtensions: [
      '.mdx',
      '.tsx',
      '.ts',
      '.jsx',
      '.js',
      '.mjs',
      '.node',
      '.json',
    ],
  },
}
```

这会用提供的列表覆盖默认的解析扩展名，因此请包含你仍然需要的所有扩展名。默认值是 `.tsx`、`.ts`、`.jsx`、`.js`、`.mjs` 和 `.json`，服务器端解析还会为原生模块添加 `.node`。在客户端列出 `.node` 也无害，因此一份列表就能同时覆盖两者。

> **Good to know:**
>
> 这适用于你自己的源文件。在 `node_modules` 内部解析的导入会保留自己的扩展名列表，不受该选项影响。

关于更多信息以及如何把应用从 webpack 迁移到 Turbopack 的指导，请参阅 [Turbopack 关于 webpack 兼容性的文档](https://turbo.build/pack/docs/migrating-from-webpack)。

### Debug ID

可以把 Turbopack 配置为在 JavaScript 打包产物和 source map 中生成 [debug ID](https://github.com/tc39/ecma426/blob/main/proposals/debug-id.md)。

要配置 debug ID，请在 `next.config.js` 中使用 `debugIds` 字段：

```js title="next.config.js"
module.exports = {
  turbopack: {
    debugIds: true,
  },
}
```

该选项会自动向 JavaScript 打包产物添加 debug ID 的 polyfill 以确保兼容性。debug ID 可通过 `globalThis._debugIds` 全局变量访问。

## 版本历史

| 版本     | 变更                                                      |
| -------- | --------------------------------------------------------- |
| `16.5.0` | 新增 `experimental.turbopackDetectGlobalVirtualStore`     |
| `16.5.0` | 支持 webpack loader 的 `utils` 和 `fs.stat`。             |
| `16.4.0` | 新增 `experimental.turbopackAdditionalRoots`              |
| `16.2.0` | 新增 `turbopackLoader` 导入属性。                         |
| `16.2.0` | 新增 `turbopack.rules.*.type`。                           |
| `16.2.0` | 新增 `turbopack.rules.*.condition.contentType`。          |
| `16.2.0` | 新增 `turbopack.rules.*.condition.query`。                |
| `16.0.0` | 新增 `turbopack.debugIds`。                               |
| `16.0.0` | 新增 `turbopack.rules.*.condition`。                      |
| `15.3.0` | `experimental.turbo` 变更为 `turbopack`。                 |
| `13.0.0` | 引入 `experimental.turbo`。                               |
