---
source_url: https://nextjs.org/docs/app/api-reference/functions/refresh
source_hash: sha256:756e7a6054cc2370ee83b83c9294fcc1d7357f46f3690a16bc948aee5bf782c9
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# refresh

`refresh` 会在不使服务器端缓存数据失效的情况下，从[服务器操作](../../guides/server-actions.md)重新运行当前路由的动态工作。

## 用法

`refresh` **只能**从服务器操作中调用。在客户端组件中请使用 [`router.refresh()`](./use-router.md#routerrefresh)。它不能在路由处理器或其他场景中使用。

## 客户端缓存行为

调用 `refresh` 会清除为前进/后退导航保留的页面，但不会使其他已预取的路由失效。在服务器操作之前预取的路由可以继续复用，直到其过期时间到期。

如果某个变更改动了其他路由使用的缓存数据，请从服务器操作中调用 [`updateTag`](./updateTag.md) 或 [`revalidatePath`](./revalidatePath.md)。这些函数会使服务器端缓存数据失效，目前还会从客户端缓存中清除已预取的路由。

## 参数

```tsx
refresh(): void;
```

## 返回值

`refresh` 不返回值。

## 示例

**TypeScript**

```ts title="app/actions.ts" 
'use server'

import { refresh } from 'next/cache'

export async function createPost(formData: FormData) {
  const title = formData.get('title')
  const content = formData.get('content')

  // Create the post in your database
  const post = await db.post.create({
    data: { title, content },
  })

  refresh()
}
```

**JavaScript**

```js title="app/actions.js" 
'use server'

import { refresh } from 'next/cache'

export async function createPost(formData) {
  const title = formData.get('title')
  const content = formData.get('content')

  // Create the post in your database
  const post = await db.post.create({
    data: { title, content },
  })

  refresh()
}
```

### 在服务器操作之外使用时的错误

```ts title="app/api/posts/route.ts" 
import { refresh } from 'next/cache'

export async function POST() {
  // This will throw an error
  refresh()
}
```

- [服务器操作](../../guides/server-actions.md)：Next.js 中服务器操作的工作方式，包括单次往返响应模型、顺序派发、安全性和缓存集成。
