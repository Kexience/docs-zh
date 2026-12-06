---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/authInterrupts
source_hash: sha256:1c7d28bdd01dded2768e0945360d04498b3f73daf426f4f889b35968c5f73915
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# authInterrupts

> 此功能目前在 canary 频道中可用，可能会发生变化。通过[升级 Next.js](../../../getting-started/upgrading.md#canary-version) 试用，并在 [GitHub](https://github.com/vercel/next.js/issues) 上分享你的反馈。

`authInterrupts` 配置项允许你在应用中使用 [`forbidden`](../../functions/forbidden.md) 和 [`unauthorized`](../../functions/unauthorized.md) API。在这些函数仍为实验性期间，你必须在 `next.config.js` 文件中启用 `authInterrupts` 选项才能使用它们：

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  experimental: {
    authInterrupts: true,
  },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
module.exports = {
  experimental: {
    authInterrupts: true,
  },
}
```

- [forbidden](../../functions/forbidden.md)：forbidden 函数的 API 参考。
- [unauthorized](../../functions/unauthorized.md)：unauthorized 函数的 API 参考。
- [forbidden.js](../../file-conventions/forbidden.md)：forbidden.js 特殊文件的 API 参考。
- [unauthorized.js](../../file-conventions/unauthorized.md)：unauthorized.js 特殊文件的 API 参考。
