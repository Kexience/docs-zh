---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/turbopackChunking
source_hash: sha256:dff5d84b78bca28fffb7d6fd8048cdd215a708b0f7f2ce3f903dc96bc7f604ca
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# turbopackChunking

> 此功能目前处于实验阶段，可能发生变化，不建议用于生产环境。欢迎试用并在 [GitHub](https://github.com/vercel/next.js/issues) 上反馈意见。

`experimental.turbopackChunking` 让你可以配置 Turbopack 的生产 JavaScript
分块器。这些选项允许你改变分块器对用户行为的假设、调整它使用的原始大小阈值，
以及启用实验性的组件分块功能。

默认情况下，Turbopack 的分块配置如下：

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig = {
  experimental: {
    turbopackChunking: {
      minChunkSize: 20000,
      maxChunkCountPerGroup: 40,
      maxMergeChunkSize: 80000,
      maxChunkSize: 400000,
      minServerChunkSize: 1600,
      maxMergeServerChunkSize: 40000,
      maxServerChunkSize: 4000000,
      minComponentChunkSize: 8000,
      generateComponentChunks: false,
    },
  },
} satisfies NextConfig

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  experimental: {
    turbopackChunking: {
      minChunkSize: 20000,
      maxChunkCountPerGroup: 40,
      maxMergeChunkSize: 80000,
      maxChunkSize: 400000,
      minServerChunkSize: 1600,
      maxMergeServerChunkSize: 40000,
      maxServerChunkSize: 4000000,
      minComponentChunkSize: 8000,
      generateComponentChunks: false,
    },
  },
}

module.exports = nextConfig
```

## 大小阈值

以下选项控制 Turbopack 合并客户端分块的激进程度，以及单个分块允许增长到多大。
大小以未压缩、压缩后代码的字节数计，因为默认情况下 Turbopack 会在分块前对每个模块进行压缩。
若不在分块前压缩，则大小按未压缩代码计量，默认值也会更大，如下所述。

- **`minChunkSize`**（默认 `20000`）：Turbopack 会尽量避免创建超过一个小于该大小的分块，
  方式是把小分块合并进更大的分块。
  提高这个数值会生成更少、更大的分块。反之，降低它会生成更多更小的分块。
- **`maxChunkCountPerGroup`**（默认 `40`）：Turbopack 每个分块组（例如一个路由或一个动态导入）
  最多只会输出这么多分块。降低这个数值会导致更激进的合并，从而减少每页的网络请求数。
  提高它会生成更小的分块，并在导航时提高缓存命中的可能性。
- **`maxMergeChunkSize`**（默认 `80000`）：Turbopack 不会把大于该大小的分块与其他分块合并。
  这可以避免大分块中的代码在多个大型输出分块中被重复。
- **`maxChunkSize`**（默认 `400000`）：一个尽力而为的最大估算客户端 JavaScript 分块大小。
  Turbopack 绝不会把分块合并成大于该值的分块，并会把自身就过大的分块拆分成更小的分块。
  它会按标识符对模块排序，优先在路径差异最大处拆分（例如两个包之间），这使拆分保持确定性，
  并有助于避免不相关的分块发生变化。为了不超过限制，它可能会创建小于 `minChunkSize` 的分块，
  或创建多于 `maxChunkCountPerGroup` 的分块。单个大于该大小的模块仍会产生更大的分块。
  该值必须至少为 `minChunkSize` 的 3 倍，且 `maxMergeChunkSize` 不能更大。
  否则 Turbopack 会相应增大 `maxChunkSize` 或减小 `maxMergeChunkSize`，并显示警告。
  将它设为 `0` 可以禁用该限制。

合并分块时所做的权衡是以导航性能为代价，换取初始页面加载性能的提升。
这是因为每多一次网络请求都有成本，但更小的分块更有可能在多个页面间复用。

> **Good to know:**
>
> 这些默认大小假定启用了实验性的
> `experimental.turbopackMinifyBeforeChunking` 选项，该选项从
> Next.js 16.5 起默认启用。启用后，Turbopack 会在分块前对每个模块进行压缩，
> 并以压缩后代码的字节数计量大小。如果你把它设为 `false`（或禁用了压缩），
> Turbopack 会改为计量未压缩代码，默认阈值和 `requestCost`（包括下面提到的
> 服务器分块阈值）都会乘以 2.5。具体来说，默认的 `maxChunkSize` 会变成
> `1000000`，默认的 `maxServerChunkSize` 会变成 `10000000`。你显式设置的值（包括 `0`）
> 会按原样使用，因此在该选项被禁用时
> 你可能需要调高它们。

## 服务器分块

上述大小阈值仅适用于客户端 JavaScript。服务器端 JavaScript 使用单独的阈值：

- **`minServerChunkSize`**（默认 `1600`）：Turbopack 会尽量避免创建超过一个小于该大小的 Node.js
  服务器分块，方式是把小分块合并进更大的分块，除非最大分块大小优先。
- **`maxMergeServerChunkSize`**（默认 `40000`）：Turbopack 不会把大于该大小的 Node.js 服务器分块
  与其他分块合并。
- **`maxServerChunkSize`**（默认 `4000000`）：类似 `maxChunkSize`，但作用于服务器（Node.js 和
  edge）JavaScript 分块而不是客户端分块。对于 Node.js，它必须至少为
  `minServerChunkSize` 的 3 倍，且 `maxMergeServerChunkSize` 不能更大。否则 Turbopack
  会相应增大 `maxServerChunkSize` 或减小 `maxMergeServerChunkSize`，并显示警告。
  将它设为 `0` 可以禁用最大大小限制。

`minServerChunkSize` 和 `maxMergeServerChunkSize` 不适用于 Edge 运行时。Edge 使用 8 KB
（若不在分块前压缩则为 20 KB）作为最小值，并以有效的 `maxServerChunkSize`
作为其合并限制。如果它的最大值已启用但低于该最小值的 3 倍（分别为 24 KB 或 60 KB），
它会被提高并给出警告。

```js title="next.config.js"
/** @type {import('next').NextConfig} */
const nextConfig = {
  experimental: {
    turbopackChunking: {
      minServerChunkSize: 4000,
      maxMergeServerChunkSize: 80000,
    },
  },
}

