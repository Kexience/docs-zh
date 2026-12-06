---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/serverComponentsHmrCache
source_hash: sha256:d4ecd1e3ab405dc3078315c29f42ad7323fcdbb9b31426c6b7b96d583e475555
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# serverComponentsHmrCache

> 此功能目前处于实验阶段，可能发生变化，不建议用于生产环境。欢迎试用并在 [GitHub](https://github.com/vercel/next.js/issues) 上反馈意见。

实验性的 `serverComponentsHmrCache` 选项允许在本地开发时，跨热模块替换（HMR）刷新缓存服务器组件中的 `fetch` 响应。这样可以加快响应速度，并降低计费 API 调用的成本。

默认情况下，HMR 缓存适用于所有 `fetch` 请求，包括带有 `cache: 'no-store'` 选项的请求。这意味着在 HMR 刷新之间，未缓存的请求不会显示最新数据。不过，在导航或整页重载时，该缓存会被清除。

你可以在 `next.config.js` 文件中将 `serverComponentsHmrCache` 设为 `false` 来禁用 HMR 缓存：

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  experimental: {
    serverComponentsHmrCache: false, // defaults to true
  },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  experimental: {
    serverComponentsHmrCache: false, // defaults to true
  },
}

module.exports = nextConfig
```

> **Good to know:**
>
> 为了获得更好的可观测性，我们建议使用 [`logging.fetches`](./logging.md) 选项，它会在开发期间于控制台记录 fetch 缓存的命中与未命中情况。
