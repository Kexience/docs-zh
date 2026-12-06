---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/taint
source_hash: sha256:2df25ddd5cbc1f1b3c9bacae6c0c698a997209cb815fb11d45b3b421ec862f47
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# taint

> 此功能目前处于实验阶段，可能发生变化，不建议用于生产环境。欢迎试用并在 [GitHub](https://github.com/vercel/next.js/issues) 上反馈意见。

## 用法

`taint` 选项启用对实验性 React API 的支持，用于标记对象和值（taint）。该功能有助于防止敏感数据被意外传递给客户端。启用后，你可以使用：

- [`experimental_taintObjectReference`](https://react.dev/reference/react/experimental_taintObjectReference) 标记对象引用。
- [`experimental_taintUniqueValue`](https://react.dev/reference/react/experimental_taintUniqueValue) 标记唯一值。

> **Good to know:**
>
> 启用该标志还会为 `app` 目录启用 React 的 `experimental` 通道，并标记 `process.env`，使其无法被整体传递给客户端组件。

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  experimental: {
    taint: true,
  },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  experimental: {
    taint: true,
  },
}

module.exports = nextConfig
```

> **Warning:**
>
> 不要把污点 API 作为防止向客户端暴露敏感数据的唯一机制。请参阅我们的[安全建议](https://nextjs.org/blog/security-nextjs-server-components-actions)。

污点 API 允许你采取防御性措施，以声明式且显式的方式标记不允许跨过服务器-客户端边界的数据。当对象或值跨过服务器-客户端边界时，React 会抛出错误。

这在以下情况下很有帮助：

- 读取数据的方法不在你的控制范围内
- 你必须处理由他人定义的敏感数据形状
- 敏感数据在服务器组件渲染期间被访问

建议对数据和 API 进行建模，使敏感数据不会被返回到不需要它的上下文中。

## 注意事项

- 标记只能按引用跟踪对象。复制对象会创建一个未被标记的版本，从而失去该 API 提供的所有保障，你需要对副本重新标记。
- 内置的 `process.env` 标记只作用于对象引用。读取单个变量（如 `process.env.MY_VAR`）并将得到的字符串传递给客户端组件不受影响，传递像 `{ ...process.env }` 这样的副本同样不受影响。
- 标记无法跟踪由被标记值派生出的数据。你还需要对派生值进行标记。
- 值的标记在其实体引用处于作用域内期间持续有效。更多信息请参阅 [`experimental_taintUniqueValue` 参数参考](https://react.dev/reference/react/experimental_taintUniqueValue#parameters)。

## 示例

### 标记对象引用

在本例中，`getUserDetails` 函数返回指定用户的数据。我们标记用户对象引用，使其无法跨过服务器-客户端边界。例如，假设 `UserCard` 是一个客户端组件。

**TypeScript**

```ts
import { experimental_taintObjectReference } from 'react'

async function getUserDetails(id: string): Promise<UserDetails> {
  const user = await db.queryUserById(id)

  experimental_taintObjectReference(
    'Do not use the entire user info object. Instead, select only the fields you need.',
    user
  )

  return user
}
```

**JavaScript**

```js
import { experimental_taintObjectReference } from 'react'

async function getUserDetails(id) {
  const user = await db.queryUserById(id)

  experimental_taintObjectReference(
    'Do not use the entire user info object. Instead, select only the fields you need.',
    user
  )

  return user
}
```

我们仍然可以访问被标记的 `userDetails` 对象中的各个字段。

```tsx filename="app/contact/page.tsx tab="TypeScript"
export async function ContactPage({
  params,
}: {
  params: Promise<{ id: string }>
}) {
  const { id } = await params
  const userDetails = await getUserDetails(id)

  return (
    <UserCard
      firstName={userDetails.firstName}
      lastName={userDetails.lastName}
    />
  )
}
```

```jsx filename="app/contact/page.js tab="JavaScript"
export async function ContactPage({ params }) {
  const { id } = await params
  const userDetails = await getUserDetails(id)

  return (
    <UserCard
      firstName={userDetails.firstName}
      lastName={userDetails.lastName}
    />
  )
}
```

现在，把整个对象传递给客户端组件会抛出错误。

**TypeScript**

```tsx
export async function ContactPage({
  params,
}: {
  params: Promise<{ id: string }>
}) {
  const userDetails = await getUserDetails(id)

  // Throws an error
  return <UserCard user={userDetails} />
}
```

**JavaScript**

```jsx
export async function ContactPage({ params }) {
  const { id } = await params
  const userDetails = await getUserDetails(id)

  // Throws an error
  return <UserCard user={userDetails} />
}
```

### 标记唯一值

在本例中，我们可以通过 await 调用 `configService.getConfigDetails` 来访问服务器配置。不过，系统配置中包含我们不希望暴露给客户端的 `SERVICE_API_KEY`。

我们可以标记 `config.SERVICE_API_KEY` 值。

**TypeScript**

```ts
import { experimental_taintUniqueValue } from 'react'

async function getSystemConfig(): Promise<SystemConfig> {
  const config = await configService.getConfigDetails()

  experimental_taintUniqueValue(
    'Do not pass configuration tokens to the client',
    config,
    config.SERVICE_API_KEY
  )

  return config
}
```

**JavaScript**

```js
import { experimental_taintUniqueValue } from 'react'

async function getSystemConfig() {
  const config = await configService.getConfigDetails()

  experimental_taintUniqueValue(
    'Do not pass configuration tokens to the client',
    config,
    config.SERVICE_API_KEY
  )

  return config
}
```

我们仍然可以访问 `systemConfig` 对象的其他属性。

```tsx
export async function Dashboard() {
  const systemConfig = await getSystemConfig()

  return <ClientDashboard version={systemConfig.SERVICE_API_VERSION} />
}
```

不过，把 `SERVICE_API_KEY` 传递给 `ClientDashboard` 会抛出错误。

```tsx
export async function Dashboard() {
  const systemConfig = await getSystemConfig()
  // Someone makes a mistake in a PR
  const version = systemConfig.SERVICE_API_KEY

  return <ClientDashboard version={version} />
}
```

请注意，即使 `systemConfig.SERVICE_API_KEY` 被重新赋值给一个新变量，把它传递给客户端组件仍然会抛出错误。

而由被标记的唯一值派生出的值，则会被暴露给客户端。

```tsx
export async function Dashboard() {
  const systemConfig = await getSystemConfig()
  // Someone makes a mistake in a PR
  const version = `version::${systemConfig.SERVICE_API_KEY}`

  return <ClientDashboard version={version} />
}
```

更好的做法是从 `getSystemConfig` 返回的数据中移除 `SERVICE_API_KEY`。
