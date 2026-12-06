---
source_url: https://nextjs.org/docs/app/api-reference/functions/revalidatePath
source_hash: sha256:43843797aba1a13b37801d9950f0a5213cd16cc6f0c2e5df9cd3093e98f93be4
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# revalidatePath

`revalidatePath` 让你可以按需使特定路径的[缓存数据](../../getting-started/caching.md)失效。

## 用法

`revalidatePath` 可以在服务器函数和路由处理器中调用。

`revalidatePath` 不能在客户端组件或 Proxy 中调用，因为它只在服务器环境中工作。

> **Good to know:**
>
> - **服务器函数**：会立即更新 UI（如果你正在查看受影响的路径）。目前，它还会导致所有之前访问过的页面在再次导航时刷新。这一行为是临时的，将来会改为只作用于特定路径。
> - **路由处理器**：把路径标记为需要重新验证。重新验证会在下一次访问该路径时进行。这意味着用动态路由段调用 `revalidatePath` 不会立即一次性触发大量重新验证。失效只会在该路径下次被访问时发生。

## 参数

```tsx
revalidatePath(path: string, type?: 'page' | 'layout'): void;
```

- `path`：一个表示路由文件结构的字符串。可以是字面路径（如 `/product/123`），也可以是带动态段的路由模式（如 `/product/[slug]`）。不要追加 `/page` 或 `/layout`，请改用 `type` 参数。长度不能超过 1024 个字符。该值区分大小写。无论你的 [`trailingSlash`](../config/next-config-js/trailingSlash.md) 配置如何，都不需要包含结尾斜杠。
- `type`：（可选）`'page'` 或 `'layout'` 字符串，用于改变要重新验证的路径类型。如果 `path` 包含动态段，例如 `/product/[slug]`，则该参数必填。如果 `path` 是字面路径（如 `/product/1`），请省略 `type`。

