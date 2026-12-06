---
source_url: https://nextjs.org/docs/app/getting-started/caching
source_hash: sha256:3ea1bd379b1ccb089489d789da2ecb36dea967b74c9c811d30e0720517a1fbd6
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 缓存

> 本页介绍配合 [Cache Components](../api-reference/config/next-config-js/cacheComponents.md) 使用的缓存机制，在 `next.config.ts` 文件中设置 [`cacheComponents: true`](../api-reference/config/next-config-js/cacheComponents.md) 即可启用。如果你没有使用 Cache Components，请参阅[缓存与重新验证（旧模型）](../guides/caching-without-cache-components.md)指南。

缓存是一种技术，用于存储数据获取及其他计算的结果，这样后续对相同数据的请求就可以直接返回结果，无需重新执行这些工作。

## 启用 Cache Components

使用推荐的 [`create-next-app`](../api-reference/cli/create-next-app.md) 默认配置创建的新 App Router 应用已经启用了 Cache Components 和 Partial Prefetching。

要在已有或手动创建的应用中启用它，请在你的 Next 配置文件中添加 [`cacheComponents`](../api-reference/config/next-config-js/cacheComponents.md) 和 [`partialPrefetching`](../api-reference/config/next-config-js/partialPrefetching.md) 选项：

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  cacheComponents: true,
  partialPrefetching: true,
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  cacheComponents: true,
  partialPrefetching: true,
}

module.exports = nextConfig
```

请显式设置 `partialPrefetching`。不设置会产生一条警告，因为 Cache Components 的第一个版本并未包含 Partial Prefetching。仅在你[迁移一个在 Partial Prefetching 之前就已采用 Cache Components 的应用](../guides/adopting-partial-prefetching.md)时，才把它设为 `false`。这两个特性将在下一个主版本中在所有场景下默认启用，相关选项也会被移除。

> **Good to know:**
>
> 启用 Cache Components 后，`GET` 路由处理器遵循与页面相同的预渲染模型。详情请参阅[配合 Cache Components 的路由处理器](./route-handlers.md#with-cache-components)。

## 用法

[`use cache`](../api-reference/directives/use-cache.md) 指令会缓存异步函数和组件的返回值。你可以在两个层级上使用它：

- **数据级**：缓存获取或计算数据的函数（例如 `getProducts()`、`getUser(id)`）
- **UI 级**：缓存整个组件或页面（例如 `async function BlogPosts()`）

缓存指令为结果赋予一个生命周期，Next.js 用它来进行基于时间的重新验证和渲染优化。关于变更后的按需重新验证，请参阅[重新验证](./revalidating.md)。关于缓存结果如何成为静态外壳的一部分并可能被包含在[预取](#prefetching)中，请参阅[预渲染](#prerendering)。

> **Good to know:**
>
> 我们建议为每个缓存指令搭配一个 [`cacheLife`](../api-reference/functions/cacheLife.md)。没有搭配时，会应用隐式的 `default` 配置。

参数以及从父作用域捕获的任何值都会自动成为[缓存键](../api-reference/directives/use-cache.md#cache-keys)的一部分，这意味着不同的输入会产生不同的缓存条目。关于条目中包含什么，请参阅[缓存输出](../api-reference/directives/use-cache.md#cache-output)；关于哪些内容可以缓存以及参数如何工作，请参阅[序列化要求与限制](../api-reference/directives/use-cache.md#constraints)。

### 数据级缓存

要缓存一个获取数据的异步函数，请在函数体顶部添加 `use cache` 指令：

```tsx highlight={1,4,5} title="app/lib/data.ts"
import { cacheLife } from 'next/cache'

export async function getUsers() {
  'use cache'
  cacheLife('hours')
  return db.query('SELECT * FROM users')
}
```

当同一份数据在多个组件中使用，或者你希望把数据缓存与 UI 解耦时，数据级缓存非常有用。

### UI 级缓存

要缓存整个组件、页面或布局，请在组件或页面主体顶部添加 `use cache` 指令：

```tsx highlight={1,4,5} title="app/page.tsx"
import { cacheLife } from 'next/cache'

