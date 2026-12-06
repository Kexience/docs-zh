---
source_url: https://nextjs.org/docs/app/api-reference/directives/use-cache
source_hash: sha256:f24d38a7ee60128f6027fa60d1df7d451810f2ea5496c7e37f2250ad3bdd8ee6
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# use cache

`use cache` 指令用于将路由、React 组件或函数标记为可缓存。它既可以写在文件顶部，表示该文件中的所有导出都应被缓存，也可以内联在函数或组件顶部，用于缓存返回值。使用 `use cache` 的函数和组件必须是异步的。

> **Good to know:**
>
> - 要使用 cookies 或 headers，请在缓存作用域之外读取，再把值作为参数传入。这是推荐的做法。
> - 如果内存缓存无法满足运行时数据的需求，[`'use cache: remote'`](./use-cache-remote.md) 允许平台提供专用的缓存处理器，不过它需要一次网络往返来检查缓存，通常还会产生平台费用。
> - 如果有合规要求，或者无法改造代码把运行时数据作为参数传给 `use cache` 作用域，请参阅 [`'use cache: private'`](./use-cache-private.md)。

## 用法

`use cache` 是一项 Cache Components 特性。要启用它，请在 `next.config.ts` 文件中添加 [`cacheComponents`](../config/next-config-js/cacheComponents.md) 选项：

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  cacheComponents: true,
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  cacheComponents: true,
}

module.exports = nextConfig
```

然后，在函数、组件或文件级别添加 `use cache`。被缓存的函数和组件必须是异步的：

```tsx
// Function level
export async function getData() {
  'use cache'
  const res = await fetch('https://api.example.com/data')
  const data = await res.json()
  return data
}

// Component level
export async function MyComponent() {
  'use cache'
  return <></>
}
```

在文件级别使用时，每个导出的函数都会变为缓存函数，并且同样必须是异步的：

```tsx
// File level
'use cache'

export default async function Page() {
  // ...
}
```

## `use cache` 的工作原理

### 缓存键

缓存条目的键由其输入的序列化版本生成，包括：

1. **函数 ID** —— 代码库中该函数位置与签名的安全哈希
2. **可序列化参数** —— 组件的 props 或函数参数
3. **实现** —— 被缓存函数的模块及其导入模块的哈希，外加 Next.js 版本。修改这些代码或升级 Next.js 都会使该函数的缓存条目失效。
4. **运行时环境变量** —— 被缓存代码在运行时读取的环境变量值哈希
5. **HMR 刷新哈希**（仅开发环境）—— 在热模块替换时使缓存失效

Next.js 在生产构建中使用 Turbopack 计算实现哈希。在开发环境、使用 webpack 时，或者被缓存代码读取 `process.env` 的方式无法被静态分析时（例如 `process.env[key]`），键中会用构建 ID 代替实现哈希和环境变量，因此新的构建会使所有缓存条目失效。如果配置了 [`deploymentId`](../config/next-config-js/deploymentId.md)，它会覆盖构建 ID 作为缓存键的依据。

当被缓存的函数引用了外层作用域的变量时，这些变量会被自动捕获并绑定为参数，从而成为缓存键的一部分。

```tsx title="lib/data.ts"
async function Component({ userId }: { userId: string }) {
  const getData = async (filter: string) => {
    'use cache'
    // Cache key includes both userId (from closure) and filter (argument)
    const res = await fetch(
      `https://api.example.com/users/${userId}/data?filter=${filter}`
    )
    return res.json()
  }

  return getData('active')
}
```

在上面的代码片段中，`userId` 从外层作用域被捕获，`filter` 作为参数传入，因此两者都会成为 `getData` 函数缓存键的一部分。这意味着不同的用户与过滤条件组合会拥有各自独立的缓存条目。

> **Good to know:**
>
> 当被缓存的函数读取[根参数](../functions/next-root-params.md)时，只有它实际读取的那些参数才会成为其缓存键的一部分。

### 缓存输出

被缓存的函数对于相同的输入会产生相同的输出。首次以某组输入调用时会执行函数体并保存输出。此后，只要条目仍然存在，任何以相同输入的调用都会复用该输出，无论是在同一次渲染过程中还是跨请求。

输出由[缓存处理器](../config/next-config-js/cacheHandlers.md)存储，默认[存在内存中](#runtime-caching-considerations)，并一直保留到它们[重新验证](#revalidation)为止。

```tsx title="lib/orders.ts"
import { cacheLife } from 'next/cache'

