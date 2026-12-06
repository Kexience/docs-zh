---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/staleTimes
source_hash: sha256:50f63358dee96b7a8ef5325cd1dc206102b79c022a1161579598d40068920d05
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# staleTimes

> 此功能目前处于实验阶段，可能发生变化，不建议用于生产环境。欢迎试用并在 [GitHub](https://github.com/vercel/next.js/issues) 上反馈意见。

`staleTimes` 是一项实验性功能，用于在[客户端缓存](../../../glossary.md#client-cache)中缓存页面段。

你可以通过设置实验性的 `staleTimes` 标志来启用该功能，并提供自定义的重新验证时间：

```js title="next.config.js"
/** @type {import('next').NextConfig} */
const nextConfig = {
  experimental: {
    staleTimes: {
      dynamic: 30,
      static: 180,
    },
  },
}

module.exports = nextConfig
```

`static` 和 `dynamic` 属性对应基于不同类型[链接预取](../../components/link.md#prefetch)的时间段（以秒为单位）。

- 当页面既不是静态生成也没有完全预取时（例如使用 `prefetch={true}`），使用 `dynamic` 属性。
  - 默认：0 秒（不缓存）
- `static` 属性用于静态生成的页面，或 `Link` 上的 `prefetch` 属性设为 `true` 时，或调用 [`router.prefetch`](../../functions/use-router.md) 时。
  - 默认：5 分钟

> **Good to know:**
>
> - [加载边界](../../file-conventions/loading.md)在该配置定义的 `static` 时间段内被视为可复用。
> - 这不会影响[部分渲染](../../../getting-started/linking-and-navigating.md#client-side-transitions)，**这意味着共享布局不会在每次导航时自动重新获取，只有发生变化的页面段会重新获取。**
> - 这不会改变[前进/后退缓存](../../../glossary.md#client-cache)行为，以避免布局偏移并防止丢失浏览器滚动位置。

### 版本历史

| 版本      | 变更                                                        |
| --------- | ----------------------------------------------------------- |
| `v15.0.0` | `dynamic` 的 `staleTimes` 默认值从 30s 改为 0s。            |
| `v14.2.0` | 引入实验性 `staleTimes`。                                   |