export default async function Page() {
  'use cache'
  cacheLife('hours')

  const users = await db.query('SELECT * FROM users')

  return (
    <ul>
      {users.map((user) => (
        <li key={user.id}>{user.name}</li>
      ))}
    </ul>
  )
}
```

> 如果你在文件顶部添加 "`use cache`"，该文件中所有导出的函数都会被缓存。

### 流式渲染未缓存的数据

对于那些从异步来源（如 API、数据库或任何其他异步操作）获取数据、并且每次请求都需要最新数据的组件，不要使用 `"use cache"`。

相反，把组件包在 [`<Suspense>`](https://react.dev/reference/react/Suspense) 中并提供回退 UI。回退 UI 随预渲染的外壳一起发送，而异步工作在请求时执行。

```tsx title="page.tsx"
import { Suspense } from 'react'

async function LatestPosts() {
  const data = await fetch('https://api.example.com/posts')
  const posts = await data.json()
  return (
    <ul>
      {posts.map((post) => (
        <li key={post.id}>{post.title}</li>
      ))}
    </ul>
  )
}

export default function Page() {
  return (
    <>
      <h1>My Blog</h1>
      <Suspense fallback={<p>Loading posts...</p>}>
        <LatestPosts />
      </Suspense>
    </>
  )
}
```

例如，`<p>Loading posts...</p>` 会被包含在静态外壳中，而文章内容在请求时流式传入。

如果未缓存的读取没有外层 `<Suspense>` 边界，开发浮层会给出 **blocking-route** 提示，并提供如下修复：

流式渲染：[包裹在 Suspense 中或移入 Suspense 内](https://nextjs.org/docs/messages/blocking-prerender-dynamic#wrap-in-or-move-into-suspense)

```
<Suspense fallback={…}>
  <DataChild />
</Suspense>
```

> **Good to know:**
>
> 每张修复卡片都链接到一篇详细演练，包含模式、代码示例和取舍说明。点击卡片即可深入阅读。

`<Suspense>` 在异步工作完成期间提供回退 UI，但它本身并不会让组件选择动态渲染。如果组件只执行同步工作，那么无论是否被 `<Suspense>` 包裹，它都会在预渲染期间完成。

## 使用运行时 API

运行时 API 需要只有在用户发起请求时才可用的信息，包括：

- [`cookies`](../api-reference/functions/cookies.md) - 用户的 cookie 数据
- [`headers`](../api-reference/functions/headers.md) - 请求头
- [`searchParams`](../api-reference/file-conventions/page.md#searchparams-optional) - URL 查询参数
- [`params`](../api-reference/file-conventions/page.md#params-optional) - 动态路由参数。使用 [`generateStaticParams`](../api-reference/functions/generate-static-params.md) 在构建时预渲染特定值，或使用[配合 Cache Components 的 ISR](../guides/incremental-static-regeneration-cache-components.md) 在未知参数于后台解析期间返回 [App Shell](../glossary.md#app-shell)。

访问运行时 API 的组件应当用 `<Suspense>` 包裹：

```tsx title="page.tsx"
import { cookies } from 'next/headers'
import { Suspense } from 'react'

async function UserGreeting() {
  const cookieStore = await cookies()
  const theme = cookieStore.get('theme')?.value || 'light'
  return <p>Your theme: {theme}</p>
}

export default function Page() {
  return (
    <>
      <h1>Dashboard</h1>
      <Suspense fallback={<p>Loading...</p>}>
        <UserGreeting />
      </Suspense>
    </>
  )
}
```

未用 `<Suspense>` 包裹的运行时 API 访问会在开发浮层中给出同样的 **blocking-route** 提示，修复方式也相同：

流式渲染：[包裹在 Suspense 中或移入 Suspense 内](https://nextjs.org/docs/messages/blocking-prerender-dynamic#wrap-in-or-move-into-suspense)

```
<Suspense fallback={…}>
  <DataChild />
</Suspense>
```

运行时相关的数据仍然可以通过 [`"use cache: private"`](../api-reference/directives/use-cache-private.md) 获得缓存生命周期，这是 Cache Components 附带的另一个变体。它为直接读取 cookies、headers 或 `searchParams` 的函数赋予生命周期，因此可以被包含在[预取](#prefetching)中。

下一节展示 `use cache: private` 的一种替代方案：提取运行时值并传递给共享的缓存函数。

### 把运行时值传给缓存函数

你可以从运行时 API 中提取值，并把它们作为参数传给缓存函数：

```tsx title="app/profile/page.tsx"
import { cookies } from 'next/headers'
import { Suspense } from 'react'

