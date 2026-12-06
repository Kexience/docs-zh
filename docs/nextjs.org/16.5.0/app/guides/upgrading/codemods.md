---
source_url: https://nextjs.org/docs/app/guides/upgrading/codemods
source_hash: sha256:61c40a15016081099f754d369aab23317ab9f21c427248ee13f46a29311bb492
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# Codemod

Codemod 是以编程方式在你的代码库上运行的转换。这样就能以编程方式应用大量变更，而无需手动逐个文件处理。

Next.js 提供 Codemod 转换，帮助你在 API 更新或废弃时升级 Next.js 代码库。

## 用法

在终端中，切换到（`cd`）项目文件夹，然后运行：

```bash title="Terminal"
npx @next/codemod <transform> <path>
```

将 `<transform>` 和 `<path>` 替换为合适的值。

- `transform` - 转换名称
- `path` - 要转换的文件或目录
- `--dry` 执行试运行，不会编辑任何代码
- `--print` 打印变更后的输出以便对比

## 升级

升级你的 Next.js 应用，自动运行 codemod 并更新 Next.js、React 和 React DOM。

若要让编码代理运行 codemod、完成剩余的迁移工作并验证应用，请改为运行 `npx next@canary upgrade --agent=latest`。详情请参阅[使用编码代理升级](./agent-upgrade.md)。

```bash title="Terminal"
npx @next/codemod upgrade [revision]
```

### 选项

- `revision`（可选）：指定升级类型（`patch`、`minor`、`major`）、NPM dist tag（例如 `latest`、`canary`、`rc`），或精确版本（例如 `15.0.0`）。对于稳定版本默认为 `minor`。
- `--verbose`：在升级过程中显示更详细的输出。
- `--skip-react-upgrade`：保留 React 依赖、类型和 overrides，并跳过 React codemod。
- `--skip-eslint-upgrade`：保留 `eslint`、`eslint-config-next`、`@next/eslint-plugin-next`，并跳过 `next-lint-to-eslint-cli`。请在验证前手动完成必需的 lint 迁移。
- `-y, --yes`：跳过所有交互式提示并接受其默认值（将 React 升级到 18 以上、启用 Turbopack、应用所有推荐的 codemod、运行 React 19 codemod）。当 stdin 不是 TTY（CI、AI 编码代理或任何非交互式 shell）时会自动启用，因此通常无需显式传入。

例如：

```bash title="Terminal"
# Upgrade to the latest patch (e.g. 16.0.7 -> 16.0.8)
npx @next/codemod upgrade patch

# Upgrade to the latest minor (e.g. 15.3.7 -> 15.4.8). This is the default.
npx @next/codemod upgrade minor

# Upgrade to the latest major (e.g. 15.5.7 -> 16.0.7)
npx @next/codemod upgrade major

# Upgrade to a specific version
npx @next/codemod upgrade 16

# Upgrade to the canary release
npx @next/codemod upgrade canary

# Run from an agent or CI: skip every prompt
npx @next/codemod upgrade canary --yes
```

> **Good to know:**
>
> - 如果目标版本与当前版本相同或更低，命令会直接退出而不做任何改动。
> - 跳过标志不会绕过目标的 peer 依赖要求。如果之前安装失败，请修复依赖并使用相关标志重试完全相同的目标版本。如果 Next.js 已与目标版本一致，请使用下面的指南单独运行任何被跳过的迁移。
> - 升级过程中，你可能会被询问要应用哪些 Next.js codemod，以及在升级 React 时是否运行 React 19 codemod。
> - 当由 AI 编码代理调用或在 CI 中运行时（任何 stdin 不是 TTY 的场景），升级会以非交互方式运行并接受所有默认值。传入 `--yes` 可即使在终端中强制使用该行为。

## Codemod 列表

### 16.3

#### 让每个路由退出 Cache Components 校验

##### `cache-components-instant-false`

```bash title="Terminal"
npx @next/codemod@canary cache-components-instant-false ./app
```

该 codemod 会为 app 目录中每个尚未导出 `instant` 的 `{page,layout,default}` 文件添加 `export const instant = false`，这样你可以启用 [`cacheComponents`](../../api-reference/config/next-config-js/cacheComponents.md)，然后逐个路由移除退出声明。它会跳过客户端组件（`"use client"`）和已声明 `instant` 的文件。生成的 `@next-codemod-ignore` 注释标记了有意的退出，同时不会阻塞编译。

