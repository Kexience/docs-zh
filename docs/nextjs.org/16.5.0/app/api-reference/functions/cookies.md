---
source_url: https://nextjs.org/docs/app/api-reference/functions/cookies
source_hash: sha256:96fc79ae319b2c274e11f109858dee552ee7cc54e3ca050e8c2417b7cd1c3deb
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# cookies

`cookies` 是一个**异步**函数，允许你在[服务器组件](../../getting-started/server-and-client-components.md)中读取 HTTP 传入请求的 cookie，并在[服务器函数](../../getting-started/mutating-data.md)或[路由处理器](../file-conventions/route.md)中读取/写入传出请求的 cookie。

**TypeScript**

```tsx title="app/page.tsx" 
import { cookies } from 'next/headers'

export default async function Page() {
  const cookieStore = await cookies()
  const theme = cookieStore.get('theme')
  return '...'
}
```

**JavaScript**

```js title="app/page.js" 
import { cookies } from 'next/headers'

export default async function Page() {
  const cookieStore = await cookies()
  const theme = cookieStore.get('theme')
  return '...'
}
```

## 参考

### 方法

以下方法可用：

| 方法                      | 返回类型      | 说明                                                                     |
| --------------------------- | ---------------- | ------------------------------------------------------------------------------- |
| `get('name')`               | Object           | 接受一个 cookie 名称，返回包含名称和值的对象。            |
| `getAll()`                  | Array of objects | 返回所有名称匹配的 cookie 列表。                         |
| `has('name')`               | Boolean          | 接受一个 cookie 名称，返回表示该 cookie 是否存在的布尔值。      |
| `set(name, value, options)` | -                | 接受 cookie 名称、值和选项，设置传出请求的 cookie。 |
| `delete(name)`              | -                | 接受一个 cookie 名称并删除该 cookie。                                   |
| `toString()`                | String           | 返回 cookie 的字符串表示。                                 |

### 选项

设置 cookie 时，支持 `options` 对象中的以下属性：