export async function getOrderSummary(accountId: string) {
  'use cache'
  cacheLife('hours')

  const orders = await getOrders(accountId)
  const totals = await getOrderTotals(accountId)

  return { orders, totals }
}

export async function getOrders(accountId: string) {
  'use cache'
  cacheLife('hours')

  return db.orders.findMany({ where: { accountId } })
}

export async function getOrderTotals(accountId: string) {
  return db.orders.aggregate({ where: { accountId }, _sum: { amount: true } })
}
```

在上面的示例中，每个 `accountId` 在 `getOrderSummary` 中都有自己的条目，保存其返回的序列化 `{ orders, totals }` 对象。对 `getOrders` 的调用有自己的条目，同样以该 `accountId` 为键。如果此前的某次调用（通过 summary 或直接调用）已经填充了其中之一，那么 `db.orders.findMany` 不会执行，这些订单会成为 summary 输出的一部分。关于内层生命周期如何影响外层条目，请参阅[嵌套缓存行为](../functions/cacheLife.md#nested-caching-behavior)。

注意，`getOrderTotals` 没有被缓存。它之所以被导出，是为了让应用的其他部分能在未缓存的作用域中读取最新的总计值。不过在 `getOrderSummary` 内部，总计查询只会在该函数按此处设置的 `'hours'` 生命周期运行时才执行。

使用 [Cache Components](../config/next-config-js/cacheComponents.md) 时，预渲染会填充该条目并继续渲染，因此这份输出会贡献到路由的[静态外壳](../../getting-started/caching.md#prerendering)，也可能贡献到它的[预取](../../getting-started/caching.md#prefetching)。如果缓存生命周期过短、无法安全存储，则会留下一个空洞，改为在请求时解析。阈值请参阅[预渲染行为](../functions/cacheLife.md#prerendering-behavior)。

## 序列化

传给缓存函数的参数及其返回值必须是可序列化的。

完整参考请见：

- [可序列化参数](https://react.dev/reference/rsc/use-server#serializable-parameters-and-return-values) —— 使用 **React Server Components** 序列化
- [可序列化返回类型](https://react.dev/reference/rsc/use-client#serializable-types) —— 使用 **React Client Components** 序列化

> **Good to know:**
>
> 参数和返回值使用不同的序列化系统。服务器组件序列化（用于参数）比客户端组件序列化（用于返回值）限制更严格。这意味着你可以返回 JSX 元素，但除非使用透传模式，否则不能把它们作为参数接收。

### 支持的类型

**参数：**

- 基本类型：`string`、`number`、`boolean`、`null`、`undefined`
- 普通对象：`{ key: value }`
- 数组：`[1, 2, 3]`
- Date、Map、Set、TypedArray、ArrayBuffer
- React 元素（仅限透传）

**返回值：**

- 与参数相同，另加 JSX 元素

### 不支持的类型

- 类的实例
- 函数（透传除外）
- Symbol、WeakMap、WeakSet
- URL 实例

```tsx title="app/components/user-card.tsx"
// Valid - primitives and plain objects
async function UserCard({
  id,
  config,
}: {
  id: string
  config: { theme: string }
}) {
  'use cache'
  return <div>{id}</div>
}

