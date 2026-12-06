---
source_url: https://nextjs.org/docs/app/api-reference/file-conventions/parallel-routes
source_hash: sha256:05da88b719575c7802e6e862b323664a6c1f727682a401f277e289a721c1b0f7
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 并行路由

并行路由让你在同一布局中同时或按条件渲染一个或多个页面。它们适用于应用中高度动态的部分，例如仪表盘和社交网站的信息流。

例如，考虑一个仪表盘，你可以用并行路由同时渲染 `team` 和 `analytics` 页面：

![并行路由示意图](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/parallel-routes.png)

## 约定

### 插槽

并行路由用命名的**插槽**创建。插槽通过 `@folder` 约定定义。例如，以下文件结构定义了两个插槽：`@analytics` 和 `@team`：

![并行路由的文件系统结构](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/parallel-routes-file-system.png)

插槽作为 props 传给共享的父布局。对于上面的示例，`app/layout.js` 中的组件现在接收 `@analytics` 和 `@team` 插槽 props，并能与 `children` prop 并列地并行渲染它们：

**TypeScript**

```tsx title="app/layout.tsx" 
export default function Layout({
  children,
  team,
  analytics,
}: {
  children: React.ReactNode
  analytics: React.ReactNode
  team: React.ReactNode
}) {
  return (
    <>
      {children}
      {team}
      {analytics}
    </>
  )
}
```

**JavaScript**

```jsx title="app/layout.js" 
export default function Layout({ children, team, analytics }) {
  return (
    <>
      {children}
      {team}
      {analytics}
    </>
  )
}
```

