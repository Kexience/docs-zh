---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/cacheMaxMemorySize
source_hash: sha256:7dfc54c538ec5c236ab8045188a9b37156ff1d8a1137b9e34306105b4fad9b79
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# cacheMaxMemorySize

`cacheMaxMemorySize` 设置每个 Next.js 服务器实例所保留的内存缓存大小（以字节为单位）。默认值为 50 MB。

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  cacheMaxMemorySize: 50 * 1024 * 1024, // 50 MB, the default
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  cacheMaxMemorySize: 50 * 1024 * 1024, // 50 MB, the default
}

module.exports = nextConfig
```

该选项用于设置两个独立缓存的大小：

- 服务器缓存，用于存储预渲染页面、路由处理器响应和优化后的图片。采用[自定义 `cacheHandler`](./incrementalCacheHandlerPath.md) 时将其设为 `0`，这样读取会直接访问你的存储，而不是每个实例的副本。
- [`'use cache'`](../../directives/use-cache.md) 背后的内置处理器。如果你通过 [`cacheHandlers`](./cacheHandlers.md) 注册自己的处理器，该处理器会自行管理内存，此选项对它不再适用。

设置 `cacheMaxMemorySize: 0` 会同时禁用两个内存缓存。这也可以用来模拟 `use cache` 在无服务器环境中的行为，在那里缓存条目很少能跨请求存活。

> **Good to know:**
>
> 无论此选项如何设置，`next dev` 都会保留自己的内存缓存，因此重新加载依然很快。生产环境会严格遵循所配置的值。