// Invalid - class instance
async function UserProfile({ user }: { user: UserClass }) {
  'use cache'
  // Error: Cannot serialize class instance
  return <div>{user.name}</div>
}
```

### 透传（不可序列化的参数）

你可以接收不可序列化的值，**只要不去内省它们**。这可以实现与 `children` 和服务器操作配合的组合模式：

```tsx title="app/components/cached-wrapper.tsx"
async function CachedWrapper({ children }: { children: ReactNode }) {
  'use cache'
  // Don't read or modify children - just pass it through
  return (
    <div className="wrapper">
      <header>Cached Header</header>
      {children}
    </div>
  )
}

// Usage: children can be dynamic
export default function Page() {
  return (
    <CachedWrapper>
      <DynamicComponent /> {/* Not cached, passed through */}
    </CachedWrapper>
  )
}
```

你也可以通过被缓存的组件透传服务器操作：

```tsx title="app/components/cached-form.tsx"
async function CachedForm({ action }: { action: () => Promise<void> }) {
  'use cache'
  // Don't call action here - just pass it through
  return <form action={action}>{/* ... */}</form>
}
```

### 抛出的错误

在被缓存的函数内部抛出的错误会跨越序列化边界，即使被服务器上的另一个函数捕获也是如此。调用方收到的是重建后的错误。自定义错误类及其属性（例如 `code` 或 `status`）不会被保留，因此像 `error instanceof CustomError` 这样的判断会失败。

在开发环境中，错误会保留原始的 `name`、`message` 和调用栈以便调试。在生产环境中，原始名称和消息会被替换为通用错误，并附带一个 `digest`，用于在服务器日志中与原始错误关联。

对于[预期中的失败](../../getting-started/error-handling.md#handling-expected-errors)，请返回可序列化的值，例如 `{ ok: false, code: 'NOT_FOUND' }`，并在调用方根据返回值分支处理。

## 约束

被缓存的函数在隔离的环境中执行。以下约束确保缓存行为保持可预测且安全。

### 请求时 API

被缓存的函数和组件**不能**访问 `cookies()`、`headers()` 或 `searchParams` 等运行时 API，而且该限制会沿调用栈传递：被缓存函数调用的某个辅助函数若读取了这些 API，也会以同样方式失败，并抛出 [`next-request-in-use-cache`](https://nextjs.org/docs/messages/next-request-in-use-cache) 错误。在动态渲染的路由上，这个问题会在路由运行时才暴露出来，因此它可能通过 `next build` 却在 `next start` 下失败。请在缓存作用域之外读取这些值，再把它们作为参数传入。

### 运行时缓存的注意事项

虽然 `use cache` 主要设计用于把未缓存的数据纳入静态外壳，但它也可以使用内存中的 LRU（最近最少使用）存储来在运行时缓存数据。

使用默认的内存处理器时，运行时缓存行为取决于你的托管环境：

| 环境     | 运行时缓存行为                                                                                                                                     |
| --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Serverless**  | 缓存条目通常不会跨请求保留（每个请求可能是不同的实例），在重新验证期间也不会保留。构建时缓存正常工作。 |
| **自托管** | 缓存条目会跨请求保留。可通过 [`cacheMaxMemorySize`](../config/next-config-js/cacheMaxMemorySize.md) 控制缓存大小。     |

例如，在 serverless 环境中，被两个页面共享的缓存函数在每次静态外壳重新验证时都会执行；而在自托管或具有持久内存的环境中，如果缓存的输出仍然新鲜，就会被复用。

关于跨服务器实例的标签失效，请参阅[分布式标签协调](../config/next-config-js/cacheHandlers.md#distributed-tag-coordination)。

托管服务商可以替换默认的缓存处理器，有些服务商在运行时并不存储 `use cache` 的输出。预渲染期间计算的值仍会被后续请求复用，但请求时计算的值则不会。请查阅你的托管服务商文档，了解其运行时缓存行为。

如果默认的内存缓存不够用，或者你的服务商不存储运行时输出，可以考虑 **[`use cache: remote`](./use-cache-remote.md)**，它允许平台提供专用的缓存处理器（例如 Redis 或 KV 数据库）。这有助于减少对未按总流量扩展的数据源的访问，但也会带来成本（存储、网络延迟、平台费用）。

> **Note:**
>
> 使用默认的内存处理器时，serverless 实例是临时的，因此条目可能不会在请求之间被复用，这一点与 `use cache: remote` 不同。内存中的条目在重新部署时也会丢失，而持久缓存处理器中的条目则可以被复用。请参阅[跨部署的持久化](./use-cache-remote.md#persistence-across-deploys)。

在极少情况下，出于合规要求，或者无法改造代码来把运行时数据作为参数传给 `use cache` 作用域时，你可能需要 [`use cache: private`](./use-cache-private.md)。

### 草稿模式

启用[草稿模式](../../guides/draft-mode.md)后，所有被缓存的函数和组件都会在每次请求时重新执行，结果不会保存到缓存中。这样可以确保草稿内容始终是最新的，而无需对缓存代码做任何修改。

你可以在 `use cache` 作用域内从 [`draftMode()`](../functions/draft-mode.md) 读取 `isEnabled`，但是即使在草稿模式启用时，也不允许使用 `cookies()` 和 `headers()` 等其他运行时 API。推荐做法请参阅[将运行时值传给缓存函数](../../getting-started/caching.md#passing-runtime-values-to-cached-functions)。

```tsx title="app/components/content.tsx"
import { draftMode } from 'next/headers'

