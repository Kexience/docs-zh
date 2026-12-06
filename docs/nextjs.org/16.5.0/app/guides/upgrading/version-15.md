---
source_url: https://nextjs.org/docs/app/guides/upgrading/version-15
source_hash: sha256:6b8b714ee4762b596b9a7f82c110851f2dacfd2a74b52b7b3b780989417991ae
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何升级到 15 版本

## 从 14 升级到 15

要更新到 Next.js 15 版本，你可以使用 `upgrade` codemod：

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

如果你更愿意手动操作，请确保安装最新的 Next 和 React 版本：

**pnpm**

```bash
pnpm add next@latest react@latest react-dom@latest eslint-config-next@latest
```

**npm**

```bash
npm install next@latest react@latest react-dom@latest eslint-config-next@latest
```

**yarn**

```bash
yarn add next@latest react@latest react-dom@latest eslint-config-next@latest
```

**bun**

```bash
bun add next@latest react@latest react-dom@latest eslint-config-next@latest
```

> **Good to know:**
>
> - 如果你看到 peer 依赖警告，可能需要将 `react` 和 `react-dom` 更新到建议的版本，或使用 `--force` 或 `--legacy-peer-deps` 标志忽略该警告。当 Next.js 15 和 React 19 都稳定后就不需要这样做了。

## React 19

- `react` 和 `react-dom` 的最低版本现在是 19。

