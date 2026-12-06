---
source_url: https://nextjs.org/docs/app/api-reference/functions/unauthorized
source_hash: sha256:497e151fa7945e148bc5c11a7e36befc6077fd30a83cecd5f8618368635fbf4d
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# unauthorized

> 此功能目前处于实验阶段，可能会发生变化，不建议用于生产环境。你可以试用并在 [GitHub](https://github.com/vercel/next.js/issues) 上分享反馈。

`unauthorized` 函数会抛出一个错误，从而渲染未授权的 UI。它适合处理请求未登录时的身份验证错误。你可以用 [`unauthorized.js` 文件](../file-conventions/unauthorized.md)自定义该 UI。

调用 `unauthorized()` 会抛出 `NEXT_HTTP_ERROR_FALLBACK;401` 错误并终止抛出所在路由段的渲染。Next.js 还会注入 `<meta name="robots" content="noindex" />` 标签，使页面不被索引。由于它的工作原理是抛出错误，请在渲染路径中调用它：即在组件中，或在组件 `await` 的函数中。若调用留在一个未被 await 的 promise 中，它会抛出而无人捕获，也就不会渲染任何未授权 UI。

要开始使用 `unauthorized`，请在 `next.config.js` 文件中启用实验性的 [`authInterrupts`](../config/next-config-js/authInterrupts.md) 配置项：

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

`unauthorized` 可以在[服务器组件](../../getting-started/server-and-client-components.md)、[服务器函数](../../getting-started/mutating-data.md)和[路由处理器](../file-conventions/route.md)中调用。

**TypeScript**

```tsx title="app/dashboard/page.tsx" 
import { verifySession } from '@/app/lib/dal'
import { unauthorized } from 'next/navigation'

export default async function DashboardPage() {
  const session = await verifySession()

  if (!session) {
    unauthorized()
  }

  // Render the dashboard for authenticated users
  return (
    <main>
      <h1>Welcome to the Dashboard</h1>
      <p>Hi, {session.user.name}.</p>
    </main>
  )
}
```

**JavaScript**

```jsx title="app/dashboard/page.js" 
import { verifySession } from '@/app/lib/dal'
import { unauthorized } from 'next/navigation'

export default async function DashboardPage() {
  const session = await verifySession()

  if (!session) {
    unauthorized()
  }

  // Render the dashboard for authenticated users
  return (
    <main>
      <h1>Welcome to the Dashboard</h1>
      <p>Hi, {session.user.name}.</p>
    </main>
  )
}
```

## Good to know

- `unauthorized` 函数不能在[根布局](../file-conventions/layout.md#root-layout)中调用。
- 你不需要写 `return unauthorized()`。它会抛出（其 TypeScript 返回类型为 [`never`](https://www.typescriptlang.org/docs/handbook/2/functions.html#never)），因此执行会停止。在调用外包裹 `try/catch` 会抑制这个中断，从而不渲染任何未授权 UI。请使用 [`unstable_rethrow`](./unstable_rethrow.md) 让它继续抛出。
- 留在未被 await 的 promise 中的 `unauthorized()` 会抛出而无人捕获，因此不会渲染未授权 UI。开发模式下服务器会记录 `⨯ unhandledRejection: NEXT_HTTP_ERROR_FALLBACK;401`。请始终 `await` 可能调用它的函数。

## 示例

### 在流式渲染开始后调用 `unauthorized()`

为了让页面的外壳和加载 UI 在验证会话期间保持可见，请把身份验证检查放到加载数据的[数据访问层](../../guides/authentication.md#creating-a-data-access-layer-dal)函数中，并在一个用 [`<Suspense>`](https://react.dev/reference/react/Suspense) 包裹的组件中渲染它。检查在边界内运行，因此外壳会在会话解析期间流式发送：

**TypeScript**

```tsx highlight={8} title="app/account/page.tsx" 
import { Suspense } from 'react'
import { verifySession } from '@/app/lib/dal'
import { unauthorized } from 'next/navigation'

async function getAccount() {
  const session = await verifySession()
  if (!session) {
    unauthorized()
  }
  return db.accounts.findByUserId(session.userId)
}

async function AccountDetails() {
  const account = await getAccount()
  return <p>Signed in as {account.email}</p>
}

export default function AccountPage() {
  return (
    <main>
      <h1>Account</h1>
      <Suspense fallback={<p>Loading...</p>}>
        <AccountDetails />
      </Suspense>
    </main>
  )
}
```

**JavaScript**

```jsx highlight={8} title="app/account/page.js" 
import { Suspense } from 'react'
import { verifySession } from '@/app/lib/dal'
import { unauthorized } from 'next/navigation'

async function getAccount() {
  const session = await verifySession()
  if (!session) {
    unauthorized()
  }
  return db.accounts.findByUserId(session.userId)
}

async function AccountDetails() {
  const account = await getAccount()
  return <p>Signed in as {account.email}</p>
}

export default function AccountPage() {
  return (
    <main>
      <h1>Account</h1>
      <Suspense fallback={<p>Loading...</p>}>
        <AccountDetails />
      </Suspense>
    </main>
  )
}
```

当请求未登录时，`getAccount` 会调用 `unauthorized()`，从而抛出错误。由于这发生在渲染期间，异常会传播到最近的 [`unauthorized`](../file-conventions/unauthorized.md) 边界，由它替代流式传入的内容进行渲染，即使页面外壳已经发送出去了。

在该路由旁添加一个 `unauthorized.tsx` 来定义这个 UI：

**TypeScript**

```tsx title="app/account/unauthorized.tsx" 
import Link from 'next/link'

export default function Unauthorized() {
  return (
    <main>
      <h1>401 - Unauthorized</h1>
      <p>
        Please <Link href="/login">sign in</Link> to view your account.
      </p>
    </main>
  )
}
```

**JavaScript**

```jsx title="app/account/unauthorized.js" 
import Link from 'next/link'

export default function Unauthorized() {
  return (
    <main>
      <h1>401 - Unauthorized</h1>
      <p>
        Please <Link href="/login">sign in</Link> to view your account.
      </p>
    </main>
  )
}
```

响应会在 `unauthorized()` 运行之前就从 `<Suspense>` 边界开始流式发送，因此会保持 `200` 状态。Next.js 会添加 `noindex` 标签。

如果 `unauthorized()` 在响应开始之前运行（包括在预渲染期间），它会返回 `401`。参见[状态码](../file-conventions/loading.md#status-codes)。

### 向未认证用户展示登录 UI

你可以用 `unauthorized` 函数展示带登录 UI 的 `unauthorized.js` 文件。

**TypeScript**

```tsx title="app/dashboard/page.tsx" 
import { verifySession } from '@/app/lib/dal'
import { unauthorized } from 'next/navigation'

export default async function DashboardPage() {
  const session = await verifySession()

  if (!session) {
    unauthorized()
  }

  return <div>Dashboard</div>
}
```

```tsx title="app/unauthorized.tsx" 
import Login from '@/app/components/Login'

export default function UnauthorizedPage() {
  return (
    <main>
      <h1>401 - Unauthorized</h1>
      <p>Please log in to access this page.</p>
      <Login />
    </main>
  )
}
```

**JavaScript**

```jsx title="app/dashboard/page.js" 
import { verifySession } from '@/app/lib/dal'
import { unauthorized } from 'next/navigation'

export default async function DashboardPage() {
  const session = await verifySession()

  if (!session) {
    unauthorized()
  }

  return <div>Dashboard</div>
}
```

```jsx title="app/unauthorized.js" 
import Login from '@/app/components/Login'

export default function UnauthorizedPage() {
  return (
    <main>
      <h1>401 - Unauthorized</h1>
      <p>Please log in to access this page.</p>
      <Login />
    </main>
  )
}
```

### 用服务器操作执行变更

你可以在服务器操作中调用 `unauthorized`，确保只有已认证的用户才能执行特定变更。

**TypeScript**

```ts title="app/actions/update-profile.ts" 
'use server'

import { verifySession } from '@/app/lib/dal'
import { unauthorized } from 'next/navigation'
import db from '@/app/lib/db'

export async function updateProfile(data: FormData) {
  const session = await verifySession()

  // If unauthenticated, render the nearest unauthorized boundary
  if (!session) {
    unauthorized()
  }

  // Proceed with mutation
  // ...
}
```

**JavaScript**

```js title="app/actions/update-profile.js" 
'use server'

import { verifySession } from '@/app/lib/dal'
import { unauthorized } from 'next/navigation'
import db from '@/app/lib/db'

export async function updateProfile(data) {
  const session = await verifySession()

  // If unauthenticated, render the nearest unauthorized boundary
  if (!session) {
    unauthorized()
  }

  // Proceed with mutation
  // ...
}
```

### 用路由处理器获取数据

你可以在路由处理器中使用 `unauthorized`，确保只有已认证的用户才能访问该端点。

**TypeScript**

```tsx title="app/api/profile/route.ts" 
import { NextRequest, NextResponse } from 'next/server'
import { verifySession } from '@/app/lib/dal'
import { unauthorized } from 'next/navigation'

export async function GET(req: NextRequest): Promise<NextResponse> {
  // Verify the user's session
  const session = await verifySession()

  // If no session exists, return an empty 401 response
  if (!session) {
    unauthorized()
  }

  // Fetch data
  // ...
}
```

**JavaScript**

```jsx title="app/api/profile/route.js" 
import { verifySession } from '@/app/lib/dal'
import { unauthorized } from 'next/navigation'

export async function GET() {
  const session = await verifySession()

  // If the user is not authenticated, return an empty 401 response
  if (!session) {
    unauthorized()
  }

  // Fetch data
  // ...
}
```

## 版本历史

| 版本      | 变更                        |
| --------- | --------------------------- |
| `v15.1.0` | 引入 `unauthorized`。       |

- [unauthorized.js](../file-conventions/unauthorized.md)：unauthorized.js 特殊文件的 API 参考。
- [notFound](./not-found.md)：notFound 函数的 API 参考。
- [forbidden](./forbidden.md)：forbidden 函数的 API 参考。
- [authInterrupts](../config/next-config-js/authInterrupts.md)：了解如何启用实验性的 `authInterrupts` 配置项以使用 `forbidden` 和 `unauthorized`。