async function Content() {
  'use cache'

  const { isEnabled } = await draftMode()
  const url = isEnabled
    ? 'https://draft.example.com/content'
    : 'https://production.example.com/content'

  const data = await fetch(url)
  return <article>{/* ... */}</article>
}
```

在缓存指令作用域内调用 `enable()` 或 `disable()` 同样会抛出错误。草稿模式只能在[路由处理器](../file-conventions/route.md)或[服务器操作](../../getting-started/mutating-data.md)中切换。

### React.cache 隔离

[`React.cache`](https://react.dev/reference/react/cache) 在 `use cache` 边界内部运行于隔离的作用域中。在 `use cache` 函数之外通过 `React.cache` 存储的值，在其内部不可见。

这意味着你不能使用 `React.cache` 把数据传入 `use cache` 作用域：

```tsx
import { cache } from 'react'

const store = cache(() => ({ current: null as string | null }))

function Parent() {
  const shared = store()
  shared.current = 'value from parent'
  return <Child />
}

async function Child() {
  'use cache'
  const shared = store()
  // shared.current is null, not 'value from parent'
  // use cache has its own isolated React.cache scope
  return <div>{shared.current}</div>
}
```

这种隔离确保被缓存的函数具有可预测且自包含的行为。要把数据传入 `use cache` 作用域，请改用函数参数。

## 运行时的 `use cache`

在**服务器**端，缓存条目存储在内存中，并遵循 `cacheLife` 配置中的 `revalidate` 和 `expire` 时间。你可以在 `next.config.js` 文件中配置 [`cacheHandlers`](../config/next-config-js/cacheHandlers.md) 来自定义缓存存储。

在**客户端**，来自服务器缓存的内容会存储在浏览器内存中，持续时间由 `stale` 时间决定。无论配置如何，客户端路由都强制要求**至少 30 秒的 stale 时间**。

`x-nextjs-stale-time` 响应头将缓存生命周期从服务器传达给客户端，以确保两端行为协同一致。

## 重新验证

被缓存的函数会根据其 `cacheLife` 配置中的 `revalidate` 和 `expire` 时间重新验证，也可以通过标签按需触发。这两种方式并不互斥，而且经常配合使用：

- **[基于时间](#time-based-revalidation)**：使用 [`cacheLife`](../functions/cacheLife.md) 在设定时长后自动刷新。
- **[按需触发](#on-demand-revalidation)**：使用 [`cacheTag`](../functions/cacheTag.md) 和 [`revalidateTag`](../functions/revalidateTag.md) 或 [`updateTag`](../functions/updateTag.md) 在数据变更后失效。

例如，一篇只在作者编辑时才变化的博客文章，可以使用像 `max` 这样较长的 `cacheLife` 搭配 `cacheTag`，在文章保存时按需失效。而一个全天都在更新的最新文章列表，则可以使用像 `hours` 这样较短的配置自行刷新，无需手动失效。

### 基于时间的重新验证

在每个 `use cache` 作用域中用 [`cacheLife`](../functions/cacheLife.md) 设置明确的缓存生命周期。这样在调用处就能看清缓存行为，而不必依赖 `default` 配置或周围的缓存。

```tsx title="lib/data.ts"
import { cacheLife } from 'next/cache'

