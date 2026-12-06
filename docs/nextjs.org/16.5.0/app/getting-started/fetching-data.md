---
source_url: https://nextjs.org/docs/app/getting-started/fetching-data
source_hash: sha256:8b6a155a26c542790afae685616880d51b189813a87d37787855901ac4f4a1c5
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 获取数据

本页将引导你了解如何在[服务器组件](#server-components)和[客户端组件](#client-components)中获取数据，以及如何[流式渲染](#streaming)依赖未缓存数据的组件。

## 获取数据

### 服务器组件

你可以使用任何异步 I/O 在服务器组件中获取数据，例如：

1. [`fetch` API](#with-the-fetch-api)
2. [ORM 或数据库](#with-an-orm-or-database)

#### 使用 `fetch` API

要使用 `fetch` API 获取数据，请将组件改为异步函数，并对 `fetch` 调用使用 await。例如：

**TypeScript**

```tsx title="app/blog/page.tsx" 
export default async function Page() {
  const data = await fetch('https://api.vercel.app/blog')
  const posts = await data.json()
  return (
    <ul>
      {posts.map((post) => (
        <li key={post.id}>{post.title}</li>
      ))}
    </ul>
  )
}
```

**JavaScript**

```jsx title="app/blog/page.js" 
export default async function Page() {
  const data = await fetch('https://api.vercel.app/blog')
  const posts = await data.json()
  return (
    <ul>
      {posts.map((post) => (
        <li key={post.id}>{post.title}</li>
      ))}
    </ul>
  )
}
```

> **Good to know:**
>
> - React 组件树中相同的 `fetch` 请求默认会被[记忆化](../glossary.md#memoization)，因此你可以在需要数据的组件中直接获取，而不必逐层传递 props。
> - `fetch` 请求默认不会被缓存，并且会阻塞页面渲染直到请求完成。使用 [`use cache`](../api-reference/directives/use-cache.md) 指令缓存结果，或将获取数据的组件包裹在 [`<Suspense>`](./caching.md#streaming-uncached-data) 中以在请求时流式发送最新数据。详情参见[缓存](./caching.md)。
> - 在开发过程中，你可以记录 `fetch` 调用以便更好地观察和调试。参见 [`logging` API 参考](../api-reference/config/next-config-js/logging.md)。

#### 使用 ORM 或数据库

由于服务器组件在服务器上渲染，凭据和查询逻辑不会被包含进客户端包，因此你可以使用 ORM 或数据库客户端安全地执行数据库查询。

**TypeScript**

```tsx title="app/blog/page.tsx" 
import { db, posts } from '@/lib/db'

export default async function Page() {
  const allPosts = await db.select().from(posts)
  return (
    <ul>
      {allPosts.map((post) => (
        <li key={post.id}>{post.title}</li>
      ))}
    </ul>
  )
}
```

**JavaScript**

```jsx title="app/blog/page.js" 
import { db, posts } from '@/lib/db'

export default async function Page() {
  const allPosts = await db.select().from(posts)
  return (
    <ul>
      {allPosts.map((post) => (
        <li key={post.id}>{post.title}</li>
      ))}
    </ul>
  )
}
```

你仍应确保请求经过正确的认证和授权。关于保护服务器端数据访问的最佳实践，参见[数据安全指南](../guides/data-security.md)。

### 流式渲染

当你在服务器组件中获取数据时，数据会在每个请求时于服务器上获取并渲染。如果你有任何慢速数据请求，整个路由都会被阻塞，直到所有数据都获取完成才能渲染。

为改善首次加载时间和用户体验，你可以将页面拆分成更小的*块*，并将这些块从服务器逐步发送到客户端。这称为流式渲染。深入了解流式渲染的工作方式（包括 HTTP 约定、基础设施考量与性能权衡），参见[流式渲染指南](../guides/streaming.md)。

![带流式渲染的服务器渲染工作方式](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/server-rendering-with-streaming.png)

在应用中使用流式渲染有两种方式：

1. 用 [`loading.js` 文件](#with-loadingjs)包裹页面
2. 用 [`<Suspense>`](#with-suspense)包裹组件

> **Good to know:**
>
> 机器人和爬虫的响应方式与浏览器不同。Next.js 会等待数据获取完成，发送完整渲染的页面，而不是逐步流式发送。参见[机器人与爬虫](../guides/streaming.md#bots-and-crawlers)。

#### 使用 `loading.js`

你可以在与页面相同的文件夹中创建 `loading.js` 文件，以在获取数据期间流式渲染**整个页面**。例如，要流式渲染 `app/blog/page.js`，请在 `app/blog` 文件夹中添加该文件。

![包含 loading.js 文件的 blog 文件夹结构](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/loading-file.png)

**TypeScript**

```tsx title="app/blog/loading.tsx" 
export default function Loading() {
  // Define the Loading UI here
  return <div>Loading...</div>
}
```

**JavaScript**

```jsx title="app/blog/loading.js" 
export default function Loading() {
  // Define the Loading UI here
  return <div>Loading...</div>
}
```

导航时，用户会立即看到布局和[加载状态](#creating-meaningful-loading-states)，同时页面正在渲染。渲染完成后，新内容会自动替换进来。

![加载 UI](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/loading-ui.png)

在幕后，`loading.js` 会[嵌套在 `layout.js` 内](./project-structure.md#component-hierarchy)，并自动将 `page.js` 文件及其下所有子级包裹在 `<Suspense>` 边界中。

![loading.js 概览](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/loading-overview.png)

因此，访问未缓存或运行时数据（例如 `cookies()`、`headers()` 或未缓存的 fetch）的布局不会回退到同一路由段的 `loading.js`。相反，它会阻塞导航，直到布局渲染完成。[缓存组件](./caching.md)通过构建时错误引导你避免这种情况。

要修复这个问题，请将未缓存的访问包裹在带 fallback 的独立 [`<Suspense>`](#with-suspense) 边界中，或把数据获取移到 `page.js` 中，让 `loading.js` 能够覆盖它。更多细节参见 [`loading.js`](../api-reference/file-conventions/loading.md)。

这就是为什么 `loading.js` 虽然能很好地流式渲染路由段，但仍推荐在更靠近运行时或未缓存数据访问的位置使用 `<Suspense>`。

#### 使用 `<Suspense>`

`<Suspense>` 让你能更细粒度地控制页面的哪些部分被流式渲染。例如，你可以立即展示 `<Suspense>` 边界之外的任何页面内容，并在边界内流式渲染博客文章列表。

**TypeScript**

```tsx title="app/blog/page.tsx" 
import { Suspense } from 'react'
import BlogList from '@/components/BlogList'
import BlogListSkeleton from '@/components/BlogListSkeleton'

export default function BlogPage() {
  return (
    <div>
      {/* This content will be sent to the client immediately */}
      <header>
        <h1>Welcome to the Blog</h1>
        <p>Read the latest posts below.</p>
      </header>
      <main>
        {/* If there's any dynamic content inside this boundary, it will be streamed in */}
        <Suspense fallback={<BlogListSkeleton />}>
          <BlogList />
        </Suspense>
      </main>
    </div>
  )
}
```

**JavaScript**

```jsx title="app/blog/page.js" 
import { Suspense } from 'react'
import BlogList from '@/components/BlogList'
import BlogListSkeleton from '@/components/BlogListSkeleton'

export default function BlogPage() {
  return (
    <div>
      {/* This content will be sent to the client immediately */}
      <header>
        <h1>Welcome to the Blog</h1>
        <p>Read the latest posts below.</p>
      </header>
      <main>
        {/* If there's any dynamic content inside this boundary, it will be streamed in */}
        <Suspense fallback={<BlogListSkeleton />}>
          <BlogList />
        </Suspense>
      </main>
    </div>
  )
}
```

#### 创建有意义的加载状态

即时加载状态是导航后立即向用户展示的 fallback UI。为获得最佳用户体验，我们建议设计有意义的加载状态，帮助用户理解应用正在响应。例如，你可以使用骨架屏和加载指示器，或使用未来屏幕中一小块但有意义的部分，比如封面图、标题等。

在开发环境中，你可以使用 [React Devtools](https://react.dev/learn/react-developer-tools) 预览并检查组件的加载状态。

### 客户端组件

在客户端组件中获取数据有两种方式：

1. React 的 [`use` API](https://react.dev/reference/react/use)
2. 社区库，例如 [SWR](https://swr.vercel.app/) 或 [React Query](https://tanstack.com/query/latest)

#### 使用 `use` API 流式发送数据

你可以使用 React 的 [`use` API](https://react.dev/reference/react/use)将数据从服务器[流式发送](#streaming)到客户端。首先在服务器组件中获取数据，并将 promise 作为 prop 传给客户端组件：

**TypeScript**

```tsx title="app/blog/page.tsx" 
import Posts from '@/app/ui/posts'
import { Suspense } from 'react'

export default function Page() {
  // Don't await the data fetching function
  const posts = getPosts()

  return (
    <Suspense fallback={<div>Loading...</div>}>
      <Posts posts={posts} />
    </Suspense>
  )
}
```

**JavaScript**

```jsx title="app/blog/page.js" 
import Posts from '@/app/ui/posts'
import { Suspense } from 'react'

export default function Page() {
  // Don't await the data fetching function
  const posts = getPosts()

  return (
    <Suspense fallback={<div>Loading...</div>}>
      <Posts posts={posts} />
    </Suspense>
  )
}
```

然后，在你的客户端组件中，使用 `use` API 读取该 promise：

**TypeScript**

```tsx title="app/ui/posts.tsx" 
'use client'
import { use } from 'react'

export default function Posts({
  posts,
}: {
  posts: Promise<{ id: string; title: string }[]>
}) {
  const allPosts = use(posts)

  return (
    <ul>
      {allPosts.map((post) => (
        <li key={post.id}>{post.title}</li>
      ))}
    </ul>
  )
}
```

**JavaScript**

```jsx title="app/ui/posts.js" 
'use client'
import { use } from 'react'

export default function Posts({ posts }) {
  const allPosts = use(posts)

  return (
    <ul>
      {allPosts.map((post) => (
        <li key={post.id}>{post.title}</li>
      ))}
    </ul>
  )
}
```

在上面的示例中，`<Posts>` 组件被包裹在 [`<Suspense>` 边界](https://react.dev/reference/react/Suspense)中。这意味着在 promise 解析期间会展示 fallback。进一步了解[流式渲染](#streaming)。

你可以在服务器上用 `await` 解析 promise，或在客户端组件中用 `use()` 解析。关于[何时在服务器组件或客户端组件中解析 Promise](https://react.dev/reference/react/use#resolve-promise-in-server-or-client-component)，React 有相关说明。要与多个客户端组件共享同一个 promise 而不是通过 prop 传递，请通过 context 提供它。参见[在 Context 提供者中使用 React 的 `use`](../guides/single-page-applications.md#using-reacts-use-within-a-context-provider)。

#### 社区库

你可以使用 [SWR](https://swr.vercel.app/) 或 [React Query](https://tanstack.com/query/latest) 等社区库在客户端组件中获取数据。这些库对缓存、流式渲染和其他功能有自己的语义。例如，使用 SWR：

**TypeScript**

```tsx title="app/blog/page.tsx" 
'use client'
import useSWR from 'swr'

const fetcher = (url) => fetch(url).then((r) => r.json())

export default function BlogPage() {
  const { data, error, isLoading } = useSWR(
    'https://api.vercel.app/blog',
    fetcher
  )

  if (isLoading) return <div>Loading...</div>
  if (error) return <div>Error: {error.message}</div>

  return (
    <ul>
      {data.map((post: { id: string; title: string }) => (
        <li key={post.id}>{post.title}</li>
      ))}
    </ul>
  )
}
```

**JavaScript**

```jsx title="app/blog/page.js" 
'use client'

import useSWR from 'swr'

const fetcher = (url) => fetch(url).then((r) => r.json())

export default function BlogPage() {
  const { data, error, isLoading } = useSWR(
    'https://api.vercel.app/blog',
    fetcher
  )

  if (isLoading) return <div>Loading...</div>
  if (error) return <div>Error: {error.message}</div>

  return (
    <ul>
      {data.map((post) => (
        <li key={post.id}>{post.title}</li>
      ))}
    </ul>
  )
}
```

关于直接在浏览器中获取数据、从服务器组件提供初始数据，以及协调库缓存与 Next.js 服务器和客户端缓存，参见[客户端数据获取](../guides/client-side-data-fetching.md)。

## 示例

### 顺序数据获取

当一个请求依赖另一个请求的数据时，就会发生顺序数据获取。

例如，`<Playlists>` 只能在 `getArtist()` 解析完成后才能获取数据，因为它需要 `artistID`：

**TypeScript**

```tsx title="app/artist/[username]/page.tsx" 
export default async function Page({
  params,
}: {
  params: Promise<{ username: string }>
}) {
  const { username } = await params
  // Get artist information
  const artist = await getArtist(username)

  return (
    <>
      <h1>{artist.name}</h1>
      {/* Show fallback UI while the Playlists component is loading */}
      <Suspense fallback={<div>Loading...</div>}>
        {/* Pass the artist ID to the Playlists component */}
        <Playlists artistID={artist.id} />
      </Suspense>
    </>
  )
}

async function Playlists({ artistID }: { artistID: string }) {
  // Use the artist ID to fetch playlists
  const playlists = await getArtistPlaylists(artistID)

  return (
    <ul>
      {playlists.map((playlist) => (
        <li key={playlist.id}>{playlist.name}</li>
      ))}
    </ul>
  )
}
```

**JavaScript**

```jsx title="app/artist/[username]/page.js" 
export default async function Page({ params }) {
  const { username } = await params
  // Get artist information
  const artist = await getArtist(username)

  return (
    <>
      <h1>{artist.name}</h1>
      {/* Show fallback UI while the Playlists component is loading */}
      <Suspense fallback={<div>Loading...</div>}>
        {/* Pass the artist ID to the Playlists component */}
        <Playlists artistID={artist.id} />
      </Suspense>
    </>
  )
}

async function Playlists({ artistID }) {
  // Use the artist ID to fetch playlists
  const playlists = await getArtistPlaylists(artistID)

  return (
    <ul>
      {playlists.map((playlist) => (
        <li key={playlist.id}>{playlist.name}</li>
      ))}
    </ul>
  )
}
```

在这个示例中，`<Suspense>` 让播放列表可以在艺术家数据加载完成后流式渲染。然而，页面在展示任何内容之前仍会等待艺术家数据。要避免这一点，你可以将整个页面组件包裹在 `<Suspense>` 边界中（例如使用 [`loading.js` 文件](#with-loadingjs)）以立即展示加载状态。

请确保你的数据源能快速解析第一个请求，因为它会阻塞其他所有内容。如果无法进一步优化该请求，可以考虑在数据不常变化时[缓存](./caching.md)结果。

### 并行数据获取

当路由中的数据请求被立即发起并同时开始时，就会发生并行数据获取。

默认情况下，[布局和页面](./layouts-and-pages.md)是并行渲染的。因此每个段都会尽快开始获取数据。

然而，在*任何*组件内，多个 `async`/`await` 请求如果依次排列，仍可能是顺序的。例如，`getAlbums` 会被阻塞，直到 `getArtist` 解析完成：

```tsx title="app/artist/[username]/page.tsx" 
import { getArtist, getAlbums } from '@/app/lib/data'

export default async function Page({ params }) {
  // These requests will be sequential
  const { username } = await params
  const artist = await getArtist(username)
  const albums = await getAlbums(username)
  return <div>{artist.name}</div>
}
```

通过调用 `fetch` 发起多个请求，然后用 [`Promise.all`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/all) 等待它们。请求在调用 `fetch` 时就开始。

**TypeScript**

```tsx highlight={3,8,24} title="app/artist/[username]/page.tsx" 
import Albums from './albums'

async function getArtist(username: string) {
  const res = await fetch(`https://api.example.com/artist/${username}`)
  return res.json()
}

async function getAlbums(username: string) {
  const res = await fetch(`https://api.example.com/artist/${username}/albums`)
  return res.json()
}

export default async function Page({
  params,
}: {
  params: Promise<{ username: string }>
}) {
  const { username } = await params

  // Initiate requests
  const artistData = getArtist(username)
  const albumsData = getAlbums(username)

  const [artist, albums] = await Promise.all([artistData, albumsData])

  return (
    <>
      <h1>{artist.name}</h1>
      <Albums list={albums} />
    </>
  )
}
```

**JavaScript**

```jsx highlight={3,8,20} title="app/artist/[username]/page.js" 
import Albums from './albums'

async function getArtist(username) {
  const res = await fetch(`https://api.example.com/artist/${username}`)
  return res.json()
}

async function getAlbums(username) {
  const res = await fetch(`https://api.example.com/artist/${username}/albums`)
  return res.json()
}

export default async function Page({ params }) {
  const { username } = await params

  // Initiate requests
  const artistData = getArtist(username)
  const albumsData = getAlbums(username)

  const [artist, albums] = await Promise.all([artistData, albumsData])

  return (
    <>
      <h1>{artist.name}</h1>
      <Albums list={albums} />
    </>
  )
}
```

> **Good to know:**
>
> 使用 `Promise.all` 时，如果其中一个请求失败，整个操作都会失败。要处理这种情况，你可以改用 [`Promise.allSettled`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/allSettled) 方法。

### 使用 `React.cache` 复用数据

对于不使用 `fetch` 的数据访问，例如 ORM 或数据库查询，请将函数包裹在 [`React.cache`](https://react.dev/reference/react/cache) 中。这样多个组件就能在同一请求内调用该函数并共享一份结果：

**TypeScript**

```ts title="app/lib/user.ts" 
import { cache } from 'react'
import { db, eq, users } from '@/lib/db'

export const getUser = cache(async (id: string) => {
  return db.query.users.findFirst({
    where: eq(users.id, id),
  })
})
```

**JavaScript**

```js title="app/lib/user.js" 
import { cache } from 'react'
import { db, eq, users } from '@/lib/db'

export const getUser = cache(async (id) => {
  return db.query.users.findFirst({
    where: eq(users.id, id),
  })
})
```

服务器组件可以直接调用 `getUser()`：

**TypeScript**

```tsx title="app/dashboard/page.tsx" 
import { getUser } from '../lib/user'

export default async function DashboardPage() {
  const user = await getUser('1')

  if (!user) {
    return null
  }

  return <h1>Dashboard for {user.name}</h1>
}
```

**JavaScript**

```jsx title="app/dashboard/page.js" 
import { getUser } from '../lib/user'

export default async function DashboardPage() {
  const user = await getUser('1')

  if (!user) {
    return null
  }

  return <h1>Dashboard for {user.name}</h1>
}
```

由于 `getUser` 用 `React.cache` 包裹，同一请求内使用相同 `id` 的调用会返回相同的记忆化结果。

> **Good to know:**
>
> [`React.cache`](https://react.dev/reference/react/cache#caveats) 的作用域仅限当前请求。每个请求都有各自的记忆化作用域，请求之间不会共享。

### 预加载数据

当组件在其他阻塞工作之后才渲染时，即使请求的输入已经可用，它的数据请求也会开始得很晚。预加载会提前发起请求，使其与该工作并行执行，从而避免请求瀑布。

要预加载数据，请在阻塞工作之前不带 `await` 地调用数据获取函数，然后在消费该结果的组件中调用同一个函数。

数据获取函数必须对相同的调用去重，这样组件才能复用预加载期间发起的请求。请使用以下方法之一：

- 对于 `fetch`，[相同请求会自动被记忆化](../api-reference/functions/fetch.md#memoization)。
- 对于 ORM 或数据库，请将数据获取函数包裹在 [`React.cache`](#reusing-data-with-reactcache) 中。
- 使用缓存组件时，请为数据获取函数添加 [`'use cache'`](../api-reference/directives/use-cache.md)。如果该函数读取 `cookies()` 或 `headers()` 等请求 API，请使用 [`'use cache: private'`](../api-reference/directives/use-cache-private.md)。

在生产环境中，对私有缓存函数的相同调用可以在一个请求内复用同一结果。这让组件能复用预加载期间发起的请求，而不会把结果跨请求存入服务器缓存。

请将预加载函数放在消费数据的组件旁边。这样如果你移动或删除该组件，也更容易找到这一依赖关系：

**TypeScript**

```tsx title="app/item/[id]/item.tsx" 
async function getItem(id: string) {
  const res = await fetch(`https://api.example.com/items/${id}`)
  return res.json()
}

export const preload = (id: string) => {
  void getItem(id)
}

export default async function Item({ id }: { id: string }) {
  const item = await getItem(id)
  return <div>{item.name}</div>
}
```

**JavaScript**

```jsx title="app/item/[id]/item.js" 
async function getItem(id) {
  const res = await fetch(`https://api.example.com/items/${id}`)
  return res.json()
}

export const preload = (id) => {
  void getItem(id)
}

export default async function Item({ id }) {
  const item = await getItem(id)
  return <div>{item.name}</div>
}
```

在另一个阻塞请求之前调用 `preload()`，以更早开始加载该项：

**TypeScript**

```tsx title="app/item/[id]/page.tsx" 
import Item, { preload } from './item'
import { checkIsAvailable } from '@/app/lib/data'

export default async function Page({
  params,
}: {
  params: Promise<{ id: string }>
}) {
  const { id } = await params

  preload(id)
  const isAvailable = await checkIsAvailable(id)

  return isAvailable ? <Item id={id} /> : null
}
```

**JavaScript**

```jsx title="app/item/[id]/page.js" 
import Item, { preload } from './item'
import { checkIsAvailable } from '@/app/lib/data'

export default async function Page({ params }) {
  const { id } = await params

  preload(id)
  const isAvailable = await checkIsAvailable(id)

  return isAvailable ? <Item id={id} /> : null
}
```

在 `checkIsAvailable()` 运行期间，该项的请求会继续进行。如果页面渲染 `<Item>`，相同的 `fetch` 调用会复用 `preload()` 发起的请求。

## 下一步

进一步了解高级数据获取模式和本页提到的功能。

- [SPA](../guides/single-page-applications.md)：Next.js 完全支持构建单页应用（SPA）。
- [数据安全](../guides/data-security.md)：了解 Next.js 内置的数据安全功能，以及保护应用数据的最佳实践。
- [fetch](../api-reference/functions/fetch.md)：扩展的 fetch 函数的 API 参考。
- [loading.js](../api-reference/file-conventions/loading.md)：loading.js 文件的 API 参考。
- [logging](../api-reference/config/next-config-js/logging.md)：配置在开发模式下运行 Next.js 时的终端日志行为，包括 fetch 日志、传入请求，以及将浏览器控制台日志转发到终端。
- [taint](../api-reference/config/next-config-js/taint.md)：启用对对象和值的污染标记。