> **Good to know:**
>
> 在 `src/` 项目中请传入 `./src/app`。路径错误时会报告 `0 ok` 而不会失败，因此请检查文件数量。

```diff title="app/page.tsx"
+ // @next-codemod-ignore Cache Components adoption: this segment temporarily allows blocking.
+ // Remove this opt-out after verifying the segment passes validation without it.
+ // See: https://nextjs.org/docs/app/guides/migrating-to-cache-components
+ export const instant = false
+
  export default function Page() {
    return <h1>Hello</h1>
  }
```

完整采用路径请参阅[迁移到 Cache Components](../migrating-to-cache-components.md)指南。

#### 启用 Partial Prefetching 后移除 `prefetch = 'partial'` 路由段配置

##### `remove-partial-prefetch`

```bash title="Terminal"
npx @next/codemod@canary remove-partial-prefetch ./app
```

该 codemod 会从 app 目录中的 `{page,layout}` 文件中移除 `export const prefetch = 'partial'`，这样你可以全局启用 [`partialPrefetching`](../../api-reference/config/next-config-js/partialPrefetching.md)，然后删除如今多余的逐路由选择性启用配置。它只移除 `'partial'` 值，保留诸如 `prefetch = 'force-disabled'` 等其他值。

> **Good to know:**
>
> 在 `src/` 项目中请传入 `./src/app`。路径错误时会报告 `0 ok` 而不会失败，因此请检查文件数量。

```diff title="app/products/[slug]/page.tsx"
- export const prefetch = 'partial'
```

完整采用路径请参阅[采用 Partial Prefetching](../adopting-partial-prefetching.md)指南。

### 16.0

#### 从 App Router 页面和布局中移除 `experimental_ppr` 路由段配置

##### `remove-experimental-ppr`

```bash title="Terminal"
npx @next/codemod@latest remove-experimental-ppr .
```

该 codemod 会从 App Router 页面和布局中移除 `experimental_ppr` 路由段配置。

```diff title="app/page.tsx"
- export const experimental_ppr = true;
```

#### 从已稳定的 API 中移除 `unstable_` 前缀

##### `remove-unstable-prefix`

```bash title="Terminal"
npx @next/codemod@latest remove-unstable-prefix .
```

该 codemod 会从已稳定的 API 中移除 `unstable_` 前缀。

例如：

```ts
import { unstable_cacheTag as cacheTag } from 'next/cache'

cacheTag()
```

转换为：

```ts
import { cacheTag } from 'next/cache'

cacheTag()
```

#### 从已废弃的 `middleware` 约定迁移到 `proxy`

##### `middleware-to-proxy`

```bash title="Terminal"
npx @next/codemod@latest middleware-to-proxy .
```

该 codemod 将项目从使用已废弃的 `middleware` 约定迁移到使用 `proxy` 约定。它会：

- 将 `middleware.<extension>` 重命名为 `proxy.<extension>`（例如 `middleware.ts` 改为 `proxy.ts`）
- 将具名导出 `middleware` 重命名为 `proxy`
- 将 Next.js 配置项 `experimental.middlewarePrefetch` 重命名为 `experimental.proxyPrefetch`
- 将 Next.js 配置项 `experimental.middlewareClientMaxBodySize` 重命名为 `experimental.proxyClientMaxBodySize`
- 将 Next.js 配置项 `experimental.externalMiddlewareRewritesResolve` 重命名为 `experimental.externalProxyRewritesResolve`
- 将 Next.js 配置项 `skipMiddlewareUrlNormalize` 重命名为 `skipProxyUrlNormalize`

例如：

```ts title="middleware.ts"
import { NextResponse } from 'next/server'

export function middleware() {
  return NextResponse.next()
}
```

转换为：

```ts title="proxy.ts"
import { NextResponse } from 'next/server'

export function proxy() {
  return NextResponse.next()
}
```

#### 从 `next lint` 迁移到 ESLint CLI

##### `next-lint-to-eslint-cli`

```bash title="Terminal"
npx @next/codemod@canary next-lint-to-eslint-cli .
```

该 codemod 将项目从使用 `next lint` 迁移到使用 ESLint CLI 及你本地的 ESLint 配置。它会：

- 创建包含 Next.js 推荐配置的 `eslint.config.mjs` 文件
- 将 `package.json` 脚本更新为使用 `eslint .` 而不是 `next lint`
- 向 `package.json` 添加必要的 ESLint 依赖
- 在发现现有 ESLint 配置时予以保留