async function getData() {
  'use cache'
  cacheLife('hours') // Use built-in 'hours' profile
  const res = await fetch('https://api.example.com/data')
  return res.json()
}
```

如果省略 `cacheLife`，则会应用 `default` 配置，生命周期在调用处不再显式可见：

- **stale**：5 分钟（客户端）
- **revalidate**：15 分钟（服务器端）
- **expire**：不按时间过期

```tsx title="lib/data.ts"
async function getData() {
  'use cache'
  // Implicitly uses the 'default' profile
  const res = await fetch('https://api.example.com/data')
  return res.json()
}
```

在没有显式设置 [cacheLife](../functions/cacheLife.md) 的 use cache 中嵌套一个短生命周期的 use cache，会在预渲染阶段导致构建失败。规则与修复方法请参阅[嵌套的短生命周期缓存](../functions/cacheLife.md#nested-short-lived-caches)。

### 按需重新验证

使用 [`cacheTag`](../functions/cacheTag.md)、[`updateTag`](../functions/updateTag.md) 或 [`revalidateTag`](../functions/revalidateTag.md) 进行按需缓存失效：

```tsx title="lib/data.ts"
import { cacheTag } from 'next/cache'

async function getProducts() {
  'use cache'
  cacheTag('products')
  const res = await fetch('https://api.example.com/products')
  return res.json()
}
```

```tsx title="app/actions.ts"
'use server'

import { updateTag } from 'next/cache'

export async function updateProduct() {
  await db.products.update(...)
  updateTag('products') // Invalidates all 'products' caches
}
```

`cacheLife` 和 `cacheTag` 都同时贯穿客户端和服务器缓存层，这意味着你只需在一处配置缓存语义，它们就会在所有地方生效。

## 示例

### 使用 `use cache` 缓存函数输出

你可以给任何异步函数添加 `use cache`，而不仅仅是组件和路由。你可能想缓存一次网络请求、一次数据库查询或一次耗时的计算。

**TypeScript**

```tsx highlight={2} title="app/actions.ts" 
export async function getData() {
  'use cache'

  const res = await fetch('https://api.example.com/data')
  const data = await res.json()
  return data
}
```

**JavaScript**

```jsx highlight={2} title="app/actions.js" 
export async function getData() {
  'use cache'

  const res = await fetch('https://api.example.com/data')
  const data = await res.json()
  return data
}
```

[代理](../file-conventions/proxy.md)不会应用[指令转换](../directives.md)，因此 `use cache` 在代理中不起作用。当代理导入应用中别处被缓存的函数时，该函数会作为普通函数运行。

在该函数中调用 [`cacheLife`](../functions/cacheLife.md) 或 [`cacheTag`](../functions/cacheTag.md) 会抛出错误，因为代理不会创建缓存作用域。

### 使用 `use cache` 缓存组件输出

你可以在组件级别使用 `use cache`，以缓存该组件内执行的任何数据获取或计算。只要序列化后的 props 在每个实例中产生相同的值，缓存条目就会被复用。

**TypeScript**

```tsx highlight={2} title="app/components/bookings.tsx" 
export async function Bookings({ type = 'haircut' }: BookingsProps) {
  'use cache'
  async function getBookingsData() {
    const response = await fetch(
      `https://api.example.com/bookings?type=${encodeURIComponent(type)}`
    )
    const data = await response.json()
    return data
  }
  return //...
}