然而，插槽**不是**路由段，也不影响 URL 结构。例如，对于 `/@analytics/views`，URL 会是 `/views`，因为 `@analytics` 是一个插槽。插槽会与常规的[页面](./page.md)组件组合，形成与该路由段关联的最终页面。因此，在同一路由段层级上，不能同时存在分别[预渲染](../../glossary.md#prerendering)和[动态渲染](../../glossary.md#dynamic-rendering)的插槽。如果一个插槽是动态的，该层级上的所有插槽都必须是动态的。

> **Good to know:**
>
> - `children` prop 是一个隐式插槽，不需要映射到文件夹。这意味着 `app/page.js` 等价于 `app/@children/page.js`。

### `default.js`

你可以定义一个 `default.js` 文件，在初始加载或整页刷新期间作为未匹配插槽的 fallback 渲染。

考虑以下文件夹结构。`@team` 插槽有 `/settings` 页面，但 `@analytics` 没有。

![并行路由未匹配的路由](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/parallel-routes-unmatched-routes.png)

导航到 `/settings` 时，`@team` 插槽会渲染 `/settings` 页面，同时 `@analytics` 插槽保持当前活跃的页面。

刷新时，Next.js 会为 `@analytics` 渲染 `default.js`。当命名插槽（`@team`、`@analytics` 等）可能处于未匹配状态时，它需要一个 `default.js` 文件，缺少该文件会导致构建失败。要为未匹配的命名插槽返回 `404`，请创建一个调用 [`notFound()`](../functions/not-found.md) 的 `default.js`：

**TypeScript**

```tsx title="app/@analytics/default.tsx" 
import { notFound } from 'next/navigation'

export default function Default() {
  notFound()
}
```

**JavaScript**

```jsx title="app/@analytics/default.js" 
import { notFound } from 'next/navigation'

export default function Default() {
  notFound()
}
```

此外，由于 `children` 是隐式插槽，你也需要创建 `default.js` 文件，以便在 Next.js 无法恢复父页面的活跃状态时为 `children` 渲染 fallback。与命名插槽不同，`children` 缺少 `default.js` 不会导致构建失败，而是为该路由渲染 `404`。

> **Good to know:**
>
> - 如果命名插槽位于 catch-all 段内，或其父段没有子路由，构建不要求该插槽提供 `default.js`。如果这样的插槽处于未匹配状态且没有 `default.js`，则会渲染 `404`。

## 行为

默认情况下，Next.js 会记录每个插槽的活跃*状态*（或子页面）。不过，插槽内渲染的内容取决于导航类型：

- [**软导航**](../../getting-started/linking-and-navigating.md#client-side-transitions)：客户端导航期间，Next.js 会执行[部分渲染](../../getting-started/linking-and-navigating.md#client-side-transitions)，改变插槽内的子页面，同时保持其他插槽的活跃子页面，即使它们与当前 URL 不匹配。
- **硬导航**：整页加载（浏览器刷新）之后，Next.js 无法确定与当前 URL 不匹配的插槽的活跃状态。此时它会为未匹配的插槽渲染 [`default.js`](#defaultjs) 文件。可能处于未匹配状态的命名插槽必须定义 `default.js`，而隐式的 `children` 插槽在 `default.js` 不存在时会渲染 `404`。

> **Good to know:**
>
> - 要求命名插槽提供 `default.js`，有助于确保你不会意外地在并非为其设计的页面上渲染并行路由。在 `default.js` 中使用 `notFound()` 为未匹配的路由渲染 `404`，或返回 `null` 以不渲染任何内容。

## 示例

### 配合 `useSelectedLayoutSegment(s)` 使用

[`useSelectedLayoutSegment`](../functions/use-selected-layout-segment.md) 和 [`useSelectedLayoutSegments`](../functions/use-selected-layout-segments.md) 都接受 `parallelRouteKey` 参数，让你可以读取插槽内活跃的路由段。

**TypeScript**

```tsx title="app/layout.tsx" 
'use client'

import { useSelectedLayoutSegment } from 'next/navigation'

export default function Layout({ auth }: { auth: React.ReactNode }) {
  const loginSegment = useSelectedLayoutSegment('auth')
  // ...
}
```

**JavaScript**

```jsx title="app/layout.js" 
'use client'

import { useSelectedLayoutSegment } from 'next/navigation'

export default function Layout({ auth }) {
  const loginSegment = useSelectedLayoutSegment('auth')
  // ...
}
```

当用户导航到 `app/@auth/login`（或地址栏中的 `/login`）时，`loginSegment` 会等于字符串 `"login"`。

### 条件路由

你可以使用并行路由根据特定条件（例如用户角色）有条件地渲染路由。例如，为 `/admin` 或 `/user` 角色渲染不同的仪表盘页面：

![条件路由示意图](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/conditional-routes-ui.png)

**TypeScript**

```tsx title="app/dashboard/layout.tsx" 
import { checkUserRole } from '@/lib/auth'

export default function Layout({
  user,
  admin,
}: {
  user: React.ReactNode
  admin: React.ReactNode
}) {
  const role = checkUserRole()
  return role === 'admin' ? admin : user
}
```

**JavaScript**

```jsx title="app/dashboard/layout.js" 
import { checkUserRole } from '@/lib/auth'

export default function Layout({ user, admin }) {
  const role = checkUserRole()
  return role === 'admin' ? admin : user
}
```

无论布局返回哪一个，两个插槽都会在服务端渲染。条件决定的是用户看到什么，而不是什么代码会运行：`@admin/page.js` 会为每个用户执行它的数据获取，其输出也会被包含在发送给浏览器的响应中。请在各个插槽的页面内，或在你的[数据访问层](../../guides/authentication.md#creating-a-data-access-layer-dal)中进行授权：

**TypeScript**

```tsx title="app/dashboard/@admin/page.tsx" 
import { getAdminStats } from '@/lib/dal'

export default async function AdminPage() {
  const stats = await getAdminStats()
  return <Stats stats={stats} />
}
```

**JavaScript**

```jsx title="app/dashboard/@admin/page.js" 
import { getAdminStats } from '@/lib/dal'

export default async function AdminPage() {
  const stats = await getAdminStats()
  return <Stats stats={stats} />
}
```

### 标签页分组

你可以在插槽内添加 `layout`，让用户可以独立地在该插槽内导航。这在创建标签页时很有用。

例如，`@analytics` 插槽有两个子页面：`/page-views` 和 `/visitors`。

![带两个子页面和一个布局的 analytics 插槽](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/parallel-routes-tab-groups.png)

在 `@analytics` 内部创建一个 [`layout`](./layout.md) 文件，在两个页面之间共享这些标签页：

**TypeScript**

```tsx title="app/@analytics/layout.tsx" 
import Link from 'next/link'

export default function Layout({ children }: { children: React.ReactNode }) {
  return (
    <>
      <nav>
        <Link href="/page-views">Page Views</Link>
        <Link href="/visitors">Visitors</Link>
      </nav>
      <div>{children}</div>
    </>
  )
}
```

**JavaScript**

```jsx title="app/@analytics/layout.js" 
import Link from 'next/link'

export default function Layout({ children }) {
  return (
    <>
      <nav>
        <Link href="/page-views">Page Views</Link>
        <Link href="/visitors">Visitors</Link>
      </nav>
      <div>{children}</div>
    </>
  )
}
```

### 模态框

并行路由可以与[拦截路由](./intercepting-routes.md)配合使用，创建支持深度链接的模态框。这让你能解决构建模态框时的一些常见挑战，例如：

- 让模态框内容**可通过 URL 分享**。
- 页面刷新时**保留上下文**，而不是关闭模态框。
- **在后退导航时关闭模态框**，而不是回到上一个路由。
- **在前进导航时重新打开模态框**。

考虑下面这个 UI 模式：用户可以从布局通过客户端导航打开登录模态框，也可以访问独立的 `/login` 页面：

![并行路由示意图](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/parallel-routes-auth-modal.png)

要实现这一模式，先创建一个 `/login` 路由，渲染你的**主**登录页面。

![并行路由示意图](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/parallel-routes-modal-login-page.png)

**TypeScript**

```tsx title="app/login/page.tsx" 
import { Login } from '@/app/ui/login'

export default function Page() {
  return <Login />
}
```

**JavaScript**

```jsx title="app/login/page.js" 
import { Login } from '@/app/ui/login'

export default function Page() {
  return <Login />
}
```

然后，在 `@auth` 插槽内添加一个返回 `null` 的 [`default.js`](./default.md) 文件。这确保模态框不活跃时不会渲染。

**TypeScript**

```tsx title="app/@auth/default.tsx" 
export default function Default() {
  return null
}
```

**JavaScript**

```jsx title="app/@auth/default.js" 
export default function Default() {
  return null
}
```

在 `@auth` 插槽内，把 `<Modal>` 组件及其子级导入 `@auth/(.)login/page.tsx` 文件，并将文件夹名更新为 `/@auth/(.)login/page.tsx`，以此拦截 `/login` 路由。

**TypeScript**

```tsx title="app/@auth/(.)login/page.tsx" 
import { Modal } from '@/app/ui/modal'
import { Login } from '@/app/ui/login'

export default function Page() {
  return (
    <Modal>
      <Login />
    </Modal>
  )
}
```

**JavaScript**

```jsx title="app/@auth/(.)login/page.js" 
import { Modal } from '@/app/ui/modal'
import { Login } from '@/app/ui/login'

export default function Page() {
  return (
    <Modal>
      <Login />
    </Modal>
  )
}
```

> **Good to know:**
>
> - `(.)` 约定用于拦截路由。更多信息请参见[拦截路由](./intercepting-routes.md#convention)文档。
> - 通过把 `<Modal>` 功能与模态框内容（`<Login>`）分离，你可以确保模态框内的任何内容（例如[表单](../../guides/forms.md)）都是服务器组件。更多信息请参见[交错使用客户端组件和服务器组件](../../getting-started/server-and-client-components.md#interleaving-server-and-client-components)。

#### 打开模态框

现在，你可以利用 Next.js 路由器来打开和关闭模态框。这确保模态框打开时以及前进后退导航时 URL 都能正确更新。

要打开模态框，把 `@auth` 插槽作为 prop 传给父布局，并与 `children` prop 并列渲染。

**TypeScript**

```tsx title="app/layout.tsx" 
import Link from 'next/link'

export default function Layout({
  auth,
  children,
}: {
  auth: React.ReactNode
  children: React.ReactNode
}) {
  return (
    <>
      <nav>
        <Link href="/login">Open modal</Link>
      </nav>
      <div>{auth}</div>
      <div>{children}</div>
    </>
  )
}
```

**JavaScript**

```jsx title="app/layout.js" 
import Link from 'next/link'

export default function Layout({ auth, children }) {
  return (
    <>
      <nav>
        <Link href="/login">Open modal</Link>
      </nav>
      <div>{auth}</div>
      <div>{children}</div>
    </>
  )
}
```

当用户点击 `<Link>` 时，模态框会打开，而不是导航到 `/login` 页面。不过在刷新或初始加载时，导航到 `/login` 会把用户带到主登录页面。

#### 关闭模态框

你可以通过调用 `router.back()` 或使用 `Link` 组件来关闭模态框。

**TypeScript**

```tsx title="app/ui/modal.tsx" 
'use client'

import { useRouter } from 'next/navigation'

export function Modal({ children }: { children: React.ReactNode }) {
  const router = useRouter()

  return (
    <>
      <button
        onClick={() => {
          router.back()
        }}
      >
        Close modal
      </button>
      <div>{children}</div>
    </>
  )
}
```

**JavaScript**

```jsx title="app/ui/modal.js" 
'use client'

import { useRouter } from 'next/navigation'

export function Modal({ children }) {
  const router = useRouter()

  return (
    <>
      <button
        onClick={() => {
          router.back()
        }}
      >
        Close modal
      </button>
      <div>{children}</div>
    </>
  )
}
```

当使用 `Link` 组件从一个不应再渲染 `@auth` 插槽的页面导航离开时，我们需要确保该并行路由匹配到一个返回 `null` 的组件。例如，当导航回根页面时，我们创建一个 `@auth/page.tsx` 组件：

**TypeScript**

```tsx title="app/ui/modal.tsx" 
import Link from 'next/link'

export function Modal({ children }: { children: React.ReactNode }) {
  return (
    <>
      <Link href="/">Close modal</Link>
      <div>{children}</div>
    </>
  )
}
```

```tsx title="app/@auth/page.tsx" 
export default function Page() {
  return null
}
```

**JavaScript**

```jsx title="app/ui/modal.js" 
import Link from 'next/link'

export function Modal({ children }) {
  return (
    <>
      <Link href="/">Close modal</Link>
      <div>{children}</div>
    </>
  )
}
```

```jsx title="app/@auth/page.js" 
export default function Page() {
  return null
}
```

或者，如果要导航到任何其他页面（例如 `/foo`、`/foo/bar` 等），你可以使用 catch-all 插槽：

**TypeScript**

```tsx title="app/@auth/[...catchAll]/page.tsx" 
export default function CatchAll() {
  return null
}
```

**JavaScript**

```jsx title="app/@auth/[...catchAll]/page.js" 
export default function CatchAll() {
  return null
}
```

> **Good to know:**
>
> - 我们在 `@auth` 插槽中使用 catch-all 路由来关闭模态框，这是由并行路由的行为决定的。由于客户端导航到一个不再匹配该插槽的路由时插槽仍会保持可见，我们需要把插槽匹配到返回 `null` 的路由才能关闭模态框。
> - 其他示例还包括：在画廊中打开照片模态框，同时又有独立的 `/photo/[id]` 页面；或者在侧边模态框中打开购物车。
> - [查看示例](https://github.com/nextjs/nextgram)，了解如何用拦截路由和并行路由实现模态框。

### 加载与错误 UI

并行路由可以独立流式渲染，让你为每条路由定义独立的错误和加载状态：

![并行路由支持自定义错误和加载状态](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/parallel-routes-cinematic-universe.png)

更多信息请参见[加载 UI](./loading.md)和[错误处理](../../getting-started/error-handling.md)文档。

- [default.js](./default.md)：default.js 文件的 API 参考。
- [身份验证](../../guides/authentication.md)：了解如何在 Next.js 应用中实现身份验证。
