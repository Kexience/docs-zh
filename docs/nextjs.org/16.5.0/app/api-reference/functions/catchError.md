---
source_url: https://nextjs.org/docs/app/api-reference/functions/catchError
source_hash: sha256:f4542401ee12c909e67aa29b55ae8994cd7eac61e4e00d471fe23e74194bc7e2
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# catchError

`catchError` 函数会创建一个组件，把它的子元素包裹在错误边界中。它提供了 [`error.js`](../file-conventions/error.md) 文件约定的编程式替代方案，让你可以在组件树的任意位置实现组件级错误恢复。

与自定义的 React 错误边界相比，`catchError` 设计为开箱即可与 Next.js 配合工作：

- **内置错误恢复** —— [`retry()`](../file-conventions/error.md#retry) 会在 [Transition](https://react.dev/reference/react/startTransition) 内重新渲染页面，同时保留错误边界之外的客户端组件状态。
- **感知框架的集成** —— `redirect()`、`notFound()` 这类 API 在底层是通过抛出特殊错误来工作的。`catchError` 能无缝处理这些情况，因此它们不会被你的错误边界误捕获。
- **客户端导航处理** —— 当你通过客户端导航切换到其他路由时，错误状态会自动清除。

`catchError` 可以从[客户端组件](../../getting-started/server-and-client-components.md)中调用。

**TypeScript**

```tsx title="app/custom-error-boundary.tsx" 
'use client'

import { catchError, type ErrorInfo } from 'next/error'

function ErrorFallback(props: { title: string }, { error, retry }: ErrorInfo) {
  const message = error instanceof Error ? error.message : String(error)

  return (
    <div>
      <h2>{props.title}</h2>
      <p>{message}</p>
      <button onClick={() => retry()}>Try again</button>
    </div>
  )
}

export default catchError(ErrorFallback)
```

**JavaScript**

```jsx title="app/custom-error-boundary.js" 
'use client'

import { catchError } from 'next/error'

function ErrorFallback(props, { error, retry }) {
  const message = error instanceof Error ? error.message : String(error)

  return (
    <div>
      <h2>{props.title}</h2>
      <p>{message}</p>
      <button onClick={() => retry()}>Try again</button>
    </div>
  )
}

export default catchError(ErrorFallback)
```

## 参考

### 参数

`catchError` 接受单个参数：

```ts
const ErrorWrapper = catchError(fallback)
```

#### `fallback`

在捕获到错误时渲染错误界面的函数。它接收两个参数：

- `props` —— 传给包装组件的 props（不包括 `children`）。
- `errorInfo` —— 包含错误相关信息的对象：

| 属性 | 类型         | 说明                                                                                                                                     |
| -------- | ------------ | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| `error`  | `unknown`    | 被抛出的值。在读取 `message` 等属性之前，先收窄它的类型，例如用 `instanceof Error`。                            |
| `retry`  | `() => void` | 重新获取并重新渲染错误边界的子元素。如果成功，回退内容会被重新渲染的结果替换。                   |
| `reset`  | `() => void` | 重置错误状态并重新渲染，但不重新获取。大多数情况下请使用 [`retry()`](../file-conventions/error.md#retry)。 |

`fallback` 函数必须是客户端组件（或定义在 `'use client'` 模块中）。

### 返回值

`catchError` 返回一个 React 组件，它会：

- 接受与 fallback 第一个参数相同的 props，再加上 `children`。
- 把 `children` 包裹在错误边界中。
- 当 `children` 中捕获到错误时渲染 `fallback`。

## 示例

### 基本用法

定义一个 fallback，并使用返回的组件包裹 UI 的各个部分：

**TypeScript**

```tsx title="app/some-component.tsx" 
import ErrorWrapper from '../custom-error-boundary'

export default function Component({ children }: { children: React.ReactNode }) {
  return <ErrorWrapper title="Dashboard Error">{children}</ErrorWrapper>
}
```

**JavaScript**

```jsx title="app/some-component.js" 
import ErrorWrapper from '../custom-error-boundary'

export default function Component({ children }) {
  return <ErrorWrapper title="Dashboard Error">{children}</ErrorWrapper>
}
```

### 从错误中恢复

使用 `retry()` 提示用户从错误中恢复。调用时，该函数会重新获取并重新渲染错误边界的子元素。如果成功，回退内容会被重新渲染的结果替换。

大多数情况下，请使用 `retry()` 而不是 `reset()`。`reset()` 函数只清除错误状态并重新渲染，不重新获取数据，这意味着它无法从服务器组件错误中恢复。

**TypeScript**

```tsx title="app/custom-error-boundary.tsx" 
'use client'

import { catchError, type ErrorInfo } from 'next/error'

function ErrorFallback(props: {}, { error, retry, reset }: ErrorInfo) {
  const message = error instanceof Error ? error.message : String(error)

  return (
    <div>
      <p>{message}</p>
      <button onClick={() => retry()}>Try again</button>
      <button onClick={() => reset()}>Reset</button>
    </div>
  )
}

export default catchError(ErrorFallback)
```

**JavaScript**

```jsx title="app/custom-error-boundary.js" 
'use client'

import { catchError } from 'next/error'

function ErrorFallback(props, { error, retry, reset }) {
  const message = error instanceof Error ? error.message : String(error)

  return (
    <div>
      <p>{message}</p>
      <button onClick={() => retry()}>Try again</button>
      <button onClick={() => reset()}>Reset</button>
    </div>
  )
}

export default catchError(ErrorFallback)
```

### 服务端渲染的错误回退

你可以把服务端渲染的内容作为 prop 传入，以显示由数据驱动的回退 UI。其原理是把服务器组件渲染为 `React.ReactNode` prop，在捕获到错误时由 fallback 显示出来。

> **Good to know:**
>
> 这种模式会在每次页面渲染时都立即渲染 fallback，即使没有发生错误也是如此。对于大多数用例，更简单的客户端回退已经足够。

**TypeScript**

```tsx title="app/error-boundary.tsx" 
'use client'

import { catchError, type ErrorInfo } from 'next/error'

function ErrorFallback(
  props: { fallback: React.ReactNode },
  errorInfo: ErrorInfo
) {
  return props.fallback
}

export default catchError(ErrorFallback)
```

```tsx title="app/some-component.tsx" 
import ErrorBoundary from '../error-boundary'

async function ErrorFallback() {
  const data = await getData()
  return <div>{data.message}</div>
}

export default function Component({ children }: { children: React.ReactNode }) {
  return <ErrorBoundary fallback={<ErrorFallback />}>{children}</ErrorBoundary>
}
```

**JavaScript**

```jsx title="app/error-boundary.js" 
'use client'

import { catchError } from 'next/error'

function ErrorFallback(props, errorInfo) {
  return props.fallback
}

export default catchError(ErrorFallback)
```

```jsx title="app/some-component.js" 
import ErrorBoundary from '../error-boundary'

async function ErrorFallback() {
  const data = await getData()
  return <div>{data.message}</div>
}

export default function Component({ children }) {
  return <ErrorBoundary fallback={<ErrorFallback />}>{children}</ErrorBoundary>
}
```

> **Good to know:**
>
> - 与作用域限定在路由段的 `error.js` 文件约定不同，`catchError` 可以用来包裹组件树的任意部分，实现组件级错误恢复。
> - 传给包装组件的 props 会转发给 fallback 函数，因此很容易创建可复用、配置各异的错误 UI。
> - 你不需要用 `catchError` 包裹 `error.js` 的默认导出。[`error.js`](../file-conventions/error.md) 文件约定本身已经渲染在 Next.js 提供的内置错误边界中。

## 版本历史

| 版本   | 变更                           |
| --------- | --------------------------------- |
| `v16.3.0` | `catchError` 转为稳定。       |
| `v16.2.0` | 引入 `unstable_catchError`。 |

## 进一步了解错误处理

- [错误处理](../../getting-started/error-handling.md)：了解如何显示预期错误并处理未捕获的异常。
- [error.js](../file-conventions/error.md)：error.js 特殊文件的 API 参考。