例如：

```json title="package.json"
{
  "scripts": {
    "lint": "next lint"
  }
}
```

变为：

```json title="package.json"
{
  "scripts": {
    "lint": "eslint ."
  }
}
```

并创建：

```js title="eslint.config.mjs"
import { dirname } from 'path'
import { fileURLToPath } from 'url'
import { FlatCompat } from '@eslint/eslintrc'

const __filename = fileURLToPath(import.meta.url)
const __dirname = dirname(__filename)

const compat = new FlatCompat({
  baseDirectory: __dirname,
})

const eslintConfig = [
  ...compat.extends('next/core-web-vitals', 'next/typescript'),
  {
    ignores: [
      'node_modules/**',
      '.next/**',
      'out/**',
      'build/**',
      'next-env.d.ts',
    ],
  },
]

export default eslintConfig
```

### 15.0

#### 将 App Router 路由段配置 `runtime` 的值从 `experimental-edge` 转换为 `edge`

##### `app-dir-runtime-config-experimental-edge`

> **Note:**
>
> 该 codemod 仅适用于 App Router。

```bash title="Terminal"
npx @next/codemod@latest app-dir-runtime-config-experimental-edge .
```

该 codemod 会将[路由段配置 `runtime`](../../api-reference/file-conventions/route-segment-config/runtime.md) 的值从 `experimental-edge` 转换为 `edge`。

例如：

```ts
export const runtime = 'experimental-edge'
```

转换为：

```ts
export const runtime = 'edge'
```

#### 迁移到异步动态 API

那些选择启用动态渲染、此前支持同步访问的 API 现在都是异步的。你可以在[升级指南](./version-15.md)中进一步了解这一破坏性变更。

##### `next-async-request-api`

```bash title="Terminal"
npx @next/codemod@latest next-async-request-api .
```

该 codemod 会将现在已是异步的动态 API（来自 `next/headers` 的 `cookies()`、`headers()` 和 `draftMode()`）转换为正确 await，或在适用时用 `React.use()` 包裹。
当无法自动迁移时，codemod 会添加 `@next-codemod-error` 注释，并可能添加临时的 `UnsafeUnwrapped*` 类型断言。请在移除它们之前完成迁移。如果建议的修改不适用，请将指令替换为 `@next-codemod-ignore` 并说明原因。

