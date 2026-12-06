---
source_url: https://nextjs.org/docs/app/guides/migrating/from-vite
source_hash: sha256:0095917a6bce7f7b3d63cd5af4aba82e9bb41a81cc8e0f8398a05a321a5c08ed
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何从 Vite 迁移到 Next.js

本指南将帮助你把你现有的 Vite 应用迁移到 Next.js。

## 为什么要切换？

你可能有多种理由想要从 Vite 切换到 Next.js：

### 初始页面加载时间慢

如果你使用 [React 的默认 Vite 插件](https://github.com/vitejs/vite-plugin-react/tree/main/packages/plugin-react)构建应用，那么你的应用是纯客户端应用。仅限客户端的应用（也称为单页应用，SPA）往往会遇到初始页面加载时间慢的问题。原因有几点：

1. 浏览器必须等待 React 代码和整个应用打包产物下载并运行完毕，你的代码才能发送请求去加载一些数据。
2. 你的应用代码会随着每个新功能和额外依赖的增加而增长。

### 没有自动代码分割

前面提到的加载时间慢的问题，可以在一定程度上通过代码分割来缓解。不过，如果你尝试手动做代码分割，往往会适得其反，让性能更差。手动分割代码很容易无意中引入网络瀑布。Next.js 在其路由器中内置了自动代码分割。

### 网络瀑布

性能不佳的一个常见原因是应用以串行的方式发起客户端-服务器请求来获取数据。SPA 中一种常见的数据获取模式是先渲染占位内容，等组件挂载后再获取数据。不幸的是，这意味着负责获取数据的子组件必须等父组件加载完自己的数据之后才能开始获取。

虽然 Next.js 支持在客户端获取数据，但它也允许你把数据获取转移到服务器端，从而消除客户端-服务器的瀑布。

### 快速且可控的加载状态

借助[通过 React Suspense 进行流式渲染](../../getting-started/linking-and-navigating.md#streaming)的内置支持，你可以更有意识地决定 UI 的哪些部分先加载、以什么顺序加载，而不会引入网络瀑布。

这让你能够构建加载更快的页面，并消除[布局偏移](https://vercel.com/blog/how-core-web-vitals-affect-seo)。

### 选择数据获取策略

根据你的需求，Next.js 允许你以页面和组件为单位选择数据获取策略。你可以决定在构建时获取、在服务器上的请求时获取，或者在客户端获取。例如，你可以在构建时从 CMS 获取数据并渲染博客文章，然后将其高效地缓存在 CDN 上。

### 代理

[Next.js 代理](../../api-reference/file-conventions/proxy.md)允许你在请求完成之前在服务器上运行代码。当用户访问仅限已认证用户的页面时，通过将用户重定向到登录页，可以避免闪现未认证的内容，这尤其有用。代理对于实验和[国际化](../internationalization.md)也很有用。

### 内置优化

[图片](../../api-reference/components/image.md)、[字体](../../api-reference/components/font.md)和[第三方脚本](../scripts.md)往往对应用性能有显著影响。Next.js 内置了会自动为你优化这些内容的组件。

## 迁移步骤

我们在本次迁移中的目标是尽快得到一个可运行的 Next.js 应用，这样你就可以随后逐步采用 Next.js 的功能。一开始，我们会保持它为一个纯客户端应用（SPA），不迁移你现有的路由器。这有助于最大程度减少迁移过程中遇到问题的可能性，并减少合并冲突。

### 第 1 步：安装 Next.js 依赖

你需要做的第一件事是把 `next` 安装为依赖：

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

在项目根目录创建 `next.config.mjs`。该文件将存放你的
[Next.js 配置选项](../../api-reference/config/next-config-js.md)。

```js title="next.config.mjs"
/** @type {import('next').NextConfig} */
const nextConfig = {
  output: 'export', // Outputs a Single-Page Application (SPA).
  distDir: './dist', // Changes the build output directory to `./dist/`.
}

export default nextConfig
```

> **Good to know:**
>
> Next.js 配置文件可以使用 `.js` 或 `.mjs`。

### 第 3 步：更新 TypeScript 配置

如果你使用 TypeScript，需要对 `tsconfig.json` 文件做以下更改，使其兼容 Next.js。如果不使用 TypeScript，可以跳过这一步。

1. 移除对 `tsconfig.node.json` 的[项目引用](https://www.typescriptlang.org/tsconfig#references)
2. 把 `./dist/types/**/*.ts` 和 `./next-env.d.ts` 添加到 [`include` 数组](https://www.typescriptlang.org/tsconfig#include)
3. 把 `./node_modules` 添加到 [`exclude` 数组](https://www.typescriptlang.org/tsconfig#exclude)
4. 把 `{ "name": "next" }` 添加到 [`compilerOptions` 中的 `plugins` 数组](https://www.typescriptlang.org/tsconfig#plugins)：`"plugins": [{ "name": "next" }]`
5. 将 [`esModuleInterop`](https://www.typescriptlang.org/tsconfig#esModuleInterop) 设为 `true`：`"esModuleInterop": true`
6. 将 [`jsx`](https://www.typescriptlang.org/tsconfig#jsx) 设为 `react-jsx`：`"jsx": "react-jsx"`
7. 将 [`allowJs`](https://www.typescriptlang.org/tsconfig#allowJs) 设为 `true`：`"allowJs": true`
8. 将 [`forceConsistentCasingInFileNames`](https://www.typescriptlang.org/tsconfig#forceConsistentCasingInFileNames) 设为 `true`：`"forceConsistentCasingInFileNames": true`
9. 将 [`incremental`](https://www.typescriptlang.org/tsconfig#incremental) 设为 `true`：`"incremental": true`

以下是包含这些更改的可用 `tsconfig.json` 示例：

```json title="tsconfig.json"
{
  "compilerOptions": {
    "target": "ES2020",
    "useDefineForClassFields": true,
    "lib": ["ES2020", "DOM", "DOM.Iterable"],
    "module": "ESNext",
    "esModuleInterop": true,
    "skipLibCheck": true,
    "moduleResolution": "bundler",
    "allowImportingTsExtensions": true,
    "resolveJsonModule": true,
    "isolatedModules": true,
    "noEmit": true,
    "jsx": "react-jsx",
    "strict": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "noFallthroughCasesInSwitch": true,
    "allowJs": true,
    "forceConsistentCasingInFileNames": true,
    "incremental": true,
    "plugins": [{ "name": "next" }]
  },
  "include": ["./src", "./dist/types/**/*.ts", "./next-env.d.ts"],
  "exclude": ["./node_modules"]
}
```

你可以在 [Next.js 文档](../../api-reference/config/typescript.md#ide-plugin)中找到关于配置 TypeScript 的更多信息。

### 第 4 步：创建根布局

Next.js 的 [App Router](https://nextjs.org/docs/app) 应用必须包含一个
[根布局](../../api-reference/file-conventions/layout.md#root-layout)
文件，它是一个 [React 服务器组件](../../getting-started/server-and-client-components.md)，
会包裹应用中的所有页面。该文件定义在 `app` 目录的顶层。

在 Vite 应用中，与根布局文件最接近的对应物是
[`index.html` 文件](https://vitejs.dev/guide/#index-html-and-project-root)，它包含了你的
`<html>`、`<head>` 和 `<body>` 标签。

在这一步中，你会把 `index.html` 文件转换为根布局文件：

1. 在 `src` 文件夹中创建一个新的 `app` 目录。
2. 在该 `app` 目录中创建一个新的 `layout.tsx` 文件：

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

> **Good to know:**
>
> 布局文件可以使用 `.js`、`.jsx` 或 `.tsx` 扩展名。

3. 把 `index.html` 文件的内容复制到刚才创建的 `<RootLayout>` 组件中，同时把 `body.div#root` 和 `body.script` 标签替换为 `<div id="root">{children}</div>`：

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
        <link rel="icon" type="image/svg+xml" href="/icon.svg" />
        <meta name="viewport" content="width=device-width, initial-scale=1.0" />
        <title>My App</title>
        <meta name="description" content="My App is a..." />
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
        <meta charSet="UTF-8" />
        <link rel="icon" type="image/svg+xml" href="/icon.svg" />
        <meta name="viewport" content="width=device-width, initial-scale=1.0" />
        <title>My App</title>
        <meta name="description" content="My App is a..." />
      </head>
      <body>
        <div id="root">{children}</div>
      </body>
    </html>
  )
}
```

4. Next.js 默认已经包含
   [meta charset](https://developer.mozilla.org/docs/Web/HTML/Element/meta#charset) 和
   [meta viewport](https://developer.mozilla.org/docs/Web/HTML/Viewport_meta_tag) 标签，因此你可以
   安全地把它们从 `<head>` 中移除：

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
        <link rel="icon" type="image/svg+xml" href="/icon.svg" />
        <title>My App</title>
        <meta name="description" content="My App is a..." />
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
        <link rel="icon" type="image/svg+xml" href="/icon.svg" />
        <title>My App</title>
        <meta name="description" content="My App is a..." />
      </head>
      <body>
        <div id="root">{children}</div>
      </body>
    </html>
  )
}
```

5. 任何[元数据文件](../../getting-started/metadata-and-og-images.md#file-based-metadata)
   例如 `favicon.ico`、`icon.png`、`robots.txt`，只要放在 `app` 目录的顶层，就会被自动添加到应用的
   `<head>` 标签中。在把
   [所有受支持的文件](../../getting-started/metadata-and-og-images.md#file-based-metadata)
   移动到 `app` 目录之后，你可以安全地删除它们的 `<link>` 标签：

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
        <title>My App</title>
        <meta name="description" content="My App is a..." />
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
        <title>My App</title>
        <meta name="description" content="My App is a..." />
      </head>
      <body>
        <div id="root">{children}</div>
      </body>
    </html>
  )
}
```

6. 最后，Next.js 可以用
   [Metadata API](../../getting-started/metadata-and-og-images.md) 管理你剩余的 `<head>` 标签。把你最后的元数据
   信息移到一个导出的
   [`metadata` 对象](../../api-reference/functions/generate-metadata.md#metadata-object)中：

**TypeScript**

```tsx title="app/layout.tsx" 
import type { Metadata } from 'next'

export const metadata: Metadata = {
  title: 'My App',
  description: 'My App is a...',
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
  title: 'My App',
  description: 'My App is a...',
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

完成上述更改后，你就从在 `index.html` 中声明一切，转向使用框架内置的 Next.js
基于约定的方式（[Metadata API](../../getting-started/metadata-and-og-images.md)）。这种方式让你能
更轻松地改进页面的 SEO 和 Web 可分享性。

### 第 5 步：创建入口页面

在 Next.js 中，你通过创建 `page.tsx` 文件来声明应用的入口。在 Vite 中与此最接近的对应物是你的 `main.tsx` 文件。在这一步中，你将设置
应用的入口。

1. **在 `app` 目录中创建 `[[...slug]]` 目录。**

由于本指南的目标是先把 Next.js 设置为 SPA（单页应用），你需要让页面入口捕获应用所有可能的路由。为此，在 `app` 目录中创建一个新的 `[[...slug]]` 目录。

这个目录就是所谓的[可选捕获所有路由段](../../api-reference/file-conventions/dynamic-routes.md#optional-catch-all-segments)。Next.js 使用基于文件系统的路由器，其中文件夹用于定义路由。这个特殊目录会确保应用的所有路由都被导向其所在位置的 `page.tsx` 文件。

2. **在 `app/[[...slug]]` 目录中创建新的 `page.tsx` 文件，内容如下：**

**TypeScript**

```tsx title="app/[[...slug]]/page.tsx" 
import '../../index.css'

export function generateStaticParams() {
  return [{ slug: [''] }]
}

export default function Page() {
  return '...' // We'll update this
}
```

**JavaScript**

```jsx title="app/[[...slug]]/page.js" 
import '../../index.css'

export function generateStaticParams() {
  return [{ slug: [''] }]
}

export default function Page() {
  return '...' // We'll update this
}
```

> **Good to know:**
>
> 页面文件可以使用 `.js`、`.jsx` 或 `.tsx` 扩展名。

该文件是一个[服务器组件](../../getting-started/server-and-client-components.md)。运行 `next build` 时，该文件会被预渲染为静态资源。它*不需要*任何动态代码。

该文件导入我们的全局 CSS，并告诉 [`generateStaticParams`](../../api-reference/functions/generate-static-params.md) 我们只生成一个路由，即位于 `/` 的索引路由。

现在，让我们把 Vite 应用的其余部分搬过来，它将只在客户端运行。

**TypeScript**

```tsx title="app/[[...slug]]/client.tsx" 
'use client'

import React from 'react'
import dynamic from 'next/dynamic'

const App = dynamic(() => import('../../App'), { ssr: false })

export function ClientOnly() {
  return <App />
}
```

**JavaScript**

```jsx title="app/[[...slug]]/client.js" 
'use client'

import React from 'react'
import dynamic from 'next/dynamic'

const App = dynamic(() => import('../../App'), { ssr: false })

export function ClientOnly() {
  return <App />
}
```

该文件是一个[客户端组件](../../getting-started/server-and-client-components.md)，由 `'use client'`
指令定义。客户端组件在发送到客户端之前仍会在服务器上[预渲染为 HTML](../../getting-started/server-and-client-components.md#how-do-server-and-client-components-work-in-nextjs)。

由于我们一开始想要一个纯客户端应用，可以配置 Next.js 从 `App` 组件向下禁用预渲染。

```tsx
const App = dynamic(() => import('../../App'), { ssr: false })
```

现在，更新你的入口页面以使用新组件：

**TypeScript**

```tsx title="app/[[...slug]]/page.tsx" 
import '../../index.css'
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
import '../../index.css'
import { ClientOnly } from './client'

export function generateStaticParams() {
  return [{ slug: [''] }]
}

export default function Page() {
  return <ClientOnly />
}
```

### 第 6 步：更新静态图片导入

Next.js 处理静态图片导入的方式与 Vite 略有不同。在 Vite 中，导入图片文件会返回其公共 URL 字符串：

```tsx title="App.tsx"
import image from './img.png' // `image` will be '/assets/img.2d8efhg.png' in production

export default function App() {
  return <img src={image} />
}
```

在 Next.js 中，静态图片导入返回一个对象。这个对象可以直接用于
Next.js 的 [`<Image>` 组件](../../api-reference/components/image.md)，也可以把该对象的
`src` 属性用于你现有的 `<img>` 标签。

`<Image>` 组件还有一个额外好处：
[自动图片优化](../../api-reference/components/image.md)。`<Image>`
组件会根据图片尺寸自动设置生成的 `<img>` 的 `width` 和 `height` 属性。这可以防止图片加载时的布局偏移。不过，如果你的应用中某些图片只设置了其中一个维度的样式，而另一个维度未设为 `auto`，这可能会引发问题。当未设为 `auto` 时，该维度会默认取 `<img>` 的维度属性值，这可能导致图片看起来变形。

保留 `<img>` 标签可以减少应用中的改动量，并避免上述问题。之后你可以选择迁移到 `<Image>` 组件，通过[配置加载器](../../api-reference/components/image.md#loader)享受图片优化，或改用默认的 Next.js 服务器，它带有自动图片优化。

1. **把从 `/public` 导入的图片的绝对导入路径改为相对导入：**

```tsx
// Before
import logo from '/logo.png'

// After
import logo from '../public/logo.png'
```

2. **把图片的 `src` 属性而不是整个图片对象传给你的 `<img>` 标签：**

```tsx
// Before
<img src={logo} />

// After
<img src={logo.src} />
```

另一种做法是根据文件名引用图片资源的公共 URL。例如，`public/logo.png` 会在 `/logo.png` 提供该图片，这就是 `src` 的值。

> **Warning:**
>
> 如果你使用 TypeScript，访问 `src`
> 属性时可能会遇到类型错误。目前可以安全地忽略它们，到本指南结束时它们会被解决。

### 第 7 步：迁移环境变量

Next.js 支持 `.env`
[环境变量](../environment-variables.md)，
与 Vite 类似。主要区别在于在客户端暴露环境变量时使用的前缀。

- 把所有带 `VITE_` 前缀的环境变量改为 `NEXT_PUBLIC_`。

Turbopack 支持 Vite 内置的 `import.meta.env.MODE`、`DEV`、`PROD`、`BASE_URL` 和 `SSR`
属性，无需任何改动。`BASE_URL` 反映 Next.js 的
[`basePath`](../../api-reference/config/next-config-js/basePath.md) 配置，并且带尾部斜杠，与 Vite 的格式一致。

**`import.meta.glob`** 受 Turbopack（Next.js 默认打包器）支持，无需任何改动。

Turbopack 没有内置处理 Vite 的 `?raw` 和 `?url` 查询，因此 `as` 选项（在 Vite 5 中已弃用）及其替代品 `query` 需要在 `next.config.ts` 中配置匹配规则：

```js
// Before (Vite)
const modules = import.meta.glob('./dir/*.txt', { as: 'raw' })

// After (Next.js / Turbopack)
const modules = import.meta.glob('./dir/*.txt', { query: '?raw' })
```

```ts title="next.config.ts"
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  turbopack: {
    rules: {
      // Any file imported with `?raw` is loaded as a string
      '*': { condition: { query: '?raw' }, type: 'text' },
    },
  },
}

export default nextConfig
```

完整的 API 参见 [import.meta.glob 文档](../../api-reference/turbopack.md#importmetaglob)。

如果你的 Vite 应用配置了自定义 base URL，请在 `next.config.mjs` 文件中设置等效的
[`basePath`](../../api-reference/config/next-config-js/basePath.md)：

```js title="next.config.mjs"
/** @type {import('next').NextConfig} */
const nextConfig = {
  output: 'export', // Outputs a Single-Page Application (SPA).
  distDir: './dist', // Changes the build output directory to `./dist/`.
  basePath: '/some-base-path',
}

export default nextConfig
```

### 第 8 步：更新 `package.json` 中的脚本

现在你应该可以运行应用，测试是否成功迁移到 Next.js。但在那之前，你需要用 Next.js 相关命令更新
`package.json` 中的 `scripts`，并把 `.next` 和 `next-env.d.ts` 添加到 `.gitignore`：

```json title="package.json"
{
  "scripts": {
    "dev": "next dev",
    "build": "next build",
    "start": "next start"
  }
}
```

```txt title=".gitignore"
# ...
.next
next-env.d.ts
dist
```

现在运行 `npm run dev`，打开 [`http://localhost:3000`](http://localhost:3000)。你应该会看到应用已经在 Next.js 上运行。

> **Example:**
>
> 查看[这个拉取请求](https://github.com/inngest/vite-to-nextjs/pull/1)，了解一个迁移到 Next.js 的 Vite 应用的
> 可运行示例。

### 第 9 步：清理

现在你可以从代码库中清理与 Vite 相关的产物：

- 删除 `main.tsx`
- 删除 `index.html`
- 删除 `vite-env.d.ts`
- 删除 `tsconfig.node.json`
- 删除 `vite.config.ts`
- 卸载 Vite 依赖

## 后续步骤

如果一切按计划进行，你现在有了一个以单页应用方式运行的可用的 Next.js 应用。不过，你还没有利用 Next.js 的大部分优势，但现在你可以开始逐步修改，以获取全部好处。以下是接下来你可能想做的事：

- 从 React Router 迁移到 [Next.js App Router](https://nextjs.org/docs/app)，从而获得：
  - 自动代码分割
  - [流式服务器渲染](../../api-reference/file-conventions/loading.md)
  - [React 服务器组件](../../getting-started/server-and-client-components.md)
- [使用 `<Image>` 组件优化图片](../../api-reference/components/image.md)
- [使用 `next/font` 优化字体](../../api-reference/components/font.md)
- [使用 `<Script>` 组件优化第三方脚本](../scripts.md)
- [更新 ESLint 配置以支持 Next.js 规则](../../api-reference/config/eslint.md)
