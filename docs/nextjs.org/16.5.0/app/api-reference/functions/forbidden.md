---
source_url: https://nextjs.org/docs/app/api-reference/functions/forbidden
source_hash: sha256:2b727c557c14e3b2e6ac1d9bedcd28154f93104417f208ee392a338b2da323e4
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# forbidden

> 此功能目前处于实验阶段，可能会发生变化，不建议用于生产环境。你可以试用并在 [GitHub](https://github.com/vercel/next.js/issues) 上分享反馈。

`forbidden` 函数会抛出一个错误，从而渲染禁止访问的 UI。它适用于处理应用中的授权错误。你可以通过 [`forbidden.js` 文件](../file-conventions/forbidden.md)自定义该 UI。

调用 `forbidden()` 会抛出 `NEXT_HTTP_ERROR_FALLBACK;403` 错误并终止抛出所在路由段的渲染。Next.js 还会注入 `<meta name="robots" content="noindex" />` 标签，使页面不被索引。由于它的工作原理是抛出错误，请在渲染路径中调用它：即在组件中，或在组件通过 `await` 等待的函数中。若调用留在一个未被等待的 promise 中，它会抛出而无人捕获，也就不会渲染任何禁止访问的 UI。

要开始使用 `forbidden`，在 `next.config.js` 文件中启用实验性的 [`authInterrupts`](../config/next-config-js/authInterrupts.md) 配置项：

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  experimental: {
    authInterrupts: true,
  },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
module.exports = {
  experimental: {
    authInterrupts: true,
  },
}
```

`forbidden` 可以在[服务器组件](../../getting-started/server-and-client-components.md)、[服务器函数](../../getting-started/mutating-data.md)和[路由处理器](../file-conventions/route.md)中调用。

**TypeScript**

```tsx title="app/admin/page.tsx" 
import { verifySession } from '@/app/lib/dal'
import { forbidden } from 'next/navigation'

export default async function AdminPage() {
  const session = await verifySession()

  // Check if the user has the 'admin' role
  if (session.role !== 'admin') {
    forbidden()
  }

  // Render the admin page for authorized users
  return <></>
}
```

**JavaScript**

```jsx title="app/admin/page.js" 
import { verifySession } from '@/app/lib/dal'
import { forbidden } from 'next/navigation'

export default async function AdminPage() {
  const session = await verifySession()

  // Check if the user has the 'admin' role
  if (session.role !== 'admin') {
    forbidden()
  }

  // Render the admin page for authorized users
  return <></>
}
```

## Good to know

- `forbidden` 函数不能在[根布局](../file-conventions/layout.md#root-layout)中调用。
- 你不需要写 `return forbidden()`。它会抛出（其 TypeScript 返回类型为 [`never`](https://www.typescriptlang.org/docs/handbook/2/functions.html#never)），因此执行会停止。在调用外包裹 `try/catch` 会抑制这个中断，从而不渲染任何禁止访问的 UI。请使用 [`unstable_rethrow`](./unstable_rethrow.md) 让它继续抛出。
- 留在未被等待的 promise 中的 `forbidden()` 会抛出而无人捕获，因此不会渲染禁止访问的 UI。开发模式下服务器会记录 `⨯ unhandledRejection: NEXT_HTTP_ERROR_FALLBACK;403`。请始终 `await` 可能调用它的函数。

## 示例

### 在流式渲染开始后调用 `forbidden()`

为了让页面外壳和加载 UI 在检查会话期间保持可见，请把角色检查放到加载数据的[数据访问层](../../guides/authentication.md#creating-a-data-access-layer-dal)函数中，并在一个用 [`<Suspense>`](https://react.dev/reference/react/Suspense) 包裹的组件中渲染它。检查在边界内运行，因此外壳会在会话解析期间流式发送：

**TypeScript**

```tsx highlight={8} title="app/projects/page.tsx" 
import { Suspense } from 'react'
import { verifySession } from '@/app/lib/dal'
import { forbidden } from 'next/navigation'

async function getProjects() {
  const session = await verifySession()
  if (session?.role !== 'admin') {
    forbidden()
  }
  return db.projects.findMany()
}

async function Projects() {
  const projects = await getProjects()
  return (
    <ul>
      {projects.map((project) => (
        <li key={project.id}>{project.name}</li>
      ))}
    </ul>
  )
}

export default function ProjectsPage() {
  return (
    <main>
      <h1>Projects</h1>
      <Suspense fallback={<p>Loading...</p>}>
        <Projects />
      </Suspense>
    </main>
  )
}
```

**JavaScript**

```jsx highlight={8} title="app/projects/page.js" 
import { Suspense } from 'react'
import { verifySession } from '@/app/lib/dal'
import { forbidden } from 'next/navigation'

async function getProjects() {
  const session = await verifySession()
  if (session?.role !== 'admin') {
    forbidden()
  }
  return db.projects.findMany()
}

async function Projects() {
  const projects = await getProjects()
  return (
    <ul>
      {projects.map((project) => (
        <li key={project.id}>{project.name}</li>
      ))}
    </ul>
  )
}

export default function ProjectsPage() {
  return (
    <main>
      <h1>Projects</h1>
      <Suspense fallback={<p>Loading...</p>}>
        <Projects />
      </Suspense>
    </main>
  )
}
```

当会话没有访问权限时，`getProjects` 会调用 `forbidden()`，从而抛出错误。由于这发生在渲染期间，异常会传播到最近的 [`forbidden`](../file-conventions/forbidden.md) 边界，由它替代流式传入的内容进行渲染，即使页面外壳已经发送出去了。

在该路由旁添加一个 `forbidden.tsx` 来定义这个 UI：

**TypeScript**

```tsx title="app/projects/forbidden.tsx" 
export default function Forbidden() {
  return (
    <main>
      <h1>403 - Forbidden</h1>
      <p>You don't have access to this page.</p>
    </main>
  )
}
```

**JavaScript**

```jsx title="app/projects/forbidden.js" 
export default function Forbidden() {
  return (
    <main>
      <h1>403 - Forbidden</h1>
      <p>You don't have access to this page.</p>
    </main>
  )
}
```

响应在 `forbidden()` 运行之前就已从 `<Suspense>` 边界开始流式发送，因此会保持 `200` 状态码。Next.js 会添加 `noindex` 标签。

如果 `forbidden()` 在响应开始之前运行（包括预渲染期间），它会返回 `403`。参见[状态码](../file-conventions/loading.md#status-codes)。

### 基于角色的路由保护

你可以用 `forbidden` 根据用户角色限制对特定路由的访问。这能确保已通过身份验证但缺少所需权限的用户无法访问该路由。

**TypeScript**

```tsx title="app/admin/page.tsx" 
import { verifySession } from '@/app/lib/dal'
import { forbidden } from 'next/navigation'

export default async function AdminPage() {
  const session = await verifySession()

  // Check if the user has the 'admin' role
  if (session.role !== 'admin') {
    forbidden()
  }

  // Render the admin page for authorized users
  return (
    <main>
      <h1>Admin Dashboard</h1>
      <p>Welcome, {session.user.name}!</p>
    </main>
  )
}
```

**JavaScript**

```jsx title="app/admin/page.js" 
import { verifySession } from '@/app/lib/dal'
import { forbidden } from 'next/navigation'

export default async function AdminPage() {
  const session = await verifySession()

  // Check if the user has the 'admin' role
  if (session.role !== 'admin') {
    forbidden()
  }

  // Render the admin page for authorized users
  return (
    <main>
      <h1>Admin Dashboard</h1>
      <p>Welcome, {session.user.name}!</p>
    </main>
  )
}
```

### 在服务器操作中执行变更

在服务器操作中实现变更时，你可以用 `forbidden` 只允许具有特定角色的用户更新敏感数据。

**TypeScript**

```ts title="app/actions/update-role.ts" 
'use server'

import { verifySession } from '@/app/lib/dal'
import { forbidden } from 'next/navigation'
import db from '@/app/lib/db'

export async function updateRole(formData: FormData) {
  const session = await verifySession()

  // Ensure only admins can update roles
  if (session.role !== 'admin') {
    forbidden()
  }

  // Perform the role update for authorized users
  // ...
}
```

**JavaScript**

```js title="app/actions/update-role.js" 
'use server'

import { verifySession } from '@/app/lib/dal'
import { forbidden } from 'next/navigation'
import db from '@/app/lib/db'

export async function updateRole(formData) {
  const session = await verifySession()

  // Ensure only admins can update roles
  if (session.role !== 'admin') {
    forbidden()
  }

  // Perform the role update for authorized users
  // ...
}
```

## 版本历史

| 版本   | 变更                 |
| --------- | ----------------------- |
| `v15.1.0` | 引入 `forbidden`。 |

- [forbidden.js](../file-conventions/forbidden.md)：forbidden.js 特殊文件的 API 参考。
- [notFound](./not-found.md)：notFound 函数的 API 参考。
- [unauthorized](./unauthorized.md)：unauthorized 函数的 API 参考。
- [authInterrupts](../config/next-config-js/authInterrupts.md)：了解如何启用实验性的 `authInterrupts` 配置项，以使用 `forbidden` 和 `unauthorized`。
