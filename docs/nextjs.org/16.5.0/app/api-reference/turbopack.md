---
source_url: https://nextjs.org/docs/app/api-reference/turbopack
source_hash: sha256:98e6da140c9aada78a5a0cb87edebc3cfda0dad44581ded3555ebef946e4ce11
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# Turbopack

Turbopack 是一个**增量打包器**，针对 JavaScript 和 TypeScript 优化，使用 Rust 编写，并内置于 **Next.js** 中。你可以在 Pages Router 和 App Router 中使用 Turbopack，获得**快得多**的本地开发体验。

## 为什么选择 Turbopack？

我们构建 Turbopack 是为了提升 Next.js 的性能，包括：

- **统一的图：** Next.js 支持多种输出环境（例如客户端和服务器）。维护多个编译器并把打包产物缝合在一起相当繁琐。Turbopack 为所有环境使用**单一的、统一的图**。
- **打包与原生 ESM：** 一些工具在开发时跳过打包，依赖浏览器原生的 ESM。这对小型应用效果不错，但会因过多网络请求而拖慢大型应用。Turbopack 在开发时**打包**，但采用优化的方式，让大型应用保持快速。
- **增量计算：** Turbopack 跨核心并行处理工作，并将结果**缓存**到函数级别。一旦某项工作完成，Turbopack 不会重复它。结果会在多次运行之间持久化到磁盘。
- **惰性打包：** Turbopack 只打包开发服务器实际请求的内容。这种惰性方式可以减少初始编译时间和内存占用。

## 支持的平台

Turbopack 需要针对各平台的原生绑定。目前支持以下平台：

| 平台           | 架构        |
| -------------- | ------------ |
| macOS (Darwin) | x64、ARM64  |
| Windows        | x64、ARM64  |
| Linux (glibc)  | x64、ARM64  |
| Linux (musl)   | x64、ARM64  |

在没有原生绑定的平台（例如 FreeBSD、OpenBSD）上，Next.js 会回退到 WebAssembly（WASM）绑定。WASM 绑定支持编译和压缩等核心 SWC 特性，但**不支持 Turbopack**。在这些平台上，请使用 `--webpack` 标志：

```bash
next dev --webpack
next build --webpack
```

## 开始使用

Turbopack 现在是 Next.js 的**默认打包器**。使用 Turbopack 无需任何配置：

```json highlight={3} title="package.json"
{
  "scripts": {
    "dev": "next dev",
    "build": "next build",
    "start": "next start"
  }
}
```

### 改用 Webpack

如果你需要改用 Webpack 而不是 Turbopack，可以使用 `--webpack` 标志选择启用：

```json title="package.json"
{
  "scripts": {
    "dev": "next dev --webpack",
    "build": "next build --webpack",
    "start": "next start"
  }
}
```

## 支持的特性

Next.js 中的 Turbopack 对常见用例提供**零配置**。下面是开箱即支持的内容概览，以及一些在需要时进一步配置 Turbopack 的参考链接。

### 语言特性

| 特性                        | 状态          | 说明                                                                                                                                                                                                                                                                                                                                                                                                                   |
| --------------------------- | ------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **JavaScript 与 TypeScript** | **支持** | 底层使用 SWC。类型检查不由 Turbopack 完成（运行 `tsc --watch` 或依赖你的 IDE 做类型检查）。                                                                                                                                                                                                                                                                                                |
| **ECMAScript (ESNext)**     | **支持** | Turbopack 支持最新的 ECMAScript 特性，与 SWC 的覆盖范围一致。                                                                                                                                                                                                                                                                                                                                             |
| **CommonJS**                | **支持** | `require()` 语法开箱即用。                                                                                                                                                                                                                                                                                                                                                                           |
| **ESM**                     | **支持** | 完全支持静态和动态 `import`。                                                                                                                                                                                                                                                                                                                                                                        |
| **Babel**                   | **支持** | 从 Next.js 16 起，Turbopack 若检测到[配置文件][babel-config]就会自动使用 Babel。与 webpack 中不同，SWC 始终用于 Next.js 的内部转换以及向更早 ECMAScript 版本降级。使用 webpack 的 Next.js 在存在 Babel 配置文件时会禁用 SWC。`node_modules` 中的文件会被排除，除非你[手动配置 `babel-loader`][manual-loader]。 |

