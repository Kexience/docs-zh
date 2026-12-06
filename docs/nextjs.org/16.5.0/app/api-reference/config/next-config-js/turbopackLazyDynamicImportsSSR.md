---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/turbopackLazyDynamicImportsSSR
source_hash: sha256:b8980b57d2b4b30f4d344b303127f19a1acd28000412be9f8f4c9f548535e89c
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# turbopackLazyDynamicImportsSSR

> 此功能目前处于实验阶段，可能发生变化，不建议用于生产环境。欢迎试用并在 [GitHub](https://github.com/vercel/next.js/issues) 上反馈意见。

`experimental.turbopackLazyDynamicImportsSSR` 选项会把动态导入的编译推迟到 `next dev` 期间服务器渲染首次触及它们时。

**TypeScript**

```ts highlight={5} title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  experimental: {
    turbopackLazyDynamicImportsSSR: true,
  },
}

export default nextConfig
```

**JavaScript**

```js highlight={4} title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  experimental: {
    turbopackLazyDynamicImportsSSR: true,
  },
}

module.exports = nextConfig
```

## 工作原理

客户端组件可以使用 [`lazy`](https://react.dev/reference/react/lazy) 动态加载组件。启用 `turbopackLazyDynamicImportsSSR` 后，Turbopack 会在服务器渲染首次触及被导入的组件时才编译它。未被渲染的目标会保持未编译状态。

在下面的示例中，当服务器渲染期间 `showPreview` 为 `true` 时，Turbopack 会编译 `Preview`：

**TypeScript**

```tsx title="app/preview.tsx" 
'use client'

import { lazy } from 'react'

const Preview = lazy(() => import('./preview-panel'))

export function MaybePreview({ showPreview }: { showPreview: boolean }) {
  return showPreview ? <Preview /> : null
}
```

**JavaScript**

```jsx title="app/preview.js" 
'use client'

import { lazy } from 'react'

const Preview = lazy(() => import('./preview-panel'))

export function MaybePreview({ showPreview }) {
  return showPreview ? <Preview /> : null
}
```

该选项也适用于服务器组件、路由处理器，以及 Pages Router 的页面和 API 路由中的 `import()` 调用。[Proxy](../../file-conventions/proxy.md) 和 [instrumentation](../../file-conventions/instrumentation.md) 文件中的动态导入会在启动时编译。

> **Good to know:**
>
> - 该选项默认为 `false`，仅在 `next dev` 期间影响使用 Turbopack 的 Node.js 运行时。它不会改变生产构建。
> - 要推迟客户端动态导入直到浏览器请求它们，请使用 [`turbopackLazyDynamicImports`](./turbopackLazyDynamicImports.md)。

## 版本历史

| 版本      | 变更                                                                      |
| --------- | ------------------------------------------------------------------------- |
| `v16.4.0` | 新增 `experimental.turbopackLazyDynamicImportsSSR` 配置选项。             |

- [turbopackLazyDynamicImports](./turbopackLazyDynamicImports.md)：在开发期间，当客户端动态导入首次被请求时才编译它们。