interface BookingsProps {
  type: string
}
```

**JavaScript**

```jsx highlight={2} title="app/components/bookings.js" 
export async function Bookings({ type = 'haircut' }) {
  'use cache'
  async function getBookingsData() {
    const response = await fetch(
      `https://api.example.com/bookings?type=${encodeURIComponent(type)}`
    )
    const data = await response.json()
    return data
  }
  return //...
}
```

### 交错组合

在 React 中，通过 `children` 或插槽进行组合是构建灵活组件的常见模式。使用 `use cache` 时，你依然可以这样组合 UI。作为 `children` 或其他组合插槽包含在返回 JSX 中的内容，会被透传经过被缓存的组件，而不会影响其缓存条目。

只要你在可缓存函数体内部不直接引用这些 JSX 插槽，它们在返回输出中的存在就不会影响缓存条目。

**TypeScript**

```tsx title="app/page.tsx" 
export default async function Page() {
  const uncachedData = await getData()
  return (
    // Pass compositional slots as props, e.g. header and children
    <CacheComponent header={<h1>Home</h1>}>
      {/* DynamicComponent is provided as the children slot */}
      <DynamicComponent data={uncachedData} />
    </CacheComponent>
  )
}

async function CacheComponent({
  header, // header: a compositional slot, injected as a prop
  children, // children: another slot for nested composition
}: {
  header: ReactNode
  children: ReactNode
}) {
  'use cache'
  const res = await fetch('https://api.example.com/cached-data')
  const cachedData = await res.json()
  return (
    <div>
      {header}
      <PrerenderedComponent data={cachedData} />
      {children}
    </div>
  )
}
```

**JavaScript**

```jsx title="app/page.js" 
export default async function Page() {
  const uncachedData = await getData()
  return (
    // Pass compositional slots as props, e.g. header and children
    <CacheComponent header={<h1>Home</h1>}>
      {/* DynamicComponent is provided as the children slot */}
      <DynamicComponent data={uncachedData} />
    </CacheComponent>
  )
}

async function CacheComponent({
  header, // header: a compositional slot, injected as a prop
  children, // children: another slot for nested composition
}) {
  'use cache'
  const res = await fetch('https://api.example.com/cached-data')
  const cachedData = await res.json()
  return (
    <div>
      {header}
      <PrerenderedComponent data={cachedData} />
      {children}
    </div>
  )
}
```

你也可以通过被缓存的组件把服务器操作透传给客户端组件，而无需在可缓存函数内部调用它们。

**TypeScript**

```tsx title="app/page.tsx" 
import ClientComponent from './ClientComponent'

export default async function Page() {
  const performUpdate = async () => {
    'use server'
    // Perform some server-side update
    await db.update(...)
  }

  return <CachedComponent performUpdate={performUpdate} />
}

async function CachedComponent({
  performUpdate,
}: {
  performUpdate: () => Promise<void>
}) {
  'use cache'
  // Do not call performUpdate here
  return <ClientComponent action={performUpdate} />
}
```

```tsx title="app/ClientComponent.tsx" 
'use client'

export default function ClientComponent({
  action,
}: {
  action: () => Promise<void>
}) {
  return <button onClick={action}>Update</button>
}
```

**JavaScript**

```jsx title="app/page.js" 
import ClientComponent from './ClientComponent'

export default async function Page() {
  const performUpdate = async () => {
    'use server'
    // Perform some server-side update
    await db.update(...)
  }

  return <CachedComponent performUpdate={performUpdate} />
}

async function CachedComponent({ performUpdate }) {
  'use cache'
  // Do not call performUpdate here
  return <ClientComponent action={performUpdate} />
}
```

```jsx title="app/ClientComponent.js" 
'use client'