当你需要刷新[单个页面](#revalidating-a-specific-path)时，使用字面路径。当你需要刷新[所有匹配的页面](#revalidating-a-page-path)时，使用路由模式加 `type`。

## 返回值

`revalidatePath` 不返回任何值。

## 哪些内容可以被失效

path 参数可以指向页面、布局或路由处理器：

- **页面**：使该特定页面失效
- **布局**：使该布局（该段中的 `layout.tsx`）、其下所有嵌套布局以及这些布局下的所有页面失效
- **路由处理器**：使路由处理器内访问的缓存数据失效。例如 `revalidatePath("/api/data")` 会使这个 GET 处理器失效：

```ts title="app/api/data/route.ts"
export async function GET() {
  const data = await fetch('https://api.vercel.app/blog', {
    cache: 'force-cache',
  })

  return Response.json(await data.json())
}
```

## 配合重写使用 `revalidatePath`

使用[重写](../config/next-config-js/rewrites.md)时，你必须传入**目标**路径（实际的路由文件位置），而不是浏览器地址栏中出现的源路径。

例如，如果你有一条从 `/blog` 到 `/news` 的重写：

```js title="next.config.js"
module.exports = {
  async rewrites() {
    return [
      {
        source: '/blog',
        destination: '/news',
      },
    ]
  },
}
```

要重新验证这个页面，请使用目标路径：

```ts
// Correct: use the destination path
revalidatePath('/news')

// Incorrect: the source path won't match the cache entry
revalidatePath('/blog')
```

这是因为 `revalidatePath` 作用于路由文件结构，而不是用户看到的 URL。缓存条目是根据渲染它们的路由文件来打标签的。

## 与 `revalidateTag` 和 `updateTag` 的关系

`revalidatePath`、[`revalidateTag`](./revalidateTag.md) 和 [`updateTag`](./updateTag.md) 的用途各不相同：

- **`revalidatePath`**：使特定页面或布局路径失效
- **`revalidateTag`**：把带有特定标签的数据标记为**过期**。作用于所有使用这些标签的页面
- **`updateTag`**：使带有特定标签的数据过期。作用于所有使用这些标签的页面

当你调用 `revalidatePath` 时，只有在下次访问时指定路径会拿到新数据。使用相同数据标签的其他页面会继续提供缓存数据，直到那些特定标签也被重新验证：

```tsx
// Page A: /blog
const posts = await fetch('https://api.vercel.app/blog', {
  next: { tags: ['posts'] },
})

// Page B: /dashboard
const recentPosts = await fetch('https://api.vercel.app/blog?limit=5', {
  next: { tags: ['posts'] },
})
```

调用 `revalidatePath('/blog')` 之后：

- **页面 A（/blog）**：显示新数据（页面已重新渲染）
- **页面 B（/dashboard）**：仍显示过期数据（缓存标签 'posts' 未失效）

了解 [`revalidateTag` 与 `updateTag` 的区别](./updateTag.md#differences-from-revalidatetag)。

### 构建重新验证工具函数

`revalidatePath` 和 `updateTag` 是互补的原语，常在工具函数中一起使用，以确保整个应用的数据一致性：

```ts
'use server'

import { revalidatePath, updateTag } from 'next/cache'

export async function updatePost() {
  await updatePostInDatabase()

  revalidatePath('/blog') // Refresh the blog page
  updateTag('posts') // Refresh all pages using 'posts' tag
}
```

这种模式既能保证特定页面一致，也能保证使用相同数据的其他页面一致。

## 示例

### 重新验证特定路径

```ts
import { revalidatePath } from 'next/cache'
revalidatePath('/blog/post-1')
```

这会让某个特定路径在下次访问页面时重新验证。

### 重新验证页面路径

```ts
import { revalidatePath } from 'next/cache'
revalidatePath('/blog/[slug]', 'page')
// or with route groups
revalidatePath('/(main)/blog/[slug]', 'page')
```

这会让所有匹配所提供 `page` 文件的路径在下次访问页面时重新验证。这*不会*使该特定页面之下的页面失效。例如，`/blog/[slug]` 不会使 `/blog/[slug]/[author]` 失效。

### 重新验证布局路径

```ts
import { revalidatePath } from 'next/cache'
revalidatePath('/blog/[slug]', 'layout')
// or with route groups
revalidatePath('/(main)/post/[slug]', 'layout')
```

这会让所有匹配所提供 `layout` 文件的路径在下次访问页面时重新验证。这会导致其下使用相同布局的页面在下次访问时被失效并重新验证。例如，在上述情况下，`/blog/[slug]/[another]` 也会在下次访问时被失效并重新验证。

### 重新验证所有数据

```ts
import { revalidatePath } from 'next/cache'

revalidatePath('/', 'layout')
```

这会清除[客户端缓存](../../glossary.md#client-cache)，并使所有缓存数据在下次访问页面时重新验证。

### 服务器函数

```ts title="app/actions.ts" 
'use server'

import { revalidatePath } from 'next/cache'

export default async function submit() {
  await submitForm()
  revalidatePath('/')
}
```

### 路由处理器

**TypeScript**

```ts title="app/api/revalidate/route.ts" 
import { revalidatePath } from 'next/cache'
import type { NextRequest } from 'next/server'

export async function GET(request: NextRequest) {
  const path = request.nextUrl.searchParams.get('path')

  if (path) {
    revalidatePath(path)
    return Response.json({ revalidated: true, now: Date.now() })
  }

  return Response.json({
    revalidated: false,
    now: Date.now(),
    message: 'Missing path to revalidate',
  })
}
```

**JavaScript**

```js title="app/api/revalidate/route.js" 
import { revalidatePath } from 'next/cache'

export async function GET(request) {
  const path = request.nextUrl.searchParams.get('path')

  if (path) {
    revalidatePath(path)
    return Response.json({ revalidated: true, now: Date.now() })
  }

  return Response.json({
    revalidated: false,
    now: Date.now(),
    message: 'Missing path to revalidate',
  })
}
```

- [服务器操作](../../guides/server-actions.md)：Next.js 中服务器操作的工作方式，包括单次往返响应模型、顺序派发、安全性和缓存集成。
