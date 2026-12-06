---
source_url: https://nextjs.org/docs/app/api-reference/file-conventions/route-segment-config/prefetch
source_hash: sha256:04d92d22cdfba501b4ca5fc63366f55999782be720b6b9e0ff4e555543c89bdd
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# prefetch

`prefetch` 路由段配置控制客户端导航期间某个段的预取方式。默认情况下，框架会根据应用的 [`partialPrefetching`](../../config/next-config-js/partialPrefetching.md) 设置来管理策略。要按段覆盖，请把该导出设置为下列值之一。

> **Good to know:**
>
> - `prefetch` 导出仅在启用 [`cacheComponents`](../../config/next-config-js/cacheComponents.md) 时有效。
> - 当该段是客户端组件时，不能使用 `prefetch`。
> - 有意义可设置的值是 `'partial'` 和 `'force-disabled'`。`'auto'` 是默认值，等同于省略该导出；不要显式写 `prefetch = 'auto'`。
> - 同时也调用 [`prefetch()`](../../functions/prefetch.md) 函数的 `page` 或 `layout` 需要用另一个名字导入它，例如 `import { prefetch as prefetchStage } from 'next/cache'`。

**TypeScript**

```tsx title="layout.tsx | page.tsx" 
export const prefetch = 'partial'

export default function Page() {
  return <div>...</div>
}
```

**JavaScript**

```jsx title="layout.js | page.js" 
export const prefetch = 'partial'

export default function Page() {
  return <div>...</div>
}
```

## 选项

### `'partial'`

让该段加入[部分预取](../../../guides/adopting-partial-prefetching.md)，而无需启用全局的 [`partialPrefetching`](../../config/next-config-js/partialPrefetching.md) 开关。指向设置了 `prefetch = 'partial'` 的段的 `<Link>` 会加载按路由的 [App Shell](../../../glossary.md#app-shell)，而不是传统的完整预取。请在目标段上设置，而不是在链接上设置。

对于使用 [`<Link prefetch={true}>`](../../components/link.md#prefetch) 开启更广泛预取的链接，Next.js 会使用按链接的预取。服务器会渲染一个全新的响应，以解析 URL 数据（`params`、`searchParams` 和完整 URL）。在所有内容都可静态渲染的页面上，Next.js 会从静态缓存中提供预取内容。如果页面访问了非静态数据，则会在运行时进行预取。

当你无法一次性为整个应用启用 `partialPrefetching` 时，可以用它来做渐进式采用。一旦范围内的每条路由都设置了 `prefetch = 'partial'`，就可以启用全局开关并移除这些按路由的导出。升级 ISR 缓存中的[未列出参数的 App Shell](../../../guides/incremental-static-regeneration-cache-components.md) 需要该全局开关，因此启用后会出现后台渲染和缓存写入。

> **Good to know:**
>
> 当 Next.js 为某个段执行按链接的预取时，所有下游段都会包含在同一个请求中。树中更深层配置了 `'force-disabled'` 的段仍会作为该响应的一部分被预取。

```tsx title="page.tsx"
export const prefetch = 'partial'
```

### `'force-disabled'`

永不预取该段。客户端不会在导航之前请求该段的数据。用于预取会造成浪费的段，例如位于认证之后且很少访问的页面。

> **Good to know:**
>
> `'force-disabled'` 不会阻止 Next.js 预取该路由的元数据。但是，该段及所有更深层段的实际段数据都会从预取中省略。

## 与 `<Link prefetch>` prop 的关系

一次预取始于表达意图的 `<Link>`（该目标是否应被预取，以及多急切），止于设置成本上限的段（对于任何指向这里的链接，提前做多少工作是合适的）。

目标段无法知道哪些链接指向它，因此段配置会限制任何 `<Link prefetch={true}>` 能拉取的内容：

- [`'partial'`](#partial)：默认链接获取 App Shell；`<Link prefetch={true}>` 还会额外解析 URL 数据（`params`、`searchParams` 和完整 URL）以及其后的缓存内容。
- [`'force-disabled'`](#force-disabled)：完全跳过段数据。

`<Link prefetch={false}>` 无论在目标段如何配置，都会在链接层级跳过预取。

> **Good to know:**
>
> 在所有内容都可静态渲染的页面上，Next.js 会从静态缓存（或 CDN）提供预取内容。如果页面访问诸如 Cookie 或请求头之类的非静态数据，则会在运行时通过一次全新的服务器渲染进行预取，这会为每次页面访问消耗服务器 CPU。

## TypeScript

```tsx
type Prefetch = 'auto' | 'partial' | 'force-disabled'

export const prefetch: Prefetch = 'partial'
```

## 版本历史

| 版本      | 变更                                                                                 |
| --------- | ------------------------------------------------------------------------------------ |
| `v16.3.0` | `prefetch` 导出已稳定，替代 `unstable_prefetch`（仅限 Cache Components）。          |

## 后续步骤

了解如何在实践中使用即时导航。

- [即时导航](../../../guides/instant-navigation.md)：了解如何组织应用以预取和预渲染更多内容，从而实现即时页面加载和客户端导航。
- [instant](./instant.md)：为路由段配置即时导航校验。
