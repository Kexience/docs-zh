---
source_url: https://nextjs.org/docs/app/guides/forms
source_hash: sha256:5d0f8a093c4c0991c07ba3af48f98d61ac23fab2b7f9e047a0299f2248ad9fa5
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何使用服务器操作创建表单

React 服务器操作是[服务器函数](https://react.dev/reference/rsc/server-functions)，在服务器上执行。它们可以在服务器组件和客户端组件中调用，用于处理表单提交。本指南将带你了解如何在 Next.js 中使用服务器操作创建表单。有关表单之外的服务器操作行为（单次往返响应、顺序分发、安全性、部署），参见[服务器操作与数据变更](./server-actions.md)。

> **Warning:**
>
> 始终在每个服务器操作内部校验[身份认证与授权](./authentication.md)，即使该表单只渲染在已认证的页面上。更多细节参见[数据安全指南](./data-security.md)。

## 工作原理

React 扩展了 HTML 的 [`<form>`](https://developer.mozilla.org/docs/Web/HTML/Element/form)元素，使服务器操作可以通过 [`action`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/form#action)属性调用。

在表单中使用时，该函数会自动接收 [`FormData`](https://developer.mozilla.org/docs/Web/API/FormData/FormData)对象。然后你可以使用原生的 [`FormData` 方法](https://developer.mozilla.org/en-US/docs/Web/API/FormData#instance_methods)提取数据：

**TypeScript**

```tsx title="app/invoices/page.tsx" 
import { auth } from '@/lib/auth'

export default function Page() {
  async function createInvoice(formData: FormData) {
    'use server'

    const session = await auth()
    if (!session?.user) {
      throw new Error('Unauthorized')
    }

    const rawFormData = {
      customerId: formData.get('customerId'),
      amount: formData.get('amount'),
      status: formData.get('status'),
    }

    // mutate data
    // revalidate the cache
  }

  return <form action={createInvoice}>...</form>
}
```

**JavaScript**

```jsx title="app/invoices/page.js" 
import { auth } from '@/lib/auth'

export default function Page() {
  async function createInvoice(formData) {
    'use server'

    const session = await auth()
    if (!session?.user) {
      throw new Error('Unauthorized')
    }

    const rawFormData = {
      customerId: formData.get('customerId'),
      amount: formData.get('amount'),
      status: formData.get('status'),
    }

    // mutate data
    // revalidate the cache
  }

  return <form action={createInvoice}>...</form>
}
```

> **Good to know:**
>
> 处理包含多个字段的表单时，请使用 JavaScript 的 [`Object.fromEntries()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/fromEntries)。例如：`const rawFormData = Object.fromEntries(formData)`。注意该对象会包含以 `$ACTION_` 为前缀的额外属性。

## 传递额外参数

除表单字段之外，你还可以使用 JavaScript 的 [`bind`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/bind)方法向服务器函数传递额外参数。例如，把 `userId` 参数传给 `updateUser` 服务器函数：

**TypeScript**

```tsx highlight={6} title="app/client-component.tsx" 
'use client'

import { updateUser } from './actions'

export function UserProfile({ userId }: { userId: string }) {
  const updateUserWithId = updateUser.bind(null, userId)

  return (
    <form action={updateUserWithId}>
      <input type="text" name="name" />
      <button type="submit">Update User Name</button>
    </form>
  )
}
```

**JavaScript**

```jsx highlight={6} title="app/client-component.js" 
'use client'

import { updateUser } from './actions'

export function UserProfile({ userId }) {
  const updateUserWithId = updateUser.bind(null, userId)

  return (
    <form action={updateUserWithId}>
      <input type="text" name="name" />
      <button type="submit">Update User Name</button>
    </form>
  )
}
```

服务器函数会收到 `userId` 作为额外参数：

**TypeScript**

```ts title="app/actions.ts" 
'use server'

export async function updateUser(userId: string, formData: FormData) {}
```

**JavaScript**

```js title="app/actions.js" 
'use server'

export async function updateUser(userId, formData) {}
```

> **Good to know:**
>
> - 另一种方式是在表单中以隐藏输入字段传递参数（例如 `<input type="hidden" name="userId" value={userId} />`）。不过，该值会成为渲染出的 HTML 的一部分，并且不会被编码。
> - `bind` 在服务器组件和客户端组件中都可用，并支持渐进增强。

## 表单校验

表单可以在客户端或服务器上校验。

- 对于**客户端校验**，你可以使用 `required`、`type="email"` 等 HTML 属性做基础校验。
- 对于**服务器端校验**，你可以使用 [Zod](https://zod.dev/) 或 [Valibot](https://valibot.dev/) 之类的 schema 校验库来校验表单字段。例如：

**TypeScript**

```tsx title="app/actions.ts" 
'use server'

import { z } from 'zod'

const schema = z.object({
  email: z.string({
    invalid_type_error: 'Invalid Email',
  }),
})

export default async function createUser(formData: FormData) {
  const validatedFields = schema.safeParse({
    email: formData.get('email'),
  })

  // Return early if the form data is invalid
  if (!validatedFields.success) {
    return {
      errors: validatedFields.error.flatten().fieldErrors,
    }
  }

  // Mutate data
}
```

**JavaScript**

```jsx title="app/actions.js" 
'use server'

import { z } from 'zod'

const schema = z.object({
  email: z.string({
    invalid_type_error: 'Invalid Email',
  }),
})

export default async function createUser(formData) {
  const validatedFields = schema.safeParse({
    email: formData.get('email'),
  })

  // Return early if the form data is invalid
  if (!validatedFields.success) {
    return {
      errors: validatedFields.error.flatten().fieldErrors,
    }
  }

  // Mutate data
}
```

## 校验错误

要显示校验错误或消息，请把定义 `<form>` 的组件改为客户端组件，并使用 React 的 [`useActionState`](https://react.dev/reference/react/useActionState)。

使用 `useActionState` 时，服务器函数的签名会变为接收一个新的 `prevState` 或 `initialState` 参数作为第一个参数。

**TypeScript**

```tsx highlight={5} title="app/actions.ts" 
'use server'

import { z } from 'zod'

export async function createUser(initialState: any, formData: FormData) {
  const validatedFields = schema.safeParse({
    email: formData.get('email'),
  })
  // ...
}
```

**JavaScript**

```jsx highlight={7} title="app/actions.js" 
'use server'

import { z } from 'zod'

// ...

export async function createUser(initialState, formData) {
  const validatedFields = schema.safeParse({
    email: formData.get('email'),
  })
  // ...
}
```

然后你可以根据 `state` 对象条件渲染错误消息。

**TypeScript**

```tsx highlight={11,18-20} title="app/ui/signup.tsx" 
'use client'

import { useActionState } from 'react'
import { createUser } from '@/app/actions'

const initialState = {
  message: '',
}

export function Signup() {
  const [state, formAction, pending] = useActionState(createUser, initialState)

  return (
    <form action={formAction}>
      <label htmlFor="email">Email</label>
      <input type="text" id="email" name="email" required />
      {/* ... */}
      <p aria-live="polite">{state?.message}</p>
      <button disabled={pending}>Sign up</button>
    </form>
  )
}
```

**JavaScript**

```jsx highlight={11,18-20} title="app/ui/signup.js" 
'use client'

import { useActionState } from 'react'
import { createUser } from '@/app/actions'

const initialState = {
  message: '',
}

export function Signup() {
  const [state, formAction, pending] = useActionState(createUser, initialState)

  return (
    <form action={formAction}>
      <label htmlFor="email">Email</label>
      <input type="text" id="email" name="email" required />
      {/* ... */}
      <p aria-live="polite">{state?.message}</p>
      <button disabled={pending}>Sign up</button>
    </form>
  )
}
```

## 待处理状态

[`useActionState`](https://react.dev/reference/react/useActionState)Hook 暴露一个 `pending` 布尔值，可用于在操作执行期间显示加载指示器或禁用提交按钮。

**TypeScript**

```tsx highlight={7,12} title="app/ui/signup.tsx" 
'use client'

import { useActionState } from 'react'
import { createUser } from '@/app/actions'

export function Signup() {
  const [state, formAction, pending] = useActionState(createUser, initialState)

  return (
    <form action={formAction}>
      {/* Other form elements */}
      <button disabled={pending}>Sign up</button>
    </form>
  )
}
```

**JavaScript**

```jsx highlight={7,12} title="app/ui/signup.js" 
'use client'

import { useActionState } from 'react'
import { createUser } from '@/app/actions'

export function Signup() {
  const [state, formAction, pending] = useActionState(createUser, initialState)

  return (
    <form action={formAction}>
      {/* Other form elements */}
      <button disabled={pending}>Sign up</button>
    </form>
  )
}
```

或者，你可以使用 [`useFormStatus`](https://react.dev/reference/react-dom/hooks/useFormStatus)Hook 在操作执行期间显示加载指示器。使用该 Hook 时，你需要创建一个单独的组件来渲染加载指示器。例如，在操作处于待处理状态时禁用按钮：

**TypeScript**

```tsx highlight={6} title="app/ui/button.tsx" 
'use client'

import { useFormStatus } from 'react-dom'

export function SubmitButton() {
  const { pending } = useFormStatus()

  return (
    <button disabled={pending} type="submit">
      Sign Up
    </button>
  )
}
```

**JavaScript**

```jsx highlight={6} title="app/ui/button.js" 
'use client'

import { useFormStatus } from 'react-dom'

export function SubmitButton() {
  const { pending } = useFormStatus()

  return (
    <button disabled={pending} type="submit">
      Sign Up
    </button>
  )
}
```

然后你可以把 `SubmitButton` 组件嵌套在表单中：

**TypeScript**

```tsx title="app/ui/signup.tsx" 
import { SubmitButton } from './button'
import { createUser } from '@/app/actions'

export function Signup() {
  return (
    <form action={createUser}>
      {/* Other form elements */}
      <SubmitButton />
    </form>
  )
}
```

**JavaScript**

```jsx title="app/ui/signup.js" 
import { SubmitButton } from './button'
import { createUser } from '@/app/actions'

export function Signup() {
  return (
    <form action={createUser}>
      {/* Other form elements */}
      <SubmitButton />
    </form>
  )
}
```

> **Good to know:**
>
> 在 React 19 中，`useFormStatus` 返回的对象包含额外键，例如 data、method 和 action。如果你不使用 React 19，则只有 `pending` 键可用。

> **Good to know:**
>
> 启用**实验性的** [`useOffline`](./offline-support.md)配置后，因连接中断而被中断的服务器操作会保持待处理状态，并在网络恢复时完成，因此用户不会丢失提交内容。

## 乐观更新

你可以使用 React 的 [`useOptimistic`](https://react.dev/reference/react/useOptimistic)Hook 在服务器函数执行完成之前乐观地更新 UI，而不是等待响应：

**TypeScript**

```tsx title="app/page.tsx" 
'use client'

import { useOptimistic } from 'react'
import { send } from './actions'

type Message = {
  message: string
}

export function Thread({ messages }: { messages: Message[] }) {
  const [optimisticMessages, addOptimisticMessage] = useOptimistic<
    Message[],
    string
  >(messages, (state, newMessage) => [...state, { message: newMessage }])

  const formAction = async (formData: FormData) => {
    const message = formData.get('message') as string
    addOptimisticMessage(message)
    await send(message)
  }

  return (
    <div>
      {optimisticMessages.map((m, i) => (
        <div key={i}>{m.message}</div>
      ))}
      <form action={formAction}>
        <input type="text" name="message" />
        <button type="submit">Send</button>
      </form>
    </div>
  )
}
```

**JavaScript**

```jsx title="app/page.js" 
'use client'

import { useOptimistic } from 'react'
import { send } from './actions'

export function Thread({ messages }) {
  const [optimisticMessages, addOptimisticMessage] = useOptimistic(
    messages,
    (state, newMessage) => [...state, { message: newMessage }]
  )

  const formAction = async (formData) => {
    const message = formData.get('message')
    addOptimisticMessage(message)
    await send(message)
  }

  return (
    <div>
      {optimisticMessages.map((m) => (
        <div>{m.message}</div>
      ))}
      <form action={formAction}>
        <input type="text" name="message" />
        <button type="submit">Send</button>
      </form>
    </div>
  )
}
```

## 嵌套表单元素

你可以在 `<form>` 内嵌套的元素中调用服务器操作，例如 `<button>`、`<input type="submit">` 和 `<input type="image">`。这些元素接受 `formAction` prop 或事件处理器。

当你想在一个表单中调用多个服务器操作时，这很有用。例如，除了发布文章，你还可以创建一个专门的 `<button>` 元素来保存文章草稿。更多信息参见 [React `<form>` 文档](https://react.dev/reference/react-dom/components/form#handling-multiple-submission-types)。

## 以编程方式提交表单

你可以使用 [`requestSubmit()`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/requestSubmit)方法以编程方式触发表单提交。例如，当用户使用 `⌘` + `Enter` 快捷键提交表单时，你可以监听 `onKeyDown` 事件：

**TypeScript**

```tsx title="app/entry.tsx" 
'use client'

export function Entry() {
  const handleKeyDown = (e: React.KeyboardEvent<HTMLTextAreaElement>) => {
    if (
      (e.ctrlKey || e.metaKey) &&
      (e.key === 'Enter' || e.key === 'NumpadEnter')
    ) {
      e.preventDefault()
      e.currentTarget.form?.requestSubmit()
    }
  }

  return (
    <div>
      <textarea name="entry" rows={20} required onKeyDown={handleKeyDown} />
    </div>
  )
}
```

**JavaScript**

```jsx title="app/entry.js" 
'use client'

export function Entry() {
  const handleKeyDown = (e) => {
    if (
      (e.ctrlKey || e.metaKey) &&
      (e.key === 'Enter' || e.key === 'NumpadEnter')
    ) {
      e.preventDefault()
      e.currentTarget.form?.requestSubmit()
    }
  }

  return (
    <div>
      <textarea name="entry" rows={20} required onKeyDown={handleKeyDown} />
    </div>
  )
}
```

这会触发最近的 `<form>` 祖先元素提交，从而调用该服务器函数。
