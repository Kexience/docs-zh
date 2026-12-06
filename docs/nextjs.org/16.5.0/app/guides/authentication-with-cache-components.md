---
source_url: https://nextjs.org/docs/app/guides/authentication-with-cache-components
source_hash: sha256:837898865e20791e214677058d853febdbdc5f8918fdd5811d297dc8847299c2
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何使用 Cache Components 实现身份验证

启用 [Cache Components](../getting-started/caching.md) 后，会话读取发生在请求时，因此无法预渲染进静态外壳。已通过身份验证的 UI 会改为在 `<Suspense>` 边界之后流式渲染，而由会话派生出的数据仍然可以被缓存。

示例使用 [iron-session](https://github.com/vvo/iron-session) 处理加密的 cookie 会话，但这些模式适用于任何会话或身份验证库。关于完整可运行的版本，请参阅 [with-iron-session-cache-components 示例](https://github.com/vercel/next.js/tree/canary/examples/with-iron-session-cache-components)。

## 前提条件

启用 [`cacheComponents`](../api-reference/config/next-config-js/cacheComponents.md)：

```ts title="next.config.ts"
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  cacheComponents: true,
}

export default nextConfig
```

本指南涵盖使用 Cache Components 进行身份验证的代码模式：在请求时读取会话、流式渲染已通过身份验证的 UI，以及缓存由会话派生的数据。它假定你已熟悉 Cache Components（如果不熟悉，请先阅读[缓存](../getting-started/caching.md)），并且已经在登录时设置好会话。

关于本指南所依托的基础知识，我们推荐两篇指南：

- [身份验证](./authentication.md)涵盖注册、登录、会话管理、授权和数据访问层。
- [数据安全](./data-security.md)涵盖把数据访问保留在服务端，以及让敏感数据不出现在客户端。

## 迁移现有应用

启用 Cache Components 后，即时导航校验会标记每一个读取会话的路由，因为请求读取无法预渲染进静态外壳。你不必在发布前全部解决。在页面或布局上设置 [`export const instant = false`](./instant-navigation.md#opting-out)，让它继续在服务端阻塞，然后逐个路由采用下面的模式。完整的迁移流程请参阅[迁移到 Cache Components](./migrating-to-cache-components.md#following-validation)。

## 步骤 1：读取当前用户

读取当前用户会读取会话 cookie，然后查找该用户。请求读取不能成为静态外壳的一部分，因此它始终位于 [`<Suspense>`](../api-reference/file-conventions/loading.md) 边界之后，并在每次导航时流式渲染进来。

由于用户会话在一段时间内有效，添加缓存生存期可以让框架提前预取该内容。

不过，服务端指令无法赋予它这样的生存期：无论普通的 [`use cache`](../api-reference/directives/use-cache.md) 还是 [`use cache: remote`](../api-reference/directives/use-cache-remote.md) 都无法调用 `cookies()`，你也不能[提取出值再传进去](../getting-started/caching.md#passing-runtime-values-to-cached-functions)，因为：

- 会话辅助函数在其内部代码深处读取 cookie，因此没有东西可以提取出来。
- 校验它需要把令牌的过期时间与当前时间比较（iron-session 的 `unsealData` 会拒绝已过期的 seal），因此这次读取依赖于请求和时间。

这正是 [`use cache: private`](../api-reference/directives/use-cache-private.md) 的用途：它直接读取 `cookies()` 和 `headers()`，把结果只保留在浏览器中，绝不留在服务端。

私有作用域保留在浏览器中，因此永远不会在服务端缓存。若要在服务端缓存，请提取一个值（例如 `userId`），并把它传入普通的 [`use cache`](../api-reference/directives/use-cache.md) 或 [`use cache: remote`](../api-reference/directives/use-cache-remote.md)。同样的模式也用于缓存由会话派生的数据，[步骤 4](#step-4-cache-session-derived-data)中有介绍。

```tsx title="lib/session.ts"
import 'server-only'
import { cookies } from 'next/headers'
import { sealData, unsealData } from 'iron-session'

export type SessionData = {
  userId?: string
}

const COOKIE_NAME = 'app_session'
const password = process.env.SESSION_PASSWORD!

export async function getSession(): Promise<SessionData> {
  const cookie = (await cookies()).get(COOKIE_NAME)?.value
  if (!cookie) {
    return {}
  }
  return unsealData<SessionData>(cookie, { password })
}
```

```tsx title="lib/auth.ts"
import 'server-only'
import { redirect } from 'next/navigation'
import { getSession } from './session'
import { findUserById } from './data'

export type User = {
  id: string
  name: string
}

export async function getCurrentUser(): Promise<User> {
  'use cache: private'

  const { userId } = await getSession()
  if (!userId) {
    redirect('/login')
  }

  const user = await findUserById(userId)
  if (!user) {
    redirect('/login')
  }

  return { id: user.id, name: user.name }
}
```

`redirect()` 调用通过抛出异常来中断渲染，而不是返回值，因此它们不会被缓存。只有已解析的用户会被缓存。

> **Good to know:**
>
> `use cache: private` 接受 `cookies()`、`headers()` 和 `searchParams`，但不接受 [`connection()`](../api-reference/functions/connection.md)。完整列表请参阅 [`use cache: private`](../api-reference/directives/use-cache-private.md)。

## 步骤 2：在不阻塞页面的情况下显示用户

读取会话的组件必须位于 [`<Suspense>`](../api-reference/file-conventions/loading.md) 边界之后。在 Cache Components 下，在边界之外读取 `cookies()` 会导致构建错误。该边界也是让页面其余部分保持快速的原因。边界之外的所有内容都会预渲染进[静态外壳](../getting-started/caching.md#prerendering)并立即加载，只要它是静态的，或者被包裹在 [`use cache`](../api-reference/directives/use-cache.md) 中且自身不读取运行时数据。只有边界之后的部分会等待请求。

```tsx title="app/page.tsx"
import { Suspense } from 'react'
import { getCurrentUser } from '@/lib/auth'
import { getAnnouncements } from '@/lib/data'

export default function Page() {
  return (
    <main>
      {/* Cached, so it prerenders into the static shell */}
      <Announcements />

      {/* Reads the session, so it streams in behind the boundary */}
      <Suspense fallback={<p>Loading your dashboard…</p>}>
        <Dashboard />
      </Suspense>
    </main>
  )
}

async function Announcements() {
  'use cache'
  const announcements = await getAnnouncements()
  return (
    <ul>
      {announcements.map((announcement) => (
        <li key={announcement}>{announcement}</li>
      ))}
    </ul>
  )
}

async function Dashboard() {
  const user = await getCurrentUser()
  return <h1>Welcome, {user.name}</h1>
}
```

在布局中对会话使用顶层 `await`，会把整个段（包括 `{children}`）挡在该请求之后，因此请把它下推到边界内的组件中。请参阅[下推动态访问](./streaming.md#push-dynamic-access-down)。

> **Good to know:**
>
> `getCurrentUser` 会读取会话、校验它，并返回一个精简的用户。把这些读取集中在一个函数中就是[数据访问层](./authentication.md#creating-a-data-access-layer-dal)模式。

## 步骤 3：在组件之间共享用户

你不必在每个需要用户的组件中重复读取会话。读取一次，然后把它交给你想要的任意多个服务器组件和客户端组件。

服务器组件可以直接调用 `getCurrentUser()`。若要在不逐层传递 props 的情况下触达客户端组件，请创建一次 promise，通过上下文传递它，并用 [`use()`](https://react.dev/reference/react/use) 解包。即使 `getCurrentUser()` 使用了 `use cache: private`，你也可以在布局顶部创建该 promise。通用模式请参阅[在上下文提供者中使用 React 的 `use`](./single-page-applications.md#using-reacts-use-within-a-context-provider)。

```tsx title="app/user-provider.tsx"
'use client'

import { createContext, use } from 'react'
import type { ReactNode } from 'react'
import type { User } from '@/lib/auth'

const UserContext = createContext<Promise<User> | null>(null)

export function UserProvider({
  userPromise,
  children,
}: {
  userPromise: Promise<User>
  children: ReactNode
}) {
  return <UserContext value={userPromise}>{children}</UserContext>
}

export function useUser() {
  const userPromise = use(UserContext)
  if (!userPromise) {
    throw new Error('useUser must be used within a UserProvider')
  }
  return use(userPromise)
}
```

服务器组件创建 promise 并把它交给提供者，而不等待它。然后每个消费者都在 `<Suspense>` 边界之后读取它，因此布局的其余部分无需等待会话即可渲染：

```tsx title="app/page.tsx"
function Dashboard() {
  const userPromise = getCurrentUser()

  return (
    <UserProvider userPromise={userPromise}>
      <Suspense fallback={<span>Loading…</span>}>
        <UserBadge />
      </Suspense>
    </UserProvider>
  )
}
```

客户端组件调用 `useUser()` 获取当前用户。由于 `use()` 会挂起直到 promise 解析，请让该组件保持在 `<Suspense>` 边界之后：

```tsx title="app/user-badge.tsx"
'use client'

import { useUser } from './user-provider'

export function UserBadge() {
  const user = useUser()
  return <span>Signed in as {user.name}</span>
}
```

> **Good to know:**
>
> 只暴露客户端需要的内容。`getCurrentUser` 辅助函数返回精简的 `{ id, name }`，而不是原始会话。若要防止敏感字段传到客户端，请参阅 [`taintUniqueValue`](https://react.dev/reference/react/experimental_taintUniqueValue)。

## 步骤 4：缓存由会话派生的数据

现在你已经拿到了用户，可以用两种方式之一缓存为其获取的数据。把用户 id 传入普通的 [`use cache`](../api-reference/directives/use-cache.md) 函数，会把结果保留在服务端，并以该 id 作为键（它成为[缓存键](../api-reference/directives/use-cache.md#cache-keys)的一部分），之后可以用 [`cacheTag`](../api-reference/functions/cacheTag.md) 使其失效。在 [`use cache: private`](../api-reference/directives/use-cache-private.md) 作用域内读取它，则只把它保留在浏览器中，绝不留在服务端——当需求禁止在服务端存储某些数据（哪怕是临时存储）时，这一点很重要。示例传入的是 id，因为这些笔记带有标签，并在发生变化时被刷新。

普通的 `use cache` 作用域无法读取 `cookies()`，因此导出的函数会解析用户，并只把 id 传给被缓存的函数：

```tsx title="lib/data.ts"
import 'server-only'
import { cacheLife, cacheTag } from 'next/cache'
import { getCurrentUser } from './auth'

export async function getNotes() {
  const user = await getCurrentUser()
  return getNotesByUserId(user.id)
}

async function getNotesByUserId(userId: string) {
  'use cache'
  cacheTag(`notes:${userId}`)
  cacheLife('minutes')

  return db.query.notes.findMany({
    where: (notes, { eq }) => eq(notes.userId, userId),
  })
}
```

让 `getNotesByUserId` 不被导出，这样调用方就无法通过传入不同的 id 来请求其他用户的 notes。在导出的 getter 内部解析用户，正是这种安全性的来源。请参阅[数据安全](./data-security.md#data-access-layer)。

从一个渲染这些笔记的服务器组件中调用它。这里没有用户 id 需要传入，而 getter 内部的 `getCurrentUser()` 调用会命中私有缓存，因此会话不会被再次读取：

```tsx title="app/page.tsx"
async function Notes() {
  const notes = await getNotes()
  // ...
}
```

> **Good to know: 缓存键和标签以明文存储。** 被缓存函数的参数和捕获的变量会被序列化进它的缓存键，`cacheTag` 的值则按原样存储。两者都不做哈希：默认缓存把它们作为明文映射键和标签列表保存，[远程缓存](../api-reference/directives/use-cache-remote.md)也以同样的方式接收它们。请使用用户 id 之类的稳定标识符作为键和标签，并让密钥和敏感个人数据（令牌、密码、原始邮箱）远离参数和标签。

在服务端，普通的 `use cache` 会尽力把条目保留在内存中：它在压力下会被逐出，在无服务器环境中也不会跨实例持久化。如果这些数据必须在多个实例和请求之间存活，请选择 [`use cache: remote`](../api-reference/directives/use-cache-remote.md) 以获得持久、共享的存储，此时[你所选择的缓存键](../api-reference/directives/use-cache-remote.md#cache-key-considerations)会决定你的命中率。

## 步骤 5：更新由会话派生的数据

当[服务器操作](../getting-started/mutating-data.md)更改用户数据时，请用相同的标签调用 [`updateTag`](../api-reference/functions/updateTag.md) 来刷新被缓存的条目。在操作内部重新读取会话，使其自行完成授权，而不是信任客户端。关于这一点为何重要，请参阅[使用服务器操作进行身份验证](./authentication.md#server-actions)。

```ts title="app/actions.ts"
'use server'
import { redirect } from 'next/navigation'
import { updateTag } from 'next/cache'
import { getSession } from '@/lib/session'
import { saveNote } from '@/lib/data'

export async function addNote(formData: FormData) {
  const { userId } = await getSession()
  if (!userId) {
    redirect('/login')
  }

  const note = String(formData.get('note') ?? '').trim()
  if (note) {
    await saveNote(userId, note)
    updateTag(`notes:${userId}`)
  }
}
```

## 步骤 6：让已通过身份验证的导航变为即时

被缓存的读取本身就有生存期，因此这大多会自行发生。除非你自行设置，`use cache: private` 作用域使用 [`default` 配置档](../api-reference/functions/cacheLife.md#preset-cache-profiles)（五分钟的 `stale`），而读取会话的路由会生成一个按会话区分的 [App Shell](../glossary.md#app-shell)，其中包含已通过身份验证的内容，并按会话预取和缓存。导航到它已经是即时的。

有两件事让它保持如此：

- 如果你用 [`cacheLife`](../api-reference/functions/cacheLife.md) 调整生存期，请让 `stale` 保持在 30 秒或以上。低于这个值，该作用域就会退出预取。请参阅 [`cacheLife` 客户端缓存行为](../api-reference/functions/cacheLife.md#client-cache-behavior)。
- 同时依赖 URL（`params` 或 `searchParams` 的值）的路由，需要在指向它的链接上使用 [`<Link prefetch={true}>`](../api-reference/components/link.md#prefetch)。这会启用[逐链接预取](./optimizing-prefetching.md)，在点击之前就解析好该链接对应的数据。

```tsx title="app/page.tsx"
<Link href={`/notes/${note.id}`} prefetch={true}>
  {note.text}
</Link>
```

为此，目标页面需要 [Partial Prefetching](./adopting-partial-prefetching.md)，因此请启用 [`partialPrefetching`](../api-reference/config/next-config-js/partialPrefetching.md) 标志，或在该段上设置 `prefetch = 'partial'`。在值得付出等待代价的地方添加该 prop：这种预取每个链接会消耗一次服务器调用，因此一个由 `/chat/[id]` 链接组成的侧边栏会为每一项付出这个代价。

## 常见陷阱

- **在普通的 `use cache` 函数内部读取 `cookies()` 或 `headers()`。** 这会抛出错误。请在外部读取请求并把值传进去，或使用 `use cache: private`。
- **把密钥或个人数据放进缓存键或标签。** 参数和 `cacheTag` 值以明文存储。应使用稳定标识符作为键和标签，而不是敏感输入。
- **在授权上信任客户端。** UI 检查会隐藏元素，但不会保护数据。请在每个服务器操作和[路由处理器](../api-reference/file-conventions/route.md)中、靠近数据的位置重新验证会话。请参阅[授权](./authentication.md#authorization)。

## 下一步

进一步了解 Next.js 中的身份验证、缓存和预取。

- [身份验证](./authentication.md)：了解如何在 Next.js 应用中实现身份验证。
- [缓存](../getting-started/caching.md)：了解如何在 Next.js 中缓存数据和 UI
- [获取数据](../getting-started/fetching-data.md)：了解如何获取数据并流式渲染依赖数据的内容。
- [优化预取](./optimizing-prefetching.md)：解析逐链接的 URL 数据，把会话数据纳入 App Shell，或把昂贵的工作推迟到后续的导航阶段。
- [use cache: private](../api-reference/directives/use-cache-private.md)：了解如何使用 "use cache: private" 指令来缓存访问运行时请求 API 的函数。
- [cacheTag](../api-reference/functions/cacheTag.md)：了解如何使用 cacheTag 函数在 Next.js 应用中管理缓存失效。
- [cacheComponents](../api-reference/config/next-config-js/cacheComponents.md)：了解如何在 Next.js 中启用 cacheComponents 标志。
