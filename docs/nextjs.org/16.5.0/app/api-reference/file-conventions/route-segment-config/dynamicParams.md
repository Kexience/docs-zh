---
source_url: https://nextjs.org/docs/app/api-reference/file-conventions/route-segment-config/dynamicParams
source_hash: sha256:b1eb9be66f3a2065df9b1f499c8ed6299b149676d3ca9516771a39ca0eed9c8e
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# dynamicParams

`dynamicParams` 选项允许你控制当访问一个未通过 [generateStaticParams](../../functions/generate-static-params.md) 生成的动态段时会发生什么。

**TypeScript**

```tsx title="layout.tsx | page.tsx | route.ts" 
export const dynamicParams = true // true | false
```

**JavaScript**

```js title="layout.js | page.js | route.js" 
export const dynamicParams = true // true | false
```

- **`true`**（默认）：未包含在 `generateStaticParams` 中的动态路由段会在请求时生成。
- **`false`**：未包含在 `generateStaticParams` 中的动态路由段会返回 404。

> **Good to know:**
>
> - 该选项替代了 `pages` 目录中 `getStaticPaths` 的 `fallback: true | false | blocking` 选项。

## 在 Cache Components 下

启用 [Cache Components](../../config/next-config-js/cacheComponents.md) 时，`dynamicParams` 不可用。`generateStaticParams` 未返回的路径会在请求时处理。当请求的资源不存在时，请在页面中调用 [`notFound()`](../../functions/not-found.md) 以渲染未找到 UI。关于流式渲染如何影响 HTTP 状态码，请参见[状态码](../loading.md#status-codes)。