export default function ClientComponent({ action }) {
  return <button onClick={action}>Update</button>
}
```

### 使用 `use cache` 缓存模块的导出

把指令放在文件顶部即可覆盖所有导出，无需逐个重复。它覆盖的每个导出函数都必须是异步的。

```tsx title="app/lib/reports.ts"
'use cache'

export async function getMonthlyTotals(accountId: string) {
  return db.orders.aggregate({ where: { accountId }, _sum: { amount: true } })
}

export async function getTopProducts() {
  return db.products.findMany({ orderBy: { sales: 'desc' }, take: 10 })
}
```

框架函数的导出同样会被覆盖，因此在这类文件中，[`generateMetadata`](../functions/generate-metadata.md) 和 [`generateStaticParams`](../functions/generate-static-params.md) 必须是异步的。

> **Good to know:**
>
> - 当缓存指令（`use cache`、[`use cache: private`](./use-cache-private.md) 或 [`use cache: remote`](./use-cache-remote.md)）位于文件顶部时，你可以把其导出的函数导入客户端组件并直接调用；它们会在服务器上运行并返回结果，类似[服务器函数](../../glossary.md#server-function)。更好的做法是在服务器上调用缓存函数，再把结果作为 props 向下传递。
> - 只有导出的函数才对客户端组件可用。其他导出（例如常量和对象）不会出现在客户端收到的内容中，因此导入它们会导致构建失败，并报出 "export doesn't exist" 错误。请把共享值移到不带该指令的单独文件中。

### 使用 `use cache` 缓存路由段的输出

`page` 或 `layout` 文件同样是模块，因此文件级别的指令在它们上面也遵循相同的规则。每个路由段都是独立的入口点，并独立缓存。要预渲染整条路由，请为它渲染的每个段文件顶部都添加 `use cache`：`page`、`layout` 以及任何[并行路由](../file-conventions/parallel-routes.md)插槽。

**TypeScript**

```tsx title="app/layout.tsx" 
'use cache'

export default async function Layout({ children }: { children: ReactNode }) {
  return <div>{children}</div>
}
```

**JavaScript**

```jsx title="app/layout.js" 
'use cache'

export default async function Layout({ children }) {
  return <div>{children}</div>
}
```

被缓存的 `layout` 不会缓存它渲染的 `children`，因为插槽会透传而不影响其条目。请参阅[交错组合](#interleaving)。

**TypeScript**

```tsx title="app/page.tsx" 
'use cache'

async function Users() {
  const res = await fetch('https://api.example.com/users')
  const users = await res.json()
  // loop through users
}

export default async function Page() {
  return (
    <main>
      <Users />
    </main>
  )
}
```

**JavaScript**

```jsx title="app/page.js" 
'use cache'

async function Users() {
  const res = await fetch('https://api.example.com/users')
  const users = await res.json()
  // loop through users
}

export default async function Page() {
  return (
    <main>
      <Users />
    </main>
  )
}
```

## 疑难解答

### 调试缓存行为

#### 详细日志

设置 `NEXT_PRIVATE_DEBUG_CACHE=1` 以启用详细的缓存日志：

```bash
NEXT_PRIVATE_DEBUG_CACHE=1 npm run dev
# or for production
NEXT_PRIVATE_DEBUG_CACHE=1 npm run start
```

> **Good to know:**
>
> 这个环境变量也会记录 ISR 和其他缓存机制。详情请参阅[验证正确的生产行为](../../guides/incremental-static-regeneration.md#verifying-correct-production-behavior)。

#### 控制台日志重放

在开发环境中，来自被缓存函数的控制台日志会带有 `Cache` 前缀。

### 构建挂起（缓存超时）

如果构建挂起，说明你访问了在 `use cache` 边界之外创建的、会解析为未缓存数据或运行时数据的 Promise。被缓存的函数会等待在构建期间无法解析的数据，从而在默认 54 秒后超时。

构建超时时，你会看到如下错误信息：

> Error: Route "/blog/\[slug]": A `"use cache"` function took too long during prerendering. The most common cause is passing unresolved request-specific arguments, such as `params` or `searchParams`, into the cached function. Resolve the data before calling the function and pass only the values you need.

常见情形包括：把这类 Promise 作为 props 传递、通过闭包访问它们，或从共享存储（Map）中取出它们。

> **Good to know:**
>
> 直接在 `use cache` 内部调用 `cookies()` 或 `headers()` 会立即失败并报出[另一个错误](https://nextjs.org/docs/messages/next-request-in-use-cache)，而不会超时。

**把运行时数据的 Promise 作为 props 传递：**

```tsx title="app/page.tsx"
import { cookies } from 'next/headers'
import { Suspense } from 'react'

