---
source_url: https://nextjs.org/docs/app/api-reference/functions/updateTag
source_hash: sha256:b82bbe2c5793dc567fc0f34018bec84b46c972c70af56c0af9ddd93b0f76c5d8
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# updateTag

`updateTag` 允许你在[服务器操作](../../getting-started/mutating-data.md)中按需更新特定缓存标签的缓存数据。

此函数专为**读己所写（read-your-own-writes）**场景设计：用户做出更改（例如创建一篇帖子）后，UI 立即显示该更改，而不是陈旧数据。

## 用法

`updateTag` **只能**在[服务器操作](../../getting-started/mutating-data.md)中调用。它不能用于路由处理器、客户端组件或任何其他上下文。

如果你需要在路由处理器或其他上下文中使缓存标签失效，请改用 [`revalidateTag`](./revalidateTag.md)。

> **Good to know:**
>
> `updateTag` 会立即让指定标签的缓存数据过期。下一个请求会等待获取最新数据，而不是从缓存中提供陈旧内容，从而确保用户立即看到他们的更改。

## 客户端缓存行为

当服务器操作调用 `updateTag` 时，Next.js 会重新渲染当前路由，并在操作的响应中发送更新后的 UI，无论该路由是否使用了该标签。未缓存的数据会被重新获取，而未包含该标签的服务端缓存数据会被复用。

客户端使用操作的响应重新渲染当前路由，并清除每一个预取的路由以及为前进/后退导航保留的路由数据，而不只是使用了该标签的路由。符合条件的可见链接可能会因此再次预取。由 [Activity](../config/next-config-js/cacheComponents.md#navigation-with-activity) 保留的页面会保持挂载并保留其 React 状态。当你返回这些页面时，它们的服务端数据会刷新。

当 [`revalidateTag`](./revalidateTag.md) 的配置解析为 `expire: 0` 时，它在服务器操作中具有相同的效果。这涵盖 `{ expire: 0 }`、`expire: 0` 的命名配置以及已废弃的单参数形式。在 `expire` 非零时（例如 `'max'`），它会把带标签的数据标记为陈旧，并跳过重新渲染和客户端缓存清除。操作中的其他调用（例如 [`refresh`](./refresh.md)）仍可触发重新渲染。

## 参数

```tsx
updateTag(tag: string): void;
```

- `tag`：一个字符串，表示与你要更新的数据关联的缓存标签。不得超过 256 个字符。此值区分大小写。

标签必须先分配给缓存数据。你可以通过两种方式做到这一点：

- 对 `fetch` 使用 [`next.tags`](./fetch.md) 选项来缓存外部 API 请求：

```tsx
fetch(url, { next: { tags: ['posts'] } })
```

- 在带有 `'use cache'` 指令的缓存函数或组件内使用 [`cacheTag`](./cacheTag.md)：

```tsx
import { cacheTag } from 'next/cache'

async function getData() {
  'use cache'
  cacheTag('posts')
  // ...
}
```

## 返回值

`updateTag` 不返回任何值。

## 与 revalidateTag 的区别

`updateTag` 和 `revalidateTag` 都会使缓存数据失效，但它们的用途不同：

- **`updateTag`**：
  - 只能在服务器操作中使用
  - 下一个请求会等待最新数据（不提供陈旧内容）
  - 专为读己所写场景设计

- **`revalidateTag`**：
  - 可在服务器操作和路由处理器中使用
  - 使用 `profile="max"`（推荐）时：提供缓存数据的同时在后台获取最新数据（陈旧内容再验证）
  - 使用自定义 profile 时：可配置为任意缓存生命周期配置以供进阶使用
  - 不使用 profile 时：旧版行为，等价于 `updateTag`

## 示例

### 读己所写的服务器操作

**TypeScript**

```ts title="app/actions.ts" 
'use server'

import { updateTag } from 'next/cache'
import { redirect } from 'next/navigation'

export async function createPost(formData: FormData) {
  const title = formData.get('title')
  const content = formData.get('content')

  // Create the post in your database
  const post = await db.post.create({
    data: { title, content },
  })

  // Invalidate cache tags so the new post is immediately visible
  // 'posts' tag: affects any page that displays a list of posts
  updateTag('posts')
  // 'post-{id}' tag: affects the individual post detail page
  updateTag(`post-${post.id}`)

  // Redirect to the new post - user will see fresh data, not cached
  redirect(`/posts/${post.id}`)
}
```

**JavaScript**

```js title="app/actions.js" 
'use server'

import { updateTag } from 'next/cache'
import { redirect } from 'next/navigation'

export async function createPost(formData) {
  const title = formData.get('title')
  const content = formData.get('content')

  // Create the post in your database
  const post = await db.post.create({
    data: { title, content },
  })

  // Invalidate cache tags so the new post is immediately visible
  // 'posts' tag: affects any page that displays a list of posts
  updateTag('posts')
  // 'post-{id}' tag: affects the individual post detail page
  updateTag(`post-${post.id}`)

  // Redirect to the new post - user will see fresh data, not cached
  redirect(`/posts/${post.id}`)
}
```

### 在服务器操作之外使用时的错误

```ts title="app/api/posts/route.ts" 
import { revalidateTag, updateTag } from 'next/cache'

export async function POST() {
  // This will throw an error
  updateTag('posts')
  // Error: updateTag can only be called from within a Server Action

  // Use revalidateTag instead in Route Handlers
  revalidateTag('posts', 'max')
}
```

## 何时使用 updateTag

在以下情况使用 `updateTag`：

- 你处于服务器操作中
- 你需要为读己所写立即失效缓存
- 你希望确保下一个请求看到更新后的数据

在以下情况改用 `revalidateTag`：

- 你处于路由处理器或其他非操作上下文中
- 你需要陈旧内容再验证语义
- 你正在为缓存失效构建 webhook 或 API 端点

## 相关

- [`revalidateTag`](./revalidateTag.md) - 用于在路由处理器中使标签失效
- [`revalidatePath`](./revalidatePath.md) - 用于使特定路径失效
