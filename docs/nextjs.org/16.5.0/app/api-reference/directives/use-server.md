---
source_url: https://nextjs.org/docs/app/api-reference/directives/use-server
source_hash: sha256:5a4dce2bd84c1cfa2ba36ca47f0a342b555bbd454afbd80fab94c75727012019
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# use server

`use server` 指令将函数或文件指定为在**服务器端**执行。它可以写在文件顶部，表示该文件中的所有函数都是服务器端函数；也可以内联在函数顶部，把该函数标记为[服务器函数](https://19.react.dev/reference/rsc/server-functions)。这是 React 的一项特性。

关于 Next.js 特有的服务器操作行为（响应模型、安全性、配置、部署），请参阅[服务器操作与数据变更](../../guides/server-actions.md)。

> **Good to know:**
>
> [代理](../file-conventions/proxy.md)不会应用[指令转换](../directives.md)，因此 `use server` 在代理中不起作用。应用中别处作为服务器函数的函数，在被代理导入时会作为普通函数运行。

## 在文件顶部使用 `use server`

下面的示例展示了一个在顶部带有 `use server` 指令的文件。该文件中的所有函数都在服务器上执行。

**TypeScript**

```tsx highlight={1} title="app/actions.ts" 
'use server'
import { db } from '@/lib/db' // Your database client
import { auth } from '@/lib/auth'

export async function createUser(data: { name: string; email: string }) {
  const session = await auth()
  if (!session?.user) {
    throw new Error('Unauthorized')
  }

  const user = await db.user.create({ data })
  return { id: user.id, name: user.name }
}
```

**JavaScript**

```jsx highlight={1} title="app/actions.js" 
'use server'
import { db } from '@/lib/db' // Your database client
import { auth } from '@/lib/auth'

export async function createUser(data) {
  const session = await auth()
  if (!session?.user) {
    throw new Error('Unauthorized')
  }

  const user = await db.user.create({ data })
  return { id: user.id, name: user.name }
}
```

> **Good to know:**
>
> 带有顶层 `use server` 的文件在运行时只能导出异步函数。导出其他值会导致 [Invalid "use server" Value](https://nextjs.org/docs/messages/invalid-use-server-value) 错误。TypeScript 的 `export type` 导出和再导出（例如 `export type { ActionResult } from './types'`）会在编译时被擦除，因此是允许的。

### 在客户端组件中使用服务器函数

要在客户端组件中使用服务器函数，你需要用文件顶部的 `use server` 指令在一个专门的文件中创建服务器函数。然后就可以把这些服务器函数导入客户端组件和服务器组件并执行。

假设你在 `actions.ts` 中有一个 `fetchUsers` 服务器函数：

**TypeScript**

```tsx highlight={1} title="app/actions.ts" 
'use server'
import { db } from '@/lib/db' // Your database client
import { auth } from '@/lib/auth'

export async function fetchUsers() {
  const session = await auth()
  if (!session?.user) {
    throw new Error('Unauthorized')
  }

  const users = await db.user.findMany({
    select: { id: true, name: true, email: true },
  })
  return users
}
```

**JavaScript**

```jsx highlight={1} title="app/actions.js" 
'use server'
import { db } from '@/lib/db' // Your database client
import { auth } from '@/lib/auth'

export async function fetchUsers() {
  const session = await auth()
  if (!session?.user) {
    throw new Error('Unauthorized')
  }

  const users = await db.user.findMany({
    select: { id: true, name: true, email: true },
  })
  return users
}
```

然后你就可以把 `fetchUsers` 服务器函数导入客户端组件，并在客户端执行它。

**TypeScript**

```tsx highlight={1,2,5} title="app/components/my-button.tsx" 
'use client'
import { fetchUsers } from '../actions'

export default function MyButton() {
  return <button onClick={() => fetchUsers()}>Fetch Users</button>
}
```

**JavaScript**

```jsx highlight={1,2,5} title="app/components/my-button.js" 
'use client'
import { fetchUsers } from '../actions'

export default function MyButton() {
  return <button onClick={() => fetchUsers()}>Fetch Users</button>
}
```

## 内联使用 `use server`

在下面的示例中，`use server` 被内联写在函数顶部，以将该函数标记为[服务器函数](https://19.react.dev/reference/rsc/server-functions)：

**TypeScript**

```tsx highlight={9} title="app/posts/[id]/page.tsx" 
import { EditPost } from './edit-post'
import { revalidatePath } from 'next/cache'

export default async function PostPage({ params }: PageProps<'/posts/[id]'>) {
  const { id } = await params
  const post = await getPost(id)

  async function updatePost(formData: FormData) {
    'use server'
    // Verify auth before saving (e.g. inside savePost)
    await savePost(id, formData)
    revalidatePath(`/posts/${id}`)
  }

  return <EditPost updatePostAction={updatePost} post={post} />
}
```

**JavaScript**

```jsx highlight={9} title="app/posts/[id]/page.js" 
import { EditPost } from './edit-post'
import { revalidatePath } from 'next/cache'

export default async function PostPage({ params }) {
  const { id } = await params
  const post = await getPost(id)

  async function updatePost(formData) {
    'use server'
    // Verify auth before saving (e.g. inside savePost)
    await savePost(id, formData)
    revalidatePath(`/posts/${id}`)
  }

  return <EditPost updatePostAction={updatePost} post={post} />
}
```

## 安全注意事项

请把数据访问函数设计为安全的基础构件：验证输入、检查身份认证与授权，并把返回类型限制在调用方真正需要的范围内。当服务器函数委托给[数据访问层](../../guides/data-security.md#using-a-data-access-layer-for-mutations)时，这些保障集中在一处，并能一致地生效。

### 身份认证与授权

在执行敏感的服务器端操作之前，务必先对用户进行身份认证和授权。请从 cookies 或 headers 中读取认证信息，而不是把令牌作为函数参数接收。

**TypeScript**

```tsx highlight={1,7,8,9,10} title="app/actions.ts" 
'use server'

import { db } from '@/lib/db' // Your database client
import { auth } from '@/lib/auth' // Your authentication library

export async function createUser(data: { name: string; email: string }) {
  const session = await auth()
  if (!session?.user) {
    throw new Error('Unauthorized')
  }
  const newUser = await db.user.create({ data })
  return { id: newUser.id, name: newUser.name }
}
```

**JavaScript**

```jsx highlight={1,7,8,9,10} title="app/actions.js" 
'use server'

import { db } from '@/lib/db' // Your database client
import { auth } from '@/lib/auth' // Your authentication library

export async function createUser(data) {
  const session = await auth()
  if (!session?.user) {
    throw new Error('Unauthorized')
  }
  const newUser = await db.user.create({ data })
  return { id: newUser.id, name: newUser.name }
}
```

### 返回值

服务器函数的返回值会被序列化并发送给客户端。只返回 UI 需要的数据，而不要返回原始数据库记录。更多细节请参阅[数据安全指南](../../guides/data-security.md#controlling-return-values)。

## 参考

有关 `use server` 的更多信息，请参阅 [React 文档](https://react.dev/reference/rsc/use-server)。
