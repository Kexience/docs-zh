---
source_url: https://nextjs.org/docs/app/api-reference/config/eslint
source_hash: sha256:7e58a02be32e702f4d2f7dcb9931a3f84c3e2e4dacbe282a4dcfd51f8291c31b
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# ESLint 插件

Next.js 提供了一个 ESLint 配置包 [`eslint-config-next`](https://www.npmjs.com/package/eslint-config-next)，让你可以轻松捕获应用中的常见问题。它包含 [`@next/eslint-plugin-next`](https://www.npmjs.com/package/@next/eslint-plugin-next) 插件，以及来自 [`eslint-plugin-react`](https://www.npmjs.com/package/eslint-plugin-react) 和 [`eslint-plugin-react-hooks`](https://www.npmjs.com/package/eslint-plugin-react-hooks) 的推荐规则集。

该包提供两种主要配置：

- **`eslint-config-next`**：包含 Next.js、React 和 React Hooks 规则的基础配置。同时支持 JavaScript 和 TypeScript 文件。
- **`eslint-config-next/core-web-vitals`**：包含基础配置的全部内容，并将影响 [Core Web Vitals](https://web.dev/vitals/) 的规则从警告升级为错误。推荐用于大多数项目。

此外，对于 TypeScript 项目：

- **`eslint-config-next/typescript`**：添加来自 [`typescript-eslint`](https://typescript-eslint.io/) 的 TypeScript 专用 lint 规则。请与基础配置或 core-web-vitals 配置一起使用。

## 设置 ESLint

使用 ESLint CLI（flat config）快速启用 lint：

1. 安装 ESLint 和 Next.js 配置：

   **pnpm**

   ```bash
   pnpm add -D eslint eslint-config-next
   ```

   **npm**

   ```bash
   npm i -D eslint eslint-config-next
   ```

   **yarn**

   ```bash
   yarn add --dev eslint eslint-config-next
   ```

   **bun**

   ```bash
   bun add -d eslint eslint-config-next
   ```

2. 使用 Next.js 配置创建 `eslint.config.mjs`：

   ```js title="eslint.config.mjs"
   import { defineConfig, globalIgnores } from 'eslint/config'
   import nextVitals from 'eslint-config-next/core-web-vitals'

   const eslintConfig = defineConfig([
     ...nextVitals,
     // Override default ignores of eslint-config-next.
     globalIgnores([
       // Default ignores of eslint-config-next:
       '.next/**',
       'out/**',
       'build/**',
       'next-env.d.ts',
     ]),
   ])

   export default eslintConfig
   ```

3. 运行 ESLint：

   **pnpm**

   ```bash
   pnpm exec eslint .
   ```

   **npm**

   ```bash
   npx eslint .
   ```

   **yarn**

   ```bash
   yarn eslint .
   ```

   **bun**

   ```bash
   bunx eslint .
   ```

> **Good to know:**
>
> - `eslint-config-next` 支持 ESLint 9 和 ESLint 10。ESLint 10 需要 Node.js `^20.19.0`、`^22.13.0` 或 `>=24`。
> - 从 `eslint-config-next@16.4.0` 开始，默认的 React 版本检测可与 ESLint 10 配合工作。你可以移除此前为规避 `context.getFilename` 错误而添加的 `settings.react.version` 覆盖。
> - `eslint-config-next` 包含的一些插件尚未在其 peer dependencies 中列出 ESLint 10，因此你的包管理器可能会显示 peer dependency 警告，或在启用严格 peer dependencies 时失败。

## 参考

`eslint-config-next` 包包含以下 ESLint 插件的 `recommended` 规则集：

- [`eslint-plugin-react`](https://www.npmjs.com/package/eslint-plugin-react)
- [`eslint-plugin-react-hooks`](https://www.npmjs.com/package/eslint-plugin-react-hooks)
- [`@next/eslint-plugin-next`](https://www.npmjs.com/package/@next/eslint-plugin-next)

### 规则

包含的 `@next/eslint-plugin-next` 规则如下：

| 推荐配置中启用 | 规则                                                                                                                     | 描述                                                                                                     |
| :------------: | ------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------- |
|       ✓        | [@next/next/google-font-display](https://nextjs.org/docs/messages/google-font-display)                                                     | 强制 Google Fonts 的 font-display 行为。                                                                 |
|       ✓        | [@next/next/google-font-preconnect](https://nextjs.org/docs/messages/google-font-preconnect)                                               | 确保与 Google Fonts 一起使用 `preconnect`。                                                              |
|       ✓        | [@next/next/inline-script-id](https://nextjs.org/docs/messages/inline-script-id)                                                           | 强制为带内联内容的 `next/script` 组件设置 `id` 属性。                                                    |
|       ✓        | [@next/next/next-script-for-ga](https://nextjs.org/docs/messages/next-script-for-ga)                                                       | 为 Google Analytics 使用内联脚本时优先使用 `next/script` 组件。                                          |
|       ✓        | [@next/next/no-assign-module-variable](https://nextjs.org/docs/messages/no-assign-module-variable)                                         | 防止对 `module` 变量赋值。                                                                               |
|       ✓        | [@next/next/no-async-client-component](https://nextjs.org/docs/messages/no-async-client-component)                                         | 防止客户端组件成为异步函数。                                                                             |
|       ✓        | [@next/next/no-before-interactive-script-outside-document](https://nextjs.org/docs/messages/no-before-interactive-script-outside-document) | 防止在 `pages/_document.js` 之外使用 `next/script` 的 `beforeInteractive` 策略。                         |
|       ✓        | [@next/next/no-css-tags](https://nextjs.org/docs/messages/no-css-tags)                                                                     | 防止手动添加样式表标签。                                                                                 |
|       ✓        | [@next/next/no-document-import-in-page](https://nextjs.org/docs/messages/no-document-import-in-page)                                       | 防止在 `pages/_document.js` 之外导入 `next/document`。                                                   |
|       ✓        | [@next/next/no-duplicate-head](https://nextjs.org/docs/messages/no-duplicate-head)                                                         | 防止在 `pages/_document.js` 中重复使用 `<Head>`。                                                        |
|       ✓        | [@next/next/no-head-element](https://nextjs.org/docs/messages/no-head-element)                                                             | 防止使用 `<head>` 元素。                                                                                 |
|       ✓        | [@next/next/no-head-import-in-document](https://nextjs.org/docs/messages/no-head-import-in-document)                                       | 防止在 `pages/_document.js` 中使用 `next/head`。                                                         |
|       ✓        | [@next/next/no-html-link-for-pages](https://nextjs.org/docs/messages/no-html-link-for-pages)                                               | 防止使用 `<a>` 元素导航到 Next.js 内部页面。                                                             |
|       ✓        | [@next/next/no-img-element](https://nextjs.org/docs/messages/no-img-element)                                                               | 由于 LCP 较慢且带宽占用更高，防止使用 `<img>` 元素。                                                    |
|       ✓        | [@next/next/no-page-custom-font](https://nextjs.org/docs/messages/no-page-custom-font)                                                     | 防止仅在页面级使用自定义字体。                                                                           |
|       ✓        | [@next/next/no-script-component-in-head](https://nextjs.org/docs/messages/no-script-component-in-head)                                     | 防止在 `next/head` 组件中使用 `next/script`。                                                            |
|       ✓        | [@next/next/no-styled-jsx-in-document](https://nextjs.org/docs/messages/no-styled-jsx-in-document)                                         | 防止在 `pages/_document.js` 中使用 `styled-jsx`。                                                        |
|       ✓        | [@next/next/no-sync-scripts](https://nextjs.org/docs/messages/no-sync-scripts)                                                             | 防止同步脚本。                                                                                           |
|       ✓        | [@next/next/no-title-in-document-head](https://nextjs.org/docs/messages/no-title-in-document-head)                                         | 防止将 `<title>` 与来自 `next/document` 的 `Head` 组件一起使用。                                        |
|       ✓        | @next/next/no-typos                                                                                                      | 防止 [Next.js 数据获取函数](https://nextjs.org/docs/pages/building-your-application/data-fetching)中的常见拼写错误         |
|       ✓        | [@next/next/no-unwanted-polyfillio](https://nextjs.org/docs/messages/no-unwanted-polyfillio)                                               | 防止 Polyfill.io 提供重复的 polyfill。                                                                   |

我们建议使用合适的[集成](https://eslint.org/docs/user-guide/integrations#editors)，在开发期间直接在代码编辑器中查看警告和错误。

**移除 `next lint`**

从 Next.js 16 开始，`next lint` 已被移除。

作为移除工作的一部分，Next 配置文件中的 `eslint` 选项不再需要，可以安全删除。

## 示例

### 在 monorepo 中指定根目录

如果你在 Next.js 未安装在根目录的项目（例如 monorepo）中使用 `@next/eslint-plugin-next`，可以通过 `eslint.config.mjs` 中的 `settings` 属性告诉 `@next/eslint-plugin-next` 在哪里找到你的 Next.js 应用：

```js title="eslint.config.mjs"
import { defineConfig } from 'eslint/config'
import eslintNextPlugin from '@next/eslint-plugin-next'

const eslintConfig = defineConfig([
  {
    files: ['**/*.{js,jsx,ts,tsx}'],
    plugins: {
      '@next/next': eslintNextPlugin,
    },
    settings: {
      next: {
        rootDir: 'packages/my-app/',
      },
    },
  },
])

export default eslintConfig
```

`rootDir` 可以是路径（相对或绝对）、glob（即 `"packages/*/"`），或路径和/或 glob 的数组。

### 禁用规则

如果你想修改或禁用受支持插件（`react`、`react-hooks`、`next`）提供的任何规则，可以直接使用 `eslint.config.mjs` 中的 `rules` 属性进行修改：

```js title="eslint.config.mjs"
import { defineConfig, globalIgnores } from 'eslint/config'
import nextVitals from 'eslint-config-next/core-web-vitals'

const eslintConfig = defineConfig([
  ...nextVitals,
  {
    rules: {
      'react/no-unescaped-entities': 'off',
      '@next/next/no-page-custom-font': 'off',
    },
  },
  // Override default ignores of eslint-config-next.
  globalIgnores([
    // Default ignores of eslint-config-next:
    '.next/**',
    'out/**',
    'build/**',
    'next-env.d.ts',
  ]),
])

export default eslintConfig
```

### 配合 Core Web Vitals

在你的 ESLint 配置中启用 `eslint-config-next/core-web-vitals` 配置。

```js title="eslint.config.mjs"
import { defineConfig, globalIgnores } from 'eslint/config'
import nextVitals from 'eslint-config-next/core-web-vitals'

const eslintConfig = defineConfig([
  ...nextVitals,
  // Override default ignores of eslint-config-next.
  globalIgnores([
    // Default ignores of eslint-config-next:
    '.next/**',
    'out/**',
    'build/**',
    'next-env.d.ts',
  ]),
])

export default eslintConfig
```

`eslint-config-next/core-web-vitals` 会将 `@next/eslint-plugin-next` 中的某些 lint 规则从警告升级为错误，以帮助改善你的 [Core Web Vitals](https://web.dev/vitals/) 指标。

> 对于使用 [Create Next App](../cli/create-next-app.md) 构建的新应用，会自动包含 `eslint-config-next/core-web-vitals` 配置。

### 配合 TypeScript

除了 Next.js 的 ESLint 规则外，`create-next-app --typescript` 还会通过 `eslint-config-next/typescript` 在你的配置中添加 TypeScript 专用的 lint 规则：

```js title="eslint.config.mjs"
import { defineConfig, globalIgnores } from 'eslint/config'
import nextVitals from 'eslint-config-next/core-web-vitals'
import nextTs from 'eslint-config-next/typescript'

const eslintConfig = defineConfig([
  ...nextVitals,
  ...nextTs,
  // Override default ignores of eslint-config-next.
  globalIgnores([
    // Default ignores of eslint-config-next:
    '.next/**',
    'out/**',
    'build/**',
    'next-env.d.ts',
  ]),
])

export default eslintConfig
```

这些规则基于 [`plugin:@typescript-eslint/recommended`](https://typescript-eslint.io/linting/configs#recommended)。
更多详情参见 [typescript-eslint > Configs](https://typescript-eslint.io/linting/configs)。

#### 配合 TypeScript 7

使用 TypeScript 7 时，`eslint-config-next` 仍需要 TypeScript 6 编译器 API 来支持 `typescript-eslint`。直接将 TypeScript 7 安装为 `typescript` 会导致 ESLint 配置加载失败。

使用 npm 时，请在你的 `package.json` 中使用以下别名，并运行 `npm install`：

```json title="package.json"
{
  "devDependencies": {
    "@typescript/native": "npm:typescript@7.0.2",
    "typescript": "npm:@typescript/typescript6@6.0.2"
  }
}
```

这样就在 `tsc` 运行 TypeScript 7 的同时，为 lint 工具提供了 TypeScript 6 API。`tsc6` 命令运行的是 TypeScript 6。

关于原生 TypeScript 7 支持，参见 Microsoft 的[并排安装说明](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/#running-side-by-side-with-typescript-6.0)以及 [typescript-eslint 跟踪 issue](https://github.com/typescript-eslint/typescript-eslint/issues/10940)。

### 配合 Prettier

ESLint 也包含代码格式化规则，这可能会与你现有的 [Prettier](https://prettier.io/) 设置冲突。我们建议在 ESLint 配置中包含 [eslint-config-prettier](https://github.com/prettier/eslint-config-prettier)，让 ESLint 和 Prettier 协同工作。

首先，安装依赖：

**pnpm**

```bash
pnpm add -D eslint-config-prettier
```

**npm**

```bash
npm i -D eslint-config-prettier
```

**yarn**

```bash
yarn add --dev eslint-config-prettier
```

**bun**

```bash
bun add -d eslint-config-prettier
```

然后，将 `prettier` 添加到现有的 ESLint 配置中：

```js title="eslint.config.mjs"
import { defineConfig, globalIgnores } from 'eslint/config'
import nextVitals from 'eslint-config-next/core-web-vitals'
import prettier from 'eslint-config-prettier/flat'

const eslintConfig = defineConfig([
  ...nextVitals,
  prettier,
  // Override default ignores of eslint-config-next.
  globalIgnores([
    // Default ignores of eslint-config-next:
    '.next/**',
    'out/**',
    'build/**',
    'next-env.d.ts',
  ]),
])

export default eslintConfig
```

### 对暂存文件运行 lint

如果你想将 ESLint 与 [lint-staged](https://github.com/okonet/lint-staged) 一起使用，对暂存的 git 文件运行 linter，请在项目根目录的 `.lintstagedrc.js` 文件中添加以下内容：

```js title=".lintstagedrc.js"
const path = require('path')

const buildEslintCommand = (filenames) =>
  `eslint --fix ${filenames
    .map((f) => `"${path.relative(process.cwd(), f)}"`)
    .join(' ')}`

module.exports = {
  '*.{js,jsx,ts,tsx}': [buildEslintCommand],
}
```

## 迁移现有配置

如果你的应用中已经配置了 ESLint，根据你的设置，有两种方式集成 Next.js 的 lint 规则。

#### 直接使用插件

如果你已经配置了以下任何一项，请直接使用 `@next/eslint-plugin-next`：

- 单独安装或通过其他配置（如 `airbnb` 或 `react-app`）安装了冲突的插件：
  - `react`
  - `react-hooks`
  - `jsx-a11y`
  - `import`
- 不同于 Next.js 默认值的自定义 `parserOptions`（仅当你[自定义了 Babel 配置](https://nextjs.org/docs/pages/guides/babel)时）
- 带自定义 Node.js 和/或 TypeScript [解析器](https://github.com/benmosher/eslint-plugin-import#resolvers)的 `eslint-plugin-import`

在这些情况下，请直接使用 `@next/eslint-plugin-next` 以避免冲突：

首先，安装插件：

**pnpm**

```bash
pnpm add -D @next/eslint-plugin-next
```

**npm**

```bash
npm i -D @next/eslint-plugin-next
```

**yarn**

```bash
yarn add --dev @next/eslint-plugin-next
```

**bun**

```bash
bun add -d @next/eslint-plugin-next
```

然后把它添加到你的 ESLint 配置中：

```js title="eslint.config.mjs"
import { defineConfig } from 'eslint/config'
import nextPlugin from '@next/eslint-plugin-next'

const eslintConfig = defineConfig([
  // Your other configurations...
  {
    files: ['**/*.{js,jsx,ts,tsx}'],
    plugins: {
      '@next/next': nextPlugin,
    },
    rules: {
      ...nextPlugin.configs.recommended.rules,
    },
  },
])

export default eslintConfig
```

这种方法消除了在多个配置中导入相同插件或解析器时可能发生的冲突或错误风险。

#### 添加到现有配置

如果你是将 Next.js 添加到现有的 ESLint 设置中，请将 Next.js 配置展开到你的数组中：

```js title="eslint.config.mjs"
import nextConfig from 'eslint-config-next/core-web-vitals'
// Your other config imports...

const eslintConfig = [
  // Your other configurations...
  ...nextConfig,
]

export default eslintConfig
```

当你展开 `...nextConfig` 时，你添加了多个配置对象，其中包含文件匹配模式、插件、规则、忽略项和解析器设置。ESLint 会按顺序应用配置，因此后面的规则可以覆盖前面针对匹配文件的规则。

> **Good to know:**
>
> 这种方法适用于简单直接的设置。如果你现有的配置较为复杂，带有特定的文件匹配模式或相互冲突的插件配置，请考虑直接使用插件（如上所示），以获得更细粒度的控制。

| 版本      | 变更                                                                                                                                                                                                                |
| --------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `v16.4.0` | `eslint-config-next` 新增 ESLint 10 兼容性，包括对默认 React 版本检测的支持。                                                                                                                                       |
| `v16.0.0` | 移除了 `next lint` 和 next.config.js 中的 `eslint` 选项，改用 ESLint CLI。提供了[代码修改工具](../../guides/upgrading/codemods.md#migrate-from-next-lint-to-eslint-cli)来帮助你迁移。                              |
