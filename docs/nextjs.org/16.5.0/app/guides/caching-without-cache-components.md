---
source_url: https://nextjs.org/docs/app/guides/caching-without-cache-components
source_hash: sha256:61e689fe3006aef85990fc021bd20e3faabea95341ab8566fea3300e4553c265
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 缓存与重新验证（旧模型）

> 本指南假设你**没有**使用 [Cache Components](../getting-started/caching.md)，它是在版本 16 中通过 [`cacheComponents` 标志](../api-reference/config/next-config-js/cacheComponents.md)引入的。

## 缓存 `fetch` 请求

默认情况下，[`fetch`](../api-reference/functions/fetch.md) 请求不会被缓存。你可以把 `cache` 选项设为 `'force-cache'` 来缓存单个请求。

**TypeScript**

```tsx title="app/page.tsx" 
export default async function Page() {
  const data = await fetch('https://...', { cache: 'force-cache' })
}
```

**JavaScript**

```jsx title="app/page.jsx" 
export default async function Page() {
  const data = await fetch('https://...', { cache: 'force-cache' })
}
```

更多内容请参阅 [`fetch` API 参考](../api-reference/functions/fetch.md)。

### 用于非 `fetch` 函数的 `unstable_cache`

`unstable_cache` 让你可以缓存数据库查询以及其他不使用 `fetch` 的异步函数的结果。把 `unstable_cache` 包在函数外层：

**TypeScript**

```ts title="app/lib/data.ts" 
import { unstable_cache } from 'next/cache'
import { db } from '@/lib/db'

export const getCachedUser = unstable_cache(
  async (id: string) => {
    return db
      .select()
      .from(users)
      .where(eq(users.id, id))
      .then((res) => res[0])
  },
  ['user'], // cache key prefix
  {
    tags: ['user'],
    revalidate: 3600,
  }
)
```

**JavaScript**

```js title="app/lib/data.js" 
import { unstable_cache } from 'next/cache'
import { db } from '@/lib/db'

export const getCachedUser = unstable_cache(
  async (id) => {
    return db
      .select()
      .from(users)
      .where(eq(users.id, id))
      .then((res) => res[0])
  },
  ['user'], // cache key prefix
  {
    tags: ['user'],
    revalidate: 3600,
  }
)
```

第三个参数接受：

- `tags`：用于配合 `revalidateTag` 做按需重新验证的标签数组。
- `revalidate`：缓存重新验证前经过的秒数。

更多内容请参阅 [`unstable_cache` API 参考](../api-reference/functions/unstable_cache.md)。

### 路由段配置

你可以通过从[页面](../api-reference/file-conventions/page.md)、[布局](../api-reference/file-conventions/layout.md)或[路由处理器](../api-reference/file-conventions/route.md)导出配置项，在路由层面配置缓存行为。

#### `dynamic`

把布局或页面的动态行为改为完全静态或完全动态。

**TypeScript**

```tsx title="layout.tsx | page.tsx | route.ts" 
export const dynamic = 'auto'
// 'auto' | 'force-dynamic' | 'error' | 'force-static'
```

**JavaScript**

```jsx title="layout.js | page.js | route.js" 
export const dynamic = 'auto'
// 'auto' | 'force-dynamic' | 'error' | 'force-static'
```

