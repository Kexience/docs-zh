---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/prefetchInlining
source_hash: sha256:2f1326fc08c2331ff9df9cb983574a47badf24386ebeb5437d2f7c2000ba2314
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# prefetchInlining

> 此功能目前处于实验阶段，可能会发生变化，不建议用于生产环境。你可以试用并到 [GitHub](https://github.com/vercel/next.js/issues) 上分享反馈。

当 App Router 预取某个路由时，它可以把小的段响应打包成一个响应，而不是逐个请求。这减少了预取请求的数量，代价是在不同路由之间重复了一些共享的段数据。该行为默认开启，大多数应用应保持如此。

`experimental.prefetchInlining` 选项让你在调试导航问题或测量请求量时覆盖该行为或禁用内联。对大多数应用来说，无需更改默认行为。

> **Good to know:**
>
> 内联行为是 App Router 的永久组成部分。只有 `experimental.prefetchInlining` 配置是实验性的，因此其选项仍可能变化。

## 用法

要关闭预取内联，请把 `experimental.prefetchInlining` 设为 `false`：

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  experimental: {
    prefetchInlining: false,
  },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  experimental: {
    prefetchInlining: false,
  },
}

module.exports = nextConfig
```

要覆盖阈值而不是禁用内联，请传入一个对象。任何省略的值都会保持默认值：

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  experimental: {
    prefetchInlining: {
      maxSize: 2048,
      maxBundleSize: 10240,
    },
  },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  experimental: {
    prefetchInlining: {
      maxSize: 2048,
      maxBundleSize: 10240,
    },
  },
}

module.exports = nextConfig
```

## 参考

| 值    | 描述                                                                  |
| -------- | ---------------------------------------------------------------------------- |
| `true`   | 使用默认阈值内联预取响应。这是默认值。 |
| `false`  | 禁用预取内联。每个段作为独立请求预取。   |
| `object` | 使用你设置的 `maxSize` 或 `maxBundleSize` 内联预取响应。   |

传入对象时，以下选项控制阈值。两者都以 gzip 压缩后的段响应字节数计量：

| 选项          | 类型     | 默认值 | 描述                                                                             |
| --------------- | -------- | ------- | --------------------------------------------------------------------------------------- |
| `maxSize`       | `number` | `2048`  | 单个段响应仍可参与内联的最大大小。             |
| `maxBundleSize` | `number` | `10240` | 沿某条路径可内联进一个打包预取响应的总大小上限。 |

阈值越低，按段去重保留得越多；阈值越高，内联的数据越多，请求数进一步减少。

## 版本历史

| 版本 | 变更                                              |
| ------- | --------------------------------------------------- |
| 16.3.0  | `experimental.prefetchInlining` 默认启用。 |
| 16.2.0  | 新增 `experimental.prefetchInlining`。              |

## 相关内容

查看相关 API 参考和指南。

- [Link 组件](../../components/link.md)：使用内置的 `next/link` 组件实现快速的客户端导航。
- [预取](../../../guides/prefetching.md)：了解如何在 Next.js 中配置预取
