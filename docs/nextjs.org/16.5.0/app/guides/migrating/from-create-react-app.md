---
source_url: https://nextjs.org/docs/app/guides/migrating/from-create-react-app
source_hash: sha256:b68ee8e6e0100ba08a23120f434935e04656e91231455c2a072843eafc52656c
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何从 Create React App 迁移到 Next.js

本指南将帮助你把你现有的 Create React App（CRA）站点迁移到 Next.js。

## 为什么要切换？

你可能有多种理由想要从 Create React App 切换到 Next.js：

### 初始页面加载时间慢

Create React App 使用纯客户端渲染。仅限客户端的应用（也称为[单页应用（SPA）](../single-page-applications.md)）往往会遇到初始页面加载时间慢的问题。原因有几点：

1. 浏览器必须等待 React 代码和整个应用打包产物下载并运行完毕，你的代码才能发送请求去加载数据。
2. 你的应用代码会随着每个新功能和依赖的增加而增长。

### 没有自动代码分割

前面提到的加载时间慢的问题，可以在一定程度上通过代码分割来缓解。不过，如果你尝试手动做代码分割，可能会无意中引入网络瀑布。Next.js 在其路由器和构建流水线中内置了自动代码分割和 tree-shaking。

### 网络瀑布

性能不佳的一个常见原因是应用以串行方式发起客户端-服务器请求来获取数据。[SPA](../single-page-applications.md) 中一种数据获取模式是先渲染占位内容，等组件挂载后再获取数据。不幸的是，子组件只有在父组件加载完自己的数据之后才能开始获取数据，从而形成请求的"瀑布"。

虽然 Next.js 支持客户端数据获取，但它也允许你把数据获取转移到服务器端。这通常可以彻底消除客户端-服务器的瀑布。

### 快速且可控的加载状态

