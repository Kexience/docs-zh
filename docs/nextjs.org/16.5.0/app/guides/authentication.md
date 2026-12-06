---
source_url: https://nextjs.org/docs/app/guides/authentication
source_hash: sha256:5294b950dabf967e6b0f953a961ee89b6b12bb2e3cab52d252939fecb697787c
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何在 Next.js 中实现身份验证

理解身份验证对于保护应用数据至关重要。本页将引导你了解应使用哪些 React 和 Next.js 特性来实现身份验证。

在开始之前，把整个过程拆解为三个概念会很有帮助：

1. **[身份验证](#authentication)**：验证用户是否如其声称的那样。它要求用户用自己拥有的东西（例如用户名和密码）来证明身份。
2. **[会话管理](#session-management)**：在多次请求之间跟踪用户的身份验证状态。
3. **[授权](#authorization)**：决定用户可以访问哪些路由和数据。

下图展示了使用 React 和 Next.js 特性时的身份验证流程：

![展示使用 React 和 Next.js 特性的身份验证流程的示意图](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/authentication-overview-new.png)

本页的示例出于教学目的，演示了基本的用户名和密码身份验证。虽然你可以实现自定义的身份验证方案，但为了更高的安全性和更简单的实现，我们推荐使用身份验证库。这些库提供了身份验证、会话管理和授权的内置方案，以及社交登录、多因素身份验证和基于角色的访问控制等附加功能。你可以在[身份验证库](#auth-libraries)一节找到列表。

> **Good to know:**
>
> 启用 [Cache Components](../api-reference/config/next-config-js/cacheComponents.md) 后，读取会话和按用户缓存数据需要遵循特定的规则。请参阅[使用 Cache Components 进行身份验证](./authentication-with-cache-components.md)。

## 身份验证

### 注册与登录功能

你可以把 [`<form>`](https://react.dev/reference/react-dom/components/form) 元素与 React 的[服务器操作](../getting-started/mutating-data.md)和 `useActionState` 结合使用，来捕获用户凭据、校验表单字段，并调用你的身份验证提供方的 API 或数据库。

由于服务器操作始终在服务端执行，它们为处理身份验证逻辑提供了安全的环境。

以下是实现注册/登录功能的步骤：

#### 1. 捕获用户凭据

要捕获用户凭据，请创建一个在提交时调用服务器操作的表单。例如，一个接受用户姓名、邮箱和密码的注册表单：

**TypeScript**

```tsx title="app/ui/signup-form.tsx" 
import { signup } from '@/app/actions/auth'

export function SignupForm() {
  return (
    <form action={signup}>
      <div>
        <label htmlFor="name">Name</label>
        <input id="name" name="name" placeholder="Name" />
      </div>
      <div>
        <label htmlFor="email">Email</label>
        <input id="email" name="email" type="email" placeholder="Email" />
      </div>
      <div>
        <label htmlFor="password">Password</label>
        <input id="password" name="password" type="password" />
      </div>
      <button type="submit">Sign Up</button>
    </form>
  )
}
```

```tsx title="app/actions/auth.ts" 
export async function signup(formData: FormData) {}
```

**JavaScript**

```jsx title="app/ui/signup-form.js" 
import { signup } from '@/app/actions/auth'

export function SignupForm() {
  return (
    <form action={signup}>
      <div>
        <label htmlFor="name">Name</label>
        <input id="name" name="name" placeholder="Name" />
      </div>
      <div>
        <label htmlFor="email">Email</label>
        <input id="email" name="email" type="email" placeholder="Email" />
      </div>
      <div>
        <label htmlFor="password">Password</label>
        <input id="password" name="password" type="password" />
      </div>
      <button type="submit">Sign Up</button>
    </form>
  )
}
```

```jsx title="app/actions/auth.js" 
export async function signup(formData) {}
```

#### 2. 在服务端校验表单字段

使用服务器操作在服务端校验表单字段。如果你的身份验证提供方不提供表单校验，可以使用 [Zod](https://zod.dev/)、[Valibot](https://valibot.dev/) 或 [Yup](https://github.com/jquense/yup) 之类的模式校验库。

以 Zod 为例，你可以定义一个带有合适错误消息的表单模式：

**TypeScript**

```ts title="app/lib/definitions.ts" 
import * as z from 'zod'

export const SignupFormSchema = z.object({
  name: z
    .string()
    .min(2, { error: 'Name must be at least 2 characters long.' })
    .trim(),
  email: z.email({ error: 'Please enter a valid email.' }).trim(),
  password: z
    .string()
    .min(8, { error: 'Be at least 8 characters long' })
    .regex(/[a-zA-Z]/, { error: 'Contain at least one letter.' })
    .regex(/[0-9]/, { error: 'Contain at least one number.' })
    .regex(/[^a-zA-Z0-9]/, {
      error: 'Contain at least one special character.',
    })
    .trim(),
})

export type FormState =
  | {
      errors?: {
        name?: string[]
        email?: string[]
        password?: string[]
      }
      message?: string
    }
  | undefined
```

**JavaScript**

```js title="app/lib/definitions.js" 
import * as z from 'zod'

export const SignupFormSchema = z.object({
  name: z
    .string()
    .min(2, { error: 'Name must be at least 2 characters long.' })
    .trim(),
  email: z.email({ error: 'Please enter a valid email.' }).trim(),
  password: z
    .string()
    .min(8, { error: 'Be at least 8 characters long' })
    .regex(/[a-zA-Z]/, { error: 'Contain at least one letter.' })
    .regex(/[0-9]/, { error: 'Contain at least one number.' })
    .regex(/[^a-zA-Z0-9]/, {
      error: 'Contain at least one special character.',
    })
    .trim(),
})
```

为避免不必要地调用身份验证提供方的 API 或数据库，你可以在服务器操作中提前 `return`，跳过任何与所定义模式不匹配的表单字段。

**TypeScript**

```ts title="app/actions/auth.ts" 
import { SignupFormSchema, FormState } from '@/app/lib/definitions'

export async function signup(state: FormState, formData: FormData) {
  // Validate form fields
  const validatedFields = SignupFormSchema.safeParse({
    name: formData.get('name'),
    email: formData.get('email'),
    password: formData.get('password'),
  })

  // If any form fields are invalid, return early
  if (!validatedFields.success) {
    return {
      errors: validatedFields.error.flatten().fieldErrors,
    }
  }

  // Call the provider or db to create a user...
}
```

**JavaScript**

```js title="app/actions/auth.js" 
import { SignupFormSchema } from '@/app/lib/definitions'

export async function signup(state, formData) {
  // Validate form fields
  const validatedFields = SignupFormSchema.safeParse({
    name: formData.get('name'),
    email: formData.get('email'),
    password: formData.get('password'),
  })

  // If any form fields are invalid, return early
  if (!validatedFields.success) {
    return {
      errors: validatedFields.error.flatten().fieldErrors,
    }
  }

  // Call the provider or db to create a user...
}
```

回到 `<SignupForm />`，你可以使用 React 的 `useActionState` hook，在表单提交期间显示校验错误：

**TypeScript**

```tsx highlight={7,15,21,27-36} title="app/ui/signup-form.tsx" 
'use client'

import { signup } from '@/app/actions/auth'
import { useActionState } from 'react'

export default function SignupForm() {
  const [state, action, pending] = useActionState(signup, undefined)

  return (
    <form action={action}>
      <div>
        <label htmlFor="name">Name</label>
        <input id="name" name="name" placeholder="Name" />
      </div>
      {state?.errors?.name && <p>{state.errors.name}</p>}

      <div>
        <label htmlFor="email">Email</label>
        <input id="email" name="email" placeholder="Email" />
      </div>
      {state?.errors?.email && <p>{state.errors.email}</p>}

      <div>
        <label htmlFor="password">Password</label>
        <input id="password" name="password" type="password" />
      </div>
      {state?.errors?.password && (
        <div>
          <p>Password must:</p>
          <ul>
            {state.errors.password.map((error) => (
              <li key={error}>- {error}</li>
            ))}
          </ul>
        </div>
      )}
      <button disabled={pending} type="submit">
        Sign Up
      </button>
    </form>
  )
}
```

**JavaScript**

```jsx highlight={7,15,21,27-36} title="app/ui/signup-form.js" 
'use client'

import { signup } from '@/app/actions/auth'
import { useActionState } from 'react'

export default function SignupForm() {
  const [state, action, pending] = useActionState(signup, undefined)

  return (
    <form action={action}>
      <div>
        <label htmlFor="name">Name</label>
        <input id="name" name="name" placeholder="Name" />
      </div>
      {state?.errors?.name && <p>{state.errors.name}</p>}

      <div>
        <label htmlFor="email">Email</label>
        <input id="email" name="email" placeholder="Email" />
      </div>
      {state?.errors?.email && <p>{state.errors.email}</p>}

      <div>
        <label htmlFor="password">Password</label>
        <input id="password" name="password" type="password" />
      </div>
      {state?.errors?.password && (
        <div>
          <p>Password must:</p>
          <ul>
            {state.errors.password.map((error) => (
              <li key={error}>- {error}</li>
            ))}
          </ul>
        </div>
      )}
      <button disabled={pending} type="submit">
        Sign Up
      </button>
    </form>
  )
}
```

> **Good to know:**
>
> - 在 React 19 中，`useFormStatus` 返回的对象包含 data、method 和 action 等额外键。如果你未使用 React 19，则只有 `pending` 键可用。
> - 在变更数据之前，你应始终确保用户也有权执行该操作。请参阅[身份验证与授权](#authorization)。

#### 3. 创建用户或校验用户凭据

校验表单字段之后，你可以通过调用身份验证提供方的 API 或数据库来创建新用户账户，或检查用户是否已存在。

继续上一个示例：

**TypeScript**

```tsx title="app/actions/auth.tsx" 
export async function signup(state: FormState, formData: FormData) {
  // 1. Validate form fields
  // ...

  // 2. Prepare data for insertion into database
  const { name, email, password } = validatedFields.data
  // e.g. Hash the user's password before storing it
  const hashedPassword = await bcrypt.hash(password, 10)

  // 3. Insert the user into the database or call an Auth Library's API
  const data = await db
    .insert(users)
    .values({
      name,
      email,
      password: hashedPassword,
    })
    .returning({ id: users.id })

  const user = data[0]

  if (!user) {
    return {
      message: 'An error occurred while creating your account.',
    }
  }

  // TODO:
  // 4. Create user session
  // 5. Redirect user
}
```

**JavaScript**

```jsx title="app/actions/auth.js" 
export async function signup(state, formData) {
  // 1. Validate form fields
  // ...

  // 2. Prepare data for insertion into database
  const { name, email, password } = validatedFields.data
  // e.g. Hash the user's password before storing it
  const hashedPassword = await bcrypt.hash(password, 10)

  // 3. Insert the user into the database or call an Library API
  const data = await db
    .insert(users)
    .values({
      name,
      email,
      password: hashedPassword,
    })
    .returning({ id: users.id })

  const user = data[0]

  if (!user) {
    return {
      message: 'An error occurred while creating your account.',
    }
  }

  // TODO:
  // 4. Create user session
  // 5. Redirect user
}
```

成功创建用户账户或验证用户凭据之后，你可以创建一个会话来管理用户的身份验证状态。取决于你的会话管理策略，会话可以存储在 cookie 或数据库中，也可以两者兼有。继续阅读[会话管理](#session-management)一节以了解更多。

> **Tips:**
>
> - 上面的示例较为冗长，因为它为了教学目的拆解了身份验证的各个步骤。这也凸显出实现自己的安全方案可能很快就会变得复杂。可以考虑使用[身份验证库](#auth-libraries)来简化流程。
> - 为改善用户体验，你可能希望在注册流程中更早地检查重复的邮箱或用户名。例如，在用户输入用户名时或输入框失去焦点时进行检查。这有助于避免不必要的表单提交，并立即向用户提供反馈。你可以使用 [use-debounce](https://www.npmjs.com/package/use-debounce) 之类的库对请求进行防抖，以控制这些检查的频率。

## 会话管理

会话管理确保用户已通过身份验证的状态在多次请求之间得以保留。它涉及创建、存储、刷新和删除会话或令牌。

会话有两种类型：

1. [**无状态**](#stateless-sessions)：会话数据（或令牌）存储在浏览器的 cookie 中。cookie 会随每次请求发送，使会话可以在服务端被验证。这种方式更简单，但如果实现不当，安全性可能较低。
2. [**数据库**](#database-sessions)：会话数据存储在数据库中，用户的浏览器只会收到加密后的会话 ID。这种方式更安全，但可能更复杂，并占用更多服务器资源。

> **Good to know:**
>
> 你可以使用其中任一方式，也可以两者兼用，但我们推荐使用 [iron-session](https://github.com/vvo/iron-session) 或 [Jose](https://github.com/panva/jose) 之类的会话管理库。

### 无状态会话

要创建和管理无状态会话，需要遵循几个步骤：

1. 生成一个密钥，用于对会话签名，并将其存储为[环境变量](./environment-variables.md)。
2. 使用会话管理库编写加密/解密会话数据的逻辑。
3. 使用 Next.js 的 [`cookies`](../api-reference/functions/cookies.md) API 管理 cookie。

除上述内容外，还可以考虑添加在用户回到应用时[更新（或刷新）](#updating-or-refreshing-sessions)会话的功能，以及在用户登出时[删除](#deleting-the-session)会话的功能。

> **Good to know:**
>
> 请检查你的[身份验证库](#auth-libraries)是否包含会话管理。

#### 1. 生成密钥

有几种方式可以生成用于对会话签名的密钥。例如，你可以选择在终端中使用 `openssl` 命令：

```bash title="terminal"
openssl rand -base64 32
```

该命令会生成一个 32 字符的随机字符串，你可以把它用作密钥，并存储在[环境变量文件](./environment-variables.md)中：

```bash title=".env"
SESSION_SECRET=your_secret_key
```

然后你可以在会话管理逻辑中引用该密钥：

```js title="app/lib/session.js"
const secretKey = process.env.SESSION_SECRET
```

#### 2. 加密和解密会话

接下来，你可以使用偏好的[会话管理库](#session-management-libraries)来加密和解密会话。继续上一个示例，我们将使用 [Jose](https://www.npmjs.com/package/jose) 和 React 的 [`server-only`](https://www.npmjs.com/package/server-only) 包，以确保会话管理逻辑只在服务端执行。

**TypeScript**

```tsx title="app/lib/session.ts" 
import 'server-only'
import { SignJWT, jwtVerify } from 'jose'
import { SessionPayload } from '@/app/lib/definitions'

const secretKey = process.env.SESSION_SECRET
const encodedKey = new TextEncoder().encode(secretKey)

export async function encrypt(payload: SessionPayload) {
  return new SignJWT(payload)
    .setProtectedHeader({ alg: 'HS256' })
    .setIssuedAt()
    .setExpirationTime('7d')
    .sign(encodedKey)
}

export async function decrypt(session: string | undefined = '') {
  try {
    const { payload } = await jwtVerify(session, encodedKey, {
      algorithms: ['HS256'],
    })
    return payload
  } catch (error) {
    console.log('Failed to verify session')
  }
}
```

**JavaScript**

```jsx title="app/lib/session.js" 
import 'server-only'
import { SignJWT, jwtVerify } from 'jose'

const secretKey = process.env.SESSION_SECRET
const encodedKey = new TextEncoder().encode(secretKey)

export async function encrypt(payload) {
  return new SignJWT(payload)
    .setProtectedHeader({ alg: 'HS256' })
    .setIssuedAt()
    .setExpirationTime('7d')
    .sign(encodedKey)
}

export async function decrypt(session) {
  try {
    const { payload } = await jwtVerify(session, encodedKey, {
      algorithms: ['HS256'],
    })
    return payload
  } catch (error) {
    console.log('Failed to verify session')
  }
}
```

> **Tips:**
>
> - 载荷应包含后续请求中会用到的最**少量**、唯一的用户数据，例如用户 ID、角色等。它不应包含电话号码、邮箱地址、信用卡信息等个人身份信息，也不应包含密码之类的敏感数据。

#### 3. 设置 cookie（推荐选项）

要把会话存储在 cookie 中，请使用 Next.js 的 [`cookies`](../api-reference/functions/cookies.md) API。cookie 应在服务端设置，并包含推荐的选项：

- **HttpOnly**：阻止客户端 JavaScript 访问该 cookie。
- **Secure**：使用 https 发送该 cookie。
- **SameSite**：指定该 cookie 是否可以随跨站请求发送。
- **Max-Age 或 Expires**：在一段时间后删除该 cookie。
- **Path**：定义该 cookie 的 URL 路径。

关于这些选项的更多信息，请参阅 [MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Cookies)。

**TypeScript**

```ts title="app/lib/session.ts" 
import 'server-only'
import { cookies } from 'next/headers'

export async function createSession(userId: string) {
  const expiresAt = new Date(Date.now() + 7 * 24 * 60 * 60 * 1000)
  const session = await encrypt({ userId, expiresAt })
  const cookieStore = await cookies()

  cookieStore.set('session', session, {
    httpOnly: true,
    secure: true,
    expires: expiresAt,
    sameSite: 'lax',
    path: '/',
  })
}
```

**JavaScript**

```js title="app/lib/session.js" 
import 'server-only'
import { cookies } from 'next/headers'

export async function createSession(userId) {
  const expiresAt = new Date(Date.now() + 7 * 24 * 60 * 60 * 1000)
  const session = await encrypt({ userId, expiresAt })
  const cookieStore = await cookies()

  cookieStore.set('session', session, {
    httpOnly: true,
    secure: true,
    expires: expiresAt,
    sameSite: 'lax',
    path: '/',
  })
}
```

回到服务器操作中，你可以调用 `createSession()` 函数，并使用 [`redirect()`](./redirecting.md) API 把用户重定向到合适的页面：

**TypeScript**

```ts title="app/actions/auth.ts" 
import { createSession } from '@/app/lib/session'

export async function signup(state: FormState, formData: FormData) {
  // Previous steps:
  // 1. Validate form fields
  // 2. Prepare data for insertion into database
  // 3. Insert the user into the database or call an Library API

  // Current steps:
  // 4. Create user session
  await createSession(user.id)
  // 5. Redirect user
  redirect('/profile')
}
```

**JavaScript**

```js title="app/actions/auth.js" 
import { createSession } from '@/app/lib/session'

export async function signup(state, formData) {
  // Previous steps:
  // 1. Validate form fields
  // 2. Prepare data for insertion into database
  // 3. Insert the user into the database or call an Library API

  // Current steps:
  // 4. Create user session
  await createSession(user.id)
  // 5. Redirect user
  redirect('/profile')
}
```

> **Tips:**
>
> - **cookie 应在服务端设置**，以防止客户端篡改。
> - 🎥 观看：进一步了解无状态会话与 Next.js 身份验证 → [YouTube（11 分钟）](https://www.youtube.com/watch?v=DJvM2lSPn6w)。

#### 更新（或刷新）会话

你还可以延长会话的过期时间。这对于在用户再次访问应用后保持其登录状态很有用。例如：

**TypeScript**

```ts title="app/lib/session.ts" 
import 'server-only'
import { cookies } from 'next/headers'
import { decrypt } from '@/app/lib/session'

export async function updateSession() {
  const session = (await cookies()).get('session')?.value
  const payload = await decrypt(session)

  if (!session || !payload) {
    return null
  }

  const expires = new Date(Date.now() + 7 * 24 * 60 * 60 * 1000)

  const cookieStore = await cookies()
  cookieStore.set('session', session, {
    httpOnly: true,
    secure: true,
    expires: expires,
    sameSite: 'lax',
    path: '/',
  })
}
```

**JavaScript**

```js title="app/lib/session.js" 
import 'server-only'
import { cookies } from 'next/headers'
import { decrypt } from '@/app/lib/session'

export async function updateSession() {
  const cookieStore = await cookies()
  const session = cookieStore.get('session')?.value
  const payload = await decrypt(session)

  if (!session || !payload) {
    return null
  }

  const expires = new Date(Date.now() + 7 * 24 * 60 * 60 * 1000)
  cookieStore.set('session', session, {
    httpOnly: true,
    secure: true,
    expires: expires,
    sameSite: 'lax',
    path: '/',
  })
}
```

> **Tip:**
>
> 请检查你的身份验证库是否支持刷新令牌，它可以用来延长用户的会话。

#### 删除会话

要删除会话，你可以删除该 cookie：

**TypeScript**

```ts title="app/lib/session.ts" 
import 'server-only'
import { cookies } from 'next/headers'

export async function deleteSession() {
  const cookieStore = await cookies()
  cookieStore.delete('session')
}
```

**JavaScript**

```js title="app/lib/session.js" 
import 'server-only'
import { cookies } from 'next/headers'

export async function deleteSession() {
  const cookieStore = await cookies()
  cookieStore.delete('session')
}
```

然后你可以在应用中复用 `deleteSession()` 函数，例如在登出时：

**TypeScript**

```ts title="app/actions/auth.ts" 
import { cookies } from 'next/headers'
import { deleteSession } from '@/app/lib/session'

export async function logout() {
  await deleteSession()
  redirect('/login')
}
```

**JavaScript**

```js title="app/actions/auth.js" 
import { cookies } from 'next/headers'
import { deleteSession } from '@/app/lib/session'

export async function logout() {
  await deleteSession()
  redirect('/login')
}
```

### 数据库会话

要创建和管理数据库会话，需要遵循以下步骤：

1. 在数据库中创建一张表来存储会话和数据（或检查你的身份验证库是否已处理这一点）。
2. 实现插入、更新和删除会话的功能。
3. 在把会话 ID 存入用户浏览器之前先加密，并确保数据库与 cookie 保持同步（这是可选的，但推荐用于[代理](#optimistic-checks-with-proxy-optional)中的乐观检查）。

例如：

**TypeScript**

```ts title="app/lib/session.ts" 
import { cookies } from 'next/headers'
import { db } from '@/app/lib/db'
import { encrypt } from '@/app/lib/session'

export async function createSession(id: number) {
  const expiresAt = new Date(Date.now() + 7 * 24 * 60 * 60 * 1000)

  // 1. Create a session in the database
  const data = await db
    .insert(sessions)
    .values({
      userId: id,
      expiresAt,
    })
    // Return the session ID
    .returning({ id: sessions.id })

  const sessionId = data[0].id

  // 2. Encrypt the session ID
  const session = await encrypt({ sessionId, expiresAt })

  // 3. Store the session in cookies for optimistic auth checks
  const cookieStore = await cookies()
  cookieStore.set('session', session, {
    httpOnly: true,
    secure: true,
    expires: expiresAt,
    sameSite: 'lax',
    path: '/',
  })
}
```

**JavaScript**

```js title="app/lib/session.js" 
import { cookies } from 'next/headers'
import { db } from '@/app/lib/db'
import { encrypt } from '@/app/lib/session'

export async function createSession(id) {
  const expiresAt = new Date(Date.now() + 7 * 24 * 60 * 60 * 1000)

  // 1. Create a session in the database
  const data = await db
    .insert(sessions)
    .values({
      userId: id,
      expiresAt,
    })
    // Return the session ID
    .returning({ id: sessions.id })

  const sessionId = data[0].id

  // 2. Encrypt the session ID
  const session = await encrypt({ sessionId, expiresAt })

  // 3. Store the session in cookies for optimistic auth checks
  const cookieStore = await cookies()
  cookieStore.set('session', session, {
    httpOnly: true,
    secure: true,
    expires: expiresAt,
    sameSite: 'lax',
    path: '/',
  })
}
```

> **Tips:**
>
> - 为了更快的访问速度，你可以考虑在会话生命周期内添加服务端缓存。你也可以把会话数据保留在主数据库中，并合并数据请求以减少查询次数。
> - 对于更高级的用例，例如跟踪用户上次登录时间、活跃设备数量，或让用户能够登出所有设备，你可以选择使用数据库会话。

实现会话管理之后，你需要添加授权逻辑，以控制用户在应用中可以访问和做什么。继续阅读[授权](#authorization)一节以了解更多。

## 授权

一旦用户通过身份验证并创建了会话，你就可以实现授权，以控制用户在应用中可以访问和做什么。

授权检查主要有两种类型：

1. **乐观**：使用存储在 cookie 中的会话数据，检查用户是否有权访问某个路由或执行某个操作。这些检查适用于快速操作，例如根据权限或角色显示/隐藏 UI 元素，或重定向用户。
2. **安全**：使用存储在数据库中的会话数据，检查用户是否有权访问某个路由或执行某个操作。这些检查更安全，用于需要访问敏感数据或执行敏感操作的场景。

对于这两种情况，我们推荐：

- 创建一个[数据访问层](#creating-a-data-access-layer-dal)来集中管理授权逻辑
- 使用[数据传输对象（DTO）](./authentication.md#using-data-transfer-objects-dto)只返回必要的数据
- 可选地使用[代理](#optimistic-checks-with-proxy-optional)执行乐观检查。

### 使用代理进行乐观检查（可选）

有些情况下，你可能希望使用[代理](../api-reference/file-conventions/proxy.md)并根据权限重定向用户：

- 执行乐观检查。由于代理会在每个路由上运行，它是集中管理重定向逻辑并预先过滤未授权用户的好方式。
- 保护在用户之间共享数据的静态路由（例如付费墙后的内容）。

然而，由于代理会在每个路由上运行，包括[已预取](../getting-started/linking-and-navigating.md#prefetching)的路由，因此重要的是只从 cookie 读取会话（乐观检查），并避免数据库检查以防止性能问题。

例如：

**TypeScript**

```tsx title="proxy.ts" 
import { NextRequest, NextResponse } from 'next/server'
import { decrypt } from '@/app/lib/session'
import { cookies } from 'next/headers'

// 1. Specify protected and public routes
const protectedRoutes = ['/dashboard']
const publicRoutes = ['/login', '/signup', '/']

export default async function proxy(req: NextRequest) {
  // 2. Check if the current route is protected or public
  const path = req.nextUrl.pathname
  const isProtectedRoute = protectedRoutes.includes(path)
  const isPublicRoute = publicRoutes.includes(path)

  // 3. Decrypt the session from the cookie
  const cookie = (await cookies()).get('session')?.value
  const session = await decrypt(cookie)

  // 4. Redirect to /login if the user is not authenticated
  if (isProtectedRoute && !session?.userId) {
    return NextResponse.redirect(new URL('/login', req.nextUrl))
  }

  // 5. Redirect to /dashboard if the user is authenticated
  if (
    isPublicRoute &&
    session?.userId &&
    !req.nextUrl.pathname.startsWith('/dashboard')
  ) {
    return NextResponse.redirect(new URL('/dashboard', req.nextUrl))
  }

  return NextResponse.next()
}

// Routes Proxy should not run on
export const config = {
  matcher: ['/((?!api|_next/static|_next/image|.*\\.png$).*)'],
}
```

**JavaScript**

```js title="proxy.js" 
import { NextResponse } from 'next/server'
import { decrypt } from '@/app/lib/session'
import { cookies } from 'next/headers'

// 1. Specify protected and public routes
const protectedRoutes = ['/dashboard']
const publicRoutes = ['/login', '/signup', '/']

export default async function proxy(req) {
  // 2. Check if the current route is protected or public
  const path = req.nextUrl.pathname
  const isProtectedRoute = protectedRoutes.includes(path)
  const isPublicRoute = publicRoutes.includes(path)

  // 3. Decrypt the session from the cookie
  const cookie = (await cookies()).get('session')?.value
  const session = await decrypt(cookie)

  // 5. Redirect to /login if the user is not authenticated
  if (isProtectedRoute && !session?.userId) {
    return NextResponse.redirect(new URL('/login', req.nextUrl))
  }

  // 6. Redirect to /dashboard if the user is authenticated
  if (
    isPublicRoute &&
    session?.userId &&
    !req.nextUrl.pathname.startsWith('/dashboard')
  ) {
    return NextResponse.redirect(new URL('/dashboard', req.nextUrl))
  }

  return NextResponse.next()
}

// Routes Proxy should not run on
export const config = {
  matcher: ['/((?!api|_next/static|_next/image|.*\\.png$).*)'],
}
```

虽然代理对初始检查很有用，但它不应成为保护数据的唯一防线。大多数安全检查应尽可能靠近数据源执行，详见[数据访问层](#creating-a-data-access-layer-dal)。

> **Tips:**
>
> - 在代理中，你也可以使用 `req.cookies.get('session')?.value` 读取 cookie。
> - 代理使用 Node.js 运行时，请检查你的身份验证库和会话管理库是否兼容。
> - 你可以使用代理中的 `matcher` 属性指定代理应在哪些路由上运行。不过对于身份验证而言，推荐让代理在所有路由上运行。

### 创建数据访问层（DAL）

我们推荐创建一个 DAL 来集中管理数据请求和授权逻辑。

DAL 应包含一个函数，在用户与应用交互时验证其会话。至少，该函数应检查会话是否有效，然后重定向或返回进行后续请求所需的用户信息。

例如，为你的 DAL 创建一个单独的文件，其中包含 `verifySession()` 函数。然后使用 React 的 [cache](https://react.dev/reference/react/cache) API 在一次 React 渲染过程中对该函数的返回值进行记忆化：

**TypeScript**

```tsx title="app/lib/dal.ts" 
import 'server-only'

import { cache } from 'react'
import { cookies } from 'next/headers'
import { redirect } from 'next/navigation'
import { decrypt } from '@/app/lib/session'

export const verifySession = cache(async () => {
  const cookie = (await cookies()).get('session')?.value
  const session = await decrypt(cookie)

  if (!session?.userId) {
    redirect('/login')
  }

  return { isAuth: true, userId: session.userId }
})
```

**JavaScript**

```js title="app/lib/dal.js" 
import 'server-only'

import { cache } from 'react'
import { cookies } from 'next/headers'
import { redirect } from 'next/navigation'
import { decrypt } from '@/app/lib/session'

export const verifySession = cache(async () => {
  const cookie = (await cookies()).get('session')?.value
  const session = await decrypt(cookie)

  if (!session.userId) {
    redirect('/login')
  }

  return { isAuth: true, userId: session.userId }
})
```

然后你可以在数据请求、服务器操作和路由处理器中调用 `verifySession()` 函数：

> **Good to know:**
>
> React 的 [`cache`](https://react.dev/reference/react/cache) 会在一次 React 渲染过程中去重。服务器操作和路由处理器不属于渲染过程，因此该包装函数不起作用，每次调用都会执行该函数。

**TypeScript**

```tsx title="app/lib/dal.ts" 
export const getUser = cache(async () => {
  const session = await verifySession()
  if (!session) return null

  try {
    const data = await db.query.users.findMany({
      where: eq(users.id, session.userId),
      // Explicitly return the columns you need rather than the whole user object
      columns: {
        id: true,
        name: true,
        email: true,
      },
    })

    const user = data[0]

    return user
  } catch (error) {
    console.log('Failed to fetch user')
    return null
  }
})
```

**JavaScript**

```jsx title="app/lib/dal.js" 
export const getUser = cache(async () => {
  const session = await verifySession()
  if (!session) return null

  try {
    const data = await db.query.users.findMany({
      where: eq(users.id, session.userId),
      // Explicitly return the columns you need rather than the whole user object
      columns: {
        id: true,
        name: true,
        email: true,
      },
    })

    const user = data[0]

    return user
  } catch (error) {
    console.log('Failed to fetch user')
    return null
  }
})
```

> **Tip:**
>
> - DAL 可用于保护在请求时获取的数据。然而，对于在用户之间共享数据的静态路由，数据会在构建时而非请求时获取。请使用[代理](#optimistic-checks-with-proxy-optional)来保护静态路由。
> - 对于安全检查，你可以通过把会话 ID 与数据库比对来检查会话是否有效。使用 React 的 [cache](https://react.dev/reference/react/cache) 函数，避免在一次渲染过程中对数据库发起不必要的重复请求。
> - 你可能希望把相关的数据请求合并到一个 JavaScript 类中，并在任何方法执行之前先运行 `verifySession()`。

### 使用数据传输对象（DTO）

在获取数据时，推荐只返回应用中会用到的必要数据，而不是整个对象。例如，如果你在获取用户数据，你可能只返回用户的 ID 和姓名，而不是可能包含密码、电话号码等的整个用户对象。

然而，如果你无法控制返回的数据结构，或者在团队中希望避免把整个对象传给客户端，你可以使用诸如指定哪些字段可以安全暴露给客户端之类的策略。

**TypeScript**

```tsx title="app/lib/dto.ts" 
import 'server-only'
import { getUser } from '@/app/lib/dal'

function canSeeUsername(viewer: User) {
  return true
}

function canSeePhoneNumber(viewer: User, team: string) {
  return viewer.isAdmin || team === viewer.team
}

export async function getProfileDTO(slug: string) {
  const data = await db.query.users.findMany({
    where: eq(users.slug, slug),
    // Return specific columns here
  })
  const user = data[0]

  const currentUser = await getUser(user.id)

  // Or return only what's specific to the query here
  return {
    username: canSeeUsername(currentUser) ? user.username : null,
    phonenumber: canSeePhoneNumber(currentUser, user.team)
      ? user.phonenumber
      : null,
  }
}
```

**JavaScript**

```js title="app/lib/dto.js" 
import 'server-only'
import { getUser } from '@/app/lib/dal'

function canSeeUsername(viewer) {
  return true
}

function canSeePhoneNumber(viewer, team) {
  return viewer.isAdmin || team === viewer.team
}

export async function getProfileDTO(slug) {
  const data = await db.query.users.findMany({
    where: eq(users.slug, slug),
    // Return specific columns here
  })
  const user = data[0]

  const currentUser = await getUser(user.id)

  // Or return only what's specific to the query here
  return {
    username: canSeeUsername(currentUser) ? user.username : null,
    phonenumber: canSeePhoneNumber(currentUser, user.team)
      ? user.phonenumber
      : null,
  }
}
```

通过在 DAL 中集中管理数据请求和授权逻辑并使用 DTO，你可以确保所有数据请求都是安全且一致的，从而在应用扩展时更容易维护、审计和调试。

> **Good to know:**
>
> - 定义 DTO 有几种不同的方式：使用 `toJSON()`、像上面示例那样使用单独的函数，或者使用 JS 类。由于这些是 JavaScript 模式而非 React 或 Next.js 的特性，我们建议做些调研，为你的应用找到最合适的模式。
> - 在我们的 [Next.js 中的安全性文章](https://nextjs.org/blog/security-nextjs-server-components-actions)中进一步了解安全最佳实践。

### 服务器组件

[服务器组件](../getting-started/server-and-client-components.md)中的身份验证检查对于基于角色的访问很有用。例如，根据用户的角色条件渲染组件：

**TypeScript**

```tsx title="app/dashboard/page.tsx" 
import { verifySession } from '@/app/lib/dal'

export default async function Dashboard() {
  const session = await verifySession()
  const userRole = session?.role // Assuming 'role' is part of the session object

  if (userRole === 'admin') {
    return <AdminDashboard />
  } else if (userRole === 'user') {
    return <UserDashboard />
  } else {
    redirect('/login')
  }
}
```

**JavaScript**

```jsx title="app/dashboard/page.jsx" 
import { verifySession } from '@/app/lib/dal'

export default async function Dashboard() {
  const session = await verifySession()
  const userRole = session?.role // Assuming 'role' is part of the session object

  if (userRole === 'admin') {
    return <AdminDashboard />
  } else if (userRole === 'user') {
    return <UserDashboard />
  } else {
    redirect('/login')
  }
}
```

在示例中，我们使用 DAL 中的 `verifySession()` 函数来检查 'admin'、'user' 和未授权角色。这种模式确保每个用户只与其角色相匹配的组件交互。

### 布局与身份验证检查

由于[部分渲染](../getting-started/linking-and-navigating.md#client-side-transitions)的原因，在[布局](../api-reference/file-conventions/layout.md)中执行检查时要谨慎，因为布局在导航时不会重新渲染，这意味着用户的会话不会在每次路由变化时被检查。

布局也无法控制路由的其余部分是否渲染。路由段和[并行路由插槽](../api-reference/file-conventions/parallel-routes.md#conditional-routes)由路由器渲染，因此隐藏或替换它们的布局并不能阻止它们运行，也不能阻止它们出现在 [RSC Payload](../glossary.md#rsc-payload) 中。

相反，你应该在靠近数据源或将要条件渲染的组件的位置执行检查。

例如，考虑一个共享布局，它获取用户数据并在导航栏中显示用户头像。与其在布局中执行身份验证检查，你应该在布局中获取用户数据（`getUser()`），并在你的 [DAL](#creating-a-data-access-layer-dal) 中执行身份验证检查。

这保证了在应用中任何调用 `getUser()` 的地方都会执行身份验证检查，并防止开发者忘记检查用户是否有权访问该数据。

#### 身份验证与流式渲染

会话和用户数据经常出现在跨路由重复的壳层 UI（页头、导航栏）中。在布局中对 `cookies()`、`headers()` 或 DAL 使用顶层 `await`，会延迟该段第一个流式渲染的数据块，并把 `{children}` 挡在这些工作之后。

如果壳层中只有一部分需要会话数据（例如用户菜单），请把 `await` 移入嵌套的服务器组件，并用 `<Suspense>` 包裹它，让页面其余部分先流式渲染。该模式的说明见[下推动态访问](./streaming.md#push-dynamic-access-down)。

客户端组件无法导入 DAL。请在父级服务器组件中运行 `verifySession()`、`getUser()` 或类似函数，然后通过 props 或上下文提供者把数据传给客户端子组件。关于该模式，请参阅[在上下文提供者中使用 React 的 `use`](./single-page-applications.md#using-reacts-use-within-a-context-provider)，并使用 React 的 [`taintUniqueValue`](https://react.dev/reference/react/experimental_taintUniqueValue) API 防止敏感的会话字段传到客户端。

#### 页面组件中的身份验证检查

例如，在仪表盘页面中，你可以验证用户会话并获取用户数据：

**TypeScript**

```tsx title="app/dashboard/page.tsx" 
import { verifySession } from '@/app/lib/dal'

export default async function DashboardPage() {
  const session = await verifySession()

  // Fetch user-specific data from your database or data source
  const user = await getUserData(session.userId)

  return (
    <div>
      <h1>Welcome, {user.name}</h1>
      {/* Dashboard content */}
    </div>
  )
}
```

**JavaScript**

```jsx title="app/dashboard/page.jsx" 
import { verifySession } from '@/app/lib/dal'

export default async function DashboardPage() {
  const session = await verifySession()

  // Fetch user-specific data from your database or data source
  const user = await getUserData(session.userId)

  return (
    <div>
      <h1>Welcome, {user.name}</h1>
      {/* Dashboard content */}
    </div>
  )
}
```

#### 叶子组件中的身份验证检查

你也可以在叶子组件中执行身份验证检查，根据用户权限条件渲染 UI 元素。例如，一个显示仅管理员可用操作的组件：

**TypeScript**

```tsx title="app/ui/admin-actions.tsx" 
import { verifySession } from '@/app/lib/dal'

export default async function AdminActions() {
  const session = await verifySession()
  const userRole = session?.role

  if (userRole !== 'admin') {
    return null
  }

  return (
    <div>
      <button>Delete User</button>
      <button>Edit Settings</button>
    </div>
  )
}
```

**JavaScript**

```jsx title="app/ui/admin-actions.jsx" 
import { verifySession } from '@/app/lib/dal'

export default async function AdminActions() {
  const session = await verifySession()
  const userRole = session?.role

  if (userRole !== 'admin') {
    return null
  }

  return (
    <div>
      <button>Delete User</button>
      <button>Edit Settings</button>
    </div>
  )
}
```

这种模式允许你根据用户权限显示或隐藏 UI 元素，同时确保身份验证检查在每个组件的渲染时发生。

> **Good to know:**
>
> - SPA 中一种常见的模式是：如果用户未获授权，就在布局或顶层组件中 `return null`。这种模式**不推荐**，因为 Next.js 应用有多个入口点，这样做无法阻止嵌套路由段和服务器操作被访问。
> - 请确保从这些组件调用的任何服务器操作也执行自己的授权检查，因为仅靠客户端 UI 限制不足以保障安全。

### 服务器操作

请像对待面向公众的 API 端点一样，对[服务器操作](./server-actions.md)采取相同的安全考量，并验证用户是否被允许执行变更。

在下面的示例中，我们在允许操作继续之前检查用户的角色：

**TypeScript**

```ts title="app/lib/actions.ts" 
'use server'
import { verifySession } from '@/app/lib/dal'

export async function serverAction(formData: FormData) {
  const session = await verifySession()
  const userRole = session?.role

  // Return early if user is not authorized to perform the action
  if (userRole !== 'admin') {
    return null
  }

  // Proceed with the action for authorized users
}
```

**JavaScript**

```js title="app/lib/actions.js" 
'use server'
import { verifySession } from '@/app/lib/dal'

export async function serverAction() {
  const session = await verifySession()
  const userRole = session?.role

  // Return early if user is not authorized to perform the action
  if (userRole !== 'admin') {
    return null
  }

  // Proceed with the action for authorized users
}
```

### 路由处理器

请像对待面向公众的 API 端点一样，对[路由处理器](../api-reference/file-conventions/route.md)采取相同的安全考量，并验证用户是否被允许访问该路由处理器。

例如：

**TypeScript**

```ts title="app/api/route.ts" 
import { verifySession } from '@/app/lib/dal'

export async function GET() {
  // User authentication and role verification
  const session = await verifySession()

  // Check if the user is authenticated
  if (!session) {
    // User is not authenticated
    return new Response(null, { status: 401 })
  }

  // Check if the user has the 'admin' role
  if (session?.role !== 'admin') {
    // User is authenticated but does not have the right permissions
    return new Response(null, { status: 403 })
  }

  // Continue for authorized users
}
```

**JavaScript**

```js title="app/api/route.js" 
import { verifySession } from '@/app/lib/dal'

export async function GET() {
  // User authentication and role verification
  const session = await verifySession()

  // Check if the user is authenticated
  if (!session) {
    // User is not authenticated
    return new Response(null, { status: 401 })
  }

  // Check if the user has the 'admin' role
  if (session?.role !== 'admin') {
    // User is authenticated but does not have the right permissions
    return new Response(null, { status: 403 })
  }

  // Continue for authorized users
}
```

上面的示例展示了一个带两级安全检查的路由处理器。它首先检查是否存在活跃会话，然后验证已登录用户是否为 'admin'。

## 资源

现在你已经了解了 Next.js 中的身份验证，以下是与 Next.js 兼容的库和资源，可帮助你实现安全的身份验证与会话管理：

### 身份验证库

- [Auth0](https://auth0.com/docs/quickstart/webapp/nextjs)
- [Better Auth](https://www.better-auth.com/docs/integrations/next)
- [Clerk](https://clerk.com/docs/quickstarts/nextjs)
- [Descope](https://docs.descope.com/getting-started/nextjs)
- [Kinde](https://kinde.com/docs/developer-tools/nextjs-sdk)
- [Logto](https://docs.logto.io/quick-starts/next-app-router)
- [NextAuth.js](https://authjs.dev/getting-started/installation?framework=next.js)
- [Ory](https://www.ory.sh/docs/getting-started/integrate-auth/nextjs)
- [Stack Auth](https://docs.stack-auth.com/getting-started/setup)
- [Supabase](https://supabase.com/docs/guides/getting-started/quickstarts/nextjs)
- [Stytch](https://stytch.com/docs/guides/quickstarts/nextjs)
- [WorkOS](https://workos.com/docs/user-management/nextjs)

### 会话管理库

- [Iron Session](https://github.com/vvo/iron-session)
- [Jose](https://github.com/panva/jose)

## 延伸阅读

要继续学习身份验证和安全性，请查阅以下资源：

- [如何看待 Next.js 中的安全性](https://nextjs.org/blog/security-nextjs-server-components-actions)
- [了解 XSS 攻击](https://vercel.com/guides/understanding-xss-attacks)
- [了解 CSRF 攻击](https://vercel.com/guides/understanding-csrf-attacks)
- [The Copenhagen Book](https://thecopenhagenbook.com/)
