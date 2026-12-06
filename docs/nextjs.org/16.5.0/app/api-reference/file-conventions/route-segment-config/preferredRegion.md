---
source_url: https://nextjs.org/docs/app/api-reference/file-conventions/route-segment-config/preferredRegion
source_hash: sha256:2152f97e2f27e541dddfa48f22c6e81ba0ee250facedbee70bf46e82cd00cc8b
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# preferredRegion（已弃用）

> **已弃用：**
>
> `preferredRegion` 路由段配置已弃用。请从路由文件中移除 `preferredRegion` 导出。详情请参见[弃用说明](https://nextjs.org/docs/messages/preferred-region-deprecated)。

`preferredRegion` 选项允许你为路由段指定首选的部署区域。该值会传递给部署平台。

**TypeScript**

```tsx title="layout.tsx | page.tsx | route.ts" 
export const preferredRegion = // string || string[]
```

**JavaScript**

```js title="layout.js | page.js | route.js" 
export const preferredRegion = // string || string[]
```

- **`string`**：把路由部署到特定区域。可用区域代码因平台而异。例如 `'iad1'`。
- **`string[]`**：把路由部署到多个指定区域。路由会被部署到**所有**列出的区域，而不是从列表中挑选一个。例如 `['iad1', 'sfo1']`。

> **Good to know:**
>
> - 如果未指定 `preferredRegion`，它会继承最近父布局的选项。根布局默认为 `'auto'`。路由处理器只使用自身的导出。
> - 子段的值会覆盖父段，值不会被合并。
> - Next.js 会把区域值传递给部署平台。具体行为和可用区域代码因平台而异。关于支持的值，请参阅部署平台的文档。

## Vercel

如果在 Vercel 上部署 Next.js，以前区域只在使用 `export const runtime = 'edge'` 时受支持，而该配置现在已[弃用](https://nextjs.org/docs/messages/edge-runtime-deprecated)。可以传入以下选项：

- **`'auto'`**（默认）：使用默认区域。
- **`'global'`**：优先把路由部署到所有可用区域。
- **`'home'`**：优先把路由部署到主区域。

如果传入了不支持的值，会抛出错误。
