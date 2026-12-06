---
source_url: https://nextjs.org/docs/app/api-reference/file-conventions/default
source_hash: sha256:5420f88b8bc84c9f959cfb3e34e3bb0e0db8669bd440d71ad68dba4463ff552e
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# default.js

`default.js` 文件用于在 Next.js 于整页加载后无法恢复[插槽](./parallel-routes.md#slots)的活动状态时，在[平行路由](./parallel-routes.md)中渲染后备内容。

在[软导航](../../getting-started/linking-and-navigating.md#client-side-transitions)期间，Next.js 会跟踪每个插槽的活动*状态*（子页面）。然而，对于硬导航（整页加载），Next.js 无法恢复活动状态。在这种情况下，可以为与当前 URL 不匹配的子页面渲染 `default.js` 文件。

考虑以下文件夹结构。`@team` 插槽有 `settings` 页面，但 `@analytics` 没有。

![平行路由中不匹配的路由](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/parallel-routes-unmatched-routes.png)

当导航到 `/settings` 时，`@team` 插槽会渲染 `settings` 页面，同时为 `@analytics` 插槽保持当前活动的页面。

刷新时，Next.js 会为 `@analytics` 渲染 `default.js`。如果 `default.js` 不存在，具名插槽（`@team`、`@analytics` 等）会返回错误，并要求你定义一个 `default.js` 才能继续。如果你想保留这些情况下返回 404 的旧行为，可以创建一个包含以下内容的 `default.js`：

```jsx title="app/@team/default.js"
import { notFound } from 'next/navigation'

export default function Default() {
  notFound()
}
```

此外，由于 `children` 是一个隐式插槽，你还需要创建 `default.js` 文件，以便在 Next.js 无法恢复父页面的活动状态时为 `children` 渲染后备内容。如果你不为 `children` 插槽创建 `default.js`，该路由将返回 404 页面。

## 参考

### `params`（可选）

一个 promise，其解析结果是一个对象，包含从根段一直到该插槽子页面的[动态路由参数](./dynamic-routes.md)。例如：

**TypeScript**

```tsx title="app/[artist]/@sidebar/default.tsx" 
export default async function Default({
  params,
}: {
  params: Promise<{ artist: string }>
}) {
  const { artist } = await params
}
```

**JavaScript**

```jsx title="app/[artist]/@sidebar/default.js" 
export default async function Default({ params }) {
  const { artist } = await params
}
```

| 示例                                       | URL          | `params`                                     |
| ------------------------------------------ | ------------ | -------------------------------------------- |
| `app/[artist]/@sidebar/default.js`         | `/zack`      | `Promise<{ artist: 'zack' }>`                |
| `app/[artist]/[album]/@sidebar/default.js` | `/zack/next` | `Promise<{ artist: 'zack', album: 'next' }>` |

- 由于 `params` prop 是一个 promise。你必须使用 `async/await` 或 React 的 [`use`](https://react.dev/reference/react/use) 函数来访问这些值。
  - 在版本 14 及更早版本中，`params` 是一个同步 prop。为了向后兼容，你仍然可以在 Next.js 15 中同步访问它，但此行为将来会被弃用。

## 进一步了解平行路由

- [平行路由](./parallel-routes.md)：在同一视图中同时渲染一个或多个可独立导航的页面。这是高度动态应用的一种模式。