- `useFormState` 已被 `useActionState` 替代。`useFormState` hook 在 React 19 中仍然可用，但已被废弃，并将在未来版本中移除。推荐使用 `useActionState`，它包含额外的能力，例如直接读取 `pending` 状态。[了解更多](https://react.dev/reference/react/useActionState)。

- `useFormStatus` 现在包含额外的键，例如 `data`、`method` 和 `action`。如果你不使用 React 19，则只有 `pending` 键可用。[了解更多](https://react.dev/reference/react-dom/hooks/useFormStatus)。

- 更多内容请阅读 [React 19 升级指南](https://react.dev/blog/2024/04/25/react-19-upgrade-guide)。

> **Good to know:**
>
> 如果你使用 TypeScript，请确保同时将 `@types/react` 和 `@types/react-dom` 升级到最新版本。

## 异步请求 API（破坏性变更）

此前依赖请求信息的同步请求时 API 现在变为**异步**：

- [`cookies`](../../api-reference/functions/cookies.md)
- [`headers`](../../api-reference/functions/headers.md)
- [`draftMode`](../../api-reference/functions/draft-mode.md)
- [`layout.js`](../../api-reference/file-conventions/layout.md)、[`page.js`](../../api-reference/file-conventions/page.md)、[`route.js`](../../api-reference/file-conventions/route.md)、[`default.js`](../../api-reference/file-conventions/default.md)、[`opengraph-image`](../../api-reference/file-conventions/metadata/opengraph-image.md)、[`twitter-image`](../../api-reference/file-conventions/metadata/opengraph-image.md)、[`icon`](../../api-reference/file-conventions/metadata/app-icons.md) 和 [`apple-icon`](../../api-reference/file-conventions/metadata/app-icons.md) 中的 `params`。
- [`page.js`](../../api-reference/file-conventions/page.md) 中的 `searchParams`

为了减轻迁移负担，[提供了 codemod](./codemods.md#150)来自动完成该过程，并且这些 API 可以临时以同步方式访问。

### `cookies`

#### 推荐的异步用法

```tsx
import { cookies } from 'next/headers'

// Before
const cookieStore = cookies()
const token = cookieStore.get('token')

// After
const cookieStore = await cookies()
const token = cookieStore.get('token')
```

#### 临时的同步用法

**TypeScript**

```tsx title="app/page.tsx" 
import { cookies, type UnsafeUnwrappedCookies } from 'next/headers'

// Before
const cookieStore = cookies()
const token = cookieStore.get('token')

// After
const cookieStore = cookies() as unknown as UnsafeUnwrappedCookies
// will log a warning in dev
const token = cookieStore.get('token')
```

**JavaScript**

```jsx title="app/page.js" 
import { cookies } from 'next/headers'

// Before
const cookieStore = cookies()
const token = cookieStore.get('token')

// After
const cookieStore = cookies()
// will log a warning in dev
const token = cookieStore.get('token')
```

### `headers`

#### 推荐的异步用法

```tsx
import { headers } from 'next/headers'

// Before
const headersList = headers()
const userAgent = headersList.get('user-agent')

// After
const headersList = await headers()
const userAgent = headersList.get('user-agent')
```

#### 临时的同步用法

**TypeScript**

```tsx title="app/page.tsx" 
import { headers, type UnsafeUnwrappedHeaders } from 'next/headers'

// Before
const headersList = headers()
const userAgent = headersList.get('user-agent')

// After
const headersList = headers() as unknown as UnsafeUnwrappedHeaders
// will log a warning in dev
const userAgent = headersList.get('user-agent')
```

**JavaScript**

```jsx title="app/page.js" 
import { headers } from 'next/headers'

// Before
const headersList = headers()
const userAgent = headersList.get('user-agent')

// After
const headersList = headers()
// will log a warning in dev
const userAgent = headersList.get('user-agent')
```

### `draftMode`

#### 推荐的异步用法

```tsx
import { draftMode } from 'next/headers'

// Before
const { isEnabled } = draftMode()

// After
const { isEnabled } = await draftMode()
```

#### 临时的同步用法

**TypeScript**

```tsx title="app/page.tsx" 
import { draftMode, type UnsafeUnwrappedDraftMode } from 'next/headers'

// Before
const { isEnabled } = draftMode()

// After
// will log a warning in dev
const { isEnabled } = draftMode() as unknown as UnsafeUnwrappedDraftMode
```

**JavaScript**

```jsx title="app/page.js" 
import { draftMode } from 'next/headers'

// Before
const { isEnabled } = draftMode()

// After
// will log a warning in dev
const { isEnabled } = draftMode()
```

### `params` 和 `searchParams`

#### 异步布局

**TypeScript**

```tsx title="app/layout.tsx" 
// Before
type Params = { slug: string }

export function generateMetadata({ params }: { params: Params }) {
  const { slug } = params
}

export default async function Layout({
  children,
  params,
}: {
  children: React.ReactNode
  params: Params
}) {
  const { slug } = params
}

// After
type Params = Promise<{ slug: string }>

export async function generateMetadata({ params }: { params: Params }) {
  const { slug } = await params
}

export default async function Layout({
  children,
  params,
}: {
  children: React.ReactNode
  params: Params
}) {
  const { slug } = await params
}
```

**JavaScript**

```jsx title="app/layout.js" 
// Before
export function generateMetadata({ params }) {
  const { slug } = params
}

export default async function Layout({ children, params }) {
  const { slug } = params
}

// After
export async function generateMetadata({ params }) {
  const { slug } = await params
}

export default async function Layout({ children, params }) {
  const { slug } = await params
}
```

#### 同步布局

**TypeScript**

```tsx title="app/layout.tsx" 
// Before
type Params = { slug: string }

export default function Layout({
  children,
  params,
}: {
  children: React.ReactNode
  params: Params
}) {
  const { slug } = params
}

// After
import { use } from 'react'

type Params = Promise<{ slug: string }>

export default function Layout(props: {
  children: React.ReactNode
  params: Params
}) {
  const params = use(props.params)
  const slug = params.slug
}
```

**JavaScript**

```jsx title="app/layout.js" 
// Before
export default function Layout({ children, params }) {
  const { slug } = params
}

// After
import { use } from 'react'
export default async function Layout(props) {
  const params = use(props.params)
  const slug = params.slug
}

```

#### 异步页面

**TypeScript**

```tsx title="app/page.tsx" 
// Before
type Params = { slug: string }
type SearchParams = { [key: string]: string | string[] | undefined }

export function generateMetadata({
  params,
  searchParams,
}: {
  params: Params
  searchParams: SearchParams
}) {
  const { slug } = params
  const { query } = searchParams
}

export default async function Page({
  params,
  searchParams,
}: {
  params: Params
  searchParams: SearchParams
}) {
  const { slug } = params
  const { query } = searchParams
}

// After
type Params = Promise<{ slug: string }>
type SearchParams = Promise<{ [key: string]: string | string[] | undefined }>

export async function generateMetadata(props: {
  params: Params
  searchParams: SearchParams
}) {
  const params = await props.params
  const searchParams = await props.searchParams
  const slug = params.slug
  const query = searchParams.query
}

export default async function Page(props: {
  params: Params
  searchParams: SearchParams
}) {
  const params = await props.params
  const searchParams = await props.searchParams
  const slug = params.slug
  const query = searchParams.query
}
```

**JavaScript**

```jsx title="app/page.js" 
// Before
export function generateMetadata({ params, searchParams }) {
  const { slug } = params
  const { query } = searchParams
}

export default function Page({ params, searchParams }) {
  const { slug } = params
  const { query } = searchParams
}

// After
export async function generateMetadata(props) {
  const params = await props.params
  const searchParams = await props.searchParams
  const slug = params.slug
  const query = searchParams.query
}

export default async function Page(props) {
  const params = await props.params
  const searchParams = await props.searchParams
  const slug = params.slug
  const query = searchParams.query
}
```

#### 同步页面

```tsx
'use client'

// Before
type Params = { slug: string }
type SearchParams = { [key: string]: string | string[] | undefined }

export default function Page({
  params,
  searchParams,
}: {
  params: Params
  searchParams: SearchParams
}) {
  const { slug } = params
  const { query } = searchParams
}

// After
import { use } from 'react'

type Params = Promise<{ slug: string }>
type SearchParams = Promise<{ [key: string]: string | string[] | undefined }>

export default function Page(props: {
  params: Params
  searchParams: SearchParams
}) {
  const params = use(props.params)
  const searchParams = use(props.searchParams)
  const slug = params.slug
  const query = searchParams.query
}
```

```jsx
// Before
export default function Page({ params, searchParams }) {
  const { slug } = params
  const { query } = searchParams
}

// After
import { use } from "react"

export default function Page(props) {
  const params = use(props.params)
  const searchParams = use(props.searchParams)
  const slug = params.slug
  const query = searchParams.query
}

```

#### 路由处理器

**TypeScript**

```tsx title="app/api/route.ts" 
// Before
type Params = { slug: string }

export async function GET(request: Request, segmentData: { params: Params }) {
  const params = segmentData.params
  const slug = params.slug
}

// After
type Params = Promise<{ slug: string }>

export async function GET(request: Request, segmentData: { params: Params }) {
  const params = await segmentData.params
  const slug = params.slug
}
```

**JavaScript**

```js title="app/api/route.js" 
// Before
export async function GET(request, segmentData) {
  const params = segmentData.params
  const slug = params.slug
}

// After
export async function GET(request, segmentData) {
  const params = await segmentData.params
  const slug = params.slug
}
```

## `runtime` 配置（破坏性变更）

`runtime` [段配置](../../api-reference/file-conventions/route-segment-config/runtime.md)此前除 `edge` 外还支持 `experimental-edge` 值。这两种配置指的是同一件事，为简化选项，我们现在会在使用 `experimental-edge` 时报错。要修复这个问题，请将 `runtime` 配置更新为 `edge`。[提供了 codemod](./codemods.md#app-dir-runtime-config-experimental-edge)来自动完成此操作。

## `fetch` 请求

[`fetch` 请求](../../api-reference/functions/fetch.md)默认不再被缓存。

要让特定的 `fetch` 请求选择启用缓存，可以传入 `cache: 'force-cache'` 选项。

```js title="app/layout.js"
export default async function RootLayout() {
  const a = await fetch('https://...') // Not Cached
  const b = await fetch('https://...', { cache: 'force-cache' }) // Cached

  // ...
}
```

要让布局或页面中的所有 `fetch` 请求选择启用缓存，可以使用 `export const fetchCache = 'default-cache'` [段配置选项](../../api-reference/file-conventions/route-segment-config.md)。如果单个 `fetch` 请求指定了 `cache` 选项，则会优先使用该选项。

```js title="app/layout.js"
// Since this is the root layout, all fetch requests in the app
// that don't set their own cache option will be cached.
export const fetchCache = 'default-cache'

export default async function RootLayout() {
  const a = await fetch('https://...') // Cached
  const b = await fetch('https://...', { cache: 'no-store' }) // Not cached

  // ...
}
```

## 路由处理器

[路由处理器](../../api-reference/file-conventions/route.md)中的 `GET` 函数默认不再被缓存。要让 `GET` 方法选择启用缓存，可以在路由处理器文件中使用[路由配置选项](../../api-reference/file-conventions/route-segment-config.md)，例如 `export const dynamic = 'force-static'`。

```js title="app/api/route.js"
export const dynamic = 'force-static'

export async function GET() {}
```

## 客户端缓存

通过 `<Link>` 或 `useRouter` 在页面之间导航时，[页面](../../api-reference/file-conventions/page.md)段不再从[客户端缓存](../../glossary.md#client-cache)中复用。不过，在浏览器的前进和后退导航以及共享布局中，它们仍会被复用。

要让页面段选择启用缓存，可以使用 [`staleTimes`](../../api-reference/config/next-config-js/staleTimes.md) 配置项：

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

[布局](../../api-reference/file-conventions/layout.md)和[加载状态](../../api-reference/file-conventions/loading.md)仍会被缓存并在导航时复用。

## `next/font`

`@next/font` 包已被移除，改用内置的 [`next/font`](../../api-reference/components/font.md)。[提供了 codemod](./codemods.md#built-in-next-font)，可安全自动地重命名你的导入。

```js title="app/layout.js"
// Before
import { Inter } from '@next/font/google'

// After
import { Inter } from 'next/font/google'
```

## bundlePagesRouterDependencies

`experimental.bundlePagesExternals` 现已稳定，并重命名为 `bundlePagesRouterDependencies`。

```js title="next.config.js"
/** @type {import('next').NextConfig} */
const nextConfig = {
  // Before
  experimental: {
    bundlePagesExternals: true,
  },

  // After
  bundlePagesRouterDependencies: true,
}

module.exports = nextConfig
```

## serverExternalPackages

`experimental.serverComponentsExternalPackages` 现已稳定，并重命名为 `serverExternalPackages`。

```js title="next.config.js"
/** @type {import('next').NextConfig} */
const nextConfig = {
  // Before
  experimental: {
    serverComponentsExternalPackages: ['package-name'],
  },

  // After
  serverExternalPackages: ['package-name'],
}

module.exports = nextConfig
```

## Speed Insights

Speed Insights 的自动埋点在 Next.js 15 中被移除。

要继续使用 Speed Insights，请遵循 [Vercel Speed Insights 快速开始](https://vercel.com/docs/speed-insights/quickstart)指南。

## `NextRequest` 地理位置

`NextRequest` 上的 `geo` 和 `ip` 属性已被移除，因为这些值由你的托管服务提供商提供。[提供了 codemod](./codemods.md#150)来自动完成此迁移。

如果你使用 Vercel，也可以改用来自 [`@vercel/functions`](https://vercel.com/docs/functions/functions-api-reference/vercel-functions-package) 的 `geolocation` 和 `ipAddress` 函数：

```ts title="middleware.ts"
import { geolocation } from '@vercel/functions'
import type { NextRequest } from 'next/server'

export function middleware(request: NextRequest) {
  const { city } = geolocation(request)

  // ...
}
```

```ts title="middleware.ts"
import { ipAddress } from '@vercel/functions'
import type { NextRequest } from 'next/server'

export function middleware(request: NextRequest) {
  const ip = ipAddress(request)

  // ...
}
```

## 故障排除

### 升级到 React 19 后安装失败

- [ ] 如果其他包的 peer 依赖拒绝 React 19，请将 `react`、`react-dom`、它们的类型以及 `react-is`（如果存在）回退到之前的版本，前提是目标 Next.js 版本和路由支持它们。
- [ ] 恢复或移除升级在 `package.json` 或 `pnpm-workspace.yaml` 中添加的 React 类型 overrides 或 resolutions。
- [ ] 如果安装中断了升级命令，请使用 `--skip-react-upgrade` 重试完全相同的目标版本，以保留已修复的依赖。如果 Next.js 已与目标版本一致，请安装依赖并单独运行任何被跳过的 codemod。运行应用的检查。

### 升级到 ESLint 9 后安装失败

- [ ] 如果其他包的 peer 依赖拒绝 ESLint 9，请恢复 `eslint`、`eslint-config-next` 和 `@next/eslint-plugin-next`（如果存在）此前兼容的版本，以及之前的 lint 配置。
- [ ] 如果安装中断了升级命令，请使用 `--skip-eslint-upgrade` 重试完全相同的目标版本，以保留已修复的依赖。如果 Next.js 已与目标版本一致，请安装依赖并单独运行任何被跳过的 codemod。手动完成任何必需的 lint 迁移，然后运行应用的 lint 检查。

## 检查迁移清单

在应用与你的应用相关的变更之后，在认为迁移完成之前，请检查以下待办事项：

- [ ] React 依赖和类型满足应用所用路由对 React 19 的要求。

- [ ] 字体导入使用 `next/font`，而不是 `@next/font`。

- [ ] 现有的 `bundlePagesExternals` 和 `serverComponentsExternalPackages` 设置使用其文档中记录的稳定名称，同时保留包配置。

- [ ] `NextRequest` 的 `geo` 和 `ip` 使用方改用适合实际托管服务提供商的来源。

- [ ] 依赖自动 Speed Insights 埋点的应用，如果仍需要该功能，已配置显式集成。

- [ ] 应用所支持的检查以及受影响的运行时行为均通过。仍有必需的失败项则说明迁移尚未完成。

- [ ] 异步请求 API 的访问（包括受影响的辅助函数和调用方）已迁移。请解决 codemod 的错误注释和 `UnsafeUnwrapped` 类型断言，而不要把它们当作已完成的修复。

- [ ] 路由段 runtime 设置不再使用 `experimental-edge`。