[babel-config]: https://babeljs.io/docs/config-files
[manual-loader]: config/next-config-js/turbopack.md#configuring-webpack-loaders
### 框架与 React 特性

| 特性                              | 状态          | 说明                                                                                                                  |
| --------------------------------- | ------------- | ---------------------------------------------------------------------------------------------------------------------- |
| **JSX / TSX**                     | **支持** | SWC 负责 JSX/TSX 编译。                                                                                       |
| **Fast Refresh**                  | **支持** | 无需配置。                                                                                               |
| **React 服务器组件（RSC）** | **支持** | 用于 Next.js App Router。Turbopack 确保正确的服务器/客户端打包。                                          |
| **根布局自动创建**          | 不支持   | 不支持在 App Router 中自动创建根布局。Turbopack 会提示你手动创建。 |

### CSS 与样式

| 特性            | 状态                  | 说明                                                                                                                                                                                                                                                                                                                                                                 |
| ------------------ | ----------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **全局 CSS**     | **支持**           | 直接在应用中导入 `.css` 文件。                                                                                                                                                                                                                                                                                                                     |
| **CSS Modules**    | **支持**           | `.module.css` 文件原生可用（Lightning CSS）。                                                                                                                                                                                                                                                                                                                    |
| **CSS 嵌套**    | **支持**           | Lightning CSS 支持[现代 CSS 嵌套](https://lightningcss.dev/)。                                                                                                                                                                                                                                                                                               |
| **@import 语法** | **支持**           | 组合多个 CSS 文件。                                                                                                                                                                                                                                                                                                                                           |
| **PostCSS**        | **支持**           | 在 Node.js 工作线程池中自动处理 PostCSS 配置文件（`postcss.config.js`、`.mjs`、`.cjs`、`.ts`、`.mts`、`.cts`）。可用于 Tailwind、Autoprefixer 等。                                                                                                                                                                                           |
| **Sass / SCSS**    | **支持**（Next.js） | 对于 Next.js，Sass 开箱即支持。不支持自定义 Sass 函数（`sassOptions.functions`），因为 Turbopack 基于 Rust 的架构无法直接执行 JavaScript 函数，这与 webpack 的 Node.js 环境不同。如果你需要该特性，请使用 webpack。未来 Turbopack 独立使用时很可能需要 loader 配置。 |
| **Less**           | 计划通过插件支持     | 默认尚不支持。一旦自定义 loader 稳定，很可能需要 loader 配置。                                                                                                                                                                                                                                                                     |
| **Lightning CSS**  | **使用中**              | 负责 CSS 转换。部分低使用率的 CSS Modules 特性（如作为独立伪类的 `:local/:global`）尚不支持。[详见下文。](#unsupported-and-unplanned-features)                                                                                                                                                       |

### 资源

| 特性                           | 状态        | 说明                                                                                                                      |
| ------------------------------ | ----------- | -------------------------------------------------------------------------------------------------------------------------- |
| **静态资源**（图片、字体） | **支持** | `import img from './img.png'` 这类导入开箱即用。在 Next.js 中会返回用于 `<Image />` 组件的对象。 |
| **JSON 导入**                  | **支持** | 支持从 `.json` 进行具名导入或默认导入。                                                                       |

### 模块解析

| 特性               | 状态              | 说明                                                                                                                                                           |
| --------------------- | ------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **路径别名**      | **支持**       | 读取 `tsconfig.json` 的 `paths` 和 `baseUrl`，与 Next.js 的行为一致。                                                                                       |
| **手动别名**    | **支持**       | [在 `next.config.js` 中配置 `resolveAlias`](config/next-config-js/turbopack.md#resolving-aliases)（类似于 `webpack.resolve.alias`）。 |
| **自定义扩展名** | **支持**       | [在 `next.config.js` 中配置 `resolveExtensions`](config/next-config-js/turbopack.md#resolving-custom-extensions)。                       |
| **AMD**               | 部分支持 | 基本转换可用；高级 AMD 用法受限。                                                                                                           |

### 性能与 Fast Refresh

| 特性                  | 状态        | 说明                                                                                                                                                       |
| ------------------------ | ------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Fast Refresh**         | **支持** | 无需完整刷新即可更新 JavaScript、TypeScript 和 CSS。                                                                                             |
| **增量打包** | **支持** | Turbopack 惰性地只构建开发服务器请求的内容，从而加速大型应用。                                                                    |
| **文件系统缓存**     | **支持** | 在多次运行之间将编译器产物持久化到磁盘。参见 [`turbopackFileSystemCache`](config/next-config-js/turbopackFileSystemCache.md)。 |

### 魔法注释

Turbopack 支持与 webpack 兼容的魔法注释，用于控制导入行为。这些注释可用于动态 `import()`、`require()`、`require.resolve()`、`new Worker()` 和 `new URL()` 表达式（不适用于静态 `import` 语句）。

| 注释                   | Webpack | Turbopack | 描述                    |
| ------------------------- | ------- | --------- | ------------------------------ |
| `webpackIgnore: true`     | ✓       | ✓         | 跳过打包，保留导入 |
| `turbopackIgnore: true`   | ✗       | ✓         | 跳过打包（仅 Turbopack） |
| `turbopackOptional: true` | ✗       | ✓         | 抑制解析错误        |
| `webpackOptional: true`   | ✗       | ✗         | 不支持                  |

用法示例参见[懒加载](../guides/lazy-loading.md#magic-comments)。

## import.meta.env

Turbopack 通过 `import.meta.env` 支持内置的环境元数据：

| 属性   | 类型      | 值                                                              |
| ---------- | --------- | ------------------------------------------------------------------ |
| `DEV`      | `boolean` | `MODE` 是否不为 `"production"`                               |
| `PROD`     | `boolean` | `MODE` 是否为 `"production"`                                   |
| `MODE`     | `string`  | 编译时的 `NODE_ENV`，默认为 `"development"`         |
| `BASE_URL` | `string`  | Next.js 的 `basePath`，带尾斜杠（默认为 `"/"`）   |
| `SSR`      | `boolean` | 在服务器包中为 `true`，在浏览器包和客户端包中为 `false` |

这些值会做静态分析，因此 Turbopack 可以移除不可达的分支：

```ts title="app/example.ts"
if (import.meta.env.DEV) {
  console.log('development mode')
}
```

你也可以读取整个对象、对它解构，或使用静态方括号访问：

```ts title="app/example.ts"
const { MODE, SSR } = import.meta.env
const baseUrl = import.meta.env['BASE_URL']
```

> **Good to know:**
>
> `import.meta.env` 需要 Turbopack。不支持自定义 `VITE_*` 变量、Vite 自定义模式、`envPrefix` 和 `envDir`。`BASE_URL` 反映 Next.js 的 [`basePath`](config/next-config-js/basePath.md) 配置，并包含尾斜杠以匹配 Vite 的格式。

## import.meta.glob

Turbopack 支持 `import.meta.glob()`，这是一个与 Vite 兼容的 API，用于通过 glob 模式一次导入多个模块。结果是一个以相对于调用文件的文件路径为键的对象。

```js
const modules = import.meta.glob('./dir/*.js')
// {
//   './dir/foo.js': () => import('./dir/foo.js'),
//   './dir/bar.js': () => import('./dir/bar.js'),
// }
```

> **Good to know:**
>
> `import.meta.glob` 需要 Turbopack。使用 webpack 时不可用。

### 模式

模式可以相对于导入文件（`./`、`../`），也可以从项目根目录绝对定位（`/`）：

```js
// Relative to the importing file
const siblings = import.meta.glob('./dir/*.js')
const parent = import.meta.glob('../docs/*.js')

// Absolute from the project root
const content = import.meta.glob('/content/*.md')
```

结果的键遵循以下规则：相对模式产生相对键（`'./dir/foo.js'`、`'../docs/intro.js'`），项目根绝对模式产生项目根绝对键（`'/content/alpha.md'`）。

`node_modules` 会像其他目录一样被匹配，因此像 `import.meta.glob('/**/*.js')` 这样宽泛的模式也会遍历你的依赖，可能耗时数秒。请收窄模式，或用负向模式排除不需要的内容。构建输出目录（`.next`）永远不会被遍历。

键始终是排序的，在开发和生产环境中确定且一致。排序是对键做逐字节比较，因此它不是自然顺序或展示顺序——`'10-ten.js'` 排在 `'2-two.js'` 之前，大写字母排在 `_` 之前、`_` 排在小写字母之前，子目录中的文件会与其同级文件交错而非分组。多个模式会合并成一个排序后的对象，而不是按模式顺序拼接。

### 懒加载（默认）

默认情况下，结果对象中的每个值都是一个 thunk——一个返回模块 `Promise` 的函数。这启用了懒加载：

```js
const modules = import.meta.glob('./dir/*.js')

for (const path in modules) {
  const module = await modules[path]()
  console.log(path, module)
}
```

### 立即加载

传入 `{ eager: true }` 可预先导入所有匹配的模块。每个值直接是模块对象，而不是 thunk：

```js
const modules = import.meta.glob('./dir/*.js', { eager: true })

for (const path in modules) {
  console.log(path, modules[path].default)
}
```

### 具名导入

使用 `import` 选项可从每个匹配的模块中选择特定的具名导出。它在懒加载和立即加载模式下都适用：

```js
// Lazy: each value is () => Promise<exportValue>
const defaults = import.meta.glob('./dir/*.js', { import: 'default' })

// Eager: each value is the export value directly
const setups = import.meta.glob('./dir/*.js', { import: 'setup', eager: true })
```

### 查询字符串

使用 `query` 选项可为每个导入请求附加查询字符串：

```js
const rawFiles = import.meta.glob('./dir/*.txt', { query: '?raw' })
```

`query` 选项也接受对象。键和值会被 URL 编码并拼接成查询字符串：

```js
const modules = import.meta.glob('./*.ts', {
  query: { bar: 'foo', raw: true },
})
// equivalent to: { query: '?bar=foo&raw=true' }
```

查询会传递给模块规则，它本身没有含义。与 Vite 不同，Turbopack 没有内置的 `?raw` 或 `?url` 处理，因此需要用[规则](config/next-config-js/turbopack.md#module-types)匹配查询，以决定这些文件如何加载：

```ts title="next.config.ts"
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  turbopack: {
    rules: {
      // `import.meta.glob('./dir/*.txt', { query: '?raw' })` returns the file contents as strings
      '*.txt': { condition: { query: '?raw' }, type: 'text' },
    },
  },
}

export default nextConfig
```

### 多个模式与取反

传入一个 glob 模式数组作为第一个参数。给模式加上 `!` 前缀可排除匹配的文件：

```js
// Combine multiple directories
const modules = import.meta.glob(['./dir/*.js', './other/*.js'])

// Exclude specific files
const withoutTests = import.meta.glob(['./src/**/*.js', '!**/*.test.js'])
```

### 基准路径

使用 `base` 选项可针对不同目录解析模式。此时结果的键相对于 `base`，而不是相对于导入文件：

```js
const modules = import.meta.glob('**/*.md', { base: '../../content' })
// {
//   './alpha.md': () => import('../../content/alpha.md'),
//   './nested/deep.md': () => import('../../content/nested/deep.md'),
// }
```

### TypeScript

`import.meta.glob` 的 TypeScript 类型已包含在 Next.js 中。当你的 `tsconfig.json` 中设置了 `"moduleResolution": "bundler"`（或 `"node16"` / `"nodenext"`）时会自动可用，这也是新建 Next.js 项目的默认设置。

返回类型根据 `eager` 选项而不同：

```ts
// Lazy (default) — Record<string, () => Promise<unknown>>
const lazy = import.meta.glob('./dir/*.ts')

// Eager — Record<string, unknown>
const eager = import.meta.glob('./dir/*.ts', { eager: true })
```

传入模块类型可描述匹配文件导出的内容：

```ts
interface Mod {
  name: string
  default: () => string
}

// Record<string, () => Promise<Mod>>
const lazy = import.meta.glob<Mod>('./dir/*.ts')

// Record<string, Mod>
const eager = import.meta.glob<Mod>('./dir/*.ts', { eager: true })
```

### 选项参考

| 选项          | 类型                                          | 默认值     | 描述                                                                                                     |
| --------------- | --------------------------------------------- | ----------- | --------------------------------------------------------------------------------------------------------------- |
| `eager`         | `boolean`                                     | `false`     | 同步导入模块，而不是返回 thunk。                                                       |
| `import`        | `string`                                      | `undefined` | 从每个匹配模块中选择的具名导出（例如 `'default'`）。                                             |
| `query`         | `string \| Record<string, string \| boolean>` | `undefined` | 附加到每个导入的查询字符串（或对象）。                                                              |
| `base`          | `string`                                      | `undefined` | 相对于导入文件，用于解析模式的目录。结果键将相对于它。 |
| `caseSensitive` | `boolean`                                     | `true`      | 以区分大小写的方式匹配 glob 模式。设为 `false` 可忽略 ASCII 大小写。                                      |

> **注意：**
>
> 不支持 `as` 选项（在 Vite 5 中已废弃）。请改用 `query` 配合匹配规则，如[查询字符串](#query-strings)中所示。旧的 `import.meta.globEager()` API 也不受支持——请改用 `import.meta.glob('...', { eager: true })`。

## 与 webpack 的已知差异

webpack 和 Turbopack 之间存在若干并非微不足道的行为差异，在迁移应用时务必了解。一般来说，对新建应用而言这些差异不太成问题。

### 文件系统根目录

Turbopack 使用根目录来解析模块。项目根目录之外的文件不会被解析。

例如，默认不会解析项目根目录之外的链接依赖（通过 `npm link`、`yarn link`、`pnpm link` 等）。对于符号链接依赖，请配置 [`experimental.turbopackAdditionalRoots`](config/next-config-js/turbopack.md#additional-roots-experimental)。

当你的应用直接导入检测到的根目录之外的文件（而非通过符号链接到达它们）时，请使用 [`turbopack.root`](config/next-config-js/turbopack.md#root-directory)。

### CSS Module 的排序

Turbopack 会遵循 JS 导入顺序来排列那些本来没有顺序的 [CSS modules](../getting-started/css.md#css-modules)。例如：

```jsx title="components/BlogPost.jsx"
import utilStyles from './utils.module.css'
import buttonStyles from './button.module.css'
export default function BlogPost() {
  return (
    <div className={utilStyles.container}>
      <button className={buttonStyles.primary}>Click me</button>
    </div>
  )
}
```

在此示例中，Turbopack 会按照导入顺序确保 `utils.module.css` 出现在生成的 CSS chunk 中 `button.module.css` 之前

webpack 通常也会这样做，但在某些情况下它会忽略 JS 推断出的顺序，例如当它推断该 JS 文件无副作用时。

如果应用已经依赖某种任意顺序，采用 Turbopack 时这可能导致细微的渲染变化。一般来说解决办法很简单，例如让 `button.module.css` `@import utils.module.css` 来强制该顺序，或者找出冲突的规则并修改它们，使其不再作用于相同的属性。

### Sass 的 node\_modules 导入

Turbopack 开箱即支持导入 `node_modules` 中的 Sass 文件。webpack 支持用于此目的的旧式波浪号 `~` 语法，Turbopack 不支持。

从：

```scss title="styles/globals.scss"
@import '~bootstrap/dist/css/bootstrap.min.css';
```

改为：

```scss title="styles/globals.scss"
@import 'bootstrap/dist/css/bootstrap.min.css';
```

如果你无法更新这些导入，可以添加 `turbopack.resolveAlias` 配置，将 `~` 语法映射到实际路径：

```js title="next.config.js"
module.exports = {
  turbopack: {
    resolveAlias: {
      '~*': '*',
    },
  },
}
```

### CSS / Sass / SCSS 小数精度

Turbopack 使用 [Lightning CSS](https://lightningcss.dev/) 编译 CSS。Lightning CSS 对数值型 CSS 值使用 5 位小数精度，而 webpack 使用 10 位。这对纯 CSS 和 Sass/SCSS 输出都适用。例如，一个求值为 `25/17` 的值会产生：

- **Webpack：** `line-height: 1.4705882353`（10 位）
- **Turbopack：** `line-height: 1.47059`（5 位）

在从 webpack 迁移到 Turbopack 时，这可能导致细微的渲染差异，尤其是对 `line-height`、`letter-spacing` 等对高精度敏感的计算值。

### Webpack 插件

Turbopack 不支持 webpack 插件。这会影响那些依赖 webpack 插件系统进行集成的第三方工具。我们确实支持 [webpack loader](config/next-config-js/turbopack.md#configuring-webpack-loaders)。如果你依赖 webpack 插件，需要找到与 Turbopack 兼容的替代方案，或继续使用 webpack 直到有等效功能可用。

## 不支持且无计划支持的特性

以下部分特性尚未实现或没有计划：

- **旧版 CSS Modules 特性**
  - 独立的 `:local` 和 `:global` 伪类（仅支持函数形式 `:global(...)`）。
  - `@value` 规则（已被 CSS 变量取代）。
  - `:import` 和 `:export` ICSS 规则。
  - `.module.css` 中的 `composes` 组合一个 `.css` 文件。在 webpack 中这会把该 `.css` 文件当作 CSS Module，而在 Turbopack 中 `.css` 文件始终是全局的。这意味着如果你想在 CSS Module 中使用 `composes`，需要把该 `.css` 文件改为 `.module.css` 文件。
  - CSS Modules 中的 `@import` 以 CSS Module 方式导入 `.css`。在 webpack 中这会把该 `.css` 文件当作 CSS Module，而在 Turbopack 中 `.css` 文件始终是全局的。这意味着如果你想在 CSS Module 中使用 `@import`，需要把该 `.css` 文件改为 `.module.css` 文件。
- **`sassOptions.functions`**
  不支持在 `sassOptions.functions` 中定义的自定义 Sass 函数。该特性允许定义可在编译期间从 Sass 代码调用的 JavaScript 函数。Turbopack 基于 Rust 的架构无法直接执行通过 `sassOptions.functions` 传入的 JavaScript 函数，这与 webpack 完全运行在 JavaScript 中的、基于 Node.js 的 sass-loader 不同。如果你在使用自定义 Sass 函数，需要用 webpack 而不是 Turbopack。
- **`next.config.js` 中的 `webpack()` 配置**
  Turbopack 取代了 webpack，因此 `webpack()` 配置不会被识别。请改用 [`turbopack` 配置](config/next-config-js/turbopack.md)。
- **Yarn PnP**
  在 Next.js 中没有为 Turbopack 提供支持的计划。
- **`experimental.urlImports`**
  没有为 Turbopack 提供计划。
- **`experimental.esmExternals`**
  没有计划。Turbopack 不支持 Next.js 中的旧式 `esmExternals` 配置。
- **部分 Next.js 实验性标志**
  - `experimental.nextScriptWorkers`
  - `experimental.fallbackNodePolyfills`
    我们计划在未来实现这些。

有关每个功能标志及其状态的完整详细说明，参见 [Turbopack API 参考](config/next-config-js/turbopack.md)。

## 配置

可以通过 `next.config.js`（或 `next.config.ts`）中的 `turbopack` 键配置 Turbopack。配置选项包括：

- **`rules`**
  为文件转换定义额外的 [webpack loader](config/next-config-js/turbopack.md#configuring-webpack-loaders)。
- **`resolveAlias`**
  创建手动别名（类似 webpack 中的 `resolve.alias`）。
- **`resolveExtensions`**
  更改或扩展用于模块解析的文件扩展名。
- **[`ignoreIssue`](config/next-config-js/turbopackIgnoreIssue.md)**
  从 CLI 输出和错误覆盖层中屏蔽特定的 Turbopack 错误和警告。

此外，`next.config.js` 的 `experimental` 下还提供以下实验性选项：

| 选项                                                                                                           | 描述                                                                                                                                                                                                                      | 默认值（开发）      | 默认值（构建）               |
| ---------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------ | ----------------------------- |
| [`turbopackFileSystemCacheForDev`](config/next-config-js/turbopackFileSystemCache.md)       | 为开发服务器启用文件系统缓存。                                                                                                                                                                                      | `true`             | 不适用                           |
| [`turbopackFileSystemCacheForBuild`](config/next-config-js/turbopackFileSystemCache.md)     | 为构建启用文件系统缓存。                                                                                                                                                                                              | 不适用                | `true`<sup>1</sup>            |
| [`turbopackGc`](config/next-config-js/turbopackGc.md)                                       | 从内存和持久化缓存中移出不可达的工作。                                                                                                                                                                    | `true`             | `true`                        |
| [`turbopackLazyDynamicImports`](config/next-config-js/turbopackLazyDynamicImports.md)       | 在浏览器首次请求时编译客户端动态导入目标。                                                                                                                                                 | `false`            | 不适用                           |
| [`turbopackLazyDynamicImportsSSR`](config/next-config-js/turbopackLazyDynamicImportsSSR.md) | 在服务器渲染首次触达时编译动态导入目标。                                                                                                                                                         | `false`            | 不适用                           |
| [`turbopackPluginRuntimeStrategy`](config/next-config-js/turbopackPluginRuntimeStrategy.md) | 选择 Node.js 求值在子进程还是工作线程中运行。                                                                                                                                                     | `'childProcesses'` | `'childProcesses'`            |
| `turbopackMinify`                                                                                                | 启用压缩。接受布尔值，或 `{ server, client, edge }` 以分别配置每个环境。                                                                                                                  | `false`            | `true`                        |
| `turbopackSourceMaps`                                                                                            | 启用 source map。                                                                                                                                                                                                              | `true`             | `productionBrowserSourceMaps` |
| `turbopackInputSourceMaps`                                                                                       | 启用从输入文件提取 source map。                                                                                                                                                                               | `true`             | `true`                        |
| `turbopackModuleFragments`                                                                                       | 目前正在积极开发中。将模块拆分为片段，chunk 只导入模块中被使用的片段。                                                                                                    | `false`            | `false`                       |
| `turbopackRemoveUnusedImports`                                                                                   | 启用移除未使用的导入。需要同时启用 `turbopackRemoveUnusedExports`。                                                                                                                                                         | `false`            | `true`                        |
| `turbopackRemoveUnusedExports`                                                                                   | 启用移除未使用的导出。                                                                                                                                                                                                  | `false`            | `true`                        |
| `turbopackMangleExportNames`                                                                                     | 缩短模块之间暴露的导出名称，以减小打包体积。导出名称可被观测到的模块（逃逸的命名空间对象、动态 `import()`、CommonJS `require()`）会保留其原始名称。 | `false`            | `true`                        |
| `turbopackMangleViaMaterializedNamespaceObject`                                                                  | 允许通过实体化的命名空间门面进行导出名称混淆。当 `turbopackMangleExportNames` 显式为 `true` 时默认为 `true`。                                                                                        | `false`            | `false`                       |
| `turbopackInferModuleSideEffects`                                                                                | 启用局部分析以推断无副作用的模块，从而改善 tree shaking。                                                                                                                                                 | `true`             | `true`                        |
| `turbopackScopeHoisting`                                                                                         | 启用作用域提升。在开发模式下始终禁用。                                                                                                                                                                              | `false`            | `true`                        |
| `turbopackSharedRuntime`                                                                                         | 在单个 `runtime.js` 资源中跨路由共享浏览器运行时。仅适用于生产构建。                                                                                                                       | 不适用                | `true`                        |
| `turbopackClientSideNestedAsyncChunking`                                                                         | 为客户端资源启用嵌套异步分块。                                                                                                                                                                             | `false`            | `true`                        |
| `turbopackServerSideNestedAsyncChunking`                                                                         | 为服务端资源启用嵌套异步分块。                                                                                                                                                                             | `false`            | `false`                       |
| `turbopackImportTypeBytes`                                                                                       | 启用对 ESM 导入的 `with {type: "bytes"}` 的支持。                                                                                                                                                                       | `false`            | `false`                       |
| `turbopackUseBuiltinBabel`                                                                                       | 在存在 Babel 配置文件时启用自动的 Babel loader 配置。                                                                                                                                                 | `true`             | `true`                        |
| `turbopackUseBuiltinSass`                                                                                        | 启用自动的 Sass loader 配置。                                                                                                                                                                                      | `true`             | `true`                        |
| `turbopackModuleIds`                                                                                             | 模块 ID 策略：`'named'` 或 `'deterministic'`。                                                                                                                                                                              | `'named'`          | `'deterministic'`             |
| [`turbopackLocalPostcssConfig`](config/next-config-js/turbopackLocalPostcssConfig.md)       | 先从 CSS 文件所在目录解析 `postcss.config.js`，然后才是项目根目录。                                                                                                                                          | `false`            | `false`                       |
| `turbopackWorkerAssetPrefix`                                                                                     | 为 Web Worker URL（入口点 + 模块 chunk）自定义资源前缀，覆盖 `assetPrefix`。对应 webpack 的 `output.workerPublicPath`。                                                                                     | `undefined`        | `undefined`                   |

**表格注释：**

1. 默认启用。当构建环境在多次构建之间不会保留 `.next/cache` 目录时，请将该选项设为 `false`。

例如，在 `turbopack` 键下配置一个别名和一个自定义文件扩展名：

```js title="next.config.js"
module.exports = {
  turbopack: {
    resolveAlias: {
      underscore: 'lodash',
    },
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

更多深入的配置示例，参见 [Turbopack 配置文档](config/next-config-js/turbopack.md)。

## 生成跟踪文件用于性能调试

如果你遇到性能或内存问题，并希望帮助 Next.js 团队诊断，可以在开发命令中添加 `--internal-trace` 标志来生成跟踪文件：

```bash
next dev --internal-trace
```

这会生成 `.next-profiles/trace-turbopack.bin` 文件。在 [Next.js 仓库](https://github.com/vercel/next.js)提交 GitHub issue 时请附上该文件，以帮助我们排查。

## 总结

Turbopack 是一个**基于 Rust** 的**增量**打包器，旨在让本地开发和构建变得快速——尤其是对大型应用。它已集成到 Next.js 中，提供零配置的 CSS、React 和 TypeScript 支持。

## 版本变更

| 版本   | 变更                                                                                                                                                           |
| --------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `v16.4.0` | 使用 [`base`](#base-path) 选项时，`import.meta.glob` 的键相对于 `base`（`'./alpha.md'`），而不是相对于导入文件（`'../../content/alpha.md'`）。 |
| `v16.0.0` | 对 `build` 的 Turbopack 支持已稳定，Turbopack 成为 Next.js 的默认打包器。发现配置文件时自动启用 Babel 支持。   |
| `v15.5.0` | 对 `build` 的 Turbopack 支持进入 beta                                                                                                                                |
| `v15.3.0` | 对 `build` 的实验性支持                                                                                                                                  |
| `v15.0.0` | 用于 `dev` 的 Turbopack 稳定                                                                                                                                        |
