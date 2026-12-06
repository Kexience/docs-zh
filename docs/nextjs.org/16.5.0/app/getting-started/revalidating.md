---
source_url: https://nextjs.org/docs/app/getting-started/revalidating
source_hash: sha256:02846f2f6238c52058cac7dbecc851e901a2ef8d57605084c7157374ca5e09ad
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 重新验证

> 本页介绍配合 [Cache Components](../api-reference/config/next-config-js/cacheComponents.md) 的重新验证机制，在 `next.config.ts` 文件中设置 [`cacheComponents: true`](../api-reference/config/next-config-js/cacheComponents.md) 即可启用。如果你没有使用 Cache Components，请参阅[缓存与重新验证（旧模型）](../guides/caching-without-cache-components.md)指南。

重新验证是更新缓存数据的过程。它让你在持续返回快速的缓存响应的同时，确保内容保持最新。共有两种策略：

- **基于时间的重新验证**：使用 [`cacheLife`](#cachelife) 在设定的时长后自动刷新缓存数据。
- **按需重新验证**：在变更后使用 [`revalidateTag`](#revalidatetag)、[`updateTag`](#updatetag) 或 [`revalidatePath`](#revalidatepath) 手动失效缓存数据。

## `cacheLife`

[`cacheLife`](../api-reference/functions/cacheLife.md) 控制缓存数据保持有效的时长。在 [`use cache`](../api-reference/directives/use-cache.md) 作用域内使用它来设置缓存生命周期。

```tsx highlight={1,4,5} title="app/lib/data.ts"
import { cacheLife } from 'next/cache'

export async function getProducts() {
  'use cache'
  cacheLife('hours')
  return db.query('SELECT * FROM products')
}
```

`cacheLife` 接受配置名称或自定义配置对象：

| 配置 | `stale` | `revalidate` | `expire` |
| --------- | ------- | ------------ | -------- |
| `default` | 5m      | 15m          | never    |
| `seconds` | 30s     | 1s           | 60s      |
| `minutes` | 5m      | 1m           | 1h       |
| `hours`   | 5m      | 1h           | 1d       |
| `days`    | 5m      | 1d           | 1w       |
| `weeks`   | 5m      | 1w           | 30d      |
| `max`     | 5m      | 30d          | 1y       |

如需更细粒度的控制，可以传入一个对象：

```tsx highlight={2-6}
'use cache'
cacheLife({
  stale: 3600, // 1 hour until considered stale
  revalidate: 7200, // 2 hours until revalidated
  expire: 86400, // 1 day until expired
})
```

> **Good to know:**
>
> 当缓存使用 `seconds` 配置、`revalidate: 0`，或 `expire` 小于 5 分钟时，该缓存被视为“短生命周期”。短生命周期缓存会被自动排除在预渲染之外，转而成为动态空洞。详情请参阅[预渲染行为](../api-reference/functions/cacheLife.md#prerendering-behavior)。

所有配置和自定义配置选项请参阅 [`cacheLife` API 参考](../api-reference/functions/cacheLife.md)。

## `cacheTag`

[`cacheTag`](../api-reference/functions/cacheTag.md) 让你为缓存数据打上标签，以便按需失效。在 [`use cache`](../api-reference/directives/use-cache.md) 作用域内使用它：

**TypeScript**

```tsx title="app/lib/data.ts" 
import { cacheTag } from 'next/cache'

export async function getProducts() {
  'use cache'
  cacheTag('products')
  return db.query('SELECT * FROM products')
}
```

**JavaScript**

```jsx title="app/lib/data.js" 
import { cacheTag } from 'next/cache'

export async function getProducts() {
  'use cache'
  cacheTag('products')
  return db.query('SELECT * FROM products')
}
```

打好标签后，使用 [`revalidateTag`](#revalidatetag) 或 [`updateTag`](#updatetag) 使缓存失效。

进一步了解请参阅 [`cacheTag` API 参考](../api-reference/functions/cacheTag.md)。

## `revalidateTag`

配合推荐的 `'max'` 配置使用时，`revalidateTag` 会以 stale-while-revalidate 语义按标签使缓存条目失效。过期内容会立即返回，同时新内容在后台加载。这非常适合可以接受更新略有延迟的内容，例如博客文章或产品目录。

**TypeScript**

```tsx highlight={1,5} title="app/lib/actions.ts" 
import { revalidateTag } from 'next/cache'

export async function updateUser(id: string) {
  // Mutate data
  revalidateTag('user', 'max') // Recommended: stale-while-revalidate
}
```

**JavaScript**

```jsx highlight={1,5} title="app/lib/actions.js" 
import { revalidateTag } from 'next/cache'

export async function updateUser(id) {
  // Mutate data
  revalidateTag('user', 'max') // Recommended: stale-while-revalidate
}
```

你可以在多个函数中复用同一个标签，从而一次性重新验证它们。在[服务器操作](./mutating-data.md)或[路由处理器](../api-reference/file-conventions/route.md)中调用 `revalidateTag`。

> **Good to know:**
>
> 第二个参数设置在新内容后台生成期间可以返回过期内容的时长。一旦超时，后续请求会阻塞直到新内容就绪。使用 `'max'` 会得到最长的过期窗口。

进一步了解请参阅 [`revalidateTag` API 参考](../api-reference/functions/revalidateTag.md)。

## `updateTag`

`updateTag` 会立即让缓存数据过期，适用于读己之写场景——用户会立刻看到自己的改动，而不是过期内容。与 `revalidateTag` 不同，它只能用在[服务器操作](../guides/server-actions.md)中。

> **Good to know:**
>
> `updateTag` 还会刷新调用方路由并使客户端缓存条目失效。关于作用范围以及与 `revalidateTag` 的对比，请参阅[客户端缓存行为](../api-reference/functions/updateTag.md#client-cache-behavior)。

**TypeScript**

```tsx highlight={1,12} title="app/lib/actions.ts" 
import { updateTag } from 'next/cache'
import { redirect } from 'next/navigation'

export async function createPost(formData: FormData) {
  const post = await db.post.create({
    data: {
      title: formData.get('title'),
      content: formData.get('content'),
    },
  })

  updateTag('posts')
  redirect(`/posts/${post.id}`)
}
```

**JavaScript**

```jsx highlight={1,12} title="app/lib/actions.js" 
import { updateTag } from 'next/cache'
import { redirect } from 'next/navigation'

export async function createPost(formData) {
  const post = await db.post.create({
    data: {
      title: formData.get('title'),
      content: formData.get('content'),
    },
  })

  updateTag('posts')
  redirect(`/posts/${post.id}`)
}
```

|  | `updateTag` | `revalidateTag(tag, 'max')` |
| ------------ | --------------------------------------------- | ------------------------------------ |
| **位置**    | 仅限服务器操作                           | 服务器操作和路由处理器    |
| **行为** | 立即使缓存过期                     | Stale-while-revalidate               |
| **使用场景** | 读己之写（用户看到自己的改动） | 后台刷新（允许轻微延迟） |

进一步了解请参阅 [`updateTag` API 参考](../api-reference/functions/updateTag.md)。

## `revalidatePath`

`revalidatePath` 会使某个特定路由路径的所有缓存数据失效。当你希望在不知道关联了哪些标签的情况下重新验证某个路由时，可以使用它。

**TypeScript**

```tsx highlight={1,5} title="app/lib/actions.ts" 
import { revalidatePath } from 'next/cache'

export async function updateUser(id: string) {
  // Mutate data
  revalidatePath('/profile')
}
```

**JavaScript**

```jsx highlight={1,5} title="app/lib/actions.js" 
import { revalidatePath } from 'next/cache'

export async function updateUser(id) {
  // Mutate data
  revalidatePath('/profile')
}
```

> **Good to know:**
>
> 尽可能优先使用基于标签的重新验证（`revalidateTag`/`updateTag`），而不是基于路径的方式。标签能更精确地定位服务端缓存数据，避免过度失效。[客户端缓存失效](../api-reference/functions/cacheLife.md#client-cache-behavior)的作用范围更广。

进一步了解请参阅 [`revalidatePath` API 参考](../api-reference/functions/revalidatePath.md)。

## 应该缓存什么？

缓存那些不依赖[运行时数据](./caching.md#working-with-runtime-apis)的数据，以及你可以接受在一段时间内从缓存返回的数据。使用 `use cache` 配合 `cacheLife` 来描述这种行为。

当内容不需要基于时间的重新验证时（例如来自 CMS 的数据），使用 [`cacheTag`](#cachetag) 和一个较长的 [`cacheLife`](#cachelife)（如 `max`）让它留在静态外壳中。配置内容源触发 webhook 或其他通知，在内容变化时调用 [`revalidateTag`](#revalidatetag)。这样可以减少对未变化内容进行不必要的基于时间的重新验证。

> **Good to know:**
>
> 在 serverless 环境中，内存缓存条目可能无法在重新验证之间持久化。详情请参阅[运行时缓存注意事项](../api-reference/directives/use-cache.md#runtime-caching-considerations)。

## API 参考

进一步了解本页提到的 API。

- [cacheLife](../api-reference/functions/cacheLife.md)：了解如何使用 cacheLife 函数为缓存函数或组件设置缓存过期时间。
- [cacheTag](../api-reference/functions/cacheTag.md)：了解如何使用 cacheTag 函数在 Next.js 应用中管理缓存失效。
- [revalidateTag](../api-reference/functions/revalidateTag.md)：revalidateTag 函数的 API 参考。
- [updateTag](../api-reference/functions/updateTag.md)：updateTag 函数的 API 参考。
- [revalidatePath](../api-reference/functions/revalidatePath.md)：revalidatePath 函数的 API 参考。
