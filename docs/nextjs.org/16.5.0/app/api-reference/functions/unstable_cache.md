---
source_url: https://nextjs.org/docs/app/api-reference/functions/unstable_cache
source_hash: sha256:b0ed80de00c5e2b1b2cb3c90916a0fccc4cc3b9d48f0410eb8d3600b944714b4
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# unstable_cache

> **Note:**
>
> 在 Next.js 16 中，大多数用例都可以用 [`use cache`](../directives/use-cache.md) 替代此 API。我们建议启用 [Cache Components](../../getting-started/caching.md) 并迁移到 `use cache` 指令。
>
> 对于必须在部署之间持久化的非 `fetch` 数据，当 `use cache` 条目[不会被复用](../directives/use-cache-remote.md#when-entries-are-not-reused)时（例如在 webpack 构建中），请继续使用 `unstable_cache`。在这些情况下，来自 `use cache` 和 [`use cache: remote`](../directives/use-cache-remote.md) 的缓存条目不会延续到新的部署，因为它们的[缓存键](../directives/use-cache.md#cache-keys)包含构建 ID 或 `deploymentId`。

`unstable_cache` 允许你缓存开销较大的操作（例如数据库查询）的结果，并在多个请求之间复用它们。

```jsx
import { getUser } from './data';
import { unstable_cache } from 'next/cache';

const getCachedUser = unstable_cache(
  async (id) => getUser(id),
  ['my-app-user']
);

export default async function Component({ userID }) {
  const user = await getCachedUser(userID);
  ...
}
```

> **Good to know:**
>
> - 不支持在缓存作用域内访问 `headers` 或 `cookies` 这类请求数据。请在缓存的函数外部读取数据，并把所需的值作为参数传入。
> - 此 API 使用 Next.js 内置缓存来跨请求和跨部署持久化结果。参见[缓存与重新验证](../../getting-started/caching.md)。

## 不支持的操作

传给 `unstable_cache` 的函数不能依赖传入的请求。请先读取 `cookies()` 或 `headers()` 中的值，再调用缓存的函数，并把那些值作为参数传入，使它们成为缓存键的一部分。

缓存的函数也不能：

- 调用 `connection()`，因为它需要传入的请求
- 启用或禁用草稿模式
- 在缓存执行期间调用 `revalidateTag()`、`updateTag()` 或 `revalidatePath()`
- 调用使用了 `use cache: private` 指令的函数

请在调用缓存的函数之前完成依赖请求的工作。之后在服务器操作或路由处理器中执行变更和重新验证。

## 参数

```jsx
const data = unstable_cache(fetchData, keyParts, options)()
```

- `fetchData`：这是一个异步函数，用于获取你想缓存的数据。它必须是一个返回 `Promise` 的函数。
- `keyParts`：这是一个额外的键数组，用于进一步标识缓存。默认情况下，`unstable_cache` 已经把参数以及你的函数的字符串化版本用作缓存键。大多数情况下它是可选的；只有在你使用外部变量且没有把它们作为参数传入时才需要使用它。不过，如果你没有把函数内使用的闭包作为参数传入，那么重要的是把这些闭包也加进去。
- `options`：这是一个控制缓存行为的对象。它可以包含以下属性：
  - `tags`：一个标签数组，可用于控制缓存失效。Next.js 不会用它来唯一标识该函数。
  - `revalidate`：缓存应重新验证的秒数。省略或传入 `false` 表示无限期缓存，直到调用匹配的 `revalidateTag()` 或 `revalidatePath()` 方法。

## 返回值

`unstable_cache` 返回一个函数，调用它时返回一个 Promise，其解析结果为缓存的数据。如果数据不在缓存中，则会调用提供的函数，其结果会被缓存并返回。

## 示例

**TypeScript**

```tsx title="app/page.tsx" 
import { unstable_cache } from 'next/cache'

export default async function Page({
  params,
}: {
  params: Promise<{ userId: string }>
}) {
  const { userId } = await params
  const getCachedUser = unstable_cache(
    async () => {
      return { id: userId }
    },
    [userId], // add the user ID to the cache key
    {
      tags: ['users'],
      revalidate: 60,
    }
  )

  //...
}
```

**JavaScript**

```jsx title="app/page.jsx" 
import { unstable_cache } from 'next/cache'

export default async function Page({ params }) {
  const { userId } = await params
  const getCachedUser = unstable_cache(
    async () => {
      return { id: userId }
    },
    [userId], // add the user ID to the cache key
    {
      tags: ['users'],
      revalidate: 60,
    }
  )

  //...
}
```

## 版本历史

| 版本 | 变更 |
| --------- | ---------------------------- |
| `v14.0.0` | `unstable_cache` introduced. |