module.exports = nextConfig
```

## 组件分块

生成组件分块是一项实验性功能，旨在让你在不牺牲可复用性的前提下，获得合并分块带来的初始
页面加载收益。该功能让运行时动态选择是以单个文件加载合并分块，还是
只加载它尚未拥有的组件分块。此外，已作为合并分块一部分加载过的分块不会
被重新下载。

这避免了在导航时重新下载浏览器已经拥有的 JavaScript。

- **`generateComponentChunks`**（默认 `false`）：启用后，每个合并的
  生产分块还会同时输出构成它的组件分块，以便
  浏览器运行时可以获取单个组件分块。
- **`minComponentChunkSize`**（默认 `8000`）：小于该大小的组件分块
  会被折叠进单个组件而不是单独输出，
  以避免产生大量极小的分块。

## 启发式规则

这些设置会改变分块器在权衡是否值得合并两个分块时所依据的假设。

- **`clusters`**（一个由 `RegExp` 数组组成的数组，例如
  `[[/^\/dashboard/, /^\/settings/]]`）：常被一起访问的路由分组，会与路由 pathname
  进行匹配。Turbopack 假设导航很可能停留在同一个聚类内，
  因此被某个聚类内路由共享的分块会更积极地被合并。
- **`firstPageLoadPriority`**（`0` 到 `1` 之间的数字）：为单次页面加载合并分块所带来的收益
  应占多大权重。更高的值会更积极地合并。如果你没有更合适的值，
  你网站的跳出率是一个不错的近似。
- **`priorityRoutes`**（一个 `RegExp` 数组）：访客首次落地时经常访问的路由
  （例如首页）。它们的客户端打包产物会更积极地被合并，以减少单路由的请求成本，
  代价是在导航到其他页面时会有额外请求。
- **`priorityBoost`**（默认 `1.5`）：`priorityRoutes` 路由单次请求概率的乘数。
  更高的值会更激进地合并这些路由的打包产物。
- **`requestCost`**（默认 `80000`）：一次额外请求的估算成本，以未压缩、压缩后代码的
  字节数计。更大的值会偏向更少、更大的分块以及整体更少的请求。
