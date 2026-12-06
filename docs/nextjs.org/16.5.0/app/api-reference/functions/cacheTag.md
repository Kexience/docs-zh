---
source_url: https://nextjs.org/docs/app/api-reference/functions/cacheTag
source_hash: sha256:37c9e3fca68ae4b5ea322e304c82a5b3aed01db1f27c6f2cdc53d4a54a26c3be
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# cacheTag

`cacheTag` 函数允许你为已缓存的数据打上标签，以便按需失效。把标签与缓存条目关联后，你就可以有选择地清除或重新验证特定的缓存条目，而不影响其他已缓存的数据。

## 用法

要使用 `cacheTag`，先在 `next.config.js` 文件中启用 [`cacheComponents` 标志](../config/next-config-js/cacheComponents.md)：

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  cacheComponents: true,
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
const nextConfig = {
  cacheComponents: true,
}

module.exports = nextConfig
```

`cacheTag` 函数接收一个或多个字符串值。

**TypeScript**

```tsx title="app/data.ts" 
import { cacheTag } from 'next/cache'

export async function getData() {
  'use cache'
  cacheTag('my-data')
  const res = await fetch('https://api.example.com/data')
  const data = await res.json()
  return data
}
```

**JavaScript**

```jsx title="app/data.js" 
import { cacheTag } from 'next/cache'

export async function getData() {
  'use cache'
  cacheTag('my-data')
  const res = await fetch('https://api.example.com/data')
  const data = await res.json()
  return data
}
```

之后你可以在[服务器函数](../../getting-started/mutating-data.md)或[路由处理器](../file-conventions/route.md)中按需清除缓存：

- 对于读写自身写入结果的场景（例如表单以及其他用户触发的变更操作），使用 [`updateTag`](./updateTag.md)：用户做出修改后，紧接着的一次读取应立即获取新数据。`updateTag` 仅在服务器函数中可用。
- 当可以接受在后台重新验证的同时继续返回过期数据时，或需要从[路由处理器](../file-conventions/route.md)等其他上下文执行重新验证时，使用 [`revalidateTag`](./revalidateTag.md)。

例如，下面这个服务器函数新增一篇文章，然后清除所有打了 `'my-data'` 标签的缓存条目，使下一次读取能反映这次修改：

**TypeScript**

```tsx title="app/action.ts" 
'use server'

import { updateTag } from 'next/cache'

export default async function submit() {
  await addPost()
  updateTag('my-data')
}
```

**JavaScript**

```jsx title="app/action.js" 
'use server'

import { updateTag } from 'next/cache'

export default async function submit() {
  await addPost()
  updateTag('my-data')
}
```

对于部署在多个服务器实例上的场景，参见[分布式标签协调](../config/next-config-js/cacheHandlers.md#distributed-tag-coordination)。

## Good to know

- **幂等标签**：多次应用同一个标签没有额外效果。
- **多个标签**：通过向 `cacheTag` 传入多个字符串值，可以给单个缓存条目分配多个标签。

```tsx
cacheTag('tag-one', 'tag-two')
```

- **限制**：单次 `cacheTag()` 调用最多接受 128 个标签，每个标签最大长度 256 个字符。超过 256 个字符的标签会被跳过，一次调用中第 128 个之后的标签会被丢弃。两种情况都会在控制台输出警告。

## 示例

### 为组件或函数打标签

在已缓存的函数或组件中调用 `cacheTag` 来为缓存数据打标签：

**TypeScript**

```tsx title="app/components/bookings.tsx" 
import { cacheTag } from 'next/cache'

interface BookingsProps {
  type: string
}

export async function Bookings({ type = 'haircut' }: BookingsProps) {
  'use cache'
  cacheTag('bookings-data')

  async function getBookingsData() {
    const response = await fetch(
      `https://api.example.com/bookings?type=${encodeURIComponent(type)}`
    )
    const data = await response.json()
    return data
  }

  return //...
}
```

**JavaScript**

```jsx title="app/components/bookings.js" 
import { cacheTag } from 'next/cache'

export async function Bookings({ type = 'haircut' }) {
  'use cache'
  cacheTag('bookings-data')

  async function getBookingsData() {
    const response = await fetch(
      `https://api.example.com/bookings?type=${encodeURIComponent(type)}`
    )
    const data = await response.json()
    return data
  }

  return //...
}
```

### 从外部数据创建标签

你可以使用异步函数返回的数据为缓存条目打标签。

**TypeScript**

```tsx title="app/components/bookings.tsx" 
import { cacheTag } from 'next/cache'

interface BookingsProps {
  type: string
}

export async function Bookings({ type = 'haircut' }: BookingsProps) {
  async function getBookingsData() {
    'use cache'
    const response = await fetch(
      `https://api.example.com/bookings?type=${encodeURIComponent(type)}`
    )
    const data = await response.json()
    cacheTag('bookings-data', data.id)
    return data
  }
  return //...
}
```

**JavaScript**

```jsx title="app/components/bookings.js" 
import { cacheTag } from 'next/cache'

export async function Bookings({ type = 'haircut' }) {
  async function getBookingsData() {
    'use cache'
    const response = await fetch(
      `https://api.example.com/bookings?type=${encodeURIComponent(type)}`
    )
    const data = await response.json()
    cacheTag('bookings-data', data.id)
    return data
  }
  return //...
}
```

### 使带标签的缓存失效

使用 [`revalidateTag`](./revalidateTag.md)，你可以在需要时让某个特定标签的缓存失效：

**TypeScript**

```tsx title="app/actions.ts" 
'use server'

import { revalidateTag } from 'next/cache'

export async function updateBookings() {
  await updateBookingData()
  revalidateTag('bookings-data', 'max')
}
```

**JavaScript**

```jsx title="app/actions.js" 
'use server'

import { revalidateTag } from 'next/cache'

export async function updateBookings() {
  await updateBookingData()
  revalidateTag('bookings-data', 'max')
}
```

## 版本历史

| 版本   | 变更                                                |
| --------- | ------------------------------------------------------ |
| `v16.0.0` | `cacheTag` 稳定。`unstable_cacheTag` 已废弃。 |

参见 [Next.js 16 升级指南](../../guides/upgrading/version-16.md#cachelife-and-cachetag)，把 `unstable_cacheTag` 的导入更新为 `cacheTag`。

## 相关

查看相关的 API 参考。

- [cacheComponents](../config/next-config-js/cacheComponents.md)：了解如何在 Next.js 中启用 cacheComponents 标志。
- [use cache](../directives/use-cache.md)：了解如何使用 "use cache" 指令在 Next.js 应用中缓存数据。
- [revalidateTag](./revalidateTag.md)：revalidateTag 函数的 API 参考。
- [updateTag](./updateTag.md)：updateTag 函数的 API 参考。
- [cacheLife](./cacheLife.md)：了解如何使用 cacheLife 函数为已缓存的函数或组件设置缓存过期时间。