示例请参阅[异步请求 API 迁移指南](./version-15.md#async-request-apis-breaking-change)。

例如：

```tsx
import { cookies, headers } from 'next/headers'
const token = cookies().get('token')

function useToken() {
  const token = cookies().get('token')
  return token
}

export default function Page() {
  const name = cookies().get('name')
}

function getHeader() {
  return headers().get('x-foo')
}
```

转换为：

```tsx
import { use } from 'react'
import {
  cookies,
  headers,
  type UnsafeUnwrappedCookies,
  type UnsafeUnwrappedHeaders,
} from 'next/headers'
const token =
  /* @next-codemod-error Await this API and update its callers; remove the temporary UnsafeUnwrappedCookies cast after repairing the migration. */
  (cookies() as unknown as UnsafeUnwrappedCookies).get('token')

function useToken() {
  const token = use(cookies()).get('token')
  return token
}

export default async function Page() {
  const name = (await cookies()).get('name')
}

function getHeader() {
  return (
    /* @next-codemod-error Await this API and update its callers; remove the temporary UnsafeUnwrappedHeaders cast after repairing the migration. */
    (headers() as unknown as UnsafeUnwrappedHeaders).get('x-foo')
  )
}
```

当我们检测到在页面/路由入口（`page.js`、`layout.js`、`route.js` 或 `default.js`）或 `generateMetadata` / `generateViewport` API 中对 `params` 或 `searchParams` props 的属性访问时，
它会尝试将调用处从同步函数转换为异步函数，并 await 该属性访问。如果无法改为异步（例如在客户端组件中），它会使用 `React.use` 来解包 promise。

例如：

```tsx
// page.tsx
export default function Page({
  params,
  searchParams,
}: {
  params: { slug: string }
  searchParams: { [key: string]: string | string[] | undefined }
}) {
  const { value } = searchParams
  if (value === 'foo') {
    // ...
  }
}

export function generateMetadata({ params }: { params: { slug: string } }) {
  const { slug } = params
  return {
    title: `My Page - ${slug}`,
  }
}
```

转换为：

```tsx
// page.tsx
export default async function Page(props: {
  params: Promise<{ slug: string }>
  searchParams: Promise<{ [key: string]: string | string[] | undefined }>
}) {
  const searchParams = await props.searchParams
  const { value } = searchParams
  if (value === 'foo') {
    // ...
  }
}

export async function generateMetadata(props: {
  params: Promise<{ slug: string }>
}) {
  const params = await props.params
  const { slug } = params
  return {
    title: `My Page - ${slug}`,
  }
}
```

> **Good to know:**
>
> 当该 codemod 识别出可能需要手动干预、但无法确定确切修复方式的位置时，它会向代码添加注释或类型断言，以告知用户需要手动更新。这些注释以 **@next/codemod** 为前缀，类型断言以 `UnsafeUnwrapped` 为前缀。
> 在你明确移除这些注释之前，构建会报错。[了解更多](https://nextjs.org/docs/messages/sync-dynamic-apis)。

#### 用 `@vercel/functions` 替换 `NextRequest` 的 `geo` 和 `ip` 属性

##### `next-request-geo-ip`

```bash title="Terminal"
npx @next/codemod@latest next-request-geo-ip .
```

该 codemod 会安装 `@vercel/functions`，并用 `@vercel/functions` 中相应的功能替换 `NextRequest` 的 `geo` 和 `ip` 属性。

例如：

```ts
import type { NextRequest } from 'next/server'

export function GET(req: NextRequest) {
  const { geo, ip } = req
}
```

转换为：

```ts
import type { NextRequest } from 'next/server'
import { geolocation, ipAddress } from '@vercel/functions'

export function GET(req: NextRequest) {
  const geo = geolocation(req)
  const ip = ipAddress(req)
}
```

### 14.0

#### 迁移 `ImageResponse` 导入

##### `next-og-import`

```bash title="Terminal"
npx @next/codemod@latest next-og-import .
```

该 codemod 将用于[动态 OG 图片生成](../../getting-started/metadata-and-og-images.md#generated-open-graph-images)的导入从 `next/server` 转换为 `next/og`。

例如：

```js
import { ImageResponse } from 'next/server'
```

转换为：

```js
import { ImageResponse } from 'next/og'
```

#### 使用 `viewport` 导出

##### `metadata-to-viewport-export`

```bash title="Terminal"
npx @next/codemod@latest metadata-to-viewport-export .
```

该 codemod 会将某些 viewport 元数据迁移到 `viewport` 导出。

例如：

```js
export const metadata = {
  title: 'My App',
  themeColor: 'dark',
  viewport: {
    width: 1,
  },
}
```

转换为：

```js
export const metadata = {
  title: 'My App',
}

export const viewport = {
  width: 1,
  themeColor: 'dark',
}
```

### 13.2

#### 使用内置字体

##### `built-in-next-font`

```bash title="Terminal"
npx @next/codemod@latest built-in-next-font .
```

该 codemod 会卸载 `@next/font` 包，并将 `@next/font` 导入转换为内置的 `next/font`。

例如：

```js
import { Inter } from '@next/font/google'
```

转换为：

```js
import { Inter } from 'next/font/google'
```

### 13.0

#### 重命名 Next Image 导入

##### `next-image-to-legacy-image`

```bash title="Terminal"
npx @next/codemod@latest next-image-to-legacy-image .
```

在 Next.js 13 中，将现有 Next.js 10、11 或 12 应用中的 `next/image` 导入安全地重命名为 `next/legacy/image`。同时将 `next/future/image` 重命名为 `next/image`。

例如：

```jsx title="pages/index.js"
import Image1 from 'next/image'
import Image2 from 'next/future/image'

export default function Home() {
  return (
    <div>
      <Image1 src="/test.jpg" width="200" height="300" />
      <Image2 src="/test.png" width="500" height="400" />
    </div>
  )
}
```

转换为：

```jsx title="pages/index.js"
// 'next/image' becomes 'next/legacy/image'
import Image1 from 'next/legacy/image'
// 'next/future/image' becomes 'next/image'
import Image2 from 'next/image'

export default function Home() {
  return (
    <div>
      <Image1 src="/test.jpg" width="200" height="300" />
      <Image2 src="/test.png" width="500" height="400" />
    </div>
  )
}
```

#### 迁移到新的 Image 组件

##### `next-image-experimental`

```bash title="Terminal"
npx @next/codemod@latest next-image-experimental .
```

以较大改动风险从 `next/legacy/image` 迁移到新的 `next/image`，方式是添加内联样式并移除未使用的 props。

- 移除 `layout` prop 并添加 `style`。
- 移除 `objectFit` prop 并添加 `style`。
- 移除 `objectPosition` prop 并添加 `style`。
- 移除 `lazyBoundary` prop。
- 移除 `lazyRoot` prop。

#### 从 Link 组件中移除 `<a>` 标签

##### `new-link`

```bash title="Terminal"
npx @next/codemod@latest new-link .
```

移除 [Link 组件](../../api-reference/components/link.md)内部的 `<a>` 标签。

例如：

```jsx
<Link href="/about">
  <a>About</a>
</Link>
// transforms into
<Link href="/about">
  About
</Link>

<Link href="/about">
  <a onClick={() => console.log('clicked')}>About</a>
</Link>
// transforms into
<Link href="/about" onClick={() => console.log('clicked')}>
  About
</Link>
```

### 11

#### 从 CRA 迁移

##### `cra-to-next`

```bash title="Terminal"
npx @next/codemod cra-to-next
```

将 Create React App 项目迁移到 Next.js：创建 Pages Router 和必要的配置以匹配原有行为。初期采用仅客户端渲染，以避免因 SSR 期间使用 `window` 而破坏兼容性，之后可无缝启用，以逐步采用 Next.js 特有功能。

请[在该讨论中](https://github.com/vercel/next.js/discussions/25858)分享与该转换相关的任何反馈。

### 10

#### 添加 React 导入

##### `add-missing-react-import`

```bash title="Terminal"
npx @next/codemod add-missing-react-import
```

将未导入 `React` 的文件转换为包含该导入，以使新的 [React JSX 转换](https://reactjs.org/blog/2020/09/22/introducing-the-new-jsx-transform.html)可以工作。

例如：

```jsx title="my-component.js"
export default class Home extends React.Component {
  render() {
    return <div>Hello World</div>
  }
}
```

转换为：

```jsx title="my-component.js"
import React from 'react'
export default class Home extends React.Component {
  render() {
    return <div>Hello World</div>
  }
}
```

### 9

#### 将匿名组件转换为具名组件

##### `name-default-component`

```bash title="Terminal"
npx @next/codemod name-default-component
```

**适用于 9 及更高版本。**

将匿名组件转换为具名组件，以确保它们能与 [Fast Refresh](https://nextjs.org/blog/next-9-4#fast-refresh) 一同工作。

例如：

```jsx title="my-component.js"
export default function () {
  return <div>Hello World</div>
}
```

转换为：

```jsx title="my-component.js"
export default function MyComponent() {
  return <div>Hello World</div>
}
```

组件会根据文件名得到一个驼峰式名称，并且它也适用于箭头函数。

### 8

> **Note:**
>
> 内置 AMP 支持和该 codemod 已在 Next.js 16 中移除。

#### 将 AMP HOC 转换为页面配置

##### `withamp-to-config`

```bash title="Terminal"
npx @next/codemod withamp-to-config
```

将 `withAmp` HOC 转换为 Next.js 9 的页面配置。

例如：

```js
// Before
import { withAmp } from 'next/amp'

function Home() {
  return <h1>My AMP Page</h1>
}

export default withAmp(Home)
```

```js
// After
export default function Home() {
  return <h1>My AMP Page</h1>
}

export const config = {
  amp: true,
}
```

### 6

#### 使用 `withRouter`

##### `url-to-withrouter`

```bash title="Terminal"
npx @next/codemod url-to-withrouter
```

将顶层页面中已废弃的自动注入的 `url` 属性转换为使用 `withRouter` 及其注入的 `router` 属性。更多内容请见：[https://nextjs.org/docs/messages/url-deprecated](https://nextjs.org/docs/messages/url-deprecated)

例如：

```js title="From"
import React from 'react'
export default class extends React.Component {
  render() {
    const { pathname } = this.props.url
    return <div>Current pathname: {pathname}</div>
  }
}
```

```js title="To"
import React from 'react'
import { withRouter } from 'next/router'
export default withRouter(
  class extends React.Component {
    render() {
      const { pathname } = this.props.router
      return <div>Current pathname: {pathname}</div>
    }
  }
)
```

这只是一个案例。所有被转换（并测试）的案例都可以在 [`__testfixtures__` 目录](https://github.com/vercel/next.js/tree/canary/packages/next-codemod/transforms/__testfixtures__/url-to-withrouter)中找到。
