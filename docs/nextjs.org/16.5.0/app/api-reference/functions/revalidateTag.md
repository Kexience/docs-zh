---
source_url: https://nextjs.org/docs/app/api-reference/functions/revalidateTag
source_hash: sha256:7aa1d14b96d3d89c33b157709161cf1e66530dd6a5184e91f3b9850174eeaf5a
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# revalidateTag

`revalidateTag` 让你可以按需使特定缓存标签的缓存数据失效。

这个函数非常适合更新稍有延迟也可接受的内容，例如博客文章、产品目录或文档。使用推荐的 `max` profile 时，用户会拿到过期内容，同时新数据在后台加载。

## 用法

`revalidateTag` 可以在服务器函数和路由处理器中调用。

`revalidateTag` 不能在客户端组件或 Proxy 中调用，因为它只在服务器环境中工作。

### 重新验证行为

调用 `revalidateTag` 会把打上该标签的数据标记为过期。对该数据的下一次请求会启动一次重新验证，并在重新验证运行期间提供过期内容，采用的是 stale-while-revalidate 语义。第二个参数设定过期内容可以继续提供多久。超过这个时间后，请求会阻塞直到重新验证完成。

- **`profile="max"`（推荐）**：一年的窗口，足够长，使请求在重新验证运行期间始终提供过期内容。
- **其他 profile 或对象**：当你想用不同的窗口时，可使用 [`cacheLife`](../config/next-config-js/cacheLife.md) 中定义的其他默认或自定义 profile，或一个带 `expire` 属性的对象。
- **`{ expire: 0 }`**：永不再提供过期内容，因此下一次请求会是一次阻塞式重新验证/缓存未命中。当你需要数据立即消失、又无法使用 [`updateTag`](./updateTag.md) 时使用它。
- **不传第二个参数（已弃用）**：行为等同于 `{ expire: 0 }`。请迁移到服务器操作中的 [`updateTag`](./updateTag.md)，或改用 `profile="max"`。

profile 设定的就是这样一个临界点：超过它之后，数据正确性比速度更重要。

> **Good to know:**
>
> 重新验证由请求触发，而不是由 `revalidateTag` 调用触发，因此使用该标签的页面会在被访问时逐个重新验证，而不是一次性全部重新验证。

对于有多个服务器实例的部署，参见[分布式标签协调](../config/next-config-js/cacheHandlers.md#distributed-tag-coordination)。

### 客户端缓存行为

在服务器操作中，解析为 `expire: 0` 的 profile 还会触发[`updateTag` 的客户端刷新和缓存失效](./updateTag.md#client-cache-behavior)。非零的 `expire` 值（例如 `'max'`）不会触发这些客户端效果。

在路由处理器中调用会使服务器端缓存数据失效，但不会立即刷新已打开页面的客户端缓存。

## 参数

```ts
revalidateTag(tag: string, profile: string | { expire?: number }): void;
```

- `tag`：一个字符串，表示与你要重新验证的数据关联的缓存标签。标签区分大小写，长度不能超过 256 个字符。超过限制的标签永远不会被分配给缓存数据，因此重新验证它不会有任何效果。
- `profile`：过期内容可以继续提供多久，参见[重新验证行为](#revalidation-behavior)。推荐值为 `"max"`。也接受 [`cacheLife`](../config/next-config-js/cacheLife.md) 中定义的其他默认或自定义 profile，且只会读取其中的 `expire`。你还可以传入一个带 `expire` 属性的对象，单位为秒。

标签必须先分配给缓存数据。可以通过两种方式做到：

- 用 `fetch` 的 [`next.tags`](./fetch.md) 选项缓存外部 API 请求：

```tsx
fetch(url, { next: { tags: ['posts'] } })
```

- 在使用 `'use cache'` 指令的缓存函数或组件内部使用 [`cacheTag`](./cacheTag.md)：

```tsx
import { cacheTag } from 'next/cache'

async function getData() {
  'use cache'
  cacheTag('posts')
  // ...
}
```

> **Good to know:**
>
> 单参数形式 `revalidateTag(tag)` 已弃用。它目前在抑制 TypeScript 错误的情况下仍可用，但这一行为可能在将来的版本中移除。请更新为双参数签名。

## 返回值

`revalidateTag` 不返回任何值。

## 与 `revalidatePath` 的关系

`revalidateTag` 使带有特定标签的数据在所有使用这些标签的页面上失效，而 [`revalidatePath`](./revalidatePath.md) 使特定的页面或布局路径失效。

> **Good to know:**
>
> 这些函数用途不同，可能需要一起使用才能保证全面的数据一致性。详细的示例和注意事项，参见[与 revalidateTag 和 updateTag 的关系](./revalidatePath.md#relationship-with-revalidatetag-and-updatetag)。

## 示例

以下示例演示了如何在不同场景中使用 `revalidateTag`。两种情况都使用 `profile="max"` 把数据标记为过期，并采用 stale-while-revalidate 语义，这是大多数用例的推荐做法。

### 服务器操作

**TypeScript**

```ts title="app/actions.ts" 
'use server'

import { revalidateTag } from 'next/cache'

export default async function submit() {
  await addPost()
  revalidateTag('posts', 'max')
}
```

**JavaScript**

```js title="app/actions.js" 
'use server'

import { revalidateTag } from 'next/cache'

export default async function submit() {
  await addPost()
  revalidateTag('posts', 'max')
}
```

### 路由处理器

**TypeScript**

```ts title="app/api/revalidate/route.ts" 
import type { NextRequest } from 'next/server'
import { revalidateTag } from 'next/cache'

export async function GET(request: NextRequest) {
  const tag = request.nextUrl.searchParams.get('tag')

  if (tag) {
    revalidateTag(tag, 'max')
    return Response.json({ revalidated: true, now: Date.now() })
  }

  return Response.json({
    revalidated: false,
    now: Date.now(),
    message: 'Missing tag to revalidate',
  })
}
```

**JavaScript**

```js title="app/api/revalidate/route.js" 
import { revalidateTag } from 'next/cache'

export async function GET(request) {
  const tag = request.nextUrl.searchParams.get('tag')

  if (tag) {
    revalidateTag(tag, 'max')
    return Response.json({ revalidated: true, now: Date.now() })
  }

  return Response.json({
    revalidated: false,
    now: Date.now(),
    message: 'Missing tag to revalidate',
  })
}
```

当失效来自服务器操作之外时，例如某个 webhook 或其他服务调用路由处理器，[`updateTag`](./updateTag.md) 就不可用。请传入 `{ expire: 0 }` 让数据立即过期：

```ts
revalidateTag(tag, { expire: 0 })
```

- [服务器操作](../../guides/server-actions.md)：Next.js 中服务器操作的工作方式，包括单次往返响应模型、顺序派发、安全性和缓存集成。
