---
source_url: https://nextjs.org/docs/app/guides/migrating/app-router-migration
source_hash: sha256:7d9c1fc27afee5aba5ab80acc60e8ebd54247d4c6a96bb3884331cbecea71cd0
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何从 Pages Router 迁移到 App Router

本指南将帮助你：

- [把 Next.js 应用从版本 12 升级到版本 13](#nextjs-version)
- [升级在 `pages` 和 `app` 目录中都能使用的新功能](#upgrading-new-features)
- [将现有应用从 `pages` 逐步迁移到 `app`](#migrating-from-pages-to-app)

## 升级

### Node.js 版本

现在最低 Node.js 版本为 **v18.17**。更多信息参见 [Node.js 文档](https://nodejs.org/docs/latest-v18.x/api/)。

### Next.js 版本

要更新到 Next.js 13，请使用你偏好的包管理器运行以下命令：

**pnpm**

```bash
pnpm add next@latest react@latest react-dom@latest
```

**npm**

```bash
npm install next@latest react@latest react-dom@latest
```

**yarn**

```bash
yarn add next@latest react@latest react-dom@latest
```

**bun**

```bash
bun add next@latest react@latest react-dom@latest
```

### ESLint 版本

如果你使用 ESLint，需要升级 ESLint 版本：

**pnpm**

```bash
pnpm add -D eslint-config-next@latest
```

**npm**

```bash
npm install -D eslint-config-next@latest
```

**yarn**

```bash
yarn add -D eslint-config-next@latest
```

**bun**

```bash
bun add -D eslint-config-next@latest
```

> **Good to know:**
>
> 你可能需要在 VS Code 中重启 ESLint 服务器，ESLint 的更改才会生效。打开命令面板（Mac 上为 `cmd+shift+p`，Windows 上为 `ctrl+shift+p`），搜索 `ESLint: Restart ESLint Server`。

## 后续步骤

完成更新后，请参考以下部分了解后续步骤：

- [升级新功能](#upgrading-new-features)：帮助你升级到新功能（例如改进后的 Image 和 Link 组件）的指南。
- [从 `pages` 迁移到 `app` 目录](#migrating-from-pages-to-app)：帮助你从 `pages` 逐步迁移到 `app` 目录的分步指南。

## 升级新功能

Next.js 13 引入了新的 [App Router](https://nextjs.org/docs/app)，带来新的功能和约定。新路由器在 `app` 目录中可用，并与 `pages` 目录共存。

升级到 Next.js 13 **并不**要求使用 App Router。你可以继续使用 `pages`，同时使用在两个目录中都能工作的新功能，例如更新后的 [Image 组件](#image-component)、[Link 组件](#link-component)、[Script 组件](#script-component)和[字体优化](#font-optimization)。

### `<Image/>` 组件

Next.js 12 通过一个临时导入 `next/future/image` 为 Image 组件带来了新的改进。这些改进包括更少的客户端 JavaScript、更简单的图片扩展与样式设置方式、更好的可访问性，以及浏览器原生懒加载。

在版本 13 中，这一新行为已成为 `next/image` 的默认行为。

有两个 codemod 可帮助你迁移到新的 Image 组件：

- [**`next-image-to-legacy-image` codemod**](../upgrading/codemods.md#next-image-to-legacy-image)：安全地自动把 `next/image` 导入重命名为 `next/legacy/image`。现有组件将保持相同的行为。
- [**`next-image-experimental` codemod**](../upgrading/codemods.md#next-image-experimental)：危险地添加内联样式并移除未使用的属性。这会改变现有组件的行为以匹配新的默认值。要使用这个 codemod，你需要先运行 `next-image-to-legacy-image` codemod。

### `<Link>` 组件

[`<Link>` 组件](../../api-reference/components/link.md)不再需要手动添加 `<a>` 标签作为子元素。这一行为曾作为实验性选项在[版本 12.2](https://nextjs.org/blog/next-12-2) 中引入，现在已成为默认行为。在 Next.js 13 中，`<Link>` 始终渲染 `<a>`，并允许你向底层标签转发属性。

例如：

```jsx
import Link from 'next/link'

// Next.js 12: `<a>` has to be nested otherwise it's excluded
<Link href="/about">
  <a>About</a>
</Link>

// Next.js 13: `<Link>` always renders `<a>` under the hood
<Link href="/about">
  About
</Link>
```

要把你的链接升级到 Next.js 13，可以使用 [`new-link` codemod](../upgrading/codemods.md#new-link)。

### `<Script>` 组件

[`next/script`](../../api-reference/components/script.md)的行为已更新，同时支持 `pages` 和 `app`，但为确保顺利迁移，需要做一些更改：

- 把之前放在 `_document.js` 中的 `beforeInteractive` 脚本移到[根布局](../../api-reference/file-conventions/layout.md#root-layout)，例如 `app/layout.tsx` 或 `app/[locale]/layout.tsx`。
- 实验性的 `worker` 策略目前在 `app` 中还不生效，使用该策略的脚本只能被移除，或改为使用其他策略（例如 `lazyOnload`）。
- `onLoad`、`onReady` 和 `onError` 处理函数在服务器组件中不起作用，因此请把它们移到[客户端组件](../../getting-started/server-and-client-components.md)中，或者干脆移除。

### 字体优化

以前，Next.js 通过[内联字体 CSS](../../api-reference/components/font.md)帮助你优化字体。版本 13 引入了新的 [`next/font`](../../api-reference/components/font.md) 模块，让你能够自定义字体加载体验，同时仍确保出色的性能和隐私性。`next/font` 在 `pages` 和 `app` 目录中都受支持。

虽然[内联 CSS](../../api-reference/components/font.md)在 `pages` 中仍然有效，但在 `app` 中无效。你应改用 [`next/font`](../../api-reference/components/font.md)。

参见[字体优化](../../api-reference/components/font.md)页面了解如何使用 `next/font`。

## 从 `pages` 迁移到 `app`

> **🎥 Watch:**
>
> 了解如何逐步采用 App Router → [YouTube（16 分钟）](https://www.youtube.com/watch?v=YQMSietiFm0)。

迁移到 App Router 可能是你第一次使用 Next.js 所构建的 React 特性，例如服务器组件、Suspense 等。当与 Next.js 的新功能（如[特殊文件](../../api-reference/file-conventions.md)和[布局](../../api-reference/file-conventions/layout.md)）结合时，迁移意味着要学习新的概念、心智模型和行为变化。

我们建议把这些更新叠加起来的复杂度拆解成更小的步骤，以降低迁移难度。`app` 目录有意设计为与 `pages` 目录同时工作，以便逐页增量迁移。

- `app` 目录支持嵌套路由*和*布局。[了解更多](../../getting-started/layouts-and-pages.md)。
- 使用嵌套文件夹定义路由，用特殊的 `page.js` 文件让路由段可公开访问。[了解更多](#step-4-migrating-pages)。
- [特殊文件约定](../../api-reference/file-conventions.md)用于为每个路由段创建 UI。最常见的特殊文件是 `page.js` 和 `layout.js`。
  - 用 `page.js` 定义某个路由独有的 UI。
  - 用 `layout.js` 定义在多个路由之间共享的 UI。
  - 特殊文件可以使用 `.js`、`.jsx` 或 `.tsx` 扩展名。
- 你可以把其他文件（如组件、样式、测试等）与路由放在一起，存放在 `app` 目录中。[了解更多](https://nextjs.org/docs/app)。
- `getServerSideProps` 和 `getStaticProps` 这类数据获取函数已被 `app` 中的[新 API](../../getting-started/fetching-data.md)取代。`getStaticPaths` 已被 [`generateStaticParams`](../../api-reference/functions/generate-static-params.md)取代。
- `pages/_app.js` 和 `pages/_document.js` 已被单个 `app/layout.js` 根布局取代。[了解更多](../../api-reference/file-conventions/layout.md#root-layout)。
- `pages/_error.js` 已被粒度更细的 `error.js` 特殊文件取代。[了解更多](../../getting-started/error-handling.md)。
- `pages/404.js` 已被 [`not-found.js`](../../api-reference/file-conventions/not-found.md) 文件取代。
- `pages/api/*` API 路由已被 [`route.js`](../../api-reference/file-conventions/route.md)（路由处理器）特殊文件取代。

### 第 1 步：创建 `app` 目录

更新到最新的 Next.js 版本（需要 13.4 或更高版本）：

**pnpm**

```bash
pnpm add next@latest
```

**npm**

```bash
npm install next@latest
```

**yarn**

```bash
yarn add next@latest
```

**bun**

```bash
bun add next@latest
```

然后，在项目根目录（或 `src/` 目录）创建新的 `app` 目录。

### 第 2 步：创建根布局

在 `app` 目录中创建新的 `app/layout.tsx` 文件。这是一个[根布局](../../api-reference/file-conventions/layout.md#root-layout)，将应用于 `app` 内的所有路由。

**TypeScript**

```tsx title="app/layout.tsx" 
export default function RootLayout({
  // Layouts must accept a children prop.
  // This will be populated with nested layouts or pages
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}
```

**JavaScript**

```jsx title="app/layout.js" 
export default function RootLayout({
  // Layouts must accept a children prop.
  // This will be populated with nested layouts or pages
  children,
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}
```

- `app` 目录**必须**包含一个根布局。
- 根布局必须定义 `<html>` 和 `<body>` 标签，因为 Next.js 不会自动创建它们
- 根布局取代 `pages/_app.tsx` 和 `pages/_document.tsx` 文件。
- 布局文件可以使用 `.js`、`.jsx` 或 `.tsx` 扩展名。

要管理 `<head>` HTML 元素，你可以使用[内置的 SEO 支持](../../getting-started/metadata-and-og-images.md)：

**TypeScript**

```tsx title="app/layout.tsx" 
import type { Metadata } from 'next'

export const metadata: Metadata = {
  title: 'Home',
  description: 'Welcome to Next.js',
}
```

**JavaScript**

```jsx title="app/layout.js" 
export const metadata = {
  title: 'Home',
  description: 'Welcome to Next.js',
}
```

#### 迁移 `_document.js` 和 `_app.js`

如果你已有 `_app` 或 `_document` 文件，可以把其内容（例如全局样式）复制到根布局（`app/layout.tsx`）。`app/layout.tsx` 中的样式*不会*应用于 `pages/*`。迁移期间你应保留 `_app`/`_document`，以免 `pages/*` 路由出错。完全迁移后，你就可以安全地删除它们。

如果你使用了任何 React Context 提供者，它们需要被移到[客户端组件](../../getting-started/server-and-client-components.md)中。

#### 把 `getLayout()` 模式迁移到布局（可选）

Next.js 曾推荐给页面组件[添加一个属性](https://nextjs.org/docs/pages/building-your-application/routing/pages-and-layouts#layout-pattern)，以在 `pages` 目录中实现按页面布局。这种模式可以在 `app` 目录中用对[嵌套布局](../../api-reference/file-conventions/layout.md)的原生支持来替代。

**查看修改前后的示例**

**修改前**

```jsx title="components/DashboardLayout.js"
export default function DashboardLayout({ children }) {
  return (
    <div>
      <h2>My Dashboard</h2>
      {children}
    </div>
  )
}
```

```jsx title="pages/dashboard/index.js"
import DashboardLayout from '../components/DashboardLayout'

export default function Page() {
  return <p>My Page</p>
}

Page.getLayout = function getLayout(page) {
  return <DashboardLayout>{page}</DashboardLayout>
}
```

**修改后**

- 从 `pages/dashboard/index.js` 中移除 `Page.getLayout` 属性，并按[迁移页面的步骤](#step-4-migrating-pages)迁移到 `app` 目录。

  ```jsx title="app/dashboard/page.js"
  export default function Page() {
    return <p>My Page</p>
  }
  ```

- 把 `DashboardLayout` 的内容移到新的[客户端组件](../../getting-started/server-and-client-components.md)中，以保留 `pages` 目录的行为。

  ```jsx title="app/dashboard/DashboardLayout.js"
  'use client' // this directive should be at top of the file, before any imports.

  // This is a Client Component
  export default function DashboardLayout({ children }) {
    return (
      <div>
        <h2>My Dashboard</h2>
        {children}
      </div>
    )
  }
  ```

- 把 `DashboardLayout` 导入到 `app` 目录中新的 `layout.js` 文件里。

  ```jsx title="app/dashboard/layout.js"
  import DashboardLayout from './DashboardLayout'

  // This is a Server Component
  export default function Layout({ children }) {
    return <DashboardLayout>{children}</DashboardLayout>
  }
  ```

- 你可以逐步把 `DashboardLayout.js`（客户端组件）中非交互的部分移入 `layout.js`（服务器组件），以减少发送到客户端的组件 JavaScript 体积。

### 第 3 步：迁移 `next/head`

在 `pages` 目录中，使用 `next/head` React 组件管理 `title` 和 `meta` 等 `<head>` HTML 元素。在 `app` 目录中，`next/head` 已被新的[内置 SEO 支持](../../getting-started/metadata-and-og-images.md)取代。

**修改前：**

**TypeScript**

```tsx title="pages/index.tsx" 
import Head from 'next/head'

export default function Page() {
  return (
    <>
      <Head>
        <title>My page title</title>
      </Head>
    </>
  )
}
```

**JavaScript**

```jsx title="pages/index.js" 
import Head from 'next/head'

export default function Page() {
  return (
    <>
      <Head>
        <title>My page title</title>
      </Head>
    </>
  )
}
```

**修改后：**

**TypeScript**

```tsx title="app/page.tsx" 
import type { Metadata } from 'next'

export const metadata: Metadata = {
  title: 'My Page Title',
}

export default function Page() {
  return '...'
}
```

**JavaScript**

```jsx title="app/page.js" 
export const metadata = {
  title: 'My Page Title',
}

export default function Page() {
  return '...'
}
```

[查看所有元数据选项](../../api-reference/functions/generate-metadata.md)。

### 第 4 步：迁移页面

- [`app` 目录](https://nextjs.org/docs/app)中的页面默认是[服务器组件](../../getting-started/server-and-client-components.md)。这与 `pages` 目录不同，那里的页面是[客户端组件](../../getting-started/server-and-client-components.md)。
- `app` 中的[数据获取](../../getting-started/fetching-data.md)方式已改变。`getServerSideProps`、`getStaticProps` 和 `getInitialProps` 已被更简单的 API 取代。
- `app` 目录使用嵌套文件夹定义路由，用特殊的 `page.js` 文件让路由段可公开访问。
- | `pages` 目录      | `app` 目录            | 路由           |
  | ----------------- | --------------------- | -------------- |
  | `index.js`        | `page.js`             | `/`            |
  | `about.js`        | `about/page.js`       | `/about`       |
  | `blog/[slug].js`  | `blog/[slug]/page.js` | `/blog/post-1` |

我们建议把单个页面的迁移拆解为两个主要步骤：

- 第 1 步：把默认导出的页面组件移入新的客户端组件。
- 第 2 步：把新的客户端组件导入到 `app` 目录中新的 `page.js` 文件。

> **Good to know:**
>
> 这是最简单的迁移路径，因为它的行为与 `pages` 目录最为接近。

**第 1 步：创建新的客户端组件**

- 在 `app` 目录中创建一个新的独立文件（即 `app/home-page.tsx` 或类似文件），导出一个客户端组件。要定义客户端组件，请在文件顶部（任何导入之前）添加 `'use client'` 指令。
  - 与 Pages Router 类似，有一个[优化步骤](../../getting-started/server-and-client-components.md#on-the-client-first-load)，会在初始页面加载时把客户端组件预渲染为静态 HTML。
- 把默认导出的页面组件从 `pages/index.js` 移到 `app/home-page.tsx`。

**TypeScript**

```tsx title="app/home-page.tsx" 
'use client'

// This is a Client Component (same as components in the `pages` directory)
// It receives data as props, has access to state and effects, and is
// prerendered on the server during the initial page load.
export default function HomePage({ recentPosts }) {
  return (
    <div>
      {recentPosts.map((post) => (
        <div key={post.id}>{post.title}</div>
      ))}
    </div>
  )
}
```

**JavaScript**

```jsx title="app/home-page.js" 
'use client'

// This is a Client Component. It receives data as props and
// has access to state and effects just like Page components
// in the `pages` directory.
export default function HomePage({ recentPosts }) {
  return (
    <div>
      {recentPosts.map((post) => (
        <div key={post.id}>{post.title}</div>
      ))}
    </div>
  )
}
```

**第 2 步：创建新页面**

- 在 `app` 目录中创建新的 `app/page.tsx` 文件。默认情况下这是一个服务器组件。

- 把 `home-page.tsx` 客户端组件导入到该页面中。

- 如果你之前在 `pages/index.js` 中获取数据，请使用新的[数据获取 API](../../getting-started/fetching-data.md)把数据获取逻辑直接移入服务器组件。更多细节参见[数据获取升级指南](#step-6-migrating-data-fetching-methods)。

  **TypeScript**

  ```tsx title="app/page.tsx" 
  // Import your Client Component
  import HomePage from './home-page'

  async function getPosts() {
    const res = await fetch('https://...')
    const posts = await res.json()
    return posts
  }

  export default async function Page() {
    // Fetch data directly in a Server Component
    const recentPosts = await getPosts()
    // Forward fetched data to your Client Component
    return <HomePage recentPosts={recentPosts} />
  }
  ```

  **JavaScript**

  ```jsx title="app/page.js" 
  // Import your Client Component
  import HomePage from './home-page'

  async function getPosts() {
    const res = await fetch('https://...')
    const posts = await res.json()
    return posts
  }

  export default async function Page() {
    // Fetch data directly in a Server Component
    const recentPosts = await getPosts()
    // Forward fetched data to your Client Component
    return <HomePage recentPosts={recentPosts} />
  }
  ```

- 如果你之前的页面使用了 `useRouter`，需要更新为新的路由 hook。[了解更多](../../api-reference/functions/use-router.md)。

- 启动开发服务器并访问 [`http://localhost:3000`](http://localhost:3000)。你应该会看到现有的索引路由，现在已通过 app 目录提供。

### 第 5 步：迁移路由 hook

为支持 `app` 目录中的新行为，新增了一个路由器。

在 `app` 中，你应使用从 `next/navigation` 导入的三个新 hook：[`useRouter()`](../../api-reference/functions/use-router.md)、[`usePathname()`](../../api-reference/functions/use-pathname.md) 和 [`useSearchParams()`](../../api-reference/functions/use-search-params.md)。

- 新的 `useRouter` hook 从 `next/navigation` 导入，行为与 `pages` 中从 `next/router` 导入的 `useRouter` hook 不同。
  - [从 `next/router` 导入的 `useRouter` hook](https://nextjs.org/docs/pages/api-reference/functions/use-router)在 `app` 目录中不受支持，但仍可继续在 `pages` 目录中使用。
- 新的 `useRouter` 不返回 `pathname` 字符串。请改用单独的 `usePathname` hook。
- 新的 `useRouter` 不返回 `query` 对象。搜索参数和动态路由参数现在是分开的。请改用 `useSearchParams` 和 `useParams` hook。
- 你可以把 `useSearchParams` 和 `usePathname` 结合使用来监听页面变化。更多细节参见[路由事件](../../api-reference/functions/use-router.md#router-events)部分。
- 这些新 hook 仅在客户端组件中受支持，不能在服务器组件中使用。

**TypeScript**

```tsx title="app/example-client-component.tsx" 
'use client'

import { useRouter, usePathname, useSearchParams } from 'next/navigation'

export default function ExampleClientComponent() {
  const router = useRouter()
  const pathname = usePathname()
  const searchParams = useSearchParams()

  // ...
}
```

**JavaScript**

```jsx title="app/example-client-component.js" 
'use client'

import { useRouter, usePathname, useSearchParams } from 'next/navigation'

export default function ExampleClientComponent() {
  const router = useRouter()
  const pathname = usePathname()
  const searchParams = useSearchParams()

  // ...
}
```

此外，新的 `useRouter` hook 还有以下变化：

- `isFallback` 已被移除，因为 `fallback` [已被替代](#replacing-fallback)。
- `locale`、`locales`、`defaultLocale`、`domainLocales` 值已被移除，因为 `app` 目录中不再需要 Next.js 的内置 i18n 功能。[了解更多关于 i18n](../internationalization.md)的内容。
- `basePath` 已被移除。替代方案不会成为 `useRouter` 的一部分，目前尚未实现。
- `asPath` 已被移除，因为新路由器中移除了 `as` 的概念。
- `isReady` 已被移除，因为不再需要它。在[预渲染](../../glossary.md#prerendering)期间，任何使用 [`useSearchParams()`](../../api-reference/functions/use-search-params.md) hook 的组件都会跳过预渲染步骤，改为在运行时于客户端渲染。
- `route` 已被移除。`usePathname` 或 `useSelectedLayoutSegments()` 提供了替代方案。
- `router.push()` 和 `router.replace()` 不再返回 Promise。它们会把路由变更作为 React Transition 排队，并立即返回。要显示待处理状态，请在 [`useTransition`](https://react.dev/reference/react/useTransition) 返回的 `startTransition` 中调用它们，并读取 `isPending`。示例参见[带待处理反馈的筛选](../interactive-apps.md#step-3-filter-with-pending-feedback)。

[查看 `useRouter()` API 参考](../../api-reference/functions/use-router.md)。

#### 在 `pages` 和 `app` 之间共享组件

要让组件在 `pages` 和 `app` 路由器之间保持兼容，请参考[来自 `next/compat/router` 的 `useRouter` hook](https://nextjs.org/docs/pages/api-reference/functions/use-router#the-nextcompatrouter-export)。
这是 `pages` 目录中的 `useRouter` hook，但意图是在路由器之间共享组件时使用。一旦你准备只在 `app` 路由器中使用，请更新为新的[来自 `next/navigation` 的 `useRouter`](../../api-reference/functions/use-router.md)。

### 第 6 步：迁移数据获取方法

`pages` 目录使用 `getServerSideProps` 和 `getStaticProps` 为页面获取数据。在 `app` 目录内，这些以前的数据获取函数已被一个基于 `fetch()` 和 `async` React 服务器组件的[更简单的 API](../../getting-started/fetching-data.md)取代。

**TypeScript**

```tsx title="app/page.tsx" 
export default async function Page() {
  // Opt into the Next.js Data Cache for this request.
  // The cached response can be reused across requests and revalidated on demand.
  // Similar to `getStaticProps`.
  const cachedData = await fetch('https://...', { cache: 'force-cache' })

  // Opt out of caching for this request.
  // Next.js fetches this from the data source on every request.
  // This is the default fetch behavior.
  // Similar to `getServerSideProps`.
  const uncachedData = await fetch('https://...', { cache: 'no-store' })

  // Cache this request, but revalidate it at most every 10 seconds.
  // Similar to `getStaticProps` with the `revalidate` option.
  const revalidatedData = await fetch('https://...', {
    next: { revalidate: 10 },
  })

  return <div>...</div>
}
```

**JavaScript**

```jsx title="app/page.js" 
export default async function Page() {
  // Opt into the Next.js Data Cache for this request.
  // The cached response can be reused across requests and revalidated on demand.
  // Similar to `getStaticProps`.
  const cachedData = await fetch('https://...', { cache: 'force-cache' })

  // Opt out of caching for this request.
  // Next.js fetches this from the data source on every request.
  // This is the default fetch behavior.
  // Similar to `getServerSideProps`.
  const uncachedData = await fetch('https://...', { cache: 'no-store' })

  // Cache this request, but revalidate it at most every 10 seconds.
  // Similar to `getStaticProps` with the `revalidate` option.
  const revalidatedData = await fetch('https://...', {
    next: { revalidate: 10 },
  })

  return <div>...</div>
}
```

#### 服务端渲染（`getServerSideProps`）

在 `pages` 目录中，`getServerSideProps` 用于在服务器上获取数据，并把 props 转发给文件中默认导出的 React 组件。页面的初始 HTML 由服务器预渲染，然后在浏览器中"水合"页面（使其可交互）。

```jsx title="pages/dashboard.js"
// `pages` directory

export async function getServerSideProps() {
  const res = await fetch(`https://...`)
  const projects = await res.json()

  return { props: { projects } }
}

export default function Dashboard({ projects }) {
  return (
    <ul>
      {projects.map((project) => (
        <li key={project.id}>{project.name}</li>
      ))}
    </ul>
  )
}
```

在 App Router 中，我们可以使用[服务器组件](../../getting-started/server-and-client-components.md)把数据获取与 React 组件放在一起。这样我们可以向客户端发送更少的 JavaScript，同时保留服务器渲染的 HTML。

通过把 `cache` 选项设为 `no-store`，我们可以表示获取的数据[永不缓存](../../getting-started/fetching-data.md)。这类似于 `pages` 目录中的 `getServerSideProps`。

**TypeScript**

```tsx title="app/dashboard/page.tsx" 
// `app` directory

// This function can be named anything
async function getProjects() {
  const res = await fetch(`https://...`, { cache: 'no-store' })
  const projects = await res.json()

  return projects
}

export default async function Dashboard() {
  const projects = await getProjects()

  return (
    <ul>
      {projects.map((project) => (
        <li key={project.id}>{project.name}</li>
      ))}
    </ul>
  )
}
```

**JavaScript**

```jsx title="app/dashboard/page.js" 
// `app` directory

// This function can be named anything
async function getProjects() {
  const res = await fetch(`https://...`, { cache: 'no-store' })
  const projects = await res.json()

  return projects
}

export default async function Dashboard() {
  const projects = await getProjects()

  return (
    <ul>
      {projects.map((project) => (
        <li key={project.id}>{project.name}</li>
      ))}
    </ul>
  )
}
```

#### 访问 Request 对象

在 `pages` 目录中，你可以基于 Node.js HTTP API 获取与请求相关的数据。

例如，你可以从 `getServerSideProps` 中获取 `req` 对象，并用它获取请求的 cookie 和 header。

```jsx title="pages/index.js"
// `pages` directory

export async function getServerSideProps({ req, query }) {
  const authHeader = req.getHeaders()['authorization'];
  const theme = req.cookies['theme'];

  return { props: { ... }}
}

export default function Page(props) {
  return ...
}
```

`app` 目录提供了新的只读函数来获取请求数据：

- [`headers`](../../api-reference/functions/headers.md)：基于 Web Headers API，可在[服务器组件](../../getting-started/server-and-client-components.md)内用于获取请求头。
- [`cookies`](../../api-reference/functions/cookies.md)：基于 Web Cookies API，可在[服务器组件](../../getting-started/server-and-client-components.md)内用于获取 cookie。

**TypeScript**

```tsx title="app/page.tsx" 
// `app` directory
import { cookies, headers } from 'next/headers'

async function getData() {
  const authHeader = (await headers()).get('authorization')

  return '...'
}

export default async function Page() {
  // You can use `cookies` or `headers` inside Server Components
  // directly or in your data fetching function
  const theme = (await cookies()).get('theme')
  const data = await getData()
  return '...'
}
```

**JavaScript**

```jsx title="app/page.js" 
// `app` directory
import { cookies, headers } from 'next/headers'

async function getData() {
  const authHeader = (await headers()).get('authorization')

  return '...'
}

export default async function Page() {
  // You can use `cookies` or `headers` inside Server Components
  // directly or in your data fetching function
  const theme = (await cookies()).get('theme')
  const data = await getData()
  return '...'
}
```

#### 静态站点生成（`getStaticProps`）

在 `pages` 目录中，`getStaticProps` 函数用于在构建时预渲染页面。该函数可用于从外部 API 或直接从数据库获取数据，并在构建期间生成页面时把这些数据传递给整个页面。

```jsx title="pages/index.js"
// `pages` directory

export async function getStaticProps() {
  const res = await fetch(`https://...`)
  const projects = await res.json()

  return { props: { projects } }
}

export default function Index({ projects }) {
  return projects.map((project) => <div>{project.name}</div>)
}
```

在 `app` 目录中，使用 [`fetch()`](../../api-reference/functions/fetch.md) 获取数据将默认使用 `cache: 'force-cache'`，这会缓存请求数据直到被手动失效。这类似于 `pages` 目录中的 `getStaticProps`。

```jsx title="app/page.js"
// `app` directory

// This function can be named anything
async function getProjects() {
  const res = await fetch(`https://...`)
  const projects = await res.json()

  return projects
}

export default async function Index() {
  const projects = await getProjects()

  return projects.map((project) => <div>{project.name}</div>)
}
```

#### 动态路径（`getStaticPaths`）

在 `pages` 目录中，`getStaticPaths` 函数用于定义应在构建时预渲染的动态路径。

```jsx title="pages/posts/[id].js"
// `pages` directory
import PostLayout from '@/components/post-layout'

export async function getStaticPaths() {
  return {
    paths: [{ params: { id: '1' } }, { params: { id: '2' } }],
  }
}

export async function getStaticProps({ params }) {
  const res = await fetch(`https://.../posts/${params.id}`)
  const post = await res.json()

  return { props: { post } }
}

export default function Post({ post }) {
  return <PostLayout post={post} />
}
```

在 `app` 目录中，`getStaticPaths` 已被 [`generateStaticParams`](../../api-reference/functions/generate-static-params.md)取代。

[`generateStaticParams`](../../api-reference/functions/generate-static-params.md)的行为与 `getStaticPaths` 类似，但提供了更简洁的 API 用于返回路由参数，并且可以在[布局](../../api-reference/file-conventions/layout.md)内使用。`generateStaticParams` 的返回结构是片段数组，而不是嵌套的 `param` 对象数组或已解析路径的字符串。

```jsx title="app/posts/[id]/page.js"
// `app` directory
import PostLayout from '@/components/post-layout'

export async function generateStaticParams() {
  return [{ id: '1' }, { id: '2' }]
}

async function getPost(params) {
  const res = await fetch(`https://.../posts/${(await params).id}`)
  const post = await res.json()

  return post
}

export default async function Post({ params }) {
  const post = await getPost(params)

  return <PostLayout post={post} />
}
```

对于 `app` 目录中的新模型来说，`generateStaticParams` 这个名称比 `getStaticPaths` 更合适。`get` 前缀被替换为更具描述性的 `generate`，由于 `getStaticProps` 和 `getServerSideProps` 已不再必要，它单独出现也更自然。`Paths` 后缀被替换为 `Params`，对于包含多个动态段的嵌套路由来说更贴切。

***

#### 替代 `fallback`

在 `pages` 目录中，`getStaticPaths` 返回的 `fallback` 属性用于定义页面在构建时未预渲染时的行为。该属性可设为 `true` 以在页面生成期间显示回退页面，设为 `false` 以显示 404 页面，或设为 `blocking` 以在请求时生成页面。

```jsx title="pages/posts/[id].js"
// `pages` directory

export async function getStaticPaths() {
  return {
    paths: [],
    fallback: 'blocking'
  };
}

export async function getStaticProps({ params }) {
  ...
}

export default function Post({ post }) {
  return ...
}
```

在 `app` 目录中，[`config.dynamicParams` 属性](../../api-reference/file-conventions/route-segment-config/dynamicParams.md)控制如何处理 [`generateStaticParams`](../../api-reference/functions/generate-static-params.md) 之外的参数：

- **`true`**：（默认）不在 `generateStaticParams` 中的动态段会按需生成。
- **`false`**：不在 `generateStaticParams` 中的动态段会返回 404。

这替代了 `pages` 目录中 `getStaticPaths` 的 `fallback: true | false | 'blocking'` 选项。`dynamicParams` 中不包含 `fallback: 'blocking'` 选项，因为在流式渲染下 `'blocking'` 与 `true` 的差别可以忽略。

```jsx title="app/posts/[id]/page.js"
// `app` directory

export const dynamicParams = true;

export async function generateStaticParams() {
  return [...]
}

async function getPost(params) {
  ...
}

export default async function Post({ params }) {
  const post = await getPost(params);

  return ...
}
```

当 [`dynamicParams`](../../api-reference/file-conventions/route-segment-config/dynamicParams.md) 设为 `true`（默认值）时，若请求一个尚未生成的路由段，它会被服务端渲染并缓存。

#### 增量静态再生成（带 `revalidate` 的 `getStaticProps`）

在 `pages` 目录中，`getStaticProps` 函数允许你添加 `revalidate` 字段，以在一定时间后自动重新生成页面。

```jsx title="pages/index.js"
// `pages` directory

export async function getStaticProps() {
  const res = await fetch(`https://.../posts`)
  const posts = await res.json()

  return {
    props: { posts },
    revalidate: 60,
  }
}

export default function Index({ posts }) {
  return (
    <Layout>
      <PostList posts={posts} />
    </Layout>
  )
}
```

在 `app` 目录中，使用 [`fetch()`](../../api-reference/functions/fetch.md) 获取数据可以使用 `revalidate`，它会把请求缓存指定的秒数。

```jsx title="app/page.js"
// `app` directory

async function getPosts() {
  const res = await fetch(`https://.../posts`, { next: { revalidate: 60 } })
  const data = await res.json()

  return data.posts
}

export default async function PostList() {
  const posts = await getPosts()

  return posts.map((post) => <div>{post.name}</div>)
}
```

#### API 路由

API 路由继续在 `pages/api` 目录中工作，无需任何更改。不过，在 `app` 目录中它们已被[路由处理器](../../api-reference/file-conventions/route.md)取代。

路由处理器允许你使用 Web 的 [Request](https://developer.mozilla.org/docs/Web/API/Request) 和 [Response](https://developer.mozilla.org/docs/Web/API/Response) API 为给定路由创建自定义请求处理器。

**TypeScript**

```ts title="app/api/route.ts" 
export async function GET(request: Request) {}
```

**JavaScript**

```js title="app/api/route.js" 
export async function GET(request) {}
```

> **Good to know:**
>
> 如果你以前用 API 路由从客户端调用外部 API，现在可以改用[服务器组件](../../getting-started/server-and-client-components.md)来安全地获取数据。进一步了解[数据获取](../../getting-started/fetching-data.md)。

#### 单页应用

如果你同时还在从单页应用（SPA）迁移到 Next.js，请参阅我们的[文档](../single-page-applications.md)了解更多。

### 第 7 步：样式

在 `pages` 目录中，全局样式表只能放在 `pages/_app.js` 中。使用 `app` 目录时，这一限制已取消。全局样式可以添加到任何布局、页面或组件中。

- [CSS Modules](../../getting-started/css.md#css-modules)
- [Tailwind CSS](../../getting-started/css.md#tailwind-css)
- [全局样式](../../getting-started/css.md#global-css)
- [CSS-in-JS](../css-in-js.md)
- [外部样式表](../../getting-started/css.md#external-stylesheets)
- [Sass](../sass.md)

#### Tailwind CSS

如果你使用 Tailwind CSS，需要把 `app` 目录添加到 `tailwind.config.js` 文件中：

```js title="tailwind.config.js"
module.exports = {
  content: [
    './app/**/*.{js,ts,jsx,tsx,mdx}', // <-- Add this line
    './pages/**/*.{js,ts,jsx,tsx,mdx}',
    './components/**/*.{js,ts,jsx,tsx,mdx}',
  ],
}
```

你还需要在 `app/layout.js` 文件中导入全局样式：

```jsx title="app/layout.js"
import '../styles/globals.css'

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}
```

进一步了解[使用 Tailwind CSS 设置样式](../../getting-started/css.md#tailwind-css)

## 同时使用 App Router 与 Pages Router

在不同 Next.js 路由器提供的路由之间导航时，会发生硬导航。使用 `next/link` 的自动链接预取不会跨路由器预取。

作为替代，你可以[优化导航](https://vercel.com/guides/optimizing-hard-navigations)，在 App Router 与 Pages Router 之间保留预取和快速的页面过渡。[了解更多](https://vercel.com/guides/optimizing-hard-navigations)。

## Codemod

Next.js 提供了 Codemod 转换，帮助你在某项功能被弃用时升级代码库。更多信息参见 [Codemod](../upgrading/codemods.md)。
