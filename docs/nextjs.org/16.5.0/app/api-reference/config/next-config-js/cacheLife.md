---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/cacheLife
source_hash: sha256:0f4e990ce27f936d6a62524b0ba9ba123d5c4a6a4c06d15b5fea0573f2ebaa9c
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# cacheLife

`cacheLife` 选项让你在组件或函数内使用 [`cacheLife`](../../functions/cacheLife.md) 函数时，以及在 [`use cache`](../../directives/use-cache.md) 指令的作用域内，定义**自定义缓存配置文件**。

## 用法

要定义配置文件，请启用 [`cacheComponents` 标志](./cacheComponents.md)，并在 `next.config.js` 文件的 `cacheLife` 对象中添加缓存配置文件。例如，一个 `blog` 配置文件：

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  cacheComponents: true,
  cacheLife: {
    blog: {
      stale: 3600, // 1 hour
      revalidate: 900, // 15 minutes
      expire: 86400, // 1 day
    },
  },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
module.exports = {
  cacheComponents: true,
  cacheLife: {
    blog: {
      stale: 3600, // 1 hour
      revalidate: 900, // 15 minutes
      expire: 86400, // 1 day
    },
  },
}
```

现在你可以在组件或函数中按如下方式使用这个自定义的 `blog` 配置：

**TypeScript**

```tsx highlight={4,5} title="app/actions.ts" 
import { cacheLife } from 'next/cache'

export async function getCachedData() {
  'use cache'
  cacheLife('blog')
  const res = await fetch('https://api.example.com/data')
  const data = await res.json()
  return data
}
```

**JavaScript**

```jsx highlight={4,5} title="app/actions.js" 
import { cacheLife } from 'next/cache'

export async function getCachedData() {
  'use cache'
  cacheLife('blog')
  const res = await fetch('https://api.example.com/data')
  const data = await res.json()
  return data
}
```

你也可以通过定义同名配置文件（`default`、`seconds`、`minutes`、`hours`、`days`、`weeks` 或 `max`）来覆盖内置配置文件。请参阅[覆盖默认缓存配置文件](../../functions/cacheLife.md#overriding-the-default-cache-profiles)。

## 参考

配置对象的键值格式如下：

| **属性** | **值** | **描述** | **要求** |
| ------------ | --------- | --------------------------------------------------------------------------------------------------------- | ------------------------------------------- |
| `stale`      | `number`  | 客户端缓存某个值而不向服务器校验的时长。                                     | 可选                                    |
| `revalidate` | `number`  | 缓存服务器端刷新的频率；重新验证期间可能返回过期值。 | 可选                                    |
| `expire`     | `number`  | 值在切换为动态之前可保持过期的最大时长。                          | 可选 - 必须长于 `revalidate` |

## 版本历史

| 版本   | 变更                                                                                             |
| --------- | --------------------------------------------------------------------------------------------------- |
| `v16.0.0` | `cacheLife` 稳定，并从 `experimental.cacheLife` 移至顶层 `cacheLife` 选项。 |

## 相关内容

查看相关 API 参考。

- [use cache](../../directives/use-cache.md)：了解如何使用 "use cache" 指令在你的 Next.js 应用中缓存数据。
- [cacheHandlers](./cacheHandlers.md)：为 Next.js 中的 use cache 指令配置自定义缓存处理器。
- [cacheLife](../../functions/cacheLife.md)：了解如何使用 cacheLife 函数为缓存的函数或组件设置缓存过期时间。
