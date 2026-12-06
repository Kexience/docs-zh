---
source_url: https://nextjs.org/docs/app/guides/production-checklist
source_hash: sha256:3c290682e39bd728a93497e5cc1c8fe4b01e499985f0ac183e33f2708bb23482
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何为生产环境优化你的 Next.js 应用

在把 Next.js 应用投入生产之前，有一些优化和模式值得考虑实现，以获得最佳的用户体验、性能和安全性。

本页提供了一些最佳实践，供你在[构建应用](#during-development)时和[投入生产之前](#before-going-to-production)参考，同时还包括你应该了解的 [Next.js 自动优化](#automatic-optimizations)。

## 自动优化

这些 Next.js 优化默认启用，无需任何配置：

- **[服务器组件](../getting-started/server-and-client-components.md)：** Next.js 默认使用服务器组件。服务器组件在服务端运行，不需要 JavaScript 就能在客户端渲染。因此，它们不会影响客户端 JavaScript 包的大小。你可以按需使用[客户端组件](../getting-started/server-and-client-components.md)来实现交互。
- **[代码分割](../getting-started/linking-and-navigating.md#how-navigation-works)：** 服务器组件让 Next.js 能按路由段自动进行代码分割。在合适的地方，你也可以考虑对客户端组件和第三方库使用[懒加载](./lazy-loading.md)。
- **[预取](../getting-started/linking-and-navigating.md#prefetching)：** 当指向新路由的链接进入用户视口时，Next.js 会在后台预取该路由。这让导航到新路由几乎瞬时完成。在合适的地方，你可以选择关闭预取。
- **[预渲染](../glossary.md#prerendering)：** Next.js 在构建时于服务端预渲染服务器组件和客户端组件，并缓存渲染结果，以提升应用性能。在合适的地方，你可以为特定路由选择[动态渲染](../glossary.md#dynamic-rendering)。&#x20;
- **[缓存](../getting-started/caching.md)：** Next.js 会缓存数据请求、服务器组件和客户端组件的渲染结果、静态资源等，以减少对服务器、数据库和后端服务的网络请求次数。在合适的地方，你可以选择退出缓存。

这些默认行为旨在提升应用性能，并降低每次网络请求的成本和数据传输量。

## 开发期间

在构建应用的过程中，我们建议使用以下功能，以确保最佳的性能和用户体验：

### 路由与渲染

- **[布局](../api-reference/file-conventions/layout.md)：** 使用布局在页面之间共享 UI，并在导航时启用[部分渲染](../getting-started/linking-and-navigating.md#client-side-transitions)。
- **[`<Link>` 组件](../api-reference/components/link.md)：** 使用 `<Link>` 组件进行[客户端导航和预取](../getting-started/linking-and-navigating.md#how-navigation-works)。
- **[错误处理](../getting-started/error-handling.md)：** 通过创建自定义错误页面，在生产环境中优雅地处理[通配错误](../getting-started/error-handling.md)和 [404 错误](../api-reference/file-conventions/not-found.md)。
- **[客户端组件与服务器组件](../getting-started/server-and-client-components.md#examples)：** 遵循推荐的服务器组件与客户端组件组合模式，并检查 [`"use client"` 边界](../getting-started/server-and-client-components.md#reducing-js-bundle-size)的位置，避免不必要地增大客户端 JavaScript 包。只把[组件用到的 props](../getting-started/server-and-client-components.md#passing-data-from-server-to-client-components)传给客户端组件，因为 props 会通过 RSC Payload 发送到浏览器。
- **[请求时 API](../getting-started/caching.md#working-with-runtime-apis)：** 像 [`cookies`](../api-reference/functions/cookies.md) 和 [`searchParams`](../api-reference/file-conventions/page.md#searchparams-optional) prop 这样的请求时 API 读取的是只有在用户发起请求时才知道的数据。把使用它们的组件包在 `<Suspense>` 中，这样路由的其余部分仍然可以被预渲染。在没有 Cache Components 的情况下，使用它们会让整个路由进入[动态渲染](../glossary.md#dynamic-rendering)（如果在[根布局](../api-reference/file-conventions/layout.md#root-layout)中使用，则整个应用都是如此）。

### 数据获取与缓存

- **[服务器组件](../getting-started/fetching-data.md)：** 利用服务器组件在服务端获取数据的优势。
- **[路由处理器](../api-reference/file-conventions/route.md)：** 用路由处理器从客户端组件访问后端资源。但不要在服务器组件中调用路由处理器，以避免额外的服务端请求。
- **[流式渲染](../api-reference/file-conventions/loading.md)：** 使用加载 UI 和 React Suspense，把 UI 从服务端逐步发送到客户端，并避免整个路由在获取数据期间被阻塞。
- **[并行数据获取](../getting-started/fetching-data.md#parallel-data-fetching)：** 在合适的地方并行获取数据，以减少网络瀑布。
- **[数据缓存](../getting-started/caching.md)：** 确认你的数据请求是否被缓存，并在合适的地方选择加入缓存。确保不使用 `fetch` 的请求也被[缓存](../api-reference/functions/unstable_cache.md)。
- **[静态图片](../api-reference/file-conventions/public-folder.md)：** 使用 `public` 目录自动缓存应用的静态资源，例如图片。

### UI 与可访问性

- **[表单与校验](./forms.md)：** 使用服务器操作处理表单提交、服务端校验以及错误处理。

- **[全局错误 UI](../api-reference/file-conventions/error.md#global-error)：** 添加 `app/global-error.tsx`，为应用范围内未捕获的错误提供一致、可访问的回退 UI 与恢复能力。

- **[全局 404](../api-reference/file-conventions/not-found.md#global-not-foundjs-experimental)：** 添加 `app/global-not-found.tsx`，为应用范围内未匹配的路由提供一个可访问的 404 页面。

- **[字体模块](../api-reference/components/font.md)：** 使用字体模块优化字体，它会自动把字体文件与其他静态资源一起托管，去除外部网络请求，并减少[布局偏移](https://web.dev/articles/cls)。

- **[`<Image>` 组件](../api-reference/components/image.md)：** 使用 Image 组件优化图片，它会自动优化图片、防止布局偏移，并以 WebP 等现代格式提供图片。

- **[`<Script>` 组件](./scripts.md)：** 使用 Script 组件优化第三方脚本，它会自动延迟脚本执行，避免它们阻塞主线程。

- **[ESLint](../../architecture/accessibility.md#linting)：** 使用内置的 `eslint-plugin-jsx-a11y` 插件尽早发现可访问性问题。

### 安全

- **[污点标记](../api-reference/config/next-config-js/taint.md)：** 通过对数据对象和/或特定值做污点标记，防止敏感数据暴露给客户端。

- **[服务器操作](../getting-started/mutating-data.md)：** 在每个操作内部验证身份验证和授权。不要只依赖代理或布局、页面级别的检查。把数据库访问移到 `server-only` 的[数据访问层](./data-security.md#data-access-layer)，并为开销大的操作考虑[限流](./backend-for-frontend.md#rate-limiting)。请查阅推荐的安全[实践](https://nextjs.org/blog/security-nextjs-server-components-actions)。

- **[环境变量](./environment-variables.md)：** 确保 `.env.*` 文件已加入 `.gitignore`，并且只有公开变量才带 `NEXT_PUBLIC_` 前缀。

- **[内容安全策略](./content-security-policy.md)：** 考虑添加内容安全策略，保护应用免受跨站脚本、点击劫持等各种安全威胁以及其他代码注入攻击。

### 元数据与 SEO

- **[Metadata API](../getting-started/metadata-and-og-images.md)：** 使用 Metadata API，通过添加页面标题、描述等内容来改善应用的搜索引擎优化（SEO）。
- **[Open Graph（OG）图片](../api-reference/file-conventions/metadata/opengraph-image.md)：** 创建 OG 图片，为应用的社交分享做好准备。
- **[站点地图](../api-reference/functions/generate-sitemaps.md)和 [Robots](../api-reference/file-conventions/metadata/robots.md)：** 通过生成站点地图和 robots 文件，帮助搜索引擎抓取和索引你的页面。

### 类型安全

- **TypeScript 与 [TS 插件](../api-reference/config/typescript.md)：** 使用 TypeScript 和 TypeScript 插件获得更好的类型安全，并帮助你尽早发现错误。

## 投入生产之前

在投入生产之前，你可以运行 `next build` 在本地构建应用并捕获构建错误，然后运行 `next start` 在类生产环境中衡量应用的性能。

### Core Web Vitals

- **[Lighthouse](https://developers.google.com/web/tools/lighthouse)：** 在无痕模式下运行 Lighthouse，以更好地了解用户会如何体验你的站点，并找出可改进之处。这是模拟测试，应结合实地数据（例如 Core Web Vitals）一起看。

- **[`useReportWebVitals` hook](../api-reference/functions/use-report-web-vitals.md)：** 使用这个 hook 把 [Core Web Vitals](https://web.dev/articles/vitals) 数据发送给分析工具。

### 分析包

使用 [`@next/bundle-analyzer` 插件](./package-bundling.md#nextbundle-analyzer-for-webpack)分析 JavaScript 包的体积，找出可能影响应用性能的大型模块和依赖。

此外，以下工具可以帮助你了解向应用添加新依赖所带来的影响：

- [Import Cost](https://marketplace.visualstudio.com/items?itemName=wix.vscode-import-cost)
- [Package Phobia](https://packagephobia.com/)
- [Bundle Phobia](https://bundlephobia.com/)
- [bundlejs](https://bundlejs.com/)