export default function Page() {
  return (
    <Suspense fallback={<div>Loading...</div>}>
      <Dynamic />
    </Suspense>
  )
}

async function Dynamic() {
  const cookieStore = cookies()
  return <Cached promise={cookieStore} /> // Build hangs
}

async function Cached({ promise }: { promise: Promise<unknown> }) {
  'use cache'
  const data = await promise // Waits for runtime data during build
  return <p>..</p>
}
```

在 `Dynamic` 组件中等待 `cookies` 存储，并把 cookie 值传给 `Cached` 组件。

**共享去重存储：**

```tsx title="app/page.tsx"
// Problem: Map stores dynamic Promises, accessed by cached code
import { Suspense } from 'react'

const cache = new Map<string, Promise<string>>()

export default function Page() {
  return (
    <>
      <Suspense fallback={<div>Loading...</div>}>
        <Dynamic id="data" />
      </Suspense>
      <Cached id="data" />
    </>
  )
}

async function Dynamic({ id }: { id: string }) {
  // Stores dynamic Promise in shared Map
  cache.set(
    id,
    fetch(`https://api.example.com/${id}`).then((r) => r.text())
  )
  return <p>Dynamic</p>
}

async function Cached({ id }: { id: string }) {
  'use cache'
  return <p>{await cache.get(id)}</p> // Build hangs - retrieves dynamic Promise
}
```

使用 Next.js 内置的 `fetch()` 去重，或者为缓存上下文和未缓存上下文分别使用不同的 Map。

## 平台支持

| 部署选项                                                   | 是否支持         |
| ------------------------------------------------------------------- | ----------------- |
| [Node.js 服务器](../../getting-started/deploying.md#nodejs-server) | 是               |
| [Docker 容器](../../getting-started/deploying.md#docker)      | 是               |
| [静态导出](../../getting-started/deploying.md#static-export)  | 否                |
| [适配器](../../getting-started/deploying.md#adapters)            | 视平台而定 |

了解自托管 Next.js 时如何[配置缓存](../../guides/self-hosting.md#caching-and-isr)。

## 版本历史

| 版本   | 变更                                                                    |
| --------- | -------------------------------------------------------------------------- |
| `v16.0.0` | `"use cache"` 稳定，并随 Cache Components 特性启用。 |
| `v15.0.0` | `"use cache"` 作为实验性特性引入。                    |

## 相关

查看相关 API 参考。

- [use cache: private](./use-cache-private.md)：了解如何使用 "use cache: private" 指令缓存访问运行时请求 API 的函数。
- [cacheComponents](../config/next-config-js/cacheComponents.md)：了解如何在 Next.js 中启用 cacheComponents 标志。
- [cacheLife](../config/next-config-js/cacheLife.md)：了解如何在 Next.js 中配置 cacheLife。
- [cacheHandlers](../config/next-config-js/cacheHandlers.md)：为 Next.js 中的 use cache 指令配置自定义缓存处理器。
- [cacheTag](../functions/cacheTag.md)：了解如何使用 cacheTag 函数管理 Next.js 应用中的缓存失效。
- [cacheLife](../functions/cacheLife.md)：了解如何使用 cacheLife 函数设置被缓存函数或组件的缓存过期时间。
- [revalidateTag](../functions/revalidateTag.md)：revalidateTag 函数的 API 参考。