- **`'auto'`**（默认）：默认选项，尽可能多地缓存，同时不妨碍任何组件选择加入动态行为。
- **`'force-dynamic'`**：强制[动态渲染](../glossary.md#dynamic-rendering)，这会导致路由在请求时为每位用户渲染。该选项等价于：
  - 把布局或页面中每个 `fetch()` 请求的选项设为 `{ cache: 'no-store', next: { revalidate: 0 } }`。
  - 把段配置设为 `export const fetchCache = 'force-no-store'`
- **`'error'`**：通过在任何组件使用请求时 API 或未缓存数据时报错，强制预渲染并缓存布局或页面的数据。该选项等价于：
  - `pages` 目录中的 `getStaticProps()`。
  - 把布局或页面中每个 `fetch()` 请求的选项设为 `{ cache: 'force-cache' }`。
  - 把段配置设为 `fetchCache = 'only-cache'`。
- **`'force-static'`**：通过强制 [`cookies`](../api-reference/functions/cookies.md)、[`headers()`](../api-reference/functions/headers.md) 和 [`useSearchParams()`](../api-reference/functions/use-search-params.md) 返回空值，强制预渲染并缓存布局或页面的数据。对于用 `force-static` 渲染的页面或布局，仍然可以执行 [`revalidate`](#route-segment-config-revalidate)、[`revalidatePath`](../api-reference/functions/revalidatePath.md) 或 [`revalidateTag`](../api-reference/functions/revalidateTag.md)。

#### `fetchCache`

**这是一个高级选项，只在你确实需要覆盖默认行为时使用。**

如果某个 `fetch` 请求没有设置 `cache` 选项，且它在任何请求时 API 被使用**之前**即可到达，那么它会在 `next build` 期间被获取一次，因为路由到那一点为止是预渲染的。在请求时 API **之后**发现的请求则会在每次请求时执行。

`fetchCache` 让你可以覆盖布局或页面中所有 `fetch` 请求的默认 `cache` 选项。

**TypeScript**

```tsx title="layout.tsx | page.tsx | route.ts" 
export const fetchCache = 'auto'
// 'auto' | 'default-cache' | 'only-cache'
// 'force-cache' | 'force-no-store' | 'default-no-store' | 'only-no-store'
```

**JavaScript**

```jsx title="layout.js | page.js | route.js" 
export const fetchCache = 'auto'
// 'auto' | 'default-cache' | 'only-cache'
// 'force-cache' | 'force-no-store' | 'default-no-store' | 'only-no-store'
```

- **`'auto'`**（默认）：默认选项，对请求时 API 之前的 `fetch` 请求按它们提供的 `cache` 选项进行缓存，而对请求时 API 之后的 `fetch` 请求不缓存。
- **`'default-cache'`**：允许向 `fetch` 传入任何 `cache` 选项，但如果未提供选项，则把 `cache` 选项设为 `'force-cache'`。这意味着即使在请求时 API 之后的 `fetch` 请求也被视为静态的。
- **`'only-cache'`**：确保所有 `fetch` 请求都选择加入缓存——未提供选项时把默认值改为 `cache: 'force-cache'`，并在任何 `fetch` 请求使用 `cache: 'no-store'` 时报错。
- **`'force-cache'`**：通过把所有 `fetch` 请求的 `cache` 选项设为 `'force-cache'`，确保所有 `fetch` 请求都选择加入缓存。
- **`'default-no-store'`**：允许向 `fetch` 传入任何 `cache` 选项，但如果未提供选项，则把 `cache` 选项设为 `'no-store'`。这意味着即使在请求时 API 之前的 `fetch` 请求也被视为动态的。
- **`'only-no-store'`**：确保所有 `fetch` 请求都选择退出缓存——未提供选项时把默认值改为 `cache: 'no-store'`，并在任何 `fetch` 请求使用 `cache: 'force-cache'` 时报错
- **`'force-no-store'`**：通过把所有 `fetch` 请求的 `cache` 选项设为 `'no-store'`，确保所有 `fetch` 请求都选择退出缓存。这迫使所有 `fetch` 请求在每次请求时重新获取，即使它们提供了 `'force-cache'` 选项。

##### 跨路由段行为

- 单个路由的各个布局和页面中设置的选项必须彼此兼容。
  - 如果同时提供了 `'only-cache'` 和 `'force-cache'`，则 `'force-cache'` 胜出。如果同时提供了 `'only-no-store'` 和 `'force-no-store'`，则 `'force-no-store'` 胜出。force 选项会改变整个路由的行为，因此带有 `'force-*'` 的单个段会阻止 `'only-*'` 引发的任何错误。
  - `'only-*'` 和 `'force-*'` 选项的意图是保证整个路由要么完全静态，要么完全动态。这意味着：
    - 单个路由中不允许同时组合 `'only-cache'` 和 `'only-no-store'`。
    - 单个路由中不允许同时组合 `'force-cache'` 和 `'force-no-store'`。
  - 如果子段提供 `'auto'` 或 `'*-cache'`，父段就不能提供 `'default-no-store'`，因为这可能让同一个 fetch 表现出不同行为。
- 通常建议把共享的父布局保持为 `'auto'`，在子段有差异的地方再定制选项。

## 基于时间的重新验证

在 `fetch` 上使用 `next.revalidate` 选项，在指定秒数后重新验证数据：

**TypeScript**

```tsx title="app/page.tsx" 
export default async function Page() {
  const data = await fetch('https://...', { next: { revalidate: 3600 } })
}
```

**JavaScript**

```jsx title="app/page.jsx" 
export default async function Page() {
  const data = await fetch('https://...', { next: { revalidate: 3600 } })
}
```

对于非 `fetch` 函数，`unstable_cache` 在其配置中接受 `revalidate` 选项（见[上面的示例](#unstable_cache-for-non-fetch-functions)）。

### 路由段配置 `revalidate`

设置布局或页面的默认重新验证时间。该选项不会覆盖单个 `fetch` 请求设置的 `revalidate` 值。

**TypeScript**

```tsx title="layout.tsx | page.tsx | route.ts" 
export const revalidate = false
// false | 0 | number
```

**JavaScript**

```jsx title="layout.js | page.js | route.js" 
export const revalidate = false
// false | 0 | number
```

- **`false`**（默认）：默认启发式规则，缓存任何把 `cache` 选项设为 `'force-cache'`、或在使用请求时 API 之前就被发现的 `fetch` 请求。语义上等价于 `revalidate: Infinity`，实际上意味着该资源应被无限期缓存。单个 `fetch` 请求仍然可以使用 `cache: 'no-store'` 或 `revalidate: 0` 来避免被缓存，并使路由以动态方式渲染。或者把 `revalidate` 设为低于路由默认值的正数，以提高该路由的重新验证频率。
- **`0`**：确保布局或页面始终以动态方式渲染，即使没有发现任何请求时 API 或未缓存的数据获取。该选项会把未设置 `cache` 选项的 `fetch` 请求的默认值改为 `'no-store'`，但不会改变选择加入 `'force-cache'` 或使用正数 `revalidate` 的 `fetch` 请求。
- **`number`**：（单位：秒）把布局或页面的默认重新验证频率设为 `n` 秒。

> **Good to know:**
>
> - revalidate 值必须可静态分析。例如 `revalidate = 600` 有效，但 `revalidate = 60 * 10` 无效。
> - 使用已废弃的 `runtime = 'edge'` 时，revalidate 值不可用。
> - 开发环境中，页面*始终*按需渲染，从不会被缓存。这让你能立即看到改动，无需等待重新验证周期结束。

#### 重新验证频率

- 单个路由中各个布局和页面里最低的 `revalidate` 将决定*整个*路由的重新验证频率。这确保子页面与其父布局以相同的频率重新验证。
- 单个 `fetch` 请求可以把 `revalidate` 设为低于路由默认 `revalidate` 的值，以提高整个路由的重新验证频率。这让你可以基于某些条件，为特定路由动态选择更频繁的重新验证。

## 按需重新验证

要在某个事件之后重新验证已缓存的数据，请在[服务器操作](../getting-started/mutating-data.md)或[路由处理器](../api-reference/file-conventions/route.md)中使用 [`revalidateTag`](../api-reference/functions/revalidateTag.md) 或 [`revalidatePath`](../api-reference/functions/revalidatePath.md)。

### 为缓存数据打标签

用 `next.tags` 给 `fetch` 请求打标签，以启用按需缓存失效：

**TypeScript**

```tsx title="app/lib/data.ts" 
export async function getUserById(id: string) {
  const data = await fetch(`https://...`, {
    next: { tags: ['user'] },
  })
}
```

**JavaScript**

```jsx title="app/lib/data.js" 
export async function getUserById(id) {
  const data = await fetch(`https://...`, {
    next: { tags: ['user'] },
  })
}
```

对于非 `fetch` 函数，`unstable_cache` 也接受 `tags` 选项（见[上面的示例](#unstable_cache-for-non-fetch-functions)）。

### `revalidateTag`

使用 [`revalidateTag`](../api-reference/functions/revalidateTag.md) 按标签使已缓存数据失效：

**TypeScript**

```tsx title="app/lib/actions.ts" 
import { revalidateTag } from 'next/cache'