借助[通过 React Suspense 进行流式渲染](../../getting-started/linking-and-navigating.md#streaming)的内置支持，你可以定义 UI 的哪些部分先加载、以什么顺序加载，而不会产生网络瀑布。

这让你能够构建加载更快的页面，并消除[布局偏移](https://vercel.com/blog/how-core-web-vitals-affect-seo)。

### 选择数据获取策略

根据你的需求，Next.js 允许你以页面或组件为单位选择数据获取策略。例如，你可以从 CMS 获取数据并在构建时渲染博客文章（SSG）以获得快速加载，或者在需要时在请求时获取数据（SSR）。

### 代理

[Next.js 代理](../../api-reference/file-conventions/proxy.md)允许你在请求完成之前在服务器上运行代码。例如，对于仅限已认证用户的页面，你可以在代理中把用户重定向到登录页，从而避免闪现未认证的内容。你也可以用它实现 A/B 测试、实验和[国际化](../internationalization.md)等功能。

### 内置优化

[图片](../../api-reference/components/image.md)、[字体](../../api-reference/components/font.md)和[第三方脚本](../scripts.md)往往对应用性能有很大影响。Next.js 内置了会为你自动优化这些内容的专用组件和 API。

## 迁移步骤

我们的目标是尽快得到一个可运行的 Next.js 应用，以便你随后逐步采用 Next.js 的功能。一开始，我们会把你的应用视为纯客户端应用（[SPA](../single-page-applications.md)），暂不立即替换现有路由器。这可以减少复杂度和合并冲突。

> **Note:**
>
> 如果你使用了高级的 CRA 配置，例如 `package.json` 中自定义的 `homepage` 字段、自定义 service worker，或特定的 Babel/webpack 调整，请参阅本指南末尾的**其他注意事项**部分，了解在 Next.js 中复刻或适配这些功能的方法。

### 第 1 步：安装 Next.js 依赖

在你现有的项目中安装 Next.js：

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

### 第 2 步：创建 Next.js 配置文件

在项目根目录（与 `package.json` 同级）创建 `next.config.ts`。该文件存放你的 [Next.js 配置选项](../../api-reference/config/next-config-js.md)。

```ts title="next.config.ts"
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  output: 'export', // Outputs a Single-Page Application (SPA)
  distDir: 'build', // Changes the build output directory to `build`
}

export default nextConfig
```

> **Note:**
>
> 使用 `output: 'export'` 意味着你在做静态导出。你将**无法**使用 SSR 或 API 等服务端功能。你可以删除这一行来利用 Next.js 的服务端功能。

### 第 3 步：创建根布局

Next.js 的 [App Router](https://nextjs.org/docs/app) 应用必须包含一个[根布局](../../api-reference/file-conventions/layout.md#root-layout)文件，它是一个 [React 服务器组件](../../getting-started/server-and-client-components.md)，会包裹你的所有页面。

在 CRA 应用中，与根布局文件最接近的对应物是 `public/index.html`，它包含你的 `<html>`、`<head>` 和 `<body>` 标签。

1. 在 `src` 文件夹中创建一个新的 `app` 目录（如果你更喜欢把 `app` 放在根目录，也可以放在项目根目录）。
2. 在 `app` 目录中创建 `layout.tsx`（或 `layout.js`）文件：

**TypeScript**

```tsx title="app/layout.tsx" 
export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return '...'
}
```

**JavaScript**

```jsx title="app/layout.js" 
export default function RootLayout({ children }) {
  return '...'
}
```

现在把旧的 `index.html` 的内容复制到这个 `<RootLayout>` 组件中。把 `body div#root`（以及 `body noscript`）替换为 `<div id="root">{children}</div>`。

**TypeScript**

```tsx title="app/layout.tsx" 
export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <head>
        <meta charSet="UTF-8" />
        <link rel="icon" href="%PUBLIC_URL%/favicon.ico" />
        <meta name="viewport" content="width=device-width, initial-scale=1" />
        <title>React App</title>
        <meta name="description" content="Web site created..." />
      </head>
      <body>
        <div id="root">{children}</div>
      </body>
    </html>
  )
}
```

**JavaScript**

```jsx title="app/layout.js" 
export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <head>
        <meta charset="UTF-8" />
        <link rel="icon" href="%PUBLIC_URL%/favicon.ico" />
        <meta name="viewport" content="width=device-width, initial-scale=1" />
        <title>React App</title>
        <meta name="description" content="Web site created..." />
      </head>
      <body>
        <div id="root">{children}</div>
      </body>
    </html>
  )
}
```

> **Good to know:**
>
> 默认情况下，Next.js 会忽略 CRA 的 `public/manifest.json`、额外的图标以及[测试配置](../testing.md)。如果你需要这些，Next.js 的 [Metadata API](../../getting-started/metadata-and-og-images.md) 和[测试](../testing.md)设置都提供了支持。

### 第 4 步：元数据

Next.js 会自动包含 `<meta charset="UTF-8" />` 和 `<meta name="viewport" content="width=device-width, initial-scale=1" />` 标签，因此你可以把它们从 `<head>` 中移除：

**TypeScript**

```tsx title="app/layout.tsx" 
export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <head>
        <link rel="icon" href="%PUBLIC_URL%/favicon.ico" />
        <title>React App</title>
        <meta name="description" content="Web site created..." />
      </head>
      <body>
        <div id="root">{children}</div>
      </body>
    </html>
  )
}
```

**JavaScript**

```jsx title="app/layout.js" 
export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <head>
        <link rel="icon" href="%PUBLIC_URL%/favicon.ico" />
        <title>React App</title>
        <meta name="description" content="Web site created..." />
      </head>
      <body>
        <div id="root">{children}</div>
      </body>
    </html>
  )
}
```

任何[元数据文件](../../getting-started/metadata-and-og-images.md#file-based-metadata)，例如 `favicon.ico`、`icon.png`、`robots.txt`，只要放在 `app` 目录的顶层，就会被自动添加到应用的 `<head>` 标签中。在把[所有受支持的文件](../../getting-started/metadata-and-og-images.md#file-based-metadata)移动到 `app` 目录之后，你可以安全地删除它们的 `<link>` 标签：

**TypeScript**

```tsx title="app/layout.tsx" 
export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <head>
        <title>React App</title>
        <meta name="description" content="Web site created..." />
      </head>
      <body>
        <div id="root">{children}</div>
      </body>
    </html>
  )
}
```

**JavaScript**

```jsx title="app/layout.js" 
export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <head>
        <title>React App</title>
        <meta name="description" content="Web site created..." />
      </head>
      <body>
        <div id="root">{children}</div>
      </body>
    </html>
  )
}
```

最后，Next.js 可以用 [Metadata API](../../getting-started/metadata-and-og-images.md) 管理你剩余的 `<head>` 标签。把你最后的元数据信息移到一个导出的 [`metadata` 对象](../../api-reference/functions/generate-metadata.md#metadata-object)中：

**TypeScript**

```tsx title="app/layout.tsx" 
import type { Metadata } from 'next'

export const metadata: Metadata = {
  title: 'React App',
  description: 'Web site created with Next.js.',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body>
        <div id="root">{children}</div>
      </body>
    </html>
  )
}
```

**JavaScript**

```jsx title="app/layout.js" 
export const metadata = {
  title: 'React App',
  description: 'Web site created with Next.js.',
}

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>
        <div id="root">{children}</div>
      </body>
    </html>
  )
}
```

完成上述更改后，你就从在 `index.html` 中声明一切，转向使用框架内置的 Next.js 基于约定的方式（[Metadata API](../../getting-started/metadata-and-og-images.md)）。这种方式让你能更轻松地改进页面的 SEO 和 Web 可分享性。

### 第 5 步：样式

与 CRA 一样，Next.js 开箱即支持 [CSS Modules](../../getting-started/css.md#css-modules)。它还支持[全局 CSS 导入](../../getting-started/css.md#global-css)。

如果你有全局 CSS 文件，把它导入到 `app/layout.tsx`：

```tsx title="app/layout.tsx" 
import '../index.css'

export const metadata = {
  title: 'React App',
  description: 'Web site created with Next.js.',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body>
        <div id="root">{children}</div>
      </body>
    </html>
  )
}
```

如果你使用 Tailwind CSS，参见我们的[安装文档](../../getting-started/css.md#tailwind-css)。

### 第 6 步：创建入口页面

Create React App 使用 `src/index.tsx`（或 `index.js`）作为入口。在 Next.js（App Router）中，`app` 目录内的每个文件夹对应一个路由，每个文件夹都应有一个 `page.tsx`。

由于我们暂时想把应用保持为 SPA 并拦截**所有**路由，我们将使用[可选捕获所有路由](../../api-reference/file-conventions/dynamic-routes.md#optional-catch-all-segments)。

1. **在 `app` 中创建 `[[...slug]]` 目录。**

```bash
app
 ┣ [[...slug]]
 ┃ ┗ page.tsx
 ┣ layout.tsx
```

2. **在 `page.tsx` 中添加以下内容**：

**TypeScript**

```tsx title="app/[[...slug]]/page.tsx" 
export function generateStaticParams() {
  return [{ slug: [''] }]
}

export default function Page() {
  return '...' // We'll update this
}
```

**JavaScript**

```jsx title="app/[[...slug]]/page.js" 
export function generateStaticParams() {
  return [{ slug: [''] }]
}

export default function Page() {
  return '...' // We'll update this
}
```

这会告诉 Next.js 为空 slug（`/`）生成单个路由，从而有效地把**所有**路由映射到同一个页面。该页面是一个[服务器组件](../../getting-started/server-and-client-components.md)，会被预渲染为静态 HTML。

### 第 7 步：添加仅客户端的入口

接下来，我们会把 CRA 的根 App 组件嵌入到一个[客户端组件](../../getting-started/server-and-client-components.md)中，让所有逻辑都留在客户端。如果这是你第一次使用 Next.js，值得了解的是，客户端组件（默认）仍然会在服务器上预渲染。你可以把它们理解为额外具备运行客户端 JavaScript 的能力。

在 `app/[[...slug]]/` 中创建 `client.tsx`（或 `client.js`）：

**TypeScript**

```tsx title="app/[[...slug]]/client.tsx" 
'use client'

import dynamic from 'next/dynamic'

const App = dynamic(() => import('../../App'), { ssr: false })

export function ClientOnly() {
  return <App />
}
```

**JavaScript**

```jsx title="app/[[...slug]]/client.js" 
'use client'

import dynamic from 'next/dynamic'

const App = dynamic(() => import('../../App'), { ssr: false })

export function ClientOnly() {
  return <App />
}
```

- `'use client'` 指令让该文件成为**客户端组件**。
- 带有 `ssr: false` 的 `dynamic` 导入会为 `<App />` 组件禁用服务端渲染，使其真正仅限客户端（SPA）。

现在更新 `page.tsx`（或 `page.js`）以使用新组件：

**TypeScript**

```tsx title="app/[[...slug]]/page.tsx" 
import { ClientOnly } from './client'

export function generateStaticParams() {
  return [{ slug: [''] }]
}

export default function Page() {
  return <ClientOnly />
}
```

**JavaScript**

```jsx title="app/[[...slug]]/page.js" 
import { ClientOnly } from './client'

export function generateStaticParams() {
  return [{ slug: [''] }]
}

export default function Page() {
  return <ClientOnly />
}
```

### 第 8 步：更新静态图片导入

在 CRA 中，导入图片文件会返回其公共 URL 字符串：

```tsx
import image from './img.png'

export default function App() {
  return <img src={image} />
}
```

在 Next.js 中，静态图片导入返回一个对象。这个对象可以直接用于 Next.js 的 [`<Image>` 组件](../../api-reference/components/image.md)，也可以把该对象的 `src` 属性用于你现有的 `<img>` 标签。

`<Image>` 组件还有一个额外好处：[自动图片优化](../../api-reference/components/image.md)。`<Image>` 组件会根据图片尺寸自动设置生成的 `<img>` 的 `width` 和 `height` 属性。这可以防止图片加载时的布局偏移。不过，如果你的应用中某些图片只设置了其中一个维度的样式，而另一个维度未设为 `auto`，这可能会引发问题。当未设为 `auto` 时，该维度会默认取 `<img>` 的维度属性值，这可能导致图片看起来变形。

保留 `<img>` 标签可以减少应用中的改动量，并避免上述问题。之后你可以选择迁移到 `<Image>` 组件，通过[配置加载器](../../api-reference/components/image.md#loader)享受图片优化，或改用默认的 Next.js 服务器，它带有自动图片优化。

**把从 `/public` 导入的图片的绝对导入路径改为相对导入：**

```tsx
// Before
import logo from '/logo.png'

// After
import logo from '../public/logo.png'
```

**把图片的 `src` 属性而不是整个图片对象传给你的 `<img>` 标签：**

```tsx
// Before
<img src={logo} />

// After
<img src={logo.src} />
```

另一种做法是根据文件名引用图片资源的公共 URL。例如，`public/logo.png` 会在 `/logo.png` 提供该图片，这就是 `src` 的值。

> **Warning:**
>
> 如果你使用 TypeScript，访问 `src` 属性时可能会遇到类型错误。要解决它们，你需要把 `next-env.d.ts` 添加到 `tsconfig.json` 文件的 [`include` 数组](https://www.typescriptlang.org/tsconfig#include)中。在第 9 步运行应用时，Next.js 会自动生成该文件。

### 第 9 步：迁移环境变量

Next.js 支持[环境变量](../environment-variables.md)，用法与 CRA 类似，但**要求**任何要在浏览器中暴露的变量都带 `NEXT_PUBLIC_` 前缀。

主要区别在于在客户端暴露环境变量时使用的前缀。把所有带 `REACT_APP_` 前缀的环境变量改为 `NEXT_PUBLIC_`。

### 第 10 步：更新 `package.json` 中的脚本

更新 `package.json` 的 scripts 以使用 Next.js 命令。同时，把 `.next` 和 `next-env.d.ts` 添加到 `.gitignore`：

```json title="package.json"
{
  "scripts": {
    "dev": "next dev",
    "build": "next build",
    "start": "npx serve@latest ./build"
  }
}
```

```txt title=".gitignore"
# ...
.next
next-env.d.ts
```

现在可以运行：

**pnpm**

```bash
pnpm dev
```

**npm**

```bash
npm run dev
```

**yarn**

```bash
yarn dev
```

**bun**

```bash
bun dev
```

打开 [http://localhost:3000](http://localhost:3000)。你应该会看到应用已经在 Next.js 上运行（SPA 模式）。

### 第 11 步：清理

现在你可以移除 Create React App 专有的产物：

- `public/index.html`
- `src/index.tsx`
- `src/react-app-env.d.ts`
- `reportWebVitals` 相关设置
- `react-scripts` 依赖（从 `package.json` 中卸载）

## 其他注意事项

### 在 CRA 中使用自定义 `homepage`

如果你在 CRA 的 `package.json` 中使用了 `homepage` 字段，把应用部署在特定子路径下，可以在 Next.js 中通过 `next.config.ts` 的 [`basePath` 配置](../../api-reference/config/next-config-js/basePath.md)复刻：

```ts title="next.config.ts"
import { NextConfig } from 'next'

const nextConfig: NextConfig = {
  basePath: '/my-subpath',
  // ...
}

export default nextConfig
```

### 处理自定义 `Service Worker`

如果你使用了 CRA 的 service worker（例如 `create-react-app` 中的 `serviceWorker.js`），可以用以下语法注册这个 service worker：

```ts
await navigator.serviceWorker.register(new URL('../serviceWorker.js', import.meta.url), ...)
```

进一步了解如何用 Next.js 创建[渐进式 Web 应用（PWA）](../progressive-web-apps.md)。

### 代理 API 请求

如果你的 CRA 应用使用 `package.json` 中的 `proxy` 字段把请求转发到后端服务器，可以在 `next.config.ts` 中通过 [Next.js 重写](../../api-reference/config/next-config-js/rewrites.md)复刻：

```ts title="next.config.ts"
import { NextConfig } from 'next'

const nextConfig: NextConfig = {
  async rewrites() {
    return [
      {
        source: '/api/:path*',
        destination: 'https://your-backend.com/:path*',
      },
    ]
  },
}
```

### 自定义 Webpack

如果你在 CRA 中有自定义的 webpack 或 Babel 配置，可以在 `next.config.ts` 中扩展 Next.js 的配置：

```ts title="next.config.ts"
import { NextConfig } from 'next'

const nextConfig: NextConfig = {
  webpack: (config, { isServer }) => {
    // Modify the webpack config here
    return config
  },
}

export default nextConfig
```

> **Note:**
>
> 这需要改用 Webpack，即在 `dev` 脚本中添加 `--webpack`。

### TypeScript 设置

如果你有 `tsconfig.json`，Next.js 会自动配置 TypeScript。请确保 `next-env.d.ts` 列在 `tsconfig.json` 的 `include` 数组中：

```json
{
  "include": ["next-env.d.ts", "app/**/*", "src/**/*"]
}
```

## 打包器兼容性

Create React App 使用 webpack 进行打包。Next.js 现在默认使用 [Turbopack](../../api-reference/config/next-config-js/turbopack.md)以加快本地开发速度：

```bash
next dev  # Uses Turbopack by default
```

如果改用 Webpack（与 CRA 类似）：

```bash
next dev --webpack
```

如果你需要从 CRA 迁移高级的 webpack 设置，仍然可以提供[自定义 webpack 配置](../../api-reference/config/next-config-js/webpack.md)。

## 后续步骤

如果一切顺利，你现在有了一个以单页应用方式运行的可用的 Next.js 应用。你还没有利用服务端渲染或基于文件的路由这类 Next.js 功能，但现在你可以逐步做到：

- **从 React Router 迁移**到 [Next.js App Router](https://nextjs.org/docs/app)，以获得：
  - 自动代码分割
  - [流式服务器渲染](../../api-reference/file-conventions/loading.md)
  - [React 服务器组件](../../getting-started/server-and-client-components.md)
- **优化图片**，使用 [`<Image>` 组件](../../api-reference/components/image.md)
- **优化字体**，使用 [`next/font`](../../api-reference/components/font.md)
- **优化第三方脚本**，使用 [`<Script>` 组件](../scripts.md)
- **启用 ESLint**，使用 Next.js [推荐规则](../../api-reference/config/eslint.md#setup-eslint)

> **Note:**
>
> 使用静态导出（`output: 'export'`）[目前不支持](https://github.com/vercel/next.js/issues/54393) `useParams` hook 或其他服务端功能。要使用 Next.js 的全部功能，请从 `next.config.ts` 中移除 `output: 'export'`。
