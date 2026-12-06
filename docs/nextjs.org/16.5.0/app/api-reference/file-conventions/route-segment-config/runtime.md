---
source_url: https://nextjs.org/docs/app/api-reference/file-conventions/route-segment-config/runtime
source_hash: sha256:0bd8bb809919285d3ccf8464579f8780310cf0696c062651c86ed3a8bb30aef7
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# runtime

`runtime` 选项允许你选择用于渲染路由的 JavaScript 运行时。

**TypeScript**

```tsx title="layout.tsx | page.tsx | route.ts" 
export const runtime = 'nodejs'
// 'nodejs'
```

**JavaScript**

```js title="layout.js | page.js | route.js" 
export const runtime = 'nodejs'
// 'nodejs'
```

- **`'nodejs'`**（默认）
- **`'edge'`**（已弃用）

> **Good to know:**
>
> - Edge Runtime 已弃用。请从路由文件中移除 `runtime` 导出。参见 [Edge Runtime 已弃用](https://nextjs.org/docs/messages/edge-runtime-deprecated)。
> - 启用 [Cache Components](../../config/next-config-js/cacheComponents.md) 时，请移除 `runtime` 导出，包括 `runtime = 'nodejs'`。Cache Components 使用默认的 Node.js 运行时，不支持 `runtime` 路由段配置。参见[迁移到 Cache Components](../../../guides/migrating-to-cache-components.md#runtime--edge)。
> - 该选项不能在[代理](../proxy.md)中使用。
