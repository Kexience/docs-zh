---
source_url: https://nextjs.org/docs/app/guides/data-security
source_hash: sha256:71096562067213a3db89ab0d2010b73639ffc63960766a8a42f97093618f2256
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何思考 Next.js 中的数据安全

[React 服务器组件](https://react.dev/reference/rsc/server-components)提升了性能并简化了数据获取，但也改变了数据被访问的位置和方式，从而改变了前端应用中处理数据时的一些传统安全假设。

本指南将帮助你理解如何在 Next.js 中思考数据安全，以及如何实施最佳实践。

## 数据获取方式

根据项目的规模和年限，我们推荐在 Next.js 中采用三种主要的数据获取方式：

- [HTTP API](#external-http-apis)：适用于已有的大型应用和组织。
- [数据访问层](#data-access-layer)：适用于新项目。
- [组件级数据访问](#component-level-data-access)：适用于原型和学习。

我们建议选择一种数据获取方式，避免混用。这样无论是对在你的代码库中工作的开发者，还是对安全审计人员，都能明确预期。

### 外部 HTTP API

在现有项目中采用服务器组件时，你应遵循**零信任**模型。你可以继续用 [`fetch`](../api-reference/functions/fetch.md) 从服务器组件调用现有的 API 端点（例如 REST 或 GraphQL），就像在客户端组件中一样。

```tsx title="app/page.tsx"
import { cookies } from 'next/headers'

export default async function Page() {
  const cookieStore = await cookies()
  const token = cookieStore.get('AUTH_TOKEN')?.value

  const res = await fetch('https://api.example.com/profile', {
    headers: {
      Cookie: `AUTH_TOKEN=${token}`,
      // Other headers
    },
  })

  // ....
}
```

这种做法在以下情况下效果良好：

- 你已经有既定的安全实践。
- 独立的后端团队使用其他语言或独立管理 API。

### 数据访问层

对于新项目，我们建议创建一个专门的**数据访问层（DAL）**。这是一个内部库，用于控制数据如何以及何时被获取，以及哪些内容会被传入你的渲染上下文。

数据访问层应当：

- 只在服务器上运行。
- 执行授权检查。
- 返回安全、最小化的**数据传输对象（DTO）**。

这种做法把所有数据访问逻辑集中起来，使统一的数据访问更易实施，并降低授权缺陷的风险。你还能获得在请求的不同部分之间共享内存缓存的收益。

```ts title="data/auth.ts"
import { cache } from 'react'
import { cookies } from 'next/headers'

// Cached helper methods makes it easy to get the same value in many places
// without manually passing it around. This discourages passing it from Server
// Component to Server Component which minimizes risk of passing it to a Client
// Component.
export const getCurrentUser = cache(async () => {
  const cookieStore = await cookies()
  const token = cookieStore.get('AUTH_TOKEN')
  const decodedToken = await decryptAndValidate(token)
  // Don't include secret tokens or private information as public fields.
  // Use classes to avoid accidentally passing the whole object to the client.
  return new User(decodedToken.id)
})
```

```tsx title="data/user-dto.tsx"
import 'server-only'
import { getCurrentUser } from './auth'

function canSeeUsername(viewer: User) {
  // Public info for now, but can change
  return true
}

function canSeePhoneNumber(viewer: User, team: string) {
  // Privacy rules
  return viewer.isAdmin || team === viewer.team
}

export async function getProfileDTO(slug: string) {
  // Don't pass values, read back cached values, also solves context and easier to make it lazy

  // use a database API that supports safe templating of queries
  const [rows] = await sql`SELECT * FROM user WHERE slug = ${slug}`
  const userData = rows[0]

  const currentUser = await getCurrentUser()

  // only return the data relevant for this query and not everything
  // <https://www.w3.org/2001/tag/doc/APIMinimization>
  return {
    username: canSeeUsername(currentUser) ? userData.username : null,
    phonenumber: canSeePhoneNumber(currentUser, userData.team)
      ? userData.phonenumber
      : null,
  }
}
```

```tsx title="app/page.tsx"
import { getProfileDTO } from '../../data/user-dto'

export default async function Page({ params }) {
  const { slug } = await params
  // This page can now safely pass around this profile knowing
  // that it shouldn't contain anything sensitive.
  const profile = await getProfileDTO(slug)
  ...
}
```

> **Good to know:**
>
> 密钥应存放在环境变量中，但只有数据访问层才应访问 `process.env`。这样可以避免密钥暴露给应用的其他部分。

### 组件级数据访问

对于快速原型和迭代，可以把数据库查询直接放在服务器组件中。

不过，这种做法更容易意外地把私有数据暴露给客户端，例如：

```tsx title="app/page.tsx"
import Profile from './components/profile.tsx'

export default async function Page({ params }) {
  const { slug } = await params
  const [rows] = await sql`SELECT * FROM user WHERE slug = ${slug}`
  const userData = rows[0]
  // EXPOSED: This exposes all the fields in userData to the client because
  // we are passing the data from the Server Component to the Client.
  return <Profile user={userData} />
}
```

```tsx title="app/ui/profile.tsx"
'use client'

// BAD: This is a bad props interface because it accepts way more data than the
// Client Component needs and it encourages server components to pass all that
// data down. A better solution would be to accept a limited object with just
// the fields necessary for rendering the profile.
export default async function Profile({ user }: { user: User }) {
  return (
    <div>
      <h1>{user.name}</h1>
      ...
    </div>
  )
}
```

在传给客户端组件之前，你应对数据进行清理：

```ts title="data/user.ts"
import { sql } from './db'

export async function getUser(slug: string) {
  const [rows] = await sql`SELECT * FROM user WHERE slug = ${slug}`
  const user = rows[0]

  // Return only the public fields
  return {
    name: user.name,
  }
}
```

```tsx title="app/page.tsx"
import { getUser } from '../data/user'
import Profile from './ui/profile'

export default async function Page({
  params,
}: {
  params: Promise<{ slug: string }>
}) {
  const { slug } = await params
  const publicProfile = await getUser(slug)
  return <Profile user={publicProfile} />
}
```

## 读取数据

### 从服务器向客户端传递数据

在初始加载时，服务器组件和客户端组件都在服务器上运行以生成 HTML。不过，它们运行在相互隔离的模块系统中。这确保服务器组件可以访问私有数据和 API，而客户端组件不能。

**服务器组件：**

- 只在服务器上运行。
- 可以安全地访问环境变量、密钥、数据库和内部 API。

**客户端组件：**

- 在预渲染期间在服务器上运行，但必须遵循与浏览器中运行的代码相同的安全假设。
- 不得访问特权数据或仅限服务器的模块。

这确保了应用默认是安全的，但仍有可能会通过数据获取或向组件传值的方式意外暴露私有数据。

### 污点标记（Tainting）

为防止私有数据意外暴露给客户端，你可以使用 React 的 Taint API：

- [`experimental_taintObjectReference`](https://react.dev/reference/react/experimental_taintObjectReference) 用于数据对象。
- [`experimental_taintUniqueValue`](https://react.dev/reference/react/experimental_taintUniqueValue) 用于特定值。

你可以通过 `next.config.js` 中的 [`experimental.taint`](../api-reference/config/next-config-js/taint.md) 选项在 Next.js 应用中启用：

```js title="next.config.js"
module.exports = {
  experimental: {
    taint: true,
  },
}
```

这样可以阻止被标记的对象或值传给客户端。不过，这只是一层额外保护，在把数据传给 React 的渲染上下文之前，你仍然应该在[数据访问层](#data-access-layer)中过滤和清理数据。

> **Good to know:**
>
> - 默认情况下，环境变量只在服务器上可用。Next.js 会把任何以 `NEXT_PUBLIC_` 为前缀的环境变量暴露给客户端。[了解更多](./environment-variables.md)。
> - 函数和类默认已被阻止传给客户端组件。

### 防止仅限服务器的代码在客户端执行

要防止仅限服务器的代码在客户端执行，你可以用 [`server-only`](https://www.npmjs.com/package/server-only) 包标记模块：

```ts title="lib/data.ts"
import 'server-only'

//...
```

如果该模块在客户端环境中被导入，就会产生构建错误，从而确保专有代码或内部业务逻辑留在服务器上。

Next.js 在内部处理 `server-only` 导入。这些来自 NPM 的包的内容不会被使用。不过，如果你的 lint 规则标记了多余依赖，你可以安装它们以避免出现问题。

**npm**

```bash
npm install server-only
```

**yarn**

```bash
yarn add server-only
```

**pnpm**

```bash
pnpm add server-only
```

**bun**

```bash
bun add server-only
```

在[防止环境污染](../getting-started/server-and-client-components.md#preventing-environment-poisoning)一节中了解更多关于 `server-only` 的内容。

## 变更数据

Next.js 通过[服务器操作](https://react.dev/reference/rsc/server-functions)处理变更操作。

### 内置的服务器操作安全特性

默认情况下，服务器操作一旦创建并导出，就可以通过直接的 POST 请求访问，而不仅仅是经由应用的 UI。这意味着，即使某个服务器操作或工具函数没有在代码的其他地方被导入，它仍然可以被外部调用。

为提升安全性，Next.js 内置了以下特性：

- **安全的操作 ID：** Next.js 生成加密的、非确定性的 ID，让客户端能够引用并调用该服务器操作。为增强安全性，这些 ID 会在多次构建之间定期重新计算。
- **无用代码消除：** 未使用的服务器操作（以其 ID 被引用）会从客户端包中移除，以避免被公开访问。

> **Good to know:**
>
> 这些 ID 在编译期间创建，最多缓存 14 天。在发起新的构建或构建缓存失效时，它们会被重新生成。
> 这项安全改进降低了缺少鉴权层时的风险。不过，你仍然应该把服务器操作视为可通过直接 POST 请求访问，并在每个操作内部校验身份认证和授权。

```jsx
// app/actions.js
'use server'

// If this action **is** used in our application, Next.js
// will create a secure ID to allow the client to reference
// and call the Server Action.
export async function updateUserAction(formData) {}

// If this action **is not** used in our application, Next.js
// will automatically remove this code during `next build`
// and will not create a public endpoint.
export async function deleteUserAction(formData) {}
```

### 校验客户端输入

你应始终校验来自客户端的输入，因为它们很容易被修改。例如表单数据、URL 参数、响应头和 searchParams：

```tsx title="app/page.tsx"
// BAD: Trusting searchParams directly
export default async function Page({ searchParams }) {
  const isAdmin = (await searchParams).isAdmin
  if (isAdmin === 'true') {
    // Vulnerable: relies on untrusted client data
    return <AdminPanel />
  }
}

// GOOD: Re-verify every time
import { cookies } from 'next/headers'
import { verifyAdmin } from './auth'

export default async function Page() {
  const cookieStore = await cookies()
  const token = cookieStore.get('AUTH_TOKEN')
  const isAdmin = await verifyAdmin(token)

  if (isAdmin) {
    return <AdminPanel />
  }
}
```

### 身份认证与授权

页面级的身份认证检查不会覆盖其内部定义的服务器操作。请始终在操作内部再次校验：

```tsx highlight={13,14,15,16} title="app/admin/page.tsx"
import { auth } from '@/lib/auth'
import { redirect } from 'next/navigation'

export default async function AdminPage() {
  const session = await auth()
  if (!session?.user?.isAdmin) {
    redirect('/login')
  }

  return (
    <form
      action={async () => {
        'use server'
        const session = await auth()
        if (!session?.user?.isAdmin) {
          throw new Error('Unauthorized')
        }
        await db.record.deleteMany()
      }}
    >
      <button>Delete Records</button>
    </form>
  )
}
```

操作内部高亮的 `auth()` 检查至关重要。第 6 行的页面级重定向控制渲染哪个 UI，但服务器操作是一个独立的入口点，必须自行校验调用方。

除了身份认证（用户是否已登录？），还要记得检查**授权**（该用户是否有权对这个特定资源执行操作？）。这可以防止[不安全的直接对象引用（IDOR）](https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html)漏洞：

```tsx title="app/actions.ts"
'use server'

import { auth } from '@/lib/auth'
import { db } from '@/lib/db'

export async function deletePost(postId: string) {
  const session = await auth()
  if (!session?.user) {
    throw new Error('Unauthorized')
  }

  const post = await db.post.findUnique({ where: { id: postId } })

  // Check that the user owns this resource
  if (post.authorId !== session.user.id) {
    throw new Error('Forbidden')
  }

  await db.post.delete({ where: { id: postId } })
}
```

在 Next.js 中进一步了解[身份认证](./authentication.md)。

### 为变更操作使用数据访问层

就像我们推荐用[数据访问层](#data-access-layer)读取数据一样，你也可以把同样的模式应用于变更操作。这样可以把身份认证、授权和数据库逻辑放在专门的 `server-only` 模块中，而 `"use server"` 操作保持轻薄。

```ts title="data/posts.ts"
import 'server-only'

import { auth } from '@/lib/auth'
import { db } from '@/lib/db'

export async function deletePost(postId: string) {
  const session = await auth()
  if (!session?.user) {
    throw new Error('Unauthorized')
  }

  const post = await db.post.findUnique({ where: { id: postId } })

  if (post.authorId !== session.user.id) {
    throw new Error('Forbidden')
  }

  await db.post.delete({ where: { id: postId } })
}
```

然后 `"use server"` 操作委托给数据访问层：

```ts title="app/actions.ts"
'use server'

import { deletePost } from '@/data/posts'
import { revalidatePath } from 'next/cache'

export async function deletePostAction(postId: string) {
  await deletePost(postId) // Auth + authz happen inside the DAL
  revalidatePath('/posts')
}
```

> **Good to know:**
>
> 你可以在数据访问层和 `"use server"` 文件本身中都使用 `import 'server-only'`。当该操作被导入到客户端组件中时（例如传给 `useActionState`），二者都能正常工作，因为 `"use server"` 模块会在仅限服务器的 webpack 层中被解析。

### 控制返回值

服务器操作的返回值会被序列化并发送给客户端。只返回 UI 需要的内容，而不是原始数据库记录。

```tsx title="app/actions.ts"
'use server'

import { auth } from '@/lib/auth'
import { db } from '@/lib/db'

// BAD: Returns the full database record, which may include
// internal fields the client should not see.
export async function updateUser(data: FormData) {
  const session = await auth()
  if (!session?.user) {
    throw new Error('Unauthorized')
  }
  return db.user.update({
    where: { id: session.user.id },
    data: { name: data.get('name') as string },
  })
}

// GOOD: Returns only what the client needs.
export async function updateUserSafe(data: FormData) {
  const session = await auth()
  if (!session?.user) {
    throw new Error('Unauthorized')
  }
  await db.user.update({
    where: { id: session.user.id },
    data: { name: data.get('name') as string },
  })
  return { success: true }
}
```

### 限流

对于开销较大的操作（发送邮件、写入数据库），考虑添加限流以防止滥用。请参阅 Backend for Frontend 指南中的[限流](./backend-for-frontend.md#rate-limiting)示例。

### 闭包与加密

在组件内部定义服务器操作会形成一个[闭包](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Closures)，操作可以访问外层函数的作用域。例如 `publish` 操作可以访问 `publishVersion` 变量：

**TypeScript**

```tsx title="app/page.tsx" 
export default async function Page() {
  const publishVersion = await getLatestVersion();

  async function publish() {
    "use server";
    if (publishVersion !== await getLatestVersion()) {
      throw new Error('The version has changed since pressing publish');
    }
    ...
  }

  return (
    <form>
      <button formAction={publish}>Publish</button>
    </form>
  );
}
```

**JavaScript**

```jsx title="app/page.js" 
export default async function Page() {
  const publishVersion = await getLatestVersion();

  async function publish() {
    "use server";
    if (publishVersion !== await getLatestVersion()) {
      throw new Error('The version has changed since pressing publish');
    }
    ...
  }

  return (
    <form>
      <button formAction={publish}>Publish</button>
    </form>
  );
}
```

当你需要在渲染时捕获数据的*快照*（例如 `publishVersion`）以便之后调用操作时使用，闭包很有用。

不过，要做到这一点，被捕获的变量会在操作被调用时发送到客户端并再回到服务器。为防止敏感数据暴露给客户端，Next.js 会自动加密被闭包捕获的变量。每次构建 Next.js 应用时，都会为每个操作生成新的私钥。这意味着操作只能在特定构建中被调用。

> **Good to know:**
>
> 我们不建议仅依赖加密来防止敏感值在客户端暴露。

### 覆盖加密密钥（高级）

在多台服务器上**自托管** Next.js 应用时，每个服务器实例可能最终得到不同的加密密钥，从而导致潜在的不一致。

为缓解这一点，你可以使用 `process.env.NEXT_SERVER_ACTIONS_ENCRYPTION_KEY` 环境变量覆盖加密密钥。指定该变量可确保你的加密密钥在多次构建之间保持持久，且所有服务器实例使用相同的密钥。

该密钥必须是 base64 编码的值，其解码后的长度需匹配有效的 AES 密钥长度（16、24 或 32 字节）。Next.js 默认生成 32 字节的密钥。你可以使用所在平台的加密工具生成兼容的密钥，例如：

```bash
openssl rand -base64 32
```

这是一个高级用例，适用于跨多个部署保持一致加密行为对你的应用至关重要的情况。请遵循密钥轮换和签名等标准安全实践。关于部署相关的考量，请参阅[自托管指南](./self-hosting.md#server-functions-encryption-key)。

### 允许的源（高级）

由于服务器操作可以在 `<form>` 元素中被调用，这就使它们面临 [CSRF 攻击](https://developer.mozilla.org/en-US/docs/Glossary/CSRF)。

在底层，服务器操作使用 `POST` 方法，且只允许用这一种 HTTP 方法调用它们。这在现代浏览器中阻止了大多数 CSRF 漏洞，尤其是在 [SameSite cookie](https://web.dev/articles/samesite-cookies-explained)已成为默认设置的情况下。

作为额外的保护，Next.js 中的服务器操作还会比较 [Origin 响应头](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Origin)与 [Host 响应头](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Host)（或 `X-Forwarded-Host`）。如果二者不匹配，请求将被中止。换句话说，服务器操作只能在承载它的页面所在的主机上被调用。

对于使用反向代理或多层后端架构（服务器 API 与生产域名不同）的大型应用，建议使用 [`experimental.serverActions.allowedOrigins`](../api-reference/config/next-config-js/serverActions.md) 选项来指定额外的受信主机。该选项接受字符串数组。

```js title="next.config.js"
/** @type {import('next').NextConfig} */
module.exports = {
  experimental: {
    serverActions: {
      allowedOrigins: ['my-proxy.com', '*.my-proxy.com'],
    },
  },
}
```

进一步了解[安全与服务器操作](https://nextjs.org/blog/security-nextjs-server-components-actions)。

### 避免渲染期间的副作用

变更操作（例如登出用户、更新数据库、使缓存失效）绝不应作为副作用出现，无论是在服务器组件还是客户端组件中。Next.js 明确禁止在渲染方法中设置 cookie 或触发缓存重新验证，以避免意外的副作用。

```tsx title="app/page.tsx"
// BAD: Triggering a mutation during rendering
export default async function Page({ searchParams }) {
  if ((await searchParams).logout) {
    const cookieStore = await cookies()
    cookieStore.delete('AUTH_TOKEN')
  }

  return <UserProfile />
}
```

相反，你应该使用服务器操作来处理变更。

```tsx title="app/page.tsx"
// GOOD: Using Server Actions to handle mutations
import { logout } from './actions'

export default function Page() {
  return (
    <>
      <UserProfile />
      <form action={logout}>
        <button type="submit">Logout</button>
      </form>
    </>
  )
}
```

> **Good to know:**
>
> Next.js 使用 `POST` 请求处理变更操作。这可以避免 GET 请求带来的意外副作用，降低跨站请求伪造（CSRF）风险。

## 审计

如果你正在对 Next.js 项目进行审计，以下是我们建议重点额外检查的几项：

- **数据访问层：** 是否已有隔离数据访问层的既定做法？确认数据库包和环境变量没有在数据访问层之外被导入。
- **`"use client"` 文件：** 组件 props 是否期望私有数据？类型签名是否过于宽泛？
- **`"use server"` 文件：** 操作参数是否在操作内部或数据访问层中被校验？用户是否在操作内部被重新授权？操作是否检查了资源的所有权（授权，而不仅是身份认证）？返回值是否被过滤为仅客户端所需的内容？数据库访问是否委托给 `server-only` 的数据访问层？
- **`/[param]/.`** 带方括号的文件夹属于用户输入。参数是否被校验？
- **`proxy.ts` 和 `route.ts`：** 权限很大。请花额外时间用传统方法审计它们。定期进行渗透测试或漏洞扫描，或与团队的软件开发生命周期保持同步。

## 下一步

进一步了解本指南中提到的主题。

- [身份认证](./authentication.md)：了解如何在你的 Next.js 应用中实现身份认证。
- [内容安全策略](./content-security-policy.md)：了解如何为你的 Next.js 应用设置内容安全策略（CSP）。
- [表单](./forms.md)：了解如何在 Next.js 中用 React 服务器操作创建表单。
- [服务器操作](./server-actions.md)：服务器操作在 Next.js 中的工作方式，包括单次往返响应模型、顺序派发、安全以及缓存集成。
