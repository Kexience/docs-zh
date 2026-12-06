---
source_url: https://nextjs.org/docs/app/guides/upgrading/version-16
source_hash: sha256:d29087271e1698d7d2d0523b8e0ece851839253a8e1b0223cabe88686c6a9f97
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何升级到 16 版本

## 使用编码代理（推荐）

在应用目录下运行最新的升级 CLI：

```bash title="Terminal"
npx next@canary upgrade --agent=latest
```

CLI 会为代理准备 Next.js 16 迁移指南和 codemod 命令，然后要求它应用变更并验证应用。详情请参阅[使用编码代理升级](./agent-upgrade.md)。

## 或手动升级

手动升级需要按顺序完成以下几个步骤：

1. 如果你现在就在使用编码代理，或希望未来的代理工作基于版本匹配的文档，请[设置 AI 代理文档](#set-up-ai-agent-docs)。
2. [运行升级 codemod](#using-the-codemod)。
3. 如果你不想运行 codemod，请[手动安装包](#install-packages-manually)。
4. 继续处理下面的破坏性变更，运行相关检查，并修复任何遗留问题。

## 设置 AI 代理文档

升级之前，将 `AGENTS.md` 指向版本匹配的 Next.js 文档，以便编码代理能协助完成后续步骤：

```bash title="Terminal"
npx @next/codemod@canary agents-md
```

升级后，请检查 `AGENTS.md` 是否指向 `node_modules/next/dist/docs/` 中已安装版本随附的文档。运行 `next dev` 会让该块保持最新。如果安装过程将文档下载到了 `.next-docs/`，在没有引用后请删除该目录。托管块和设置详情请参阅[版本匹配的文档](../ai-agents.md#version-matched-documentation)。

## 使用 codemod

要更新到 Next.js 16 版本，你可以使用 `upgrade` [codemod](./codemods.md#160)：

**pnpm**

```bash
pnpm dlx @next/codemod@canary upgrade latest
```

**npm**

```bash
npx @next/codemod@canary upgrade latest
```

**yarn**

```bash
yarn dlx @next/codemod@canary upgrade latest
```

**bun**

```bash
bunx @next/codemod@canary upgrade latest
```

该 [codemod](./codemods.md#160) 可以：

- 更新 `next.config.js` 以使用新的 `turbopack` 配置
- 从 `next lint` 迁移到 ESLint CLI
- 从已废弃的 `middleware` 约定迁移到 `proxy`
- 从已稳定的 API 中移除 `unstable_` 前缀
- 从页面和布局中移除 `experimental_ppr` 路由段配置

`upgrade` codemod 并不会运行每一个迁移 codemod。如果你的应用仍在使用 Next.js 15 兼容期内提供的同步 `params`、`searchParams`、`cookies()`、`headers()` 或 `draftMode()` 访问方式，请同时运行异步请求 API codemod：

```bash title="Terminal"
npx @next/codemod@canary next-async-request-api .
```

## 手动安装包

如果你更愿意手动操作，请安装最新的 Next.js 和 React 版本：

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

如果你使用 TypeScript，请确保同时将 `@types/react` 和 `@types/react-dom` 升级到最新版本。

## Node.js 运行时和浏览器支持

| 要求          | 变更 / 详情                                                        |
| ------------- | ------------------------------------------------------------------ |
| Node.js 20.9+ | 最低版本现为 `20.9.0`（LTS）；不再支持 Node.js 18                  |
| TypeScript 5+ | 最低版本现为 `5.1.0`                                               |
| 浏览器        | Chrome 111+、Edge 111+、Firefox 111+、Safari 16.4+                 |

## 默认使用 Turbopack

从 **Next.js 16** 开始，Turbopack 已稳定，并且在 `next dev` 和 `next build` 中默认使用

此前你必须通过 `--turbopack` 或 `--turbo` 来启用 Turbopack。

```json title="package.json"
{
  "scripts": {
    "dev": "next dev --turbopack",
    "build": "next build --turbopack",
    "start": "next start"
  }
}
```

现在不再需要这样做。你可以更新 `package.json` 中的脚本：

```json title="package.json"
{
  "scripts": {
    "dev": "next dev",
    "build": "next build",
    "start": "next start"
  }
}
```

如果你的项目有[自定义 `webpack`](../../api-reference/config/next-config-js/webpack.md) 配置，并且你运行 `next build`（现在默认使用 Turbopack），构建会**失败**，以避免配置错误问题。

你有几种不同的方式来处理：

- **继续使用 Turbopack：** 使用 `next build --turbopack` 运行，以 Turbopack 构建并忽略你的 `webpack` 配置。
- **完全切换到 Turbopack：** 将 `webpack` 配置迁移到 Turbopack 兼容的选项。
- **继续使用 Webpack：** 使用 `--webpack` 标志退出 Turbopack，改用 Webpack 构建。

> **Good to know:**
>
> 如果你看到因发现 `webpack` 配置而导致构建失败，但你自己并没有定义这样的配置，那很可能是某个插件添加了 `webpack` 选项

### 退出 Turbopack

如果你需要继续使用 Webpack，可以用 `--webpack` 标志退出。例如，在开发时使用 Turbopack，而在生产构建时使用 Webpack：

```json title="package.json"
{
  "scripts": {
    "dev": "next dev",
    "build": "next build --webpack",
    "start": "next start"
  }
}
```

我们建议在开发和生产中都使用 Turbopack。如果你无法切换到 Turbopack，请到这个[讨论帖](https://github.com/vercel/next.js/discussions/77721)留言。

### Turbopack 配置位置

`experimental.turbopack` 配置已不再处于实验阶段。

```ts title="next.config.ts"
import type { NextConfig } from 'next'

// Next.js 15 - experimental.turbopack
const nextConfig: NextConfig = {
  experimental: {
    turbopack: {
      // options
    },
  },
}

export default nextConfig
```

你可以将其作为顶层 `turbopack` 选项使用：

```ts title="next.config.ts"
import type { NextConfig } from 'next'

// Next.js 16 - turbopack at the top level of nextConfig
const nextConfig: NextConfig = {
  turbopack: {
    // options
  },
}

export default nextConfig
```

请务必查阅 `Turbopack` 配置[选项](../../api-reference/config/next-config-js/turbopack.md)。**Next.js 16** 引入了多项改进和新选项，例如：

- [高级 Webpack loader 条件](../../api-reference/config/next-config-js/turbopack.md#advanced-webpack-loader-conditions)
- [debugIds](../../api-reference/config/next-config-js/turbopack.md#debug-ids)

### 解析 alias 回退

在某些项目中，客户端代码可能会导入包含 Node.js 原生模块的文件。这会导致 `Module not found: Can't resolve 'fs'` 之类的错误。

出现这种情况时，你应当重构代码，使客户端 bundle 不再引用这些 Node.js 原生模块。

然而，在某些情况下这可能无法做到。在 Webpack 中，通常使用 `resolve.fallback` 选项来**消除**该错误。Turbopack 提供了类似的选项 `turbopack.resolveAlias`。在这种情况下，可以让 Turbopack 在浏览器请求 `fs` 时加载一个空模块。

```ts title="next.config.ts"
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  turbopack: {
    resolveAlias: {
      fs: {
        browser: './empty.ts', // We recommend to fix code imports before using this method
      },
    },
  },
}

export default nextConfig
```

更好的做法是重构你的模块，使客户端代码从不导入使用 Node.js 原生模块的模块。

### Sass node\_modules 导入

Turbopack 完全支持从 `node_modules` 导入 Sass 文件。请注意，Webpack 允许使用旧式的波浪号（`~`）前缀，而 Turbopack 不支持该语法。

在 Webpack 中：

```scss title="styles/globals.scss"
@import '~bootstrap/dist/css/bootstrap.min.css';
```

在 Turbopack 中：

```scss title="styles/globals.scss"
@import 'bootstrap/dist/css/bootstrap.min.css';
```

如果无法修改导入，你可以使用 `turbopack.resolveAlias`。例如：

```ts title="next.config.ts"
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  turbopack: {
    resolveAlias: {
      '~*': '*',
    },
  },
}

export default nextConfig
```

### Turbopack 文件系统缓存

Turbopack 会在两次运行之间将编译产物存储到磁盘，从而在重启后显著加快编译速度。文件系统缓存对 `next dev` 和 `next build` 都默认启用，分别通过 `experimental.turbopackFileSystemCacheForDev` 和 `experimental.turbopackFileSystemCacheForBuild` 控制。要配置或禁用其中任意一个，请参阅 [Turbopack 文件系统缓存](../../api-reference/config/next-config-js/turbopackFileSystemCache.md)。

## 异步请求 API（破坏性变更）

版本 15 将[异步请求 API](./version-15.md#async-request-apis-breaking-change) 作为破坏性变更引入，并提供了**临时**的同步兼容。

从 **Next.js 16** 开始，同步访问已被完全移除。这些 API 只能以异步方式访问。

- [`cookies`](../../api-reference/functions/cookies.md)
- [`headers`](../../api-reference/functions/headers.md)
- [`draftMode`](../../api-reference/functions/draft-mode.md)
- [`layout.js`](../../api-reference/file-conventions/layout.md)、[`page.js`](../../api-reference/file-conventions/page.md)、[`route.js`](../../api-reference/file-conventions/route.md)、[`default.js`](../../api-reference/file-conventions/default.md)、[`opengraph-image`](../../api-reference/file-conventions/metadata/opengraph-image.md#opengraph-image)、[`twitter-image`](../../api-reference/file-conventions/metadata/opengraph-image.md#twitter-image)、[`icon`](../../api-reference/file-conventions/metadata/app-icons.md#icon) 和 [`apple-icon`](../../api-reference/file-conventions/metadata/app-icons.md#apple-icon) 中的 `params`。
- [`page.js`](../../api-reference/file-conventions/page.md) 中的 `searchParams`

使用 [codemod](./codemods.md#migrate-to-async-dynamic-apis)迁移到异步请求时 API。

### 为异步请求时 API 迁移类型

为帮助迁移到异步 `params` 和 `searchParams`，你可以运行 [`npx next typegen`](../../api-reference/cli/next.md#next-typegen-options) 来自动生成这些全局可用的类型辅助工具：

- [`PageProps`](../../api-reference/file-conventions/page.md#page-props-helper)
- [`LayoutProps`](../../api-reference/file-conventions/layout.md#layout-props-helper)
- [`RouteContext`](../../api-reference/file-conventions/route.md#route-context-helper)

> **Good to know:**
>
> `typegen` 在 Next.js 15.5 中引入

这简化了向新异步 API 模式的类型安全迁移，并使你能够在保持完整类型安全的情况下更新组件，例如：

```tsx title="/app/blog/[slug]/page.tsx"
export default async function Page(props: PageProps<'/blog/[slug]'>) {
  const { slug } = await props.params
  const query = await props.searchParams
  return <h1>Blog Post: {slug}</h1>
}
```

这种方式让你可以在页面中直接以完全类型安全的方式访问 `props.params`（包括 `slug`）以及 `searchParams`。

## 图标和 Open Graph 图片的异步参数（破坏性变更）

> 传给 `opengraph-image`、`twitter-image`、`icon` 和 `apple-icon` 中图片生成函数的 props 现在都是 Promise。

在之前的版本中，`Image`（图片生成函数）和 `generateImageMetadata` 都会收到一个 `params` 对象。`generateImageMetadata` 返回的 `id` 会以字符串形式传给图片生成函数。

```js title="app/shop/[slug]/opengraph-image.js"
// Next.js 15 - synchronous params access
export function generateImageMetadata({ params }) {
  const { slug } = params
  return [{ id: '1' }, { id: '2' }]
}

// Next.js 15 - synchronous params and id access
export default function Image({ params, id }) {
  const slug = params.slug
  const imageId = id // string
  // ...
}
```

从 **Next.js 16** 开始，为与[异步请求 API](#async-request-apis-breaking-change)变更保持一致，图片生成函数现在以 Promise 形式接收 `params` 和 `id`。`generateImageMetadata` 函数仍然接收同步的 `params`。

```js title="app/shop/[slug]/opengraph-image.js"
export async function generateImageMetadata({ params }) {
  const { slug } = params
  return [{ id: '1' }, { id: '2' }]
}

// Next.js 16 - asynchronous params and id access
export default async function Image({ params, id }) {
  const { slug } = await params // params now async
  const imageId = await id // id is now Promise<string> when using generateImageMetadata
  // ...
}
```

## `sitemap` 的异步 `id` 参数（破坏性变更）

此前，[`generateSitemaps`](../../api-reference/functions/generate-sitemaps.md)返回的 `id` 值会直接传给 `sitemap` 生成函数。

```js title="app/product/sitemap.js"
export async function generateSitemaps() {
  return [{ id: 0 }, { id: 1 }, { id: 2 }, { id: 3 }]
}

// Next.js 15 - synchronous id access
export default async function sitemap({ id }) {
  const start = id * 50000 // id is a number
  // ...
}
```

从 **Next.js 16** 开始，`sitemap` 生成函数现在以 Promise 形式接收 `id`。

```js title="app/product/sitemap.js"
export async function generateSitemaps() {
  return [{ id: 0 }, { id: 1 }, { id: 2 }, { id: 3 }]
}

// Next.js 16 - asynchronous id access
export default async function sitemap({ id }) {
  const resolvedId = await id // id is now Promise<string>
  const start = Number(resolvedId) * 50000
  // ...
}
```

## React 19.2

**Next.js 16** 中的 App Router 使用最新的 React [Canary 版本](https://react.dev/blog/2023/05/03/react-canaries)，其中包含新发布的 React 19.2 功能以及其他正在逐步稳定的功能。亮点包括：

- **[View Transitions](https://react.dev/reference/react/ViewTransition)**：为 Transition 或导航中更新的元素添加动画
- **[`useEffectEvent`](https://react.dev/reference/react/useEffectEvent)**：将 Effect 中的非响应式逻辑抽取为可复用的 Effect Event 函数
- **[Activity](https://react.dev/reference/react/Activity)**：通过 `display: none` 隐藏 UI 来渲染“后台活动”，同时保持状态并清理 Effect

更多内容请参阅 [React 19.2 发布公告](https://react.dev/blog/2025/10/01/react-19-2)。

## React Compiler 支持

随着 React Compiler 1.0 发布，**Next.js 16** 中对 React Compiler 的内置支持现已稳定。React Compiler 会自动对组件进行记忆化，在无需任何手动代码改动的情况下减少不必要的重新渲染。

`reactCompiler` 配置项已从 `experimental` 提升为稳定。由于我们仍在收集不同应用类型的构建性能数据，它默认未启用。

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  reactCompiler: true,
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  reactCompiler: true,
}

module.exports = nextConfig
```

安装最新版本的 React Compiler 插件：

**pnpm**

```bash
pnpm add -D babel-plugin-react-compiler
```

**npm**

```bash
npm install -D babel-plugin-react-compiler
```

**yarn**

```bash
yarn add -D babel-plugin-react-compiler
```

**bun**

```bash
bun add -D babel-plugin-react-compiler
```

> **Good to know:**
>
> 启用该选项后，开发和构建期间的编译时间预计会更长，因为 React Compiler 依赖 Babel。

## 缓存 API

### revalidateTag

[`revalidateTag`](../../api-reference/functions/revalidateTag.md)现在需要第二个参数来指定 [`cacheLife`](../../api-reference/functions/cacheLife.md#reference) 配置文件。单参数形式已废弃，并会产生 TypeScript 错误。

```ts
// Before
revalidateTag('posts')

// After
revalidateTag('posts', 'max')
```

如果你需要立即过期而不是 stale-while-revalidate，请在服务器操作中改用 [`updateTag`](../../api-reference/functions/updateTag.md)。它还会保留[客户端刷新](../../api-reference/functions/updateTag.md#client-cache-behavior)。

**TypeScript**

```ts title="app/actions.ts" 
'use server'

import { revalidateTag } from 'next/cache'

export async function updateArticle(articleId: string) {
  // Mark article data as stale - article readers see stale data while it revalidates
  revalidateTag(`article-${articleId}`, 'max')
}
```

**JavaScript**

```js title="app/actions.js" 
'use server'

import { revalidateTag } from 'next/cache'

export async function updateArticle(articleId) {
  // Mark article data as stale - article readers see stale data while it revalidates
  revalidateTag(`article-${articleId}`, 'max')
}
```

对于更新略有延迟可以接受的内容，请使用 `revalidateTag`，例如博客文章、产品目录或文档。用户在后台加载最新数据时会看到过期内容。

### updateTag

[`updateTag`](../../api-reference/functions/updateTag.md)是一个新的、仅限[服务器操作](../../getting-started/mutating-data.md#what-are-server-functions)使用的 API，它提供**读己之写**语义，即用户做出修改后 UI 立即显示该修改，而不是过期数据。

它的实现方式是在同一请求内使数据过期并立即刷新。

**TypeScript**

```ts title="app/actions.ts" 
'use server'

import { updateTag } from 'next/cache'

export async function updateUserProfile(userId: string, profile: Profile) {
  await db.users.update(userId, profile)

  // Expire cache and refresh immediately - user sees their changes right away
  updateTag(`user-${userId}`)
}
```

**JavaScript**

```js title="app/actions.js" 
'use server'

import { updateTag } from 'next/cache'

export async function updateUserProfile(userId, profile) {
  await db.users.update(userId, profile)

  // Expire cache and refresh immediately - user sees their changes right away
  updateTag(`user-${userId}`)
}
```

这确保交互功能立即反映变更。非常适合表单、用户设置以及任何用户期望立即看到其更新的工作流。

更多关于何时使用 `updateTag` 或 `revalidateTag` 的内容请见[此处](../../api-reference/functions/updateTag.md#when-to-use-updatetag)。

### refresh

[`refresh`](../../api-reference/functions/refresh.md)允许你在服务器操作内部刷新客户端路由。

**TypeScript**

```ts title="app/actions.ts" 
'use server'

import { refresh } from 'next/cache'

export async function markNotificationAsRead(notificationId: string) {
  // Update the notification in the database
  await db.notifications.markAsRead(notificationId)

  // Refresh the notification count displayed in the header
  refresh()
}
```

**JavaScript**

```js title="app/actions.js" 
'use server'

import { refresh } from 'next/cache'

export async function markNotificationAsRead(notificationId) {
  // Update the notification in the database
  await db.notifications.markAsRead(notificationId)

  // Refresh the notification count displayed in the header
  refresh()
}
```

当你需要在执行操作后刷新客户端路由时使用它。

### cacheLife 和 cacheTag

[`cacheLife`](../../api-reference/functions/cacheLife.md)和 [`cacheTag`](../../api-reference/functions/cacheTag.md)现已稳定，不再需要 `unstable_` 前缀。

凡是之前使用别名导入的地方，例如：

```ts
import {
  unstable_cacheLife as cacheLife,
  unstable_cacheTag as cacheTag,
} from 'next/cache'
```

你可以将导入更新为：

```ts
import { cacheLife, cacheTag } from 'next/cache'
```

## 增强的路由与导航

**Next.js 16** 对路由和导航系统进行了彻底重构，使页面过渡更轻量、更快速。这优化了 Next.js 预取和缓存导航数据的方式：

- **布局去重**：预取多个共享同一布局的 URL 时，该布局只下载一次。
- **增量预取**：Next.js 只预取尚未缓存的部分，而不是整个页面。

这些变更**无需修改代码**，旨在提升所有应用的性能。

不过，你可能会看到更多的单个预取请求，但总传输量要低得多。我们认为这对几乎所有应用来说都是正确的取舍。

如果请求数量增加带来了问题，请通过创建 [issue](https://github.com/vercel/next.js/issues) 或 [discussion](https://github.com/vercel/next.js/discussions) 告诉我们。

## 部分预渲染（PPR）

**Next.js 16** 移除了实验性的**部分预渲染（PPR）**标志和配置选项，包括路由级段配置 `experimental_ppr`。

从 **Next.js 16** 开始，你可以使用 [`cacheComponents`](../../api-reference/config/next-config-js/cacheComponents.md) 配置选择启用 PPR。

```js title="next.config.js"
/** @type {import('next').NextConfig} */
const nextConfig = {
  cacheComponents: true,
}

module.exports = nextConfig
```

**Next.js 16** 中的 PPR 与 **Next.js 15** canary 中的行为不同。如果你目前正在使用 PPR，请继续留在你正在使用的 Next.js 15 canary 中。迁移模式请参阅[迁移到 Cache Components](../migrating-to-cache-components.md)。

```js title="next.config.js"
/** @type {import('next').NextConfig} */
const nextConfig = {
  // If you are using PPR today
  // stay in the current Next.js 15 canary
  experimental: {
    ppr: true,
  },
}

module.exports = nextConfig
```

## 从 `middleware` 到 `proxy`

`middleware` 文件名已废弃，并被重命名为 `proxy`，以明确网络边界和路由相关的定位。

`proxy` **不**支持 `edge` 运行时。`proxy` 的运行时是 `nodejs`，且不可配置。如果你想继续使用 `edge` 运行时，请继续使用 `middleware`。我们会在后续的一个次版本发布中提供关于 `edge` 运行时的进一步说明。

```bash title="Terminal"
# Rename your middleware file
mv middleware.ts proxy.ts
# or
mv middleware.js proxy.js
```

具名导出 `middleware` 也已废弃。请将函数重命名为 `proxy`。

**TypeScript**

```ts title="proxy.ts" 
export function proxy(request: Request) {}
```

**JavaScript**

```js title="proxy.js" 
export function proxy(request) {}
```

即使你使用默认导出，我们也建议将函数名改为 `proxy`。

包含 `middleware` 名称的配置标志也已重命名。例如，`skipMiddlewareUrlNormalize` 现在是 `skipProxyUrlNormalize`

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  skipProxyUrlNormalize: true,
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  skipProxyUrlNormalize: true,
}

module.exports = nextConfig
```

版本 16 的 [codemod](./codemods.md#160)也可以更新这些标志。

## `next/image` 变更

### 带查询字符串的本地图片（破坏性变更）

带查询字符串的本地图片来源现在需要配置 `images.localPatterns.search`，以防止枚举攻击。

```tsx title="app/page.tsx"
import Image from 'next/image'

export default function Page() {
  return <Image src="/assets/photo?v=1" alt="Photo" width="100" height="100" />
}
```

如果你需要在本地图片中使用查询字符串，请将相应模式添加到配置中：

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  images: {
    localPatterns: [
      {
        pathname: '/assets/**',
        search: '?v=1',
      },
    ],
  },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  images: {
    localPatterns: [
      {
        pathname: '/assets/**',
        search: '?v=1',
      },
    ],
  },
}

module.exports = nextConfig
```

### `minimumCacheTTL` 默认值（破坏性变更）

`images.minimumCacheTTL` 的默认值已从 `60 seconds` 改为 `4 hours`（14400 秒）。这降低了没有 cache-control 响应头的图片的重新验证成本。

对于一些 Next.js 用户来说，图片重新验证发生得很频繁，通常是因为上游源图片缺少 `cache-control` 响应头。这导致每 `60` 秒就进行一次重新验证，从而增加了 CPU 使用量和成本。

由于大多数图片并不经常变化，这么短的间隔并不理想。将默认值设为 4 小时可默认提供更持久的缓存，同时在需要时仍允许图片每天更新几次。

如果你需要之前的行为，请将 `minimumCacheTTL` 改为更小的值，例如改回 `60` 秒：

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  images: {
    minimumCacheTTL: 60,
  },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  images: {
    minimumCacheTTL: 60,
  },
}

module.exports = nextConfig
```

### `imageSizes` 默认值（破坏性变更）

值 `16` 已从默认的 `images.imageSizes` 数组中移除。

我们查看了请求分析数据，发现很少有项目会提供 16 像素宽的图片。移除该设置可减小 `next/image` 发送到浏览器的 `srcset` 属性大小。

如果你需要支持 16px 图片：

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  images: {
    imageSizes: [16, 32, 48, 64, 96, 128, 256, 384],
  },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  images: {
    imageSizes: [16, 32, 48, 64, 96, 128, 256, 384],
  },
}

module.exports = nextConfig
```

我们认为 16 像素宽图片变得不那么常见并非因为开发者不再使用，而是因为 `devicePixelRatio: 2` 实际上会获取 32px 的图片，以避免在视网膜屏幕上出现模糊。

### `qualities` 默认值（破坏性变更）

`images.qualities` 的默认值已从允许所有质量改为仅 `[75]`。

如果你需要支持多个质量级别：

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  images: {
    qualities: [50, 75, 100],
  },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  images: {
    qualities: [50, 75, 100],
  },
}

module.exports = nextConfig
```

如果你指定的 `quality` prop 未包含在 `images.qualities` 数组中，该质量会被强制转换为 `images.qualities` 中最接近的值。例如，在上述配置下，`quality` prop 为 80 时会被强制转换为 75。

请检查自定义图片质量。将所需的值添加到 `images.qualities`，并测试直接向 `/_next/image` 发起的请求，因为不受支持的 `q` 值会返回 `400`。

### 本地 IP 限制（破坏性变更）

一项新的安全限制默认会阻止本地 IP 优化。仅在私有网络中才将 `images.dangerouslyAllowLocalIP` 设为 `true`。

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  images: {
    dangerouslyAllowLocalIP: true, // Only for private networks
  },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  images: {
    dangerouslyAllowLocalIP: true, // Only for private networks
  },
}

module.exports = nextConfig
```

当你在使用分离视图 DNS（split-horizon DNS）的 VPC 中托管 Next.js 并收到 400 Bad Request 状态时，这可能会有必要。请仅在理解 SSRF 风险后才启用。

### 最大重定向次数（破坏性变更）

`images.maximumRedirects` 的默认值已从无限制改为最多 3 次重定向。

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  images: {
    maximumRedirects: 0, // Disable redirects
    // or
    maximumRedirects: 5, // Increase for edge cases
  },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  images: {
    maximumRedirects: 0, // Disable redirects
    // or
    maximumRedirects: 5, // Increase for edge cases
  },
}

module.exports = nextConfig
```

### `next/legacy/image` 组件（已废弃）

`next/legacy/image` 组件已废弃。请改用 `next/image`：

```tsx
// Before
import Image from 'next/legacy/image'

// After
import Image from 'next/image'
```

### `images.domains` 配置（已废弃）

`images.domains` 配置已废弃。

```js title="next.config.js"
// image.domains is deprecated
module.exports = {
  images: {
    domains: ['example.com'],
  },
}
```

为提升安全性，请改用 `images.remotePatterns`：

```js title="next.config.js"
// Use image.remotePatterns instead
module.exports = {
  images: {
    remotePatterns: [
      {
        protocol: 'https',
        hostname: 'example.com',
      },
    ],
  },
}
```

## 并发的 `dev` 和 `build`

`next dev` 和 `next build` 现在使用各自独立的输出目录，从而支持并发执行。`next dev` 命令输出到 `.next/dev`。

此外，锁文件机制会阻止同一项目上运行多个 `next dev` 或 `next build` 实例。

[Turbopack 追踪命令](../local-development.md#turbopack-tracing)应当是：

**pnpm**

```bash
pnpm next internal trace .next-profiles/trace-turbopack.bin
```

**npm**

```bash
npx next internal trace .next-profiles/trace-turbopack.bin
```

**yarn**

```bash
yarn next internal trace .next-profiles/trace-turbopack.bin
```

**bun**

```bash
bunx next internal trace .next-profiles/trace-turbopack.bin
```

## 并行路由的 `default.js` 要求

所有[并行路由](../../api-reference/file-conventions/parallel-routes.md)插槽现在都要求有显式的 `default.js` 文件。缺少它们时构建会失败。

为保持之前的行为，请创建一个调用 `notFound()` 或返回 `null` 的 [`default.js`](../../api-reference/file-conventions/default.md) 文件。

```tsx title="app/@modal/default.tsx"
import { notFound } from 'next/navigation'

export default function Default() {
  notFound()
}
```

或者返回 `null`：

```tsx title="app/@modal/default.tsx"
export default function Default() {
  return null
}
```

## ESLint 扁平配置

`@next/eslint-plugin-next` 现在默认采用 ESLint Flat Config 格式，以与将放弃旧式配置支持的 ESLint v10 保持一致。

请务必查阅我们关于 [`@next/eslint-plugin-next`](../../api-reference/config/eslint.md#setup-eslint) 插件的 API 参考。

如果你使用的是旧式 `.eslintrc` 格式，请考虑迁移到 flat config 格式。详情请参阅 [ESLint 迁移指南](https://eslint.org/docs/latest/use/configure/migration-guide)。

## 滚动行为覆盖

在 **Next.js 的之前版本中**，如果你通过 CSS 在 `<html>` 元素上全局设置了 `scroll-behavior: smooth`，Next.js 会在 SPA 路由过渡期间覆盖该设置，具体如下：

1. 临时将 `scroll-behavior` 设为 `auto`
2. 执行导航（导致瞬间滚动到顶部）
3. 恢复你原本的 `scroll-behavior` 值

这确保了即使你为页内导航启用了平滑滚动，页面导航也始终感觉敏捷而即时。不过，这种操作可能开销较大，尤其是在每次导航开始时。

在 **Next.js 16** 中，该行为已改变。默认情况下，Next.js 在导航期间将**不再覆盖**你的 `scroll-behavior` 设置。

**如果你希望 Next.js 执行此覆盖**（即之前的默认行为），请在 `<html>` 元素上添加 `data-scroll-behavior="smooth"` 属性：

```tsx title="app/layout.tsx"
export default function RootLayout({ children }) {
  return (
    <html lang="en" data-scroll-behavior="smooth">
      <body>{children}</body>
    </html>
  )
}
```

## 性能改进

`next dev` 和 `next start` 命令获得了显著的性能优化，同时终端输出也得到改进：格式更清晰、错误信息更好、性能指标更佳。

**Next.js 16** 从 `next build` 输出中移除了 `size` 和 `First Load JS` 指标。我们发现，在使用 React 服务器组件的服务器驱动架构中，这些指标并不准确。我们的 Turbopack 和 Webpack 实现都存在该问题，并且在如何计算客户端组件负载上存在分歧。

衡量实际路由性能最有效的方式是使用 [Chrome Lighthouse](https://developer.chrome.com/docs/lighthouse/overview) 或 Vercel Analytics 之类的工具，它们关注 Core Web Vitals 和下载资源大小。

### `next dev` 配置加载

在之前的版本中，Next 配置文件在开发期间会被加载两次：

- 运行 `next dev` 命令时
- `next dev` 命令启动 Next.js 服务器时

这并不高效，因为 `next dev` 命令启动 Next.js 服务器并不需要该配置文件。

这一变更的一个后果是：在运行 `next dev` 时，如果你在 Next.js 配置文件中检查 `process.argv` 是否包含 `'dev'`，将返回 `false`。

> **Good to know:**
>
> `typegen` 和 `build` 命令在 `process.argv` 中仍然可见。

这对会在 `next dev` 时触发副作用的插件尤为重要。如果是这种情况，检查 `NODE_ENV` 是否设为 `development` 可能就足够了。

```js title="next.config.js"
import { startServer } from 'docs-lib/dev-server'

const isDev = process.env.NODE_ENV === 'development'

if (isDev) {
  startServer()
}

const nextConfig = {
  /* Your config options */
}

module.exports = nextConfig
```

或者，使用加载配置文件时所处的[阶段（phase）](../../api-reference/config/next-config-js.md#phase)。

## 构建适配器 API（alpha）

在 [Build Adapters RFC](https://github.com/vercel/next.js/discussions/77740) 之后，Build Adapters API 的第一个 alpha 版本现已可用。

Build Adapters 允许你创建可接入构建过程的自定义适配器，使部署平台和自定义构建集成能够修改 Next.js 配置或处理构建输出。

```js title="next.config.js"
const nextConfig = {
  experimental: {
    adapterPath: require.resolve('./my-adapter.js'),
  },
}

module.exports = nextConfig
```

`adapterPath` 在 16.2.0 中已被提升为稳定的顶层选项。当前 API 参考请见 [`adapterPath`](../../api-reference/config/next-config-js/adapterPath.md)。

## 现代 Sass API

`sass-loader` 已升级到 v16，它支持[现代 Sass 语法](https://sass-lang.com/documentation/js-api/#md:usage)和新特性。

## 移除项

以下功能此前已废弃，现在已被移除：

### AMP 支持

AMP 的采用率已显著下降，而维护该功能增加了框架的复杂度。所有 AMP API 和配置都已被移除：

- Next 配置文件中的 `amp` 配置
- `next/amp` hook 的导入和使用（`useAmp`）

```tsx
// Removed
import { useAmp } from 'next/amp'

// Removed
export const config = { amp: true }
```

- 页面中的 `export const config = { amp: true }`

```js title="next.config.js"
const nextConfig = {
  // Removed
  amp: {
    canonicalBase: 'https://example.com',
  },
}

module.exports = nextConfig
```

请评估 AMP 对你的用例是否仍然必要。如今大多数性能收益都可以通过 Next.js 的内置优化和现代 Web 标准来实现。

### `next lint` 命令

`next lint` 命令已被移除。请直接使用 Biome 或 ESLint。`next build` 不再运行 lint。

提供了 codemod 来自动完成迁移：

**pnpm**

```bash
pnpm dlx @next/codemod@canary next-lint-to-eslint-cli .
```

**npm**

```bash
npx @next/codemod@canary next-lint-to-eslint-cli .
```

**yarn**

```bash
yarn dlx @next/codemod@canary next-lint-to-eslint-cli .
```

**bun**

```bash
bunx @next/codemod@canary next-lint-to-eslint-cli .
```

Next.js 配置文件中的 `eslint` 选项也已被移除。

```js title="next.config.mjs"
/** @type {import('next').NextConfig} */
const nextConfig = {
  // No longer supported
  // eslint: {},
}

export default nextConfig
```

### 运行时配置

`serverRuntimeConfig` 和 `publicRuntimeConfig` 已被移除。请改用环境变量。

**之前（Next.js 15）：**

```js title="next.config.js"
module.exports = {
  serverRuntimeConfig: {
    dbUrl: process.env.DATABASE_URL,
  },
  publicRuntimeConfig: {
    apiUrl: '/api',
  },
}
```

```tsx title="pages/index.tsx"
import getConfig from 'next/config'

export default function Page() {
  const { publicRuntimeConfig } = getConfig()
  return <p>API URL: {publicRuntimeConfig.apiUrl}</p>
}
```

**之后（Next.js 16）：**

对于仅限服务器的值，请在服务器组件中直接访问环境变量：

```tsx title="app/page.tsx"
async function fetchData() {
  const dbUrl = process.env.DATABASE_URL
  // Use for server-side operations only
  return await db.query(dbUrl, 'SELECT * FROM users')
}

export default async function Page() {
  const data = await fetchData()
  return <div>{/* render data */}</div>
}
```

> **Good to know:**
>
> 使用 [taint API](../../api-reference/config/next-config-js/taint.md)防止意外将敏感的服务器值传给客户端组件。

对于客户端可访问的值，请使用 `NEXT_PUBLIC_` 前缀：

```bash title=".env.local"
NEXT_PUBLIC_API_URL="/api"
```

```tsx title="app/components/client-component.tsx"
'use client'

export default function ClientComponent() {
  const apiUrl = process.env.NEXT_PUBLIC_API_URL
  return <p>API URL: {apiUrl}</p>
}
```

要确保环境变量在运行时读取（而不是在构建时打包），请在从 `process.env` 读取之前使用 [`connection()`](../../api-reference/functions/connection.md) 函数：

```tsx title="app/page.tsx"
import { connection } from 'next/server'

export default async function Page() {
  await connection()
  const config = process.env.RUNTIME_CONFIG
  return <p>{config}</p>
}
```

进一步了解[环境变量](../environment-variables.md)。

### `devIndicators` 选项

以下选项已从 [`devIndicators`](../../api-reference/config/next-config-js/devIndicators.md) 中移除：

- `appIsrStatus`
- `buildActivity`
- `buildActivityPosition`

指示器本身仍然可用。

### `experimental.dynamicIO` 和 `experimental.useCache`

`experimental.dynamicIO` 和 `experimental.useCache` 标志已被移除。

```js title="next.config.js"
// Before: experimental.useCache
module.exports = {
  experimental: {
    useCache: true,
  },
}
```

```js title="next.config.js"
// Before: experimental.dynamicIO
module.exports = {
  experimental: {
    dynamicIO: true,
  },
}
```

如果你之前主动使用了这些标志，请迁移到顶层的 [`cacheComponents`](../../api-reference/config/next-config-js/cacheComponents.md)：

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

// After
const nextConfig: NextConfig = {
  cacheComponents: true,
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
// After
module.exports = {
  cacheComponents: true,
}
```

如果你之前并未主动采用 Cache Components，请改为移除这些标志。启用 `cacheComponents` 并非只是重命名：它可能会让 `<Suspense>` 之外的未缓存数据产生构建错误，并且需要采用 Cache Components 模型。

完整迁移路径请参阅[迁移到 Cache Components](../migrating-to-cache-components.md)。

### `unstable_rootParams`

`unstable_rootParams` 函数已被移除。请改用 [`next/root-params`](../../api-reference/functions/next-root-params.md)。

### Next.js 16 中移除的其他实验性标志

以下实验性标志在后续的 Next.js 16 次版本中被移除。升级到相应版本时，请从 Next 配置中移除它们。

| 标志                               | 版本历史                                                          | 迁移                                                                                                                                                        |
| ---------------------------------- | ----------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `experimental.viewTransition`      | 在 15.2.0 中引入，在 16.3.0 中移除。                              | 移除该标志。视图过渡在 App Router 中无需配置即可使用。                                                                                                      |
| `experimental.appNewScrollHandler` | 在 16.2.0 中引入，在 16.3.0 中默认启用，在 16.4.0 中移除。        | 移除该标志。`true` 值已与默认行为一致。不再提供 `false` 退出选项，并且新的处理器不会改变焦点。                                                              |
| `experimental.lockDistDir`         | 在 16.0.0 中引入，在 16.5.0 中移除。                              | 移除该标志。`true` 值已与默认行为一致，不再提供 `false` 退出选项。                                                                                          |

## 故障排除

### 升级到 React 19 后安装失败

- [ ] 遵循 [React 恢复清单](./version-15.md#installation-fails-after-upgrading-to-react-19)。

### 升级 ESLint 后安装失败

Next.js 16 移除了 `next lint`，但迁移到 ESLint CLI 并不需要升级 ESLint。`eslint-config-next@16` 要求 ESLint 9 或更高版本，`eslint-config-next@16.4.0` 或更高版本支持 ESLint 10。如果你现有的 lint 配置不使用 `eslint-config-next@16`，可以保留其兼容的 ESLint 版本。

- [ ] 如果 ESLint 升级导致 peer 依赖冲突，请恢复 `eslint`、`eslint-config-next` 和 `@next/eslint-plugin-next`（如果存在）此前兼容的版本，以及之前的 lint 配置。
- [ ] 如果安装中断了升级，请使用 `--skip-eslint-upgrade` 重试完全相同的目标版本，以保留已修复的 lint 栈并跳过 lint codemod。如果 Next.js 已与目标版本一致，请安装依赖并逐个完成被中断的迁移。将 `next lint` 脚本替换为与保留配置兼容的 ESLint CLI 命令。确认安装和 lint 都通过。

## 检查迁移清单

在应用与你的应用相关的变更之后，在认为迁移完成之前，请检查以下待办事项：

- [ ] 应用满足本指南中的 Node.js、TypeScript 和 React 要求。

- [ ] 开发和构建脚本与实际生效的打包器配置一致，包括插件、loader、别名以及受影响的 Sass 导入。

- [ ] Middleware 和 proxy 变更保留了所需的运行时和路由行为。不要不加判断地把 edge middleware 重命名为 proxy。

- [ ] 受影响的图片请求在文档所述的限制和默认值下成功，同时保持预期的质量。

- [ ] 现有缓存 API 调用遵循文档所述的签名和语义。不要仅为了完成升级而启用 React Compiler 和 Cache Components。

- [ ] 已移除的 API 和配置不再有使用方。运行时配置的替代方案保留了服务器端和客户端的可见性以及所需的求值时机。

- [ ] 脚本和 CI 不再调用 `next lint`；在应用需要的地方单独运行 lint。

- [ ] 应用所支持的检查以及受影响的运行时行为均通过。仅有构建通过并不能消除运行时发现的问题。

- [ ] 异步请求 API 的访问以及受影响的调用方已迁移。请解决 codemod 的错误注释和 `UnsafeUnwrapped` 类型断言；在适当情况下对同步的客户端组件使用 React 的 `use`。

- [ ] 动态元数据图片函数和 sitemap 函数已处理其异步参数，并且受影响的生成 URL 正常工作。

- [ ] 并行路由插槽具有合适的默认值，直接导航和重新加载保持了预期的回退行为。
