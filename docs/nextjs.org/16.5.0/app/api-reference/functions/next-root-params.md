---
source_url: https://nextjs.org/docs/app/api-reference/functions/next-root-params
source_hash: sha256:897ede9233efcabafacbfd5c4c6a0cfe0237e368bae286217222e2d0af28cd48
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# next/root-params

`next/root-params` 模块提供了 getter 函数，用于在[**服务器组件**](../../glossary.md#server-component)中访问根级[参数](../file-conventions/dynamic-routes.md)。每个根参数都导出一个异步函数，解析结果为当前路由的该参数值。

导出名由你的动态段文件夹名生成。例如，如果根布局位于 `app/[locale]`，你就可以从 `next/root-params` 导入 `locale`。

这对语言或 locale 段这类需要在整个应用中访问的值很有用，例如在共享工具函数、布局和深层嵌套的组件中，而无需通过 props 逐层传递。

**TypeScript**

```tsx highlight={1,5} title="app/[lang]/layout.tsx" 
import { lang } from 'next/root-params'

export default async function RootLayout(props: LayoutProps<'/[lang]'>) {
  return (
    <html lang={await lang()}>
      <body>{props.children}</body>
    </html>
  )
}
```

**JavaScript**

```jsx highlight={1,5} title="app/[lang]/layout.js" 
import { lang } from 'next/root-params'

export default async function RootLayout({ children }) {
  return (
    <html lang={await lang()}>
      <body>{children}</body>
    </html>
  )
}
```

根参数是出现在[根布局](../file-conventions/layout.md#root-layout)之前的[动态段](../file-conventions/dynamic-routes.md)。与常规的 [`params` prop](../file-conventions/page.md#params-optional) 不同，根参数的 getter 可以在应用中的任何服务器组件里调用，无需逐层传递 props。更多细节参见[为什么根参数很特殊](#why-root-parameters-are-special)。

> **Good to know:**
>
> - 根参数名必须是合法的 JavaScript 函数标识符。不支持 kebab-case 的段名（例如 `[post-slug]`），在开发时或构建期间会报错。
> - `next/root-params` 可以在服务器组件中使用，但不能在客户端组件、服务器操作或[路由处理器](../file-conventions/route.md)中使用。对路由处理器的支持计划在未来的版本中提供。
> - `next/root-params` 导出的类型会在 `next dev`、`next build` 或 [`next typegen`](../cli/next.md#next-typegen-options) 期间生成，与 [`PageProps` 和 `LayoutProps`](../config/typescript.md#route-aware-type-helpers) 相同。

## 根参数与 `generateStaticParams`

创建定义根参数的路由之后，根参数就可以使用了。只有在 [Cache Components](../config/next-config-js/cacheComponents.md) 下才需要 [`generateStaticParams`](./generate-static-params.md) 函数，此时每个根参数必须至少有一个值，否则构建会失败。

只有一个根参数时：

**TypeScript**

```tsx highlight={11,12,13} title="app/[lang]/layout.tsx" 
import { lang } from 'next/root-params'

export default async function RootLayout(props: LayoutProps<'/[lang]'>) {
  return (
    <html lang={await lang()}>
      <body>{props.children}</body>
    </html>
  )
}

export async function generateStaticParams() {
  return [{ lang: 'en' }, { lang: 'fr' }]
}
```

**JavaScript**

```jsx highlight={11,12,13} title="app/[lang]/layout.js" 
import { lang } from 'next/root-params'

export default async function RootLayout({ children }) {
  return (
    <html lang={await lang()}>
      <body>{children}</body>
    </html>
  )
}

export async function generateStaticParams() {
  return [{ lang: 'en' }, { lang: 'fr' }]
}
```

有多个根参数时，为每个参数各返回一个值：

```tsx title="app/[lang]/[locale]/layout.tsx"
export async function generateStaticParams() {
  return [
    { lang: 'en', locale: 'us' },
    { lang: 'en', locale: 'uk' },
  ]
}
```

### 在嵌套的 `generateStaticParams` 中读取根参数

在嵌套段的 [`generateStaticParams`](./generate-static-params.md) 内部，你可以直接用根参数的 getter 读取它，而不必从 `params` 参数中解构：

**TypeScript**

```tsx highlight={1,4} title="app/[lang]/posts/[slug]/page.tsx" 
import { lang } from 'next/root-params'

export async function generateStaticParams() {
  const language = await lang()
  const posts = await fetch(
    `https://api.example.com/posts?lang=${language}`
  ).then((res) => res.json())
  return posts.map((post) => ({ slug: post.slug }))
}

export default async function Page() {
  // ...
}
```

**JavaScript**

```jsx highlight={1,4} title="app/[lang]/posts/[slug]/page.js" 
import { lang } from 'next/root-params'

export async function generateStaticParams() {
  const language = await lang()
  const posts = await fetch(
    `https://api.example.com/posts?lang=${language}`
  ).then((res) => res.json())
  return posts.map((post) => ({ slug: post.slug }))
}

export default async function Page() {
  // ...
}
```

## 根参数与其他路由参数

根参数是[动态段](../../glossary.md#dynamic-route-segments)中出现在根布局文件之前的那部分路径参数。路由树中更深层的其他路由参数通过 [`params` prop](../file-conventions/page.md#params-optional) 访问。

给定以下文件结构：

- `app/[lang]/layout.tsx`（根布局）
- `app/[lang]/posts/[slug]/page.tsx`

只有 `lang` 是根参数。`slug` 是常规的路由参数：

**TypeScript**

```tsx highlight={1,7} title="app/[lang]/posts/[slug]/page.tsx" 
import { lang } from 'next/root-params'

export default async function PostPage(
  props: PageProps<'/[lang]/posts/[slug]'>
) {
  const { slug } = await props.params
  const language = await lang()

  return (
    <article>
      <p>Language: {language}</p>
      <p>Post: {slug}</p>
    </article>
  )
}
```

**JavaScript**

```jsx highlight={1,5} title="app/[lang]/posts/[slug]/page.js" 
import { lang } from 'next/root-params'

export default async function PostPage({ params }) {
  const { slug } = await params
  const language = await lang()

  return (
    <article>
      <p>Language: {language}</p>
      <p>Post: {slug}</p>
    </article>
  )
}
```

## 在共享代码中访问根参数

根参数的 getter 是模块导入，可以在任何服务器组件或服务端工具函数中调用，而不限于布局和页面：

```tsx highlight={4} title="lib/get-translations.ts"
import { lang } from 'next/root-params'

export async function getTranslations() {
  const language = await lang()
  // Load translations based on the root language parameter
  return import(`@/locales/${language}.json`)
}
```

> **Good to know:**
>
> 你不需要为使用 `next/root-params` 的文件添加 `import 'server-only'`。如果在客户端组件中使用，该导入在构建时就会失败。

## 与缓存指令一起使用时的行为

由于根参数的 getter 是导入的函数，Next.js 可以追踪某个[已缓存](../directives/use-cache.md)函数使用了哪些 getter。只有这些根参数会成为[缓存键](../directives/use-cache.md#cache-keys)的一部分，因此缓存条目不会因不相关的参数值而被拆分。

**TypeScript**

```tsx highlight={7} title="app/[lang]/components/cached-nav.tsx" 
import { lang } from 'next/root-params'

// The cache key for this function only includes `lang`,
// not every dynamic segment in the route.
async function getNavigation() {
  'use cache'
  const language = await lang()
  const res = await fetch(`https://api.example.com/nav?lang=${language}`)
  return res.json()
}

export default async function CachedNav() {
  const nav = await getNavigation()
  return <nav>{/* render nav items */}</nav>
}
```

**JavaScript**

```jsx highlight={7} title="app/[lang]/components/cached-nav.js" 
import { lang } from 'next/root-params'

// The cache key for this function only includes `lang`,
// not every dynamic segment in the route.
async function getNavigation() {
  'use cache'
  const language = await lang()
  const res = await fetch(`https://api.example.com/nav?lang=${language}`)
  return res.json()
}

export default async function CachedNav() {
  const nav = await getNavigation()
  return <nav>{/* render nav items */}</nav>
}
```

如果使用常规的 `params` prop，你就需要在缓存函数之外 `await params`，再把值作为参数传入：

**TypeScript**

```tsx highlight={6,17} title="app/[lang]/page.tsx" 
import { lang } from 'next/root-params'

// With root params: call directly inside the cached function
async function getDataWithRootParams() {
  'use cache'
  const language = await lang()
  return fetch(`https://api.example.com/data?lang=${language}`)
}

// Without root params: await params outside, pass as argument
async function getDataWithParams(language: string) {
  'use cache'
  return fetch(`https://api.example.com/data?lang=${language}`)
}

export default async function Page(props: PageProps<'/[lang]'>) {
  const { lang: language } = await props.params
  const data = await getDataWithParams(language)
  // ...
}
```

**JavaScript**

```jsx highlight={6,17} title="app/[lang]/page.js" 
import { lang } from 'next/root-params'

// With root params: call directly inside the cached function
async function getDataWithRootParams() {
  'use cache'
  const language = await lang()
  return fetch(`https://api.example.com/data?lang=${language}`)
}

// Without root params: await params outside, pass as argument
async function getDataWithParams(language) {
  'use cache'
  return fetch(`https://api.example.com/data?lang=${language}`)
}

export default async function Page({ params }) {
  const { lang: language } = await params
  const data = await getDataWithParams(language)
  // ...
}
```

## 多个根布局

当应用有多个带不同参数的根布局时，getter 函数的类型会考虑在所有可能路由中的使用情况。并非每个根布局都存在的参数，其类型为 `string | undefined`。

给定以下文件结构：

- `app/dashboard/[id]/layout.tsx`（带 `id` 的根布局）
- `app/marketing/layout.tsx`（不带 `id` 的根布局）

**TypeScript**

```tsx highlight={4} title="app/dashboard/[id]/page.tsx" 
import { id } from 'next/root-params'

export default async function DashboardPage() {
  const dashboardId = await id() // string | undefined
  return <div>Dashboard: {dashboardId}</div>
}
```

**JavaScript**

```jsx highlight={4} title="app/dashboard/[id]/page.js" 
import { id } from 'next/root-params'

export default async function DashboardPage() {
  const dashboardId = await id() // string | undefined
  return <div>Dashboard: {dashboardId}</div>
}
```

由于 `id` 在 marketing 根布局中不存在，从 marketing 路由访问时 `await id()` 会返回 `undefined`。

## Catch-all 与可选的 catch-all 段

根参数可以配合 [catch-all 和可选的 catch-all](../file-conventions/dynamic-routes.md#catch-all-segments)段使用：

**TypeScript**

```tsx highlight={6} title="app/docs/[...path]/layout.tsx" 
import { path } from 'next/root-params'

export default async function DocsLayout(
  props: LayoutProps<'/docs/[...path]'>
) {
  const segments = await path() // string[] | undefined
  return (
    <div>
      <nav>Path: {segments?.join(' / ')}</nav>
      {props.children}
    </div>
  )
}
```

**JavaScript**

```jsx highlight={4} title="app/docs/[...path]/layout.js" 
import { path } from 'next/root-params'

export default async function DocsLayout({ children }) {
  const segments = await path() // string[] | undefined
  return (
    <div>
      <nav>Path: {segments?.join(' / ')}</nav>
      {children}
    </div>
  )
}
```

## 返回值

每个根参数 getter 返回一个 `Promise`，其解析结果为以下之一：

| 段类型           | 示例          | 返回类型                |
| ---------------- | ------------- | ----------------------- |
| 动态             | `[id]`        | `string`                |
| 全捕获            | `[...path]`   | `string[]`              |
| 可选 catch-all   | `[[...path]]` | `string[] \| undefined` |

如果该参数在当前路由的根布局中不存在（参见[多个根布局](#multiple-root-layouts)），返回类型会包含 `undefined`。

## 限制

其中大部分是根参数工作方式的永久约束。例外是[路由处理器](../file-conventions/route.md)，它目前尚不支持，但计划在未来的版本中提供。

### 仅限服务器组件

根参数的 getter 只能在服务器组件中使用：

```tsx
// This will cause a build error
'use client'

import { lang } from 'next/root-params' // Error: Cannot import in Client Component
```

### 在 `unstable_cache` 中不可用

在 `unstable_cache` 内部调用根参数的 getter 会抛出运行时错误。请改用 [`"use cache"`](../directives/use-cache.md)。

```tsx
import { lang } from 'next/root-params'
import { unstable_cache } from 'next/cache'

const getCachedData = unstable_cache(async () => {
  const language = await lang() // Error: Not supported inside unstable_cache
  return fetch(`https://api.example.com/data?lang=${language}`)
})
```

### 在服务器操作中不可用

```tsx
import { lang } from 'next/root-params'

async function submitForm() {
  'use server'
  const language = await lang() // Error: Not supported in Server Actions
}
```

## 为什么根参数很特殊

[根布局](../file-conventions/layout.md#root-layout)是顶层渲染边界。它之前的那些路由参数由该根布局下的所有路由共享，这正是它们可以安全地从该树中任何服务器组件访问的原因。路由中更深层的路由参数会随渲染的子页面而变化，因此只能通过定义它们的页面或布局中的 [`params` prop](../file-conventions/page.md#params-optional) 访问。

```txt
app/
  [lang]/              ← root parameter (shared by all routes below)
    layout.tsx         ← root layout
    page.tsx           ← has no slug, doesn't know about blog or store
    blog/
      [slug]/          ← route parameter
        page.tsx
    store/
      [...slug]/       ← catch-all route parameter with the same name
        page.tsx
```

在这个示例中，`lang` 是唯一的根参数。直接位于根布局下的 `page.tsx` 完全没有 `slug`。博客和商店两个分支都定义了 `slug`，但段类型不同（`[slug]` 与 `[...slug]`）。每个路由只知道自己路由参数。同一个名称可能类型不同、含义不同，甚至完全不存在，取决于具体路由。这就是为什么根布局之下的路由参数要通过 `params` prop 访问，而不是作为全局 getter 访问。

例外情况是[多个根布局](#multiple-root-layouts)。当不同的根布局定义不同的路由参数时，getter 函数的返回类型会包含 `undefined`，以涵盖给定参数可能不存在的路由。

## 版本历史

| 版本      | 变更                              |
| --------- | --------------------------------- |
| `v16.3.0` | 引入 `next/root-params`。         |

相关 API 参考与约定。

- [layout.js](../file-conventions/layout.md)：layout.js 文件的 API 参考。
- [generateStaticParams](./generate-static-params.md)：generateStaticParams 函数的 API 参考。
- [use cache](../directives/use-cache.md)：了解如何使用 "use cache" 指令在 Next.js 应用中缓存数据。
- [动态段](../file-conventions/dynamic-routes.md)：使用动态段读取 URL 路径参数，并从动态数据生成路由。
