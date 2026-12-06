---
source_url: https://nextjs.org/docs/app/glossary
source_hash: sha256:5edd594b6c66630b76360b839989a3a02e5962d32ce1ccbe1ff6d37f141ea24e
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# Next.js 术语表

本术语表定义了 Next.js 文档中通用的常见术语，包括与路由、渲染和缓存相关的术语。

# A

## App Router

Next.js 在版本 13 中引入的路由器，构建于 React 服务器组件之上。它使用基于文件系统的路由，支持布局、嵌套路由、加载状态、错误处理等。详见 [App Router 文档](https://nextjs.org/docs/app)。

## App Shell

一种按路由预渲染的结果，包含页面中不依赖 URL 数据的部分。当缓存内容的 [`stale`](api-reference/functions/cacheLife.md#stale) 时间至少为 5 分钟时，缓存内容会被包含进来，因为外壳被复用的时间比生命周期更短的内容保持新鲜的时间更长。读取 `cookies()` 或 `headers()` 的路由生成的 App Shell 还会包含会话数据，并在客户端按会话缓存。它被用作客户端导航期间默认的预取负载、[按链接预取](guides/optimizing-prefetching.md)尚未就绪时的加载状态，以及[使用 Cache Components 的 ISR](guides/incremental-static-regeneration-cache-components.md) 的回退。

# B

## 构建时

应用被编译的阶段。在构建时，Next.js 会把你的代码转换成面向生产的优化文件、生成静态页面，并为部署准备静态资源。参见 [`next build` CLI 参考](api-reference/cli/next.md#next-build-options)。

# C

## Cache Components

一项使用 [`"use cache"` 指令](api-reference/directives/use-cache.md)在组件和函数级别启用缓存的功能。Cache Components 允许你在单个路由中混合静态、缓存和动态内容：预渲染一个立即提供的静态 HTML 外壳，同时动态内容在就绪时流式传入。使用 [`cacheLife()`](api-reference/functions/cacheLife.md) 配置缓存时长，使用 [`cacheTag()`](api-reference/functions/cacheTag.md) 为缓存数据打标签，并使用 [`updateTag()`](api-reference/functions/updateTag.md) 按需使其失效。详见 [Cache Components 指南](getting-started/caching.md)。

## 全捕获段

使用 `[...folder]/page.js` 语法可以匹配多个 URL 部分的动态路由段。这些段会捕获所有剩余的 URL 段，适合实现文档站点或文件浏览器之类的功能。详见[动态路由段](api-reference/file-conventions/dynamic-routes.md#catch-all-segments)。

## 客户端包

发送到浏览器的 JavaScript 包。Next.js 会根据[模块图](#module-graph)自动拆分这些包，以减小初始负载体积，并只加载每个页面所需的代码。

## 客户端组件

在浏览器中运行的 React 组件。在 Next.js 中，客户端组件在初始页面生成期间也可以在服务器上渲染。它们可以使用状态、副作用、事件处理器和浏览器 API，并在文件顶部用 [`"use client"` 指令](#use-client-directive)标记。详见[服务器组件与客户端组件](getting-started/server-and-client-components.md)。

## 客户端导航

一种页面内容动态更新而无需整页刷新的导航技术。Next.js 使用 [`<Link>` 组件](api-reference/components/link.md)进行客户端导航，保持共享布局可交互并保留浏览器状态。详见[链接与导航](getting-started/linking-and-navigating.md#client-side-transitions)。

## 客户端缓存

浏览器中的内存缓存，用于存储已访问和已预取路由的 [RSC Payload](#rsc-payload)。在[客户端导航](#client-side-navigation)期间，Next.js 无需请求服务器即可立即提供缓存的[布局](#layout)和[加载状态](#loading-ui)。页面默认不会被缓存，但会在浏览器前进/后退导航时被复用。

客户端缓存在页面刷新时会被清空。可以通过 [`revalidateTag`](api-reference/functions/revalidateTag.md)、[`revalidatePath`](api-reference/functions/revalidatePath.md)、[`updateTag`](api-reference/functions/updateTag.md)、[`router.refresh`](api-reference/functions/use-router.md)、[`cookies.set`](api-reference/functions/cookies.md) 或 [`cookies.delete`](api-reference/functions/cookies.md) 以编程方式使其失效。

你可以通过 [`staleTimes`](api-reference/config/next-config-js/staleTimes.md) 全局配置客户端缓存时长，或通过 [`cacheLife`](api-reference/functions/cacheLife.md#client-cache-behavior) 中的 `stale` 属性按路由配置（推荐）。

## 代码分割

按路由将应用拆分成更小的 JavaScript 块的过程。无需预先加载所有代码，只加载当前路由所需的代码，从而缩短初始加载时间。Next.js 会自动按路由进行代码分割。详见[包打包指南](guides/package-bundling.md)。

# D

## 动态渲染

组件在请求时而非[构建时](#build-time)渲染。当组件使用[请求时 API](#request-time-apis) 时，它就会变为动态。

## 动态路由段

在请求时由数据生成的[路由段](#route-segment)。通过在文件夹名外加方括号创建（例如 `[slug]`），你可以根据博客文章或产品页面等动态数据创建路由。详见[动态路由段](api-reference/file-conventions/dynamic-routes.md)。

# E

## 环境变量

在构建时或请求时可访问的配置值。在 Next.js 中，以 `NEXT_PUBLIC_` 为前缀的变量会暴露给浏览器，其他变量仅在服务器端可用。详见[环境变量](guides/environment-variables.md)。

## 错误边界

一种 React 组件，用于捕获其子组件树中的 JavaScript 错误并显示回退 UI。在 Next.js 中，创建 [`error.js` 文件](api-reference/file-conventions/error.md)即可自动用错误边界包裹某个路由段。详见[错误处理](getting-started/error-handling.md)。

# F

## 字体优化

使用 [`next/font`](api-reference/components/font.md) 自动进行字体优化。Next.js 会自托管字体、消除布局偏移，并应用性能最佳实践。它支持 Google Fonts 和本地字体文件。详见[字体](getting-started/fonts.md)。

## 文件系统缓存

Turbopack 的一项特性，它会把编译器产物存储在磁盘上以便在多次运行之间复用，从而减少 `next dev` 或 `next build` 命令之间的重复工作，显著缩短编译时间。详见 [Turbopack 文件系统缓存](api-reference/config/next-config-js/turbopackFileSystemCache.md)。

# H

## 水合

React 将事件处理器附加到 DOM 上，使服务器渲染的静态 HTML 具备交互能力的过程。在水合期间，React 会把服务器渲染的标记与客户端 JavaScript 进行协调。详见[服务器组件与客户端组件](getting-started/server-and-client-components.md#how-do-server-and-client-components-work-in-nextjs)。

# I

## 导入别名

为常用目录提供简写引用的自定义路径映射。导入别名降低了相对导入的复杂度，使代码更易读、更易维护。详见[绝对导入与模块路径别名](getting-started/installation.md#set-up-absolute-imports-and-module-path-aliases)。

## 增量静态再生成（ISR）

一种无需重建整个站点即可更新静态内容的技术。ISR 允许你按页面进行静态生成，同时在有流量进入时在后台重新验证页面。详见 [ISR 指南](guides/incremental-static-regeneration.md)；如果使用 Cache Components，请参阅[使用 Cache Components 的 ISR](guides/incremental-static-regeneration-cache-components.md)。

> **Good to know:**
>
> 在 Next.js 中，ISR 也被称为[重新验证](#revalidation)。

## 拦截路由

一种路由模式，允许在当前布局中从应用的其他部分加载某个路由。它适合在不切换用户上下文的情况下展示内容（例如模态框），同时保持 URL 可分享。详见[拦截路由](api-reference/file-conventions/intercepting-routes.md)。

## 图片优化

使用 [`<Image>` 组件](api-reference/components/image.md)自动进行图片优化。Next.js 会按需优化图片、以 WebP 等现代格式提供图片，并自动处理懒加载和响应式尺寸。详见[图片](getting-started/images.md)。

# L

## 布局

在多个页面之间共享的 UI。布局会保留状态、保持可交互，并且在导航时不会重新渲染。通过在 [`layout.js` 文件](api-reference/file-conventions/layout.md)中导出一个 React 组件来定义。详见[布局与页面](getting-started/layouts-and-pages.md)。

## 加载 UI

[路由段](#route-segment)加载期间显示的回退 UI。通过向文件夹添加 [`loading.js` 文件](api-reference/file-conventions/loading.md)来创建，它会自动用 [Suspense 边界](#suspense-boundary)包裹页面。详见[加载 UI](api-reference/file-conventions/loading.md)。

# M

## 模块图

应用中文件依赖关系的图。每个文件（模块）是一个节点，导入/导出关系构成边。Next.js 会分析这张图，以确定最优的打包和代码分割策略。详见[服务器组件与客户端组件](getting-started/server-and-client-components.md#reducing-js-bundle-size)。

## 元数据

供浏览器和搜索引擎使用的页面信息，例如标题、描述和 Open Graph 图片。在 Next.js 中，可以在布局或页面文件中通过 [`metadata` 导出](api-reference/functions/generate-metadata.md)或 [`generateMetadata` 函数](api-reference/functions/generate-metadata.md)来定义元数据。详见[元数据与 OG 图片](getting-started/metadata-and-og-images.md)。

## 记忆化

缓存函数的返回值，使得在一次渲染过程（请求）中多次调用同一函数时只执行一次。在 Next.js 中，具有相同 URL 和选项的 `fetch` `GET` 请求会在服务器组件、布局、页面和 `generateMetadata`/`generateStaticParams` 之间自动记忆化（但[路由处理器](api-reference/file-conventions/route.md)除外，因为它们不属于 React 组件树）。

对于非 `fetch` 操作，请使用 React 的 [`cache`](https://react.dev/reference/react/cache) 函数。详见 [`fetch` API 参考](api-reference/functions/fetch.md)。

## 中间件

参见[代理](#proxy)。

# N

## 导航阶段

客户端导航期间服务器渲染的工作开始可用的时间点。使用[部分预取](#partial-prefetching)时，这些阶段分别是 [App Shell](#app-shell)、按链接预取和导航。详见 [`ensureStatic`](api-reference/file-conventions/route-segment-config/ensureStatic.md)、[`prefetch()`](api-reference/functions/prefetch.md) 和 [`navigation()`](api-reference/functions/navigation.md) API 参考。

## 未找到

当路由不存在或调用 [`notFound()` 函数](api-reference/functions/not-found.md)时显示的特殊组件。通过向应用目录添加 [`not-found.js` 文件](api-reference/file-conventions/not-found.md)来创建。详见[错误处理](getting-started/error-handling.md#not-found)。

# P

## 私有文件夹

以下划线为前缀（例如 `_components`）的文件夹，会被排除在路由系统之外。这些文件夹用于组织代码和存放共享工具，而不会创建可访问的路由。详见[私有文件夹](getting-started/project-structure.md#private-folders)。

## 页面

某个路由独有的 UI。通过在 `app` 目录下的 [`page.js` 文件](api-reference/file-conventions/page.md)中导出一个 React 组件来定义。详见[布局与页面](getting-started/layouts-and-pages.md)。

## 并行路由

一种允许在同一布局中同时或按条件渲染多个页面的模式。使用 `@folder` 约定创建具名插槽，适合仪表盘、模态框和复杂布局。详见[并行路由](api-reference/file-conventions/parallel-routes.md)。

## 部分预取

一种针对 [Cache Components](#cache-components) 路由的预取策略，其中 `<Link>` 默认预取按路由的 [App Shell](#app-shell) 而不是整个页面。在 `next.config.ts` 中通过 [`partialPrefetching: true`](api-reference/config/next-config-js/partialPrefetching.md) 启用。详见[采用部分预取指南](guides/adopting-partial-prefetching.md)。

## 部分预渲染（PPR）

一种在单个路由中结合预渲染和动态渲染的渲染优化。静态外壳会立即提供，动态内容在就绪时流式传入，从而兼得两种渲染策略的优点。详见 [Cache Components](getting-started/caching.md)。

## 预取

在用户导航到某个路由之前，在后台加载该路由。当使用 [`<Link>` 组件](api-reference/components/link.md)链接的路由进入视口时，Next.js 会自动预取它们，让导航感觉是即时的。详见[预取指南](guides/prefetching.md)。

## 预渲染

组件在[构建时](#build-time)或在[重新验证](#revalidation)期间于后台渲染。结果是 HTML 和 [RSC Payload](#rsc-payload)，它们可以被缓存并从 CDN 提供。对于不使用[请求时 API](#request-time-apis) 的组件，预渲染是默认行为。

## 代理

一个在请求完成之前在服务器上运行代码的文件（[`proxy.js`](api-reference/file-conventions/proxy.md)）。用于实现日志记录、重定向和重写等服务器端逻辑。以前称为 Middleware。详见[代理指南](getting-started/proxy.md)。

# R

## 重定向

把用户从一个 URL 发送到另一个 URL。在 Next.js 中，可以在 [`next.config.js`](api-reference/config/next-config-js/redirects.md) 中配置重定向、从[代理](api-reference/file-conventions/proxy.md)返回重定向，或使用 [`redirect()` 函数](api-reference/functions/redirect.md)以编程方式触发重定向。详见[重定向](guides/redirecting.md)。

## 请求时 API

访问请求相关数据、从而使组件选择[动态渲染](#dynamic-rendering)的函数。它们包括：

- [`cookies()`](api-reference/functions/cookies.md) - 访问请求 cookie
- [`headers()`](api-reference/functions/headers.md) - 访问请求标头
- [`searchParams`](api-reference/file-conventions/page.md#searchparams-optional) - 访问 URL 查询参数
- [`draftMode()`](api-reference/functions/draft-mode.md) - 启用或检查草稿模式

## 运行时渲染

参见[动态渲染](#dynamic-rendering)。

## 重新验证

更新缓存数据的过程。可以是基于时间的（使用 [`cacheLife()`](api-reference/functions/cacheLife.md) 设置缓存时长），也可以是按需的（使用 [`cacheTag()`](api-reference/functions/cacheTag.md) 为数据打标签，然后用 [`updateTag()`](api-reference/functions/updateTag.md) 使其失效）。详见[缓存与重新验证](getting-started/caching.md)。

## 重写

在不改变浏览器中 URL 的情况下，把传入的请求路径映射到不同的目标路径。可以在 [`next.config.js`](api-reference/config/next-config-js/rewrites.md) 中配置，或从[代理](api-reference/file-conventions/proxy.md)返回。它适合代理到外部服务或旧版 URL。

## 路由组

一种在不影响 URL 结构的前提下组织路由的方式。通过把文件夹名放在圆括号中创建（例如 `(marketing)`），路由组有助于组织相关路由，并支持按组设置[布局](#layout)。详见[路由组](api-reference/file-conventions/route-groups.md)。

## 路由处理器

为特定路由处理 HTTP 请求的函数，定义在 [`route.js` 文件](api-reference/file-conventions/route.md)中。路由处理器使用 Web Request 和 Response API，可以处理 `GET`、`POST`、`PUT`、`PATCH`、`DELETE`、`HEAD` 和 `OPTIONS` 方法。详见[路由处理器](getting-started/route-handlers.md)。

## 路由段

URL 路径的一部分（两个斜杠之间），由 `app` 目录中的文件夹定义。每个文件夹代表 URL 结构中的一个段。详见[项目结构](getting-started/project-structure.md)。

## RSC Payload

React 服务器组件负载是渲染后的 React 服务器组件树的紧凑二进制表示。它包含服务器组件的渲染结果、客户端组件的占位符，以及它们之间传递的 props。详见[服务器组件与客户端组件](getting-started/server-and-client-components.md#how-do-server-and-client-components-work-in-nextjs)。

# S

## 服务器组件

App Router 中的默认组件类型。服务器组件在服务器上渲染，可以直接获取数据，并且不会增大客户端 JavaScript 包。它们不能使用状态或浏览器 API。详见[服务器组件与客户端组件](getting-started/server-and-client-components.md)。

## 服务器操作

一种[服务器函数](#server-function)，它作为 prop 传给客户端组件，或绑定到表单 action。服务器操作常用于表单提交和数据变更。详见[服务器操作与数据变更](guides/server-actions.md)。

## 服务器函数

在服务器上运行的异步函数，用 [`"use server"` 指令](api-reference/directives/use-server.md)标记。服务器函数可以从客户端组件中调用。当它们作为 prop 传给客户端组件或绑定到表单 action 时，被称为[服务器操作](#server-action)。详见 [React 服务器函数](https://react.dev/reference/rsc/server-functions)。

## 静态导出

一种生成由 HTML、CSS 和 JavaScript 文件组成的完全静态站点的部署模式。通过在 `next.config.js` 中设置 `output: 'export'` 启用。静态导出可以托管在任何静态文件服务器上，无需 Node.js 服务器。详见[静态导出](guides/static-exports.md)。

## 静态渲染

参见[预渲染](#prerendering)。

## 静态资源

如图片、字体、视频和其他媒体等在提供时不经过处理的文件。静态资源通常存储在 `public` 目录中，并通过相对路径引用。详见[静态资源](api-reference/file-conventions/public-folder.md)。

## 静态外壳

页面预渲染后的 HTML 结构，会立即提供给浏览器。借助[部分预渲染](#partial-prerendering-ppr)，静态外壳包含所有可静态渲染的内容，以及为稍后流式传入的动态内容准备的 [Suspense 边界](#suspense-boundary)回退。

## 流式渲染

一种技术，允许服务器在页面各部分就绪时将它们发送给客户端，而不必等待整个页面渲染完成。通过 [`loading.js`](api-reference/file-conventions/loading.md) 或手动 `<Suspense>` 边界自动启用。详见[流式渲染指南](guides/streaming.md)。

## Suspense 边界

一种 React [`<Suspense>`](https://react.dev/reference/react/Suspense) 组件，用于包裹异步内容并在加载时显示回退 UI。在 Next.js 中，Suspense 边界定义了[静态外壳](#static-shell)在哪里结束、[流式渲染](#streaming)从哪里开始，从而实现[部分预渲染](#partial-prerendering-ppr)。

# T

## Turbopack

一个为 Next.js 打造的快速 Rust 打包器。Turbopack 是 `next dev` 的默认打包器，也可用于 `next build`。与 Webpack 相比，它显著缩短了编译时间。详见 [Turbopack](api-reference/turbopack.md)。

## Tree Shaking

在构建过程中从 JavaScript 包中移除未使用代码的过程。Next.js 会自动对你的代码执行 tree shaking 以减小包体积。详见[包打包指南](guides/package-bundling.md)。

# U

## URL 数据

用于标识特定 URL 的数据，例如路径名和查询参数。在 App Router 中，这指的是 [`params`](api-reference/file-conventions/page.md#params-optional) 和 [`searchParams`](api-reference/file-conventions/page.md#searchparams-optional)，以及读取它们的客户端 Hook，例如 [`usePathname`](api-reference/functions/use-pathname.md) 和 [`useSearchParams`](api-reference/functions/use-search-params.md)。URL 数据因链接而异，而不是因会话而异，因此它不能成为共享 [App Shell](#app-shell) 的一部分。

## `"use cache"` 指令

一种把组件或函数标记为可缓存的指令。它可以放在文件顶部，表示文件中的所有导出都可缓存；也可以内联放在函数或组件顶部，把该特定作用域标记为可缓存。详见 [`"use cache"` 参考](api-reference/directives/use-cache.md)。

## `"use client"` 指令

一种特殊的 React 指令，用于标记服务器代码与客户端代码之间的边界。它必须放在文件顶部，位于任何导入或其他代码之前。它表示 React 组件、辅助函数、变量声明以及所有导入的依赖都应包含在[客户端包](#client-bundles)中。详见 [`"use client"` 参考](api-reference/directives/use-client.md)。

## `"use server"` 指令

一种把函数标记为可从客户端代码调用的[服务器函数](#server-function)的指令。它可以放在文件顶部，表示文件中的所有导出都是服务器函数；也可以内联放在函数顶部，标记该特定函数。详见 [`"use server"` 参考](api-reference/directives/use-server.md)。

# V

## 版本偏移

部署应用的新版本之后，仍然活跃的客户端可能还在引用旧构建中的 JavaScript、CSS 或数据。这种客户端与服务器版本之间的不匹配称为版本偏移，它可能导致资源缺失、服务器操作错误和导航失败。Next.js 使用 [`deploymentId`](api-reference/config/next-config-js/deploymentId.md) 来检测并处理版本偏移。详见[自托管 - 版本偏移](guides/self-hosting.md#version-skew)。