export async function updateUser(id: string) {
  // Mutate data
  revalidateTag('user', 'max')
}
```

**JavaScript**

```jsx title="app/lib/actions.js" 
import { revalidateTag } from 'next/cache'

export async function updateUser(id) {
  // Mutate data
  revalidateTag('user', 'max')
}
```

### `revalidatePath`

使用 [`revalidatePath`](../api-reference/functions/revalidatePath.md) 使特定路由路径的所有已缓存数据失效：

**TypeScript**

```tsx title="app/lib/actions.ts" 
import { revalidatePath } from 'next/cache'

export async function updateUser(id: string) {
  // Mutate data
  revalidatePath('/profile')
}
```

**JavaScript**

```jsx title="app/lib/actions.js" 
import { revalidatePath } from 'next/cache'

export async function updateUser(id) {
  // Mutate data
  revalidatePath('/profile')
}
```

## 请求去重

如果你没有使用 `fetch`（它会[自动记忆化](../api-reference/functions/fetch.md#memoization)），而是直接使用 ORM 或数据库，可以用 React 的 [`cache`](https://react.dev/reference/react/cache) 包裹数据访问逻辑，以在单次渲染过程中对请求去重：

**TypeScript**

```tsx title="app/lib/data.ts" 
import { cache } from 'react'
import { db, posts, eq } from '@/lib/db'

