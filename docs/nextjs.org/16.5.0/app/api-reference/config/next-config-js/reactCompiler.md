---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/reactCompiler
source_hash: sha256:983263cc35ad30a68736483208318f5ab9253ff68f01c381c02771bb688be3d9
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# reactCompiler

Next.js 支持 [React Compiler](https://react.dev/learn/react-compiler/introduction)，这是一个通过自动优化组件渲染来提升性能的工具。它减少了对 `useMemo` 和 `useCallback` 手动记忆化的需求。

Next.js 包含一项用 SWC 编写的自定义性能优化，可让 React Compiler 更高效。Next.js 不会对每个文件都运行编译器，而是分析你的项目，只对相关文件应用 React Compiler。这避免了不必要的工作，相比单独使用 Babel 插件，构建速度更快。

## 工作原理

React Compiler 通过 Babel 插件运行。为了保持构建速度，Next.js 使用自定义的 SWC 优化，只对相关文件应用 React Compiler——例如包含 JSX 或 React Hooks 的文件。

这样就不必编译所有内容，性能开销保持在最低水平。与默认基于 Rust 的编译器相比，你可能仍会看到构建略慢，但影响很小且局限在局部。

要使用它，请安装 `babel-plugin-react-compiler`：

**pnpm**

```bash
pnpm add -D babel-plugin-react-compiler
```

**npm**

```bash
npm install -D babel-plugin-react-compiler
```

**yarn**

```bash
yarn add -D babel-plugin-react-compiler
```

**bun**

```bash
bun add -D babel-plugin-react-compiler
```

然后在 `next.config.js` 中添加 `reactCompiler` 选项：

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  reactCompiler: true,
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  reactCompiler: true,
}

module.exports = nextConfig
```

## 标注

你可以将编译器配置为以 "opt-in" 模式运行：

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  reactCompiler: {
    compilationMode: 'annotation',
  },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  reactCompiler: {
    compilationMode: 'annotation',
  },
}

module.exports = nextConfig
```

之后，你可以用 React 的 `"use memo"` 指令标注特定组件或 Hook 来选择启用：

**TypeScript**

```ts title="app/page.tsx" 
export default function Page() {
  'use memo'
  // ...
}
```

**JavaScript**

```js title="app/page.js" 
export default function Page() {
  'use memo'
  // ...
}
```

> **Note:**
>
> 你也可以使用 React 的 `"use no memo"` 指令达到相反效果，让某个组件或 Hook 选择退出。

## 既有记忆化保障

你可以配置编译器是否保留来自 `useMemo`、`useCallback` 和 `React.memo` 的既有记忆化保障：

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  reactCompiler: {
    environment: {
      enablePreserveExistingMemoizationGuarantees: false,
    },
  },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  reactCompiler: {
    environment: {
      enablePreserveExistingMemoizationGuarantees: false,
    },
  },
}

module.exports = nextConfig
```

省略该选项时，Next.js 使用当前 React Compiler 实现的默认值。由于不同编译器实现和版本之间的默认值可能不同，请显式设置该选项以确保行为一致。

## 版本历史

| 版本      | 变更                                                                                                          |
| --------- | ------------------------------------------------------------------------------------------------------------- |
| `v16.0.0` | `reactCompiler` 转为稳定，并从 `experimental.reactCompiler` 移到顶层 `reactCompiler` 选项。                    |