export default function Page() {
  return (
    <Suspense fallback={<div>Loading...</div>}>
      <ProfileContent />
    </Suspense>
  )
}

// Component (not cached) reads runtime data
async function ProfileContent() {
  const session = (await cookies()).get('session')?.value
  return <CachedContent sessionId={session} />
}

// Cached component receives extracted value as a prop
async function CachedContent({ sessionId }: { sessionId: string }) {
  'use cache'
  // sessionId becomes part of the cache key
  const data = await fetchUserData(sessionId)
  return <div>{data}</div>
}
```

在请求时，如果没有找到匹配的缓存条目，`<CachedContent />` 就会执行，并把结果存储起来供后续具有相同 `sessionId` 的请求使用。

> **Good to know:**
>
> 由于 `<CachedContent />` 依赖请求数据，它不会被加入预渲染的静态外壳。运行时它默认[在内存中](../api-reference/directives/use-cache.md#runtime-caching-considerations)缓存，这种缓存不会跨 serverless 请求持久化，因此它可能在每次请求时重新计算。要获得持久且共享的缓存，请使用 [`'use cache: remote'`](../api-reference/directives/use-cache-remote.md)。

采用这种模式，[预取](#prefetching)可以在客户端跳转期间用用户真实的会话来预渲染 `<CachedContent />`，并在点击之前就准备好结果。即使服务端条目在请求之间很少存活，这种做法依然有效，因为你赋予的生命周期让结果能够加入预取，并且客户端会在其 [`cacheLife`](../api-reference/functions/cacheLife.md) 的 `stale` 窗口内把它视为新鲜内容。

## 静态、缓存与流式渲染

下面是一个完整示例，展示静态内容、缓存的动态内容和流式渲染的动态内容如何在一个页面上协同工作：

```tsx title="app/blog/page.tsx"
import { Suspense } from 'react'
import { cookies } from 'next/headers'
import { cacheLife, cacheTag } from 'next/cache'
import Link from 'next/link'

export default function BlogPage() {
  return (
    <>
      {/* Static content - prerendered automatically */}
      <header>
        <h1>Our Blog</h1>
        <nav>
          <Link href="/">Home</Link> | <Link href="/about">About</Link>
        </nav>
      </header>

      {/* Cached dynamic content - included in the static shell */}
      <BlogPosts />

      {/* Runtime dynamic content - streams at request time */}
      <Suspense fallback={<p>Loading your preferences...</p>}>
        <UserPreferences />
      </Suspense>
    </>
  )
}

type Post = { id: string; title: string; author: string; date: string }

// Everyone sees the same blog posts (revalidated every hour)
async function BlogPosts() {
  'use cache'
  cacheLife('hours')
  cacheTag('posts')

  const res = await fetch('https://api.vercel.app/blog')
  const posts: Post[] = await res.json()

  return (
    <section>
      <h2>Latest Posts</h2>
      <ul>
        {posts.map((post) => (
          <li key={post.id}>
            <h3>{post.title}</h3>
            <p>
              By {post.author} on {post.date}
            </p>
          </li>
        ))}
      </ul>
    </section>
  )
}

// UI that depends on a value stored in cookies
async function UserPreferences() {
  const theme = (await cookies()).get('theme')?.value || 'light'
  const favoriteCategory = (await cookies()).get('category')?.value

  return (
    <aside>
      <p>Your theme: {theme}</p>
      {favoriteCategory && <p>Favorite category: {favoriteCategory}</p>}
    </aside>
  )
}
```

在预渲染期间，页头（静态）和博客文章（通过 `use cache` 缓存）会成为静态外壳的一部分，用户偏好设置的回退 UI 也一样。存储在 cookie 中的 UI 偏好则在请求时流式传入。

在这里读取 `cookies()` 不会像之前的渲染模型那样让整个路由选择动态渲染。Suspense 边界在运行时访问发生的位置提供回退 UI，而静态和缓存的内容仍然随初始 HTML 一起发送。

正如 `<Suspense>` 包住异步访问，**错误边界**包住失败：把它们包裹在渲染时可能出错的子树上。组件级边界使用 [`catchError`](../api-reference/functions/catchError.md)，路由级边界使用 [`error.js`](../api-reference/file-conventions/error.md) 文件约定。

在构建过程中请注意，在 [`generateMetadata`](../api-reference/functions/generate-metadata.md#with-cache-components) 和 [`generateViewport`](../api-reference/functions/generate-viewport.md#with-cache-components) 内部，未缓存的获取或运行时数据访问会像在页面中一样给出相同的提示和错误，引导你得到预期的渲染结果。关于参数值已知与未知两种情况下的增量静态再生，请参阅[配合 Cache Components 的 ISR](../guides/incremental-static-regeneration-cache-components.md)。

## 随机值与时间戳

`Math.random()`、`Date.now()` 或 `crypto.randomUUID()` 之类的操作每次执行都会产生不同的值。Cache Components 要求你显式处理它们。

> **Good to know:**
>
> `performance.now()` 用于遥测，因此 Next.js 不会把它当作需要防护的值。请用它来计时，并把结果传给日志或指标系统，而不是渲染出来。

**要每次请求生成唯一值**，请在这些操作之前调用 [`connection()`](../api-reference/functions/connection.md) 把执行推迟到请求时，并用 `<Suspense>` 包裹组件：

```tsx highlight={1,4-6} title="page.tsx"
import { connection } from 'next/server'
import { Suspense } from 'react'

