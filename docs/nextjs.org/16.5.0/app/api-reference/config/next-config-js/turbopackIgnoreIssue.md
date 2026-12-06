---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/turbopackIgnoreIssue
source_hash: sha256:c6ea89e3310634342861cfd6495ac5751595903bd86ce61ef6d2bdca7e12dd91
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# turbopack.ignoreIssue

`turbopack.ignoreIssue` 选项允许你过滤掉特定的 [Turbopack](../../turbopack.md) 错误和警告，使其不出现在 CLI 输出或错误浮层中。这对于抑制已知且不影响应用的警告很有用，例如有意未解析的可选依赖。

该选项仅在使用 Turbopack（`next dev --turbopack`）时可用。

## 用法

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  turbopack: {
    ignoreIssue: [
      {
        path: '**/vendor/**',
      },
    ],
  },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  turbopack: {
    ignoreIssue: [
      {
        path: '**/vendor/**',
      },
    ],
  },
}

module.exports = nextConfig
```

## 选项

`ignoreIssue` 数组中的每条规则都是一个包含以下字段的对象：

| 字段                          | 类型               | 必填 | 说明                           |
| ----------------------------- | ------------------ | ---- | ------------------------------ |
| [`path`](#path)               | `string \| RegExp` | 是   | 与问题的文件路径匹配           |
| [`title`](#title)             | `string \| RegExp` | 否   | 与问题标题匹配                 |
| [`description`](#description) | `string \| RegExp` | 否   | 与问题描述匹配                 |

当某个问题匹配规则中的 `path` **以及**所有其他已指定字段时，该问题会被抑制。如果只提供 `path`，则来自匹配文件的任何问题都会被抑制。

> **Good to know:**
>
> 问题的标题和描述可能会随 Turbopack 版本变化。`path` 字段通常比较稳定，但并不保证对所有问题类型都保持一致。在可能的情况下，优先使用更具体的 `path` 模式，而不是匹配 `title` 或 `description`。

### `path`

一个**glob 模式**（当为字符串时）或**正则表达式**，与问题来源的文件路径匹配。

```js title="next.config.js"
module.exports = {
  turbopack: {
    ignoreIssue: [
      // Glob pattern: suppress issues from any file under vendor/
      { path: '**/vendor/**' },
      // RegExp: suppress issues from files matching a pattern
      { path: /node_modules\/legacy-lib/ },
    ],
  },
}
```

### `title`

一个**精确字符串匹配**（当为字符串时）或**正则表达式**，与问题标题匹配。

```js title="next.config.js"
module.exports = {
  turbopack: {
    ignoreIssue: [
      {
        path: '**/src/**',
        title: /^Module not found/,
      },
    ],
  },
}
```

### `description`

一个**精确字符串匹配**（当为字符串时）或**正则表达式**，与问题描述匹配。

```js title="next.config.js"
module.exports = {
  turbopack: {
    ignoreIssue: [
      {
        path: '**/src/**',
        description: /Cannot find module 'optional-dep'/,
      },
    ],
  },
}
```

## 示例

### 抑制可选依赖的警告

如果你的代码在可选 `require()` 调用外层使用了 `try/catch`，Turbopack 可能会报告 "Module not found" 警告。你可以抑制它：

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  turbopack: {
    ignoreIssue: [
      {
        path: '**/lib/optional-feature/**',
        title: /^Module not found/,
      },
    ],
  },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  turbopack: {
    ignoreIssue: [
      {
        path: '**/lib/optional-feature/**',
        title: /^Module not found/,
      },
    ],
  },
}

module.exports = nextConfig
```

### 组合多条规则

你可以指定多条规则来抑制不同的问题：

```js title="next.config.js"
module.exports = {
  turbopack: {
    ignoreIssue: [
      { path: '**/vendor/**' },
      { path: '**/legacy/**', title: /^Module not found/ },
      { path: /generated\//, description: /expected identifier/ },
    ],
  },
}
```

## 版本历史

| 版本      | 变更                                |
| --------- | ----------------------------------- |
| `v16.2.0` | 引入 `turbopack.ignoreIssue`。      |

## 后续步骤

进一步了解 Turbopack 配置。

- [turbopack](./turbopack.md)：使用 Turbopack 特有的选项配置 Next.js
- [Turbopack](../../turbopack.md)：Turbopack 是一个为 JavaScript 和 TypeScript 优化的增量打包器，使用 Rust 编写，内置于 Next.js。
