---
source_url: https://nextjs.org/docs/app/api-reference/functions/fetch
source_hash: sha256:091163b2055dfae35132e913f6e0903d39e511315580a5a0a4391850f5798f6a
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# fetch

Next.js 扩展了 [Web `fetch()` API](https://developer.mozilla.org/docs/Web/API/Fetch_API)，使服务器上的每个请求都可以设置自己持久的缓存与重新验证语义。

在浏览器中，`cache` 选项表示 fetch 请求如何与*浏览器*的 HTTP 缓存交互。借助这一扩展，`cache` 表示*服务端*的 fetch 请求如何与框架的持久缓存交互。

你可以在服务器组件中直接用 `async` 和 `await` 调用 `fetch`。

**TypeScript**

```tsx title="app/page.tsx" 
export default async function Page() {
  let data = await fetch('https://api.vercel.app/blog')
  let posts = await data.json()
  return (
    <ul>
      {posts.map((post) => (
        <li key={post.id}>{post.title}</li>
      ))}
    </ul>
  )
}
```

**JavaScript**

```jsx title="app/page.js" 
export default async function Page() {
  let data = await fetch('https://api.vercel.app/blog')
  let posts = await data.json()
  return (
    <ul>
      {posts.map((post) => (
        <li key={post.id}>{post.title}</li>
      ))}
    </ul>
  )
}
```

## `fetch(url, options)`

由于 Next.js 扩展了 [Web `fetch()` API](https://developer.mozilla.org/docs/Web/API/Fetch_API)，你可以使用[任何原生选项](https://developer.mozilla.org/docs/Web/API/fetch#parameters)。

### `options.cache`

配置请求应如何与 Next.js 的[缓存](../../getting-started/caching.md)交互。

```ts
fetch(`https://...`, { cache: 'force-cache' | 'no-store' })
```

- **`auto no cache`**（默认）：在开发环境中，Next.js 会在每次请求时从远程服务器获取资源，但在 `next build` 期间只获取一次，因为该路由会被静态预渲染。如果路由上检测到[请求时 API](../../glossary.md#request-time-apis)，Next.js 会在每次请求时获取资源。
- **`no-store`**：即使路由上没有检测到请求时 API，Next.js 也会在每次请求时从远程服务器获取资源。
- **`force-cache`**：Next.js 会在服务端缓存中查找匹配的请求。请求按 URL、方法、请求头和请求体匹配，因此这些方面有任何不同的请求会被分别缓存。
  - 如果有匹配且是新鲜的，就从缓存返回。
  - 如果没有匹配或匹配已过期，Next.js 会从远程服务器获取资源，并用下载到的资源更新缓存。只有 HTTP 状态码为 `200` 的响应才会被存储。

> **Good to know:**
>
> 缓存是选择启用的。设置 `cache: 'force-cache'` 可以缓存任何请求，包括 `POST` 以及发送 `authorization` 或 `cookie` 请求头的请求。[草稿模式](../../guides/draft-mode.md)会完全绕过缓存（既不读取也不写入）。

### `options.next.revalidate`

```ts
fetch(`https://...`, { next: { revalidate: false | 0 | number } })
```

设置资源的缓存生命周期（以秒为单位）。

- **`false`** - 无限期缓存该资源。语义上等同于 `revalidate: Infinity`。HTTP 缓存可能会随时间淘汰较旧的资源。
- **`0`** - 阻止该资源被缓存。
- **`number`** -（以秒为单位）指定该资源的缓存生命周期最多为 `n` 秒。

> **Good to know:**
>
> - 如果某个 `fetch()` 请求设置的 `revalidate` 数值低于该路由的[默认 `revalidate`](../../guides/caching-without-cache-components.md#route-segment-config-revalidate)，整个路由的重新验证间隔都会缩短。
> - 如果同一路由中两个 URL 相同的 fetch 请求有不同的 `revalidate` 值，将使用较小的那个值。
> - 诸如 `{ revalidate: 3600, cache: 'no-store' }` 这类相互冲突的选项不被允许，两者都会被忽略，开发模式下还会在终端打印警告。

### `options.next.tags`

```ts
fetch(`https://...`, { next: { tags: ['collection'] } })
```

设置资源的缓存标签。之后可以用 [`revalidateTag`](./revalidateTag.md) 按需重新验证数据。自定义标签的最大长度为 256 个字符，标签项最多 128 个。

## 记忆化

在服务器渲染过程中，使用 `GET` 且 URL 和选项相同的 `fetch` 请求会被自动[记忆化](../../glossary.md#memoization)。如果你在多个服务器组件、布局、页面、`generateStaticParams` 和 `generateViewport` 中调用同一个 `fetch`，Next.js 只会执行一次并共享结果。这与持久[缓存](../../getting-started/caching.md)不同：记忆化只在单次渲染过程中有效，而缓存的响应会跨请求持久存在。

要关闭这一行为，向 `fetch` 传入 [`AbortController`](https://developer.mozilla.org/en-US/docs/Web/API/AbortController) 的 signal：

```js
const { signal } = new AbortController()
fetch(url, { signal })
```

> **Good to know:**
>
> 记忆化不适用于[路由处理器](../file-conventions/route.md)，因为它们不属于 React 组件树。

## 故障排查

### fetch 默认的 `auto no cache` 和 `cache: 'no-store'` 在开发环境中没有显示新数据

在本地开发中，Next.js 会在热模块替换（HMR）之间缓存服务器组件中的 `fetch` 响应，以加快响应速度并降低计费 API 调用的成本。

默认情况下，[HMR 缓存](../config/next-config-js/serverComponentsHmrCache.md)会应用于所有 fetch 请求，包括使用默认 `auto no cache` 和 `cache: 'no-store'` 选项的请求。这意味着未缓存的请求在 HMR 刷新之间不会显示新数据。不过，在导航或整页重新加载时缓存会被清除。

更多信息参见 [`serverComponentsHmrCache`](../config/next-config-js/serverComponentsHmrCache.md) 文档。

### 开发环境中的硬刷新与缓存

在开发模式下，如果请求包含 `cache-control: no-cache` 请求头，`options.cache`、`options.next.revalidate` 和 `options.next.tags` 都会被忽略，`fetch` 请求会直接从源获取。

当在开发者工具中禁用缓存或执行硬刷新时，浏览器通常会自动加上 `cache-control: no-cache`。

## 版本历史

| 版本   | 变更             |
| --------- | ------------------- |
| `v13.0.0` | 引入 `fetch`。 |
