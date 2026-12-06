---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/inlineCss
source_hash: sha256:9189393b6961313886eebc93b99aca2014ede65cb403620b461fa281d5de55fa
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# inlineCss

> 此功能目前处于实验阶段，可能会发生变化，不建议用于生产环境。你可以试用并到 [GitHub](https://github.com/vercel/next.js/issues) 上分享反馈。

## 用法

在 `<head>` 中内联 CSS 的实验性支持。启用此标志后，我们通常生成 `<link>` 标签的所有位置都会改为生成 `<style>` 标签。

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  experimental: {
    inlineCss: true,
  },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  experimental: {
    inlineCss: true,
  },
}

module.exports = nextConfig
```

## 权衡

- 如果你使用原子化 CSS（如 Tailwind）并希望优化新访客的首次加载性能，请**启用**
- 如果回访访客较多、且你希望他们受益于已缓存的样式表，请**跳过**

### 内联 CSS 何时有帮助

正常情况下，浏览器必须先下载 HTML、解析它、发现 CSS `<link>` 标签，然后请求样式表，之后才能渲染。内联[消除了这一请求瀑布](https://web.dev/learn/performance/optimize-resource-loading#inline_critical_css)，让样式随 HTML 一起到达，浏览器因而可以立即渲染。

这种收益在以下情况下最明显：

- **首次访问者**：由于 CSS 文件会阻塞渲染，内联消除了首次访问者经历的初始下载延迟。已缓存样式表的回访访客不会感受到这一收益。

- **性能指标**：通过移除 CSS 文件的额外网络请求，内联可以显著改善[首次内容绘制（FCP）](https://web.dev/articles/fcp)和[最大内容绘制（LCP）](https://web.dev/articles/lcp)。

- **慢速连接**：对于高延迟网络的用户，每个额外请求都会增加延迟。内联减少了往返次数，这在连接缓慢时最为重要。

- **原子化 CSS（Tailwind）**：实用优先框架只生成你使用的类名，让 CSS 保持精简。页面的样式不会随页面复杂度成比例增长——无论你构建多少 UI，它们通常都很紧凑。这使得内联可行，因为你在获得性能收益的同时不会显著膨胀 HTML。

### 外部 CSS 更好的情况

内联样式无法与 HTML 分开缓存。每次页面加载都会重新下载相同的 CSS。

这种权衡在以下情况下最为明显：

- **回访访客**：反复访问你站点的用户会受益于已缓存的外部样式表。使用内联时，他们每次访问都要重新下载样式。

- **大型 CSS 包**：外部样式表可独立缓存，并在现代基础设施上高效加载。内联 CSS 会随每个 HTML 响应一起到达，增加[首字节时间（TTFB）](https://web.dev/articles/ttfb)并阻止浏览器单独缓存样式。这种权衡对小体积 CSS（如 Tailwind 这类原子化框架）可行，但对较大的包（如 Bootstrap 或 Material UI 这类组件库）会增加开销。

- **多个页面共享样式**：在一个页面上缓存的外部样式表可以加快导航到其他页面的速度。内联样式不提供跨页面缓存收益。

> **Good to know:**
>
> 此功能目前处于实验阶段，且有一些已知限制：
>
> - CSS 内联是全局应用的，无法按页面单独配置
> - 在初始页面加载期间样式会重复——一次在 SSR 的 `<style>` 标签中，一次在 RSC payload 中
> - 导航到预渲染页面时，样式会使用 `<link>` 标签而不是内联 CSS，以避免重复
> - 此功能在开发模式下不可用，只在生产构建中有效