async function UniqueContent() {
  await connection()
  const uuid = crypto.randomUUID()
  return <p>Request ID: {uuid}</p>
}

export default function Page() {
  return (
    <Suspense fallback={<p>Loading...</p>}>
      <UniqueContent />
    </Suspense>
  )
}
```

或者，你也可以**缓存结果**，让所有用户在重新验证之前看到相同的值：

```tsx title="page.tsx"
export default async function Page() {
  'use cache'
  const buildId = crypto.randomUUID()
  return <p>Build ID: {buildId}</p>
}
```

你不需要记住哪些操作会这样表现。开发浮层会根据调用给出 **blocking-prerender-random**、**blocking-prerender-current-time** 或 **blocking-prerender-crypto** 提示，并提供这些修复：

动态：[在每次请求时生成](https://nextjs.org/docs/messages/blocking-prerender-random#generate-on-every-request)

```
await connection()
const id = Math.random()
return <Item id={id} />
```

缓存：[缓存该值](https://nextjs.org/docs/messages/blocking-prerender-random#cache-the-random-value)

```
function RandomId() {
  "use cache"
  return String(Math.random())
```

## 可预测的值

与可能在多次渲染之间变化的随机值和时间戳不同，模块导入、同步 I/O 和纯计算每次运行都会产生相同的结果。只使用这些操作的组件会被自动预渲染，其输出在构建时成为静态 HTML 的一部分。

```tsx title="page.tsx"
import fs from 'node:fs'

export default async function Page() {
  const constants = await import('./constants.json')
  const content = fs.readFileSync('./config.json', 'utf-8')
  const items = JSON.parse(content).items ?? []

  return (
    <div>
      <h1>{constants.appName}</h1>
      <ul>
        {items.map((item) => (
          <li key={item.id}>{item.value}</li>
        ))}
      </ul>
    </div>
  )
}
```

> **Good to know:**
>
> 这包括对具有同步 API 的嵌入式数据库的查询，例如 `better-sqlite3` 或 Node.js 内置的 [`node:sqlite`](https://nodejs.org/api/sqlite.html)。如果你需要从同步来源获取每次请求的数据，请在查询前调用 [`connection()`](../api-reference/functions/connection.md)。

有些异步 API 会读取不依赖传入请求的本地资源，例如字体或配置文件。当这些资源在每次请求中都预期相同时，请在模块作用域中读取一次，而不是在渲染期间读取

如果数据应当在渲染期间计算并跨请求复用，请把读取包在 [`use cache`](../api-reference/directives/use-cache.md) 中。如果数据依赖传入请求或预期会随时间变化，请在请求时渲染阶段读取它。

```tsx title="page.tsx"
import { readFile } from 'node:fs/promises'

const content = await readFile('./config.json', 'utf-8')
const items = JSON.parse(content).items ?? []

export default function Page() {
  return (
    <ul>
      {items.map((item) => (
        <li key={item.id}>{item.value}</li>
      ))}
    </ul>
  )
}
```

在这个示例中，配置文件在每次请求中都预期相同，因此在模块作用域中读取一次。如果在组件内部调用 `await readFile()`，它会被视为未缓存数据，必须在 `use cache` 内部访问，或放在 `<Suspense>` 边界之后。由于该文件不依赖请求且预期不会变化，模块作用域是最简单的选择。

## 预渲染

在构建时，Next.js 会渲染路由的组件树。每个组件如何被处理取决于它使用的 API：

- [`use cache`](#usage)：结果会被缓存并加入静态外壳，前提是其生命周期[不会太短](../api-reference/functions/cacheLife.md#prerendering-behavior)
- [`<Suspense>`](#streaming-uncached-data)：回退 UI 会加入静态外壳，内容在请求时流式传入
- [可预测的值](#predictable-values)：模块导入、`fs.readFileSync` 和纯计算在预渲染期间完成，并自动加入静态外壳
- [随机值与时间戳](#random-values-and-timestamps)：使用 `connection()` + `<Suspense>` 获得每次请求唯一的值，或用 `use cache` 在所有用户之间共享同一个值

这会生成一个静态外壳，由用于首次页面加载的 HTML 和用于客户端导航的序列化 [RSC Payload](./server-and-client-components.md#on-the-server) 组成，确保无论用户是直接访问 URL 还是从其他页面跳转，浏览器都能立即收到完整渲染的内容。这种渲染方式称为 **Partial Prerendering（PPR）**，是启用 Cache Components 后的默认行为。

![部分重新渲染的产品页，显示静态导航和产品信息，以及动态的购物车和推荐产品](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/learn/light/thinking-in-ppr.png)

生成的每个静态外壳都可以直接从 CDN 提供，无需经过上游服务器。这让直接访问变得[即时](#instant-navigation)。

路由的静态外壳中包含什么，取决于构建时已知的信息。当路由的[动态参数](../api-reference/functions/generate-static-params.md)已知时，外壳包含这些具体内容，而其余未缓存或运行时的数据仍在各自的 `<Suspense>` 回退之后流式传入。当参数未知时，可复用且与 URL 无关的版本就是[**App Shell**](../glossary.md#app-shell)：同样的静态外壳，只是与参数相关的部分留在回退之后。[增量静态再生](#incremental-static-regeneration)会在首次访问之后补全具体版本。

Next.js 要求你显式处理无法在预渲染期间完成渲染的组件。它会在开发浮层和开发服务器控制台中给出验证提示，指明路由并给出修复方式（缓存该访问、把它移入 `<Suspense>` 边界，或让该路由退出该机制）。这项校验确保每个路由都能生成静态外壳，从而让直接访问保持即时。

![示意图：客户端上的部分渲染页面，正在流式传输的部分显示加载 UI。](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/server-rendering-with-streaming.png)

> **🎥 观看：**
>
> 为什么要用 Partial Prerendering，以及它是如何工作的 → [YouTube（10 分钟）](https://www.youtube.com/watch?v=MTcPrTIBkpA)。

### 最大化静态外壳

异步工作所在的位置在树中越深，页面能被预渲染的部分就越多。这正是 Cache Components 所鼓励的结构模式：一种值得到处应用的通用实践，也是后续即时导航与预取的基础。它适用于所有[运行时 API](#working-with-runtime-apis)以及数据获取等异步操作。

考虑一个在顶层解构 `params` 的布局：

```tsx title="app/shop/[slug]/layout.tsx"
export default async function Layout({
  children,
  params,
}: LayoutProps<'/shop/[slug]'>) {
  const { slug } = await params

  return (
    <div>
      <Sidebar />
      <h1>{slug}</h1>
      {children}
    </div>
  )
}
```

如果这个参数是动态的（不是由 [`generateStaticParams`](../api-reference/functions/generate-static-params.md) 提供的），它就是运行时数据，该布局无法被预渲染。

不过，通常可以在树的更下层读取参数值。不要在布局层级 await，而是把 params promise 往下传，在那里 await：

```tsx highlight={3-4,11-16} title="app/shop/[slug]/layout.tsx"
import { Suspense } from 'react'

// Not async: this layout never awaits params
export default function Layout({
  children,
  params,
}: LayoutProps<'/shop/[slug]'>) {
  return (
    <div>
      <Sidebar />
      <Suspense fallback={<h1>Loading...</h1>}>
        {/* await happens inside the boundary, so the shell still renders */}
        {params.then(({ slug }) => (
          <SlugHeading slug={slug} />
        ))}
      </Suspense>
      {children}
    </div>
  )
}

function SlugHeading({ slug }: { slug: string }) {
  return <h1>{slug}</h1>
}
```

现在 `<Sidebar />`、`{children}` 和 Suspense 回退都是静态外壳的一部分，只有 `SlugHeading` 在请求时流式传入。你也可以传递整个 `params` promise，在子组件中 await。

同样的原则适用于 `cookies()`、`headers()`、`searchParams` 和数据获取。相关模式请参阅[用 `React.cache` 复用数据](./fetching-data.md#reusing-data-with-reactcache)。

完整工作流请参阅[优化静态外壳](../guides/optimizing-the-static-shell.md)。

### 即时导航

Cache Components 在 16.0.0 中发布，并附带了对直接访问路由会生成静态外壳的校验。客户端导航则不同：覆盖直接访问的 `<Suspense>` 边界在跳转期间可能不参与渲染。当框架介入时，把这种结构做对会更容易。Cache Components 现在也会校验这些导航，给出提示和错误，引导你让到该路由的导航变得即时。例如，用 `<Suspense>` 包裹数据、用 `use cache` 缓存数据，或改变访问发生的位置。

示例和检查工具请参阅[即时导航指南](../guides/instant-navigation.md)。

### 预取

启用 [Partial Prefetching](../api-reference/config/next-config-js/partialPrefetching.md) 后，路由器默认会预取每个路由的 [App Shell](../glossary.md#app-shell)。App Shell 包含静态内容以及由 `cookies()` 和 `headers()` 派生出的会话数据。要同时预取依赖链接 **URL 数据**（例如 `searchParams` 或动态 `params`）的缓存内容，请在该链接上设置 `prefetch={true}`。

当指向 [Partial Prefetching](../api-reference/config/next-config-js/partialPrefetching.md) 路由的 [`<Link prefetch={true}>`](../api-reference/components/link.md#prefetch) 进行预取时，Next.js 会在预取时再次渲染该路由的组件树，这一次会解析目标 URL。规则相同，但由于 `searchParams` 和 `params` 已在作用域内，树中能解析的部分更多：

- 用从运行时 API 提取的值（作为参数传入）调用的 [`use cache`](#usage) 会加入按链接的预取
- [`use cache: private`](../api-reference/directives/use-cache-private.md) 在服务端执行，直接读取运行时数据，并作为按链接预取的一部分把结果缓存在浏览器中
- [`<Suspense>`](#streaming-uncached-data) 回退会留在预取的 UI 中，而未缓存的内容在请求时流式传入

这种按链接的预取会包含在目标 URL 已知之后才解析出的缓存内容。每个可预取的链接都会产生一次服务端调用。

例如，假设有一个从 URL 读取 `searchParams` 的搜索页面：

```tsx title="app/search/page.tsx"
import { Suspense } from 'react'

export default function SearchPage(props: PageProps<'/search'>) {
  return (
    <Suspense fallback={<p>Loading results...</p>}>
      <Results searchParams={props.searchParams} />
    </Suspense>
  )
}

async function Results({
  searchParams,
}: Pick<PageProps<'/search'>, 'searchParams'>) {
  const { q } = await searchParams
  const results = await search(q)
  return (
    <ul>
      {results.map((result) => (
        <li key={result.id}>{result.title}</li>
      ))}
    </ul>
  )
}

async function search(query: string | string[] | undefined) {
  'use cache'
  return db.search(query)
}
```

在直接访问时，`<Results>` 在回退之后流式传入。

当指向 `/search?q=shoes` 的 [`<Link>`](../api-reference/components/link.md) 被预取时，框架会从链接的 URL 中解析 `searchParams`，因此缓存中的 `search` 结果会在点击之前纳入运行时预渲染。浏览器随后会复用它，直到其 [`stale`](../api-reference/functions/cacheLife.md#stale) 时间过去或 `searchParams` 发生变化。

要了解 `<Link>` 预取的行为以及如何采用它，请参阅[采用 Partial Prefetching](../guides/adopting-partial-prefetching.md)。

完整模式请参阅[优化预取指南](../guides/optimizing-prefetching.md)，所有模式请参阅 [`prefetch` 参考](../api-reference/file-conventions/route-segment-config/prefetch.md)。

## 缓存内容存储在哪里

缓存函数的输出会被序列化为 **RSC payload**，在构建时或运行时生成。其他一切都基于这个 payload 工作。Next.js 把它渲染为 HTML、保存在服务端或远程存储中，或发送到浏览器，而 [`cacheLife`](../api-reference/functions/cacheLife.md) 决定每份副本保持新鲜多久：

- **预渲染输出。** payload 会被渲染为 HTML，自托管时 HTML 与 RSC payload 存储在磁盘上，或存储在 CDN 之后你平台的持久化存储中。直接访问会得到 HTML，客户端导航会得到 RSC payload。二者合起来在构建时构成[静态外壳](#prerendering)，在 [ISR](#incremental-static-regeneration) 升级之后构成具体页面，由 [`revalidate`](../api-reference/functions/cacheLife.md#revalidate) 和 [`expire`](../api-reference/functions/cacheLife.md#expire) 控制何时重建。
- **共享存储。** 默认情况下结果保存在每个实例的内存存储中，在 serverless 环境中是临时的。[`use cache: remote`](../api-reference/directives/use-cache-remote.md) 会把它移到跨实例共享的持久化[缓存处理器](../api-reference/config/next-config-js/cacheHandlers.md)，这会带来一次网络往返，只有在**命中率很高**时才划算。
- **浏览器。** payload 会被包含在为客户端导航或[预取](#prefetching)发送的 RSC 中，浏览器会在其 [`stale`](../api-reference/functions/cacheLife.md#stale) 窗口内保持它新鲜。[`use cache: private`](../api-reference/directives/use-cache-private.md) 的结果只存在这里。

> **Good to know:**
>
> 读取 `cookies()` 或 `headers()` 的 [App Shell](../glossary.md#app-shell) 是会话专属的，在客户端按会话缓存，而不是放在共享的服务端缓存中。

预渲染输出和内存存储的作用域都是单次部署。新的部署会构建新的预渲染内容，并从空的内存存储开始。持久化[缓存处理器](../api-reference/config/next-config-js/cacheHandlers.md)（例如 [`use cache: remote`](../api-reference/directives/use-cache-remote.md) 背后的那个）中的条目在缓存函数代码未变时可以延续，因为[缓存键](../api-reference/directives/use-cache.md#cache-keys)由该代码派生。各环境的具体行为请参阅[运行时缓存注意事项](../api-reference/directives/use-cache.md#runtime-caching-considerations)，配置服务端缓存请参阅[自托管](../guides/self-hosting.md#caching-and-isr)。

> **Good to know:**
>
> 在使用 Turbopack 的生产构建中，条目会延续到新的部署。使用 webpack 时，它们的作用域限于单次部署。请参阅[跨部署持久化](../api-reference/directives/use-cache-remote.md#persistence-across-deploys)。

## 增量静态再生

在带有动态参数段的路由中，[`generateStaticParams`](../api-reference/functions/generate-static-params.md) 会在构建时预渲染你列出的 URL。任何其他 URL 都会立即返回 [App Shell](../glossary.md#app-shell)，然后在后台用此时已知的参数升级，并缓存起来供下一位访问者使用。

完整演练请参阅[配合 Cache Components 的 ISR](../guides/incremental-static-regeneration-cache-components.md)。

## 机器人与爬虫

借助 [Partial Prerendering](#prerendering)，元数据可以是动态的，而页面其余部分被预渲染进静态外壳。外壳会立即返回，元数据随后流式传入。有些机器人和爬虫无法处理这种情况，它们需要看到元数据包含在文档的 `<head>` 标签中。Next.js 通过 user agent 识别它们，跳过静态外壳，并在请求时动态渲染页面。

构建时预渲染可用的数据源在请求时也必须可用。否则渲染可能抛错，这些机器人会收到 500 错误。关于这涵盖哪些 user agent 以及如何修改列表，请参阅流式渲染指南中的[机器人与爬虫](../guides/streaming.md#bots-and-crawlers)。

## 后续步骤

进一步了解重新验证以及本页提到的 API。

- [重新验证](./revalidating.md)：了解如何使用基于时间和按需策略重新验证缓存数据。
- [use cache](../api-reference/directives/use-cache.md)：了解如何使用 "use cache" 指令在 Next.js 应用中缓存数据。
- [cacheComponents](../api-reference/config/next-config-js/cacheComponents.md)：了解如何在 Next.js 中启用 cacheComponents 标志。
- [即时导航](../guides/instant-navigation.md)：了解如何组织应用以预取和预渲染更多内容，从而实现即时的页面加载和客户端导航。
