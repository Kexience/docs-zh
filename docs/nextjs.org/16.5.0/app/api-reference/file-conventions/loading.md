---
source_url: https://nextjs.org/docs/app/api-reference/file-conventions/loading
source_hash: sha256:0d1385319d10e48d6820b05f8a27420f219eae71bb81bd8926f8f9981756411d
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# loading.js

特殊文件 `loading.js` 帮助你用 [React Suspense](https://react.dev/reference/react/Suspense) 创建有意义的加载 UI。借助这一约定，你可以在路由段内容流式传入的同时，先从服务端显示[即时加载状态](#instant-loading-states)。新内容完成后会自动替换进来。

![加载 UI](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/loading-ui.png)

**TypeScript**

```tsx title="app/feed/loading.tsx" 
export default function Loading() {
  // Or a custom loading skeleton component
  return <p>Loading...</p>
}
```

**JavaScript**

```jsx title="app/feed/loading.js" 
export default function Loading() {
  // Or a custom loading skeleton component
  return <p>Loading...</p>
}
```

在 `loading.js` 文件内，你可以添加任何轻量的加载 UI。你可能会发现，使用 [React Developer Tools](https://react.dev/learn/react-developer-tools) 手动切换 Suspense 边界会很有帮助。

默认情况下，该文件是[服务器组件](../../getting-started/server-and-client-components.md)，但也可以通过 `"use client"` 指令作为客户端组件使用。

## 参考

### 参数

加载 UI 组件不接受任何参数。

## 行为

### 导航

- Fallback UI 会被[预取](../../getting-started/linking-and-navigating.md#prefetching)，因此除非预取尚未完成，导航是即时的。
- 导航是可中断的，也就是说切换路由无需等待当前路由内容完全加载完成。
- 在新的路由段加载期间，共享布局保持可交互。

### 即时加载状态

即时加载状态是在导航时立即显示的 fallback UI。你可以预渲染骨架屏、加载指示器等加载标识，也可以预渲染未来屏幕中一小块但有意义的部分，例如封面图、标题等。这有助于用户了解应用正在响应，从而带来更好的用户体验。

在文件夹内添加 `loading.js` 文件即可创建加载状态。

![loading.js 特殊文件](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/loading-special-file.png)

**TypeScript**

```tsx title="app/dashboard/loading.tsx" 
export default function Loading() {
  // You can add any UI inside Loading, including a Skeleton.
  return <LoadingSkeleton />
}
```

**JavaScript**

```jsx title="app/dashboard/loading.js" 
export default function Loading() {
  // You can add any UI inside Loading, including a Skeleton.
  return <LoadingSkeleton />
}
```

在同一文件夹中，`loading.js` 会嵌套在 `layout.js` 内部。它会自动把 `page.js` 文件及其下方的所有子级包裹在 `<Suspense>` 边界中。

![loading.js 概览](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/loading-overview.png)

在[组件层级](../../getting-started/project-structure.md#component-hierarchy)中，`loading.js` 会把 `not-found.js`、`page.js` 和嵌套的 `layout.js` 文件包裹在 `<Suspense>` 边界中。它**不会**包裹同一段中的 `layout.js`、`template.js` 或 `error.js`。

> **Good to know:**
>
> 如果布局访问了未缓存或运行时的数据（例如 `cookies()`、`headers()` 或未缓存的 fetch），`loading.js` 不会为其显示 fallback。
>
> - **未启用[缓存组件](../../getting-started/caching.md)：** 导航会阻塞，直到布局渲染完成。
> - **启用[缓存组件](../../getting-started/caching.md)：** 布局中未缓存或运行时的数据访问必须显式包裹在 `<Suspense>` 中，否则 Next.js 会在构建时通过错误给出指引。静态外壳会先流式输出，未缓存的内容随后填充进来。
>
> 要确保即时导航，请把未缓存的数据获取从 `layout.js` 移到 `page.js`，或者在布局中用单独的 `<Suspense>` 边界包裹运行时数据访问。详情和示例请参见 [layout.js 注意事项](./layout.md#interaction-with-loadingjs)。

### SEO

- 对于只抓取静态 HTML、无法像完整浏览器那样执行 JavaScript 的爬虫（例如 Twitterbot），Next.js 会在流式输出 UI 之前解析 [`generateMetadata`](../functions/generate-metadata.md)，元数据会被放入初始 HTML 的 `<head>` 中。
- 其他情况下可以使用[流式元数据](../functions/generate-metadata.md#streaming-metadata)。Next.js 会自动检测 user agent，以便在阻塞与流式行为之间选择。
- 由于流式渲染是服务端渲染，它不会影响 SEO。你可以使用 Google 的 [Rich Results Test](https://search.google.com/test/rich-results) 工具查看你的页面对 Google 网络爬虫的呈现效果，并查看序列化后的 HTML（[来源](https://web.dev/rendering-on-the-web/#seo-considerations)）。

### 状态码

流式页面响应以 `200` 状态码开始。

初始响应头会为整个响应的其余部分设定状态。随后 Next.js 可以用 [`redirect`](../functions/redirect.md)、[`notFound`](../functions/not-found.md)、[`forbidden`](../functions/forbidden.md) 或 [`unauthorized`](../functions/unauthorized.md) 流式输出重定向和 HTTP 访问回退。

> **Good to know:**
>
> 启用缓存组件后，Next.js 会先发送预渲染的外壳，同时发送用于预加载 CSS、字体和图片等资源的响应头。发送外壳就意味着响应以 `200` 开始，即使外壳没有任何可见 UI。

例如，当 404 页面被流式发送到客户端时，Next.js 会在流式输出的 HTML 中包含 `<meta name="robots" content="noindex">` 标签。这样即使 HTTP 状态是 200，搜索引擎也不会索引该 URL。参见 Google 关于 [`robots` meta 标签](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag)的指引。

更多背景请参见[流式渲染是否影响 SEO，流式内容可以被索引吗？](https://vercel.com/kb/guide/does-streaming-affect-seo) 以及[Google 在整个索引过程中如何处理 JavaScript](https://vercel.com/blog/how-google-handles-javascript-throughout-the-indexing-process)。

有些爬虫可能会把这类响应标记为“软 404”。`noindex` 标签能让它们不出现在搜索结果中。

为了合规或分析需要，请在流式渲染开始前执行相应检查，以返回 `404`、`403` 或 `401` 状态。

对于 `404`，你可以在[代理](./proxy.md)中检查 slug，然后将其重写到 not-found 路由，或[返回 `404` 响应](./proxy.md#producing-a-response)。请保持代理检查足够快，避免在其中获取完整内容。

**流式渲染何时开始？**

开始流式输出会发送响应头并固定状态码。

未启用缓存组件时，从 `loading.js` 或 `<Suspense>` 渲染 fallback 就会开始流式输出。如果两者都没有开始响应，Next.js 在相应的中断执行时仍可以返回 `404`、`403` 或 `401`。

启用缓存组件时，如果中断在预渲染期间、响应开始之前执行，它可以保留自己的状态。页面内部的请求时检查在外壳发送之后才执行，即使外壳为空且路由设置了 `instant = false`，因此状态仍保持 `200`。

### 浏览器限制

[部分浏览器](https://bugs.webkit.org/show_bug.cgi?id=252413)会缓冲流式响应。在响应超过 1024 字节之前，你可能看不到流式输出的内容。这通常只影响“hello world”应用，不影响真实应用。

## 平台支持

| 部署选项                                                          | 是否支持          |
| ----------------------------------------------------------------- | ----------------- |
| [Node.js 服务器](../../getting-started/deploying.md#nodejs-server) | 是                |
| [Docker 容器](../../getting-started/deploying.md#docker)          | 是                |
| [静态导出](../../getting-started/deploying.md#static-export)      | 否                |
| [适配器](../../getting-started/deploying.md#adapters)             | 视平台而定        |

了解在自托管 Next.js 时如何[配置流式渲染](../../guides/self-hosting.md#streaming-and-suspense)。

## 示例

### 使用 Suspense 进行流式渲染

除了 `loading.js`，你还可以为自己的 UI 组件手动创建 Suspense 边界。App Router 支持使用 [Suspense](https://react.dev/reference/react/Suspense) 进行流式渲染。关于流式渲染的工作原理（包括细粒度 Suspense 模式、路由处理器流式渲染和基础设施方面的考虑），请参见[流式渲染指南](../../guides/streaming.md)。

`<Suspense>` 的工作方式是：包裹一个执行异步操作（例如获取数据）的组件，在操作进行期间显示 fallback UI（例如骨架屏、spinner），操作完成后替换为你的组件。

**TypeScript**

```tsx title="app/dashboard/page.tsx" 
import { Suspense } from 'react'
import { PostFeed, Weather } from './Components'

export default function Posts() {
  return (
    <section>
      <Suspense fallback={<p>Loading feed...</p>}>
        <PostFeed />
      </Suspense>
      <Suspense fallback={<p>Loading weather...</p>}>
        <Weather />
      </Suspense>
    </section>
  )
}
```

**JavaScript**

```jsx title="app/dashboard/page.js" 
import { Suspense } from 'react'
import { PostFeed, Weather } from './Components'

export default function Posts() {
  return (
    <section>
      <Suspense fallback={<p>Loading feed...</p>}>
        <PostFeed />
      </Suspense>
      <Suspense fallback={<p>Loading weather...</p>}>
        <Weather />
      </Suspense>
    </section>
  )
}
```

通过使用 Suspense，你可以获得以下好处：

1. **流式服务端渲染** - 从服务端逐步向客户端渲染 HTML。
2. **选择性水合** - React 会根据用户交互优先决定哪些组件先变为可交互。

更多 Suspense 示例和用例请参见 [React 文档](https://react.dev/reference/react/Suspense)。

## 版本历史

| 版本      | 变更                  |
| --------- | --------------------- |
| `v13.0.0` | 引入 `loading`。      |
