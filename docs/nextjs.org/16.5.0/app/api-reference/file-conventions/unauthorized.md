---
source_url: https://nextjs.org/docs/app/api-reference/file-conventions/unauthorized
source_hash: sha256:c9dfe6d4cf53131d6a212b32970405fb1034b9fd8a1eb4525ae1f1f696a2d921
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# unauthorized.js

> 此功能目前处于实验阶段，可能会发生变化，不建议用于生产环境。欢迎试用并在 [GitHub](https://github.com/vercel/next.js/issues) 上分享你的反馈。

**unauthorized** 文件在调用 [`unauthorized`](../functions/unauthorized.md) 函数时渲染 UI。

在流式渲染开始前，Next.js 会返回 `401` 状态码。流式渲染开始后，状态码保持为 `200`，未授权 UI 会渲染在响应中。两种情况 Next.js 都会注入 `<meta name="robots" content="noindex" />` 标签。详情请参见[状态码](./loading.md#status-codes)。

**TypeScript**

```tsx title="app/unauthorized.tsx" 
import Login from '@/app/components/Login'

export default function Unauthorized() {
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

```jsx title="app/unauthorized.js" 
import Login from '@/app/components/Login'

export default function Unauthorized() {
  return (
    <main>
      <h1>401 - Unauthorized</h1>
      <p>Please log in to access this page.</p>
      <Login />
    </main>
  )
}
```

## 参考

### Props

`unauthorized.js` 组件不接受任何 props。

> **Good to know:**
>
> 即使从未调用 `unauthorized()`，Next.js 也会为其段下的每条路由发送每个 `unauthorized.js` 文件，并在这些页面上加载它导入的客户端组件。在这些地方优先使用服务器组件和 [`<Link>`](../components/link.md)，而不是交互式 UI。

## 示例

### 向未认证用户展示登录 UI

你可以使用 [`unauthorized`](../functions/unauthorized.md) 函数配合登录 UI 来渲染 `unauthorized.js` 文件。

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

## 版本历史

| 版本      | 变更                        |
| --------- | --------------------------- |
| `v15.1.0` | 引入 `unauthorized.js`。    |

- [unauthorized](../functions/unauthorized.md)：unauthorized 函数的 API 参考。