| 选项        | 类型                                   | 说明                                                                        |
| ------------- | -------------------------------------- | ---------------------------------------------------------------------------------- |
| `name`        | String                                 | 指定 cookie 的名称。                                                  |
| `value`       | String                                 | 指定要存储在 cookie 中的值。                                    |
| `expires`     | Date                                   | 定义 cookie 过期的确切日期。                                |
| `maxAge`      | Number                                 | 以秒为单位设置 cookie 的寿命。                                             |
| `domain`      | String                                 | 指定 cookie 可用的域名。                                |
| `path`        | String，默认值：`'/'`                 | 把 cookie 的作用域限制在域名内的特定路径。                    |
| `secure`      | Boolean                                | 确保 cookie 仅通过 HTTPS 连接发送，以提升安全性。         |
| `httpOnly`    | Boolean                                | 把 cookie 限制在 HTTP 请求中，阻止客户端访问。              |
| `sameSite`    | Boolean、`'lax'`、`'strict'`、`'none'` | 控制 cookie 的跨站请求行为。                                 |
| `priority`    | String（`"low"`、`"medium"`、`"high"`） | 指定 cookie 的优先级                                                    |
| `partitioned` | Boolean                                | 表示 cookie 是否[分区](https://github.com/privacycg/CHIPS)。 |

唯一有默认值的选项是 `path`。

要进一步了解这些选项，参见 [MDN 文档](https://developer.mozilla.org/en-US/docs/Web/HTTP/Cookies)。

## Good to know

- `cookies` 是一个**异步**函数，返回 promise。你必须使用 `async/await` 或 React 的 [`use`](https://react.dev/reference/react/use) 函数来访问 cookie。
  - 在 14 及更早版本中，`cookies` 是同步函数。为帮助保持向后兼容，在 Next.js 15 中你仍然可以同步访问它，但这一行为将来会被废弃。
- `cookies` 是[请求时 API](../../glossary.md#request-time-apis)，其返回值无法提前预知。
- 使用 [Cache Components](../../getting-started/caching.md) 时，在 [`<Suspense>`](https://react.dev/reference/react/Suspense) 边界内调用 `cookies()` 只会在请求时流式渲染该子树，路由的其余部分仍会被预渲染。在边界之外调用它会让整个路由无法预渲染。修复选项参见 [Next.js 在预渲染期间遇到运行时数据](https://nextjs.org/docs/messages/blocking-prerender-runtime)。
- 未使用 Cache Components 时，在布局或页面中使用 `cookies` 会让该路由进入[动态渲染](../../glossary.md#dynamic-rendering)。
- `.delete` 方法只能在以下情况调用：
  - 在[服务器函数](../../getting-started/mutating-data.md)或[路由处理器](../file-conventions/route.md)中。
  - 如果要删除的 cookie 与调用 `.set` 的域相同。对于通配符域名，具体子域必须完全匹配。此外，代码执行的协议（HTTP 或 HTTPS）必须与要删除的 cookie 一致。
- HTTP 不允许在流式渲染开始后设置 cookie，因此你必须在[服务器函数](../../getting-started/mutating-data.md)或[路由处理器](../file-conventions/route.md)中使用 `.set`。

## 理解服务器组件中的 Cookie 行为

在服务器组件中处理 cookie 时，重要的一点是要理解 cookie 本质上是客户端存储机制：

- **读取 cookie** 在服务器组件中可以工作，因为你访问的是客户端浏览器在 HTTP 请求头中发送给服务器的 cookie 数据。
- **设置 cookie** 在服务器组件渲染期间不受支持。要修改 cookie，请从客户端调用服务器函数，或使用路由处理器。

服务器只能发送指令（通过 `Set-Cookie` 响应头）告诉浏览器存储 cookie——实际存储发生在客户端。这就是为什么修改状态的 cookie 操作（`.set`、`.delete`）必须在服务器函数或路由处理器中执行，因为那里可以正确设置响应头。

## 理解服务器函数中的 Cookie 行为

在服务器函数中设置或删除 cookie 之后，当该函数被用作[服务器操作](../../getting-started/mutating-data.md#what-are-server-functions)时（例如传给表单的 `action` prop），Next.js 可以在一次服务器往返中同时返回更新后的 UI 和新数据。参见[缓存与重新验证](../../getting-started/caching.md)。

UI 不会被卸载，但依赖服务器数据的副作用会重新执行。

要同时刷新缓存数据，请在函数中调用 [`revalidatePath`](./revalidatePath.md) 或 [`revalidateTag`](./revalidateTag.md)。

## 示例

### 获取单个 cookie

你可以使用 `(await cookies()).get('name')` 方法获取单个 cookie：

**TypeScript**

```tsx title="app/page.tsx" 
import { cookies } from 'next/headers'

export default async function Page() {
  const cookieStore = await cookies()
  const theme = cookieStore.get('theme')
  return '...'
}
```

**JavaScript**

```jsx title="app/page.js" 
import { cookies } from 'next/headers'

export default async function Page() {
  const cookieStore = await cookies()
  const theme = cookieStore.get('theme')
  return '...'
}
```

### 获取所有 cookie

你可以使用 `(await cookies()).getAll()` 方法获取所有名称匹配的 cookie。如果未指定 `name`，则返回所有可用的 cookie。

**TypeScript**

```tsx title="app/page.tsx" 
import { cookies } from 'next/headers'

export default async function Page() {
  const cookieStore = await cookies()
  return cookieStore.getAll().map((cookie) => (
    <div key={cookie.name}>
      <p>Name: {cookie.name}</p>
      <p>Value: {cookie.value}</p>
    </div>
  ))
}
```

**JavaScript**

```jsx title="app/page.js" 
import { cookies } from 'next/headers'

export default async function Page() {
  const cookieStore = await cookies()
  return cookieStore.getAll().map((cookie) => (
    <div key={cookie.name}>
      <p>Name: {cookie.name}</p>
      <p>Value: {cookie.value}</p>
    </div>
  ))
}
```

### 设置 cookie

你可以在[服务器函数](../../getting-started/mutating-data.md)或[路由处理器](../file-conventions/route.md)中使用 `(await cookies()).set(name, value, options)` 方法设置 cookie。[`options` 对象](#options)是可选的。

**TypeScript**

```tsx title="app/actions.ts" 
'use server'

import { cookies } from 'next/headers'

export async function create(data) {
  const cookieStore = await cookies()

  cookieStore.set('name', 'lee')
  // or
  cookieStore.set('name', 'lee', { secure: true })
  // or
  cookieStore.set({
    name: 'name',
    value: 'lee',
    httpOnly: true,
    path: '/',
  })
}
```

**JavaScript**

```js title="app/actions.js" 
'use server'

import { cookies } from 'next/headers'

export async function create(data) {
  const cookieStore = await cookies()

  cookieStore.set('name', 'lee')
  // or
  cookieStore.set('name', 'lee', { secure: true })
  // or
  cookieStore.set({
    name: 'name',
    value: 'lee',
    httpOnly: true,
    path: '/',
  })
}
```

### 检查 cookie 是否存在

你可以使用 `(await cookies()).has(name)` 方法检查 cookie 是否存在：

**TypeScript**

```tsx title="app/page.tsx" 
import { cookies } from 'next/headers'

export default async function Page() {
  const cookieStore = await cookies()
  const hasCookie = cookieStore.has('theme')
  return '...'
}
```

**JavaScript**

```jsx title="app/page.js" 
import { cookies } from 'next/headers'

export default async function Page() {
  const cookieStore = await cookies()
  const hasCookie = cookieStore.has('theme')
  return '...'
}
```

### 删除 cookie

有三种方式可以删除 cookie。

使用 `delete()` 方法：

**TypeScript**

```tsx title="app/actions.ts" 
'use server'

import { cookies } from 'next/headers'

export async function deleteCookie(data) {
  const cookieStore = await cookies()
  cookieStore.delete('name')
}
```

**JavaScript**

```js title="app/actions.js" 
'use server'

import { cookies } from 'next/headers'

export async function deleteCookie(data) {
  const cookieStore = await cookies()
  cookieStore.delete('name')
}
```

设置一个同名且值为空的新 cookie：

**TypeScript**

```tsx title="app/actions.ts" 
'use server'

import { cookies } from 'next/headers'

export async function deleteCookie(data) {
  const cookieStore = await cookies()
  cookieStore.set('name', '')
}
```

**JavaScript**

```js title="app/actions.js" 
'use server'

import { cookies } from 'next/headers'

export async function deleteCookie(data) {
  const cookieStore = await cookies()
  cookieStore.set('name', '')
}
```

把 `maxAge` 设为 0 会让 cookie 立即过期。`maxAge` 接受以秒为单位的值。

**TypeScript**

```tsx title="app/actions.ts" 
'use server'

import { cookies } from 'next/headers'

export async function deleteCookie(data) {
  const cookieStore = await cookies()
  cookieStore.set('name', 'value', { maxAge: 0 })
}
```

**JavaScript**

```js title="app/actions.js" 
'use server'

import { cookies } from 'next/headers'

export async function deleteCookie(data) {
  const cookieStore = await cookies()
  cookieStore.set('name', 'value', { maxAge: 0 })
}
```

## 版本历史

| 版本      | 变更                                                                                                |
| ------------ | ------------------------------------------------------------------------------------------------------ |
| `v15.0.0-RC` | `cookies` 现在是异步函数。提供了[自动化迁移脚本（codemod）](../../guides/upgrading/codemods.md#150)。 |
| `v13.0.0`    | 引入 `cookies`。                                                                                  |