export const getPost = cache(async (id: string) => {
  const post = await db.query.posts.findFirst({
    where: eq(posts.id, parseInt(id)),
  })
})
```

**JavaScript**

```jsx title="app/lib/data.js" 
import { cache } from 'react'
import { db, posts, eq } from '@/lib/db'

export const getPost = cache(async (id) => {
  const post = await db.query.posts.findFirst({
    where: eq(posts.id, parseInt(id)),
  })
})
```

## 预加载数据

你可以创建一个工具函数，并在阻塞性请求之前主动调用它，从而预加载数据。这样数据获取能尽早开始，等到组件渲染时数据已经就绪。

把 [`server-only` 包](https://www.npmjs.com/package/server-only)与 React 的 [`cache`](https://react.dev/reference/react/cache) 结合，可以创建一个可复用的预加载工具：

**TypeScript**

```ts title="utils/get-item.ts" 
import { cache } from 'react'
import 'server-only'

export const getItem = cache(async (id: string) => {
  // ...
})

export const preload = (id: string) => {
  void getItem(id)
}
```

**JavaScript**

```js title="utils/get-item.js" 
import { cache } from 'react'
import 'server-only'

export const getItem = cache(async (id) => {
  // ...
})

export const preload = (id) => {
  void getItem(id)
}
```

然后在任何阻塞性工作之前调用 `preload()`，让数据立即开始加载：

**TypeScript**

```tsx title="app/item/[id]/page.tsx" 
import { getItem, preload, checkIsAvailable } from '@/lib/data'

export default async function Page({
  params,
}: {
  params: Promise<{ id: string }>
}) {
  const { id } = await params
  // Start loading item data
  preload(id)
  // Perform another asynchronous task
  const isAvailable = await checkIsAvailable()

  return isAvailable ? <Item id={id} /> : null
}

async function Item({ id }: { id: string }) {
  const result = await getItem(id)
  // ...
}
```

**JavaScript**

```jsx title="app/item/[id]/page.js" 
import { getItem, preload, checkIsAvailable } from '@/lib/data'

export default async function Page({ params }) {
  const { id } = await params
  // Start loading item data
  preload(id)
  // Perform another asynchronous task
  const isAvailable = await checkIsAvailable()

  return isAvailable ? <Item id={id} /> : null
}

async function Item({ id }) {
  const result = await getItem(id)
  // ...
}
```

## 静态生成动态路由

要使用 [`generateStaticParams`](../api-reference/functions/generate-static-params.md) 预渲染动态路由并随时间重新验证，请参阅[增量静态再生成](./incremental-static-regeneration.md)指南。
