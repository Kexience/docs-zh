---
source_url: https://nextjs.org/docs/app/api-reference/functions/io
source_hash: sha256:28af8e88217a1753bf6e57a25210670008dc19e7770d3514f6b3fe6d20c318ad
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# io

启用 [Cache Components](../config/next-config-js/cacheComponents.md) 后，Next.js 需要你决定：把 `new Date()` 或 `Math.random()` 这样的同步值捕获一次并对每位访问者复用，还是为每个请求重新生成。

要把该值捕获到[静态外壳](../../glossary.md#static-shell)中，请用 [`"use cache"`](../directives/use-cache.md) 包裹它。要让它不进入静态外壳，请使用 `await io()`，它会在预渲染期间挂起。

在请求过程中、缓存作用域内、浏览器中，以及未启用 Cache Components 的应用（包括 Pages Router）中，调用 `io()` 会立即解析。

## 用法

调用 `io()` 可以告知 Next.js 接下来会发生一次 IO 操作。

在服务器组件中，读取 `new Date()`、`Math.random()`、`crypto.randomUUID()` 或 [`node:sqlite`](https://nodejs.org/api/sqlite.html) 这类同步数据库驱动之前，请调用 `await io()`：

**TypeScript**

```tsx highlight={13} title="app/page.tsx" 
import { Suspense } from 'react'
import { io } from 'next/cache'

export default function Page() {
  return (
    <Suspense fallback={<p>Loading...</p>}>
      <CurrentTime />
    </Suspense>
  )
}

async function CurrentTime() {
  await io()
  return <p>{new Date().toISOString()}</p>
}
```

**JavaScript**

```jsx highlight={13} title="app/page.js" 
import { Suspense } from 'react'
import { io } from 'next/cache'

export default function Page() {
  return (
    <Suspense fallback={<p>Loading...</p>}>
      <CurrentTime />
    </Suspense>
  )
}

async function CurrentTime() {
  await io()
  return <p>{new Date().toISOString()}</p>
}
```

在这个路由中 `CurrentTime` 被包在 `<Suspense>` 边界内，预渲染时 `await io()` 会挂起，回退内容会被放进静态外壳。如果改为在 [`"use cache"`](../directives/use-cache.md) 作用域内渲染 `CurrentTime`，`io()` 就成了空操作，该值会被捕获进静态外壳，也就不需要 `<Suspense>` 边界。

在客户端组件中，读取 `Date.now()` 这类同步来源之前，请配合 React 的 [`use`](https://react.dev/reference/react/use) hook 调用 `io()`。客户端组件在 SSR 期间会在服务器上预渲染，否则这次读取就会被包含进静态外壳：

**TypeScript**

```tsx highlight={6} title="app/components.tsx" 
'use client'
import { use } from 'react'
import { io } from 'next/cache'

export function CurrentTime() {
  use(io())
  // Runs at request time after `io()`
  // eslint-disable-next-line react-hooks/purity
  return <div>{Date.now()}</div>
}
```

**JavaScript**

```jsx highlight={6} title="app/components.js" 
'use client'
import { use } from 'react'
import { io } from 'next/cache'

export function CurrentTime() {
  use(io())
  // Runs at request time after `io()`
  // eslint-disable-next-line react-hooks/purity
  return <div>{Date.now()}</div>
}
```

## 何时不需要 `io()`

如果某个操作已经会挂起预渲染，例如 `<Suspense>` 内未缓存的 `fetch` 或异步数据库查询，那么它之前不需要额外调用 `io()`。

### 请求数据之后的同步 IO

在构建时预渲染期间，等待 [`cookies()`](./cookies.md) 或 [`headers()`](./headers.md) 会挂起，之后的代码不会执行。使用 [Partial Prefetching](../config/next-config-js/partialPrefetching.md) 时，这些 API 可以在运行时预渲染中解析。在这些 API 之后对时间或随机数做未缓存的读取，仍可能触发预渲染错误，即使在 `<Suspense>` 内也是如此。

请在同步读取之前，或在调用执行该读取的辅助函数之前调用 `await io()`。若想让该辅助函数仍可用于运行时预取，请改为[在 `use cache` 作用域之外读取所需的请求值，并把它们作为参数传入](../../getting-started/caching.md#passing-runtime-values-to-cached-functions)。把同步读取纳入缓存作用域。

## `io()` 与 `connection()` 的区别

与 [`connection()`](./connection.md) 不同，`io()` 在 [`"use cache"`](../directives/use-cache.md) 作用域内也能工作，在那里它会立即解析，因此调用它的函数既能在缓存代码中运行，也能在非缓存代码中运行。在缓存作用域内调用 `connection()` 会抛出错误。在缓存作用域之外，两者行为相同：无论预渲染发生在构建时还是用于[预取](../../guides/prefetching.md)，紧随其后执行的代码都被排除在每次预渲染之外。优先使用 `io()` 而不是 `connection()`，只有当你需要等待真实的用户请求时才用 `connection()`。

## 参考

### 类型

```ts
function io(): Promise<void>
```

### 参数

- 该函数不接受任何参数。

### 返回值

一个 `Promise<void>`。启用 Cache Components 后，等待这个 promise 会停止预渲染，使其后的代码被排除在预渲染输出之外。在其他所有场景中（真实请求、缓存作用域、[`generateStaticParams`](./generate-static-params.md)、浏览器，以及未启用 Cache Components 的路由），它会立即解析。

## 版本历史

| 版本      | 变更          |
| --------- | ------------- |
| `v16.3.0` | 新增 `io`。   |
