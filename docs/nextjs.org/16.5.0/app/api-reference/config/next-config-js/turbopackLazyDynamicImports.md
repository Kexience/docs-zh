---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/turbopackLazyDynamicImports
source_hash: sha256:fa4ef2b153275bd48c5d44dd00d9827e35e11d4dea0a94f38ff821d7959a259c
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# turbopackLazyDynamicImports

> 此功能目前处于实验阶段，可能发生变化，不建议用于生产环境。欢迎试用并在 [GitHub](https://github.com/vercel/next.js/issues) 上反馈意见。

`experimental.turbopackLazyDynamicImports` 选项会把客户端动态 `import()` 目标的编译推迟到 `next dev` 期间浏览器首次请求它们时。

**TypeScript**

```ts highlight={5} title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  experimental: {
    turbopackLazyDynamicImports: true,
  },
}

export default nextConfig
```

**JavaScript**

```js highlight={4} title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  experimental: {
    turbopackLazyDynamicImports: true,
  },
}

module.exports = nextConfig
```

## 工作原理

启用 `turbopackLazyDynamicImports` 后，Turbopack 会等到浏览器请求某个客户端动态 `import()` 目标的分块时才编译该目标。应用从未导入的代码在开发会话期间保持未编译状态。

例如，下面这个客户端组件中的模块会在访客点击按钮时才编译：

**TypeScript**

```tsx title="app/greeting-button.tsx" 
'use client'

import { useState } from 'react'

export function GreetingButton() {
  const [message, setMessage] = useState('')

  async function showGreeting() {
    const { getGreeting } = await import('./get-greeting')
    setMessage(getGreeting('Ada'))
  }

  return (
    <>
      <button onClick={showGreeting}>Show greeting</button>
      <p>{message}</p>
    </>
  )
}
```

**JavaScript**

```jsx title="app/greeting-button.js" 
'use client'

import { useState } from 'react'

export function GreetingButton() {
  const [message, setMessage] = useState('')

  async function showGreeting() {
    const { getGreeting } = await import('./get-greeting')
    setMessage(getGreeting('Ada'))
  }

  return (
    <>
      <button onClick={showGreeting}>Show greeting</button>
      <p>{message}</p>
    </>
  )
}
```

> **Good to know:**
>
> - 该选项默认为 `false`，仅在 `next dev` 期间影响 Turbopack。它不会改变生产构建。
> - 被推迟模块中的错误会在 Turbopack 首次编译该模块时出现。
> - 部分 [`next/dynamic`](../../../guides/lazy-loading.md#nextdynamic) 目标仍会被立即编译。
> - 要推迟在服务器上渲染客户端组件时触及的动态导入，请使用 [`turbopackLazyDynamicImportsSSR`](./turbopackLazyDynamicImportsSSR.md)。

## 版本历史

| 版本      | 变更                                                                   |
| --------- | ---------------------------------------------------------------------- |
| `v16.4.0` | 新增 `experimental.turbopackLazyDynamicImports` 配置选项。             |

- [turbopackLazyDynamicImportsSSR](./turbopackLazyDynamicImportsSSR.md)：在开发期间，当服务器渲染首次触及动态导入时才编译它们。
