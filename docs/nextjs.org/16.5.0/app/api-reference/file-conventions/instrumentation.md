---
source_url: https://nextjs.org/docs/app/api-reference/file-conventions/instrumentation
source_hash: sha256:8ac72e78ba68ebd84d952edcdfea29868c1a92474b26a617efff863c94d6ad4f
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# instrumentation.js

`instrumentation.js|ts` 文件用于将可观测性工具集成到你的应用中，使你能够跟踪性能和运行行为，并在生产环境中调试问题。

要使用它，请将该文件放在应用的**根目录**下，如果使用了 [`src` 文件夹](./src-folder.md)，则放在其中。

## 导出

### `register`（可选）

该文件导出一个 `register` 函数，它会在新的 Next.js 服务器实例初始化时被调用**一次**，并且必须在服务器准备好处理请求之前完成。`register` 可以是异步函数。

**TypeScript**

```ts title="instrumentation.ts" 
import { registerOTel } from '@vercel/otel'

export function register() {
  registerOTel('next-app')
}
```

**JavaScript**

```js title="instrumentation.js" 
import { registerOTel } from '@vercel/otel'

export function register() {
  registerOTel('next-app')
}
```

### `onRequestError`（可选）

你可以选择导出 `onRequestError` 函数，以将**服务器**错误跟踪到任何自定义可观测性提供商。

- 如果你在 `onRequestError` 中运行任何异步任务，请确保对它们进行了 await。`onRequestError` 会在 Next.js 服务器捕获错误时触发。
- `error` 实例可能不是最初抛出的原始错误实例，因为如果错误发生在服务器组件渲染期间，它可能会被 React 处理。如果出现这种情况，你可以使用错误上的 `digest` 属性来确定实际的错误类型。

**TypeScript**

```ts title="instrumentation.ts" 
import { type Instrumentation } from 'next'

export const onRequestError: Instrumentation.onRequestError = async (
  err,
  request,
  context
) => {
  const message = err instanceof Error ? err.message : String(err)
  const digest =
    typeof err === 'object' && err !== null && 'digest' in err
      ? String(err.digest)
      : undefined

  await fetch('https://.../report-error', {
    method: 'POST',
    body: JSON.stringify({
      message,
      digest,
      request,
      context,
    }),
    headers: {
      'Content-Type': 'application/json',
    },
  })
}
```

**JavaScript**

```js title="instrumentation.js" 
export async function onRequestError(err, request, context) {
  const message = err instanceof Error ? err.message : String(err)
  const digest =
    typeof err === 'object' && err !== null && 'digest' in err
      ? String(err.digest)
      : undefined

  await fetch('https://.../report-error', {
    method: 'POST',
    body: JSON.stringify({
      message,
      digest,
      request,
      context,
    }),
    headers: {
      'Content-Type': 'application/json',
    },
  })
}
```

#### 参数

该函数接受三个参数：`error`、`request` 和 `context`。

```ts title="Types"
export function onRequestError(
  error: unknown,
  request: {
    path: string // resource path, e.g. /blog?name=foo
    method: string // request method. e.g. GET, POST, etc
    headers: { [key: string]: string | string[] }
  },
  context: {
    routerKind: 'Pages Router' | 'App Router' // the router type
    routePath: string // the route file path, e.g. /app/blog/[dynamic]
    routeType: 'render' | 'route' | 'action' | 'proxy' // the context in which the error occurred
    renderSource:
      | 'react-server-components'
      | 'react-server-components-payload'
      | 'server-rendering'
    revalidateReason: 'on-demand' | 'stale' | undefined // undefined is a normal request without revalidation
  }
): void | Promise<void>
```

- `error`：捕获到的值类型为 `unknown`。在读取 `message` 或 `digest` 等属性之前，请先收窄类型。
- `request`：与该错误关联的只读请求信息。
- `context`：错误发生的上下文。它可以是路由器的类型（App Router 或 Pages Router），和/或（服务器组件（`'render'`）、路由处理器（`'route'`）、服务器操作（`'action'`）或 Proxy（`'proxy'`））。

### 指定运行时

`instrumentation.js` 文件在 Node.js 和 Edge 运行时中都可以工作，不过你可以使用 `process.env.NEXT_RUNTIME` 来指定特定的运行时。

```js title="instrumentation.js"
export function register() {
  if (process.env.NEXT_RUNTIME === 'edge') {
    return require('./register.edge')
  } else {
    return require('./register.node')
  }
}

export function onRequestError() {
  if (process.env.NEXT_RUNTIME === 'edge') {
    return require('./on-request-error.edge')
  } else {
    return require('./on-request-error.node')
  }
}
```

## 版本历史

| 版本      | 变更                                                    |
| --------- | ------------------------------------------------------- |
| `v15.0.0` | 引入 `onRequestError`，`instrumentation` 稳定           |
| `v14.0.4` | `instrumentation` 支持 Turbopack                        |
| `v13.2.0` | `instrumentation` 作为实验性功能引入                    |

## 进一步了解 Instrumentation

- [Instrumentation](../../guides/instrumentation.md)：了解如何使用 instrumentation 在 Next.js 应用的服务器启动时运行代码
