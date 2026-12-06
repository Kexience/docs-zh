---
source_url: https://nextjs.org/docs/app/api-reference/file-conventions/error
source_hash: sha256:c65e8ba7f8685b91cbbef25e53ec96a3839cd8c1b86cb7ff29c0261dc78bc700
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# error.js

**error** 文件允许你处理意外的运行时错误并显示后备 UI。

![error.js 特殊文件](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/error-special-file.png)

**TypeScript**

```tsx title="app/dashboard/error.tsx" 
'use client' // Error boundaries must be Client Components

import { useEffect } from 'react'

export default function Error({
  error,
  retry,
}: {
  error: unknown
  retry: () => void
}) {
  useEffect(() => {
    // Log the error to an error reporting service
    console.error(error)
  }, [error])

  return (
    <div>
      <h2>Something went wrong!</h2>
      <button
        onClick={
          // Attempt to recover by re-fetching and re-rendering the segment
          () => retry()
        }
      >
        Try again
      </button>
    </div>
  )
}
```

**JavaScript**

```jsx title="app/dashboard/error.js" 
'use client' // Error boundaries must be Client Components

import { useEffect } from 'react'

export default function Error({ error, retry }) {
  useEffect(() => {
    // Log the error to an error reporting service
    console.error(error)
  }, [error])

  return (
    <div>
      <h2>Something went wrong!</h2>
      <button
        onClick={
          // Attempt to recover by re-fetching and re-rendering the segment
          () => retry()
        }
      >
        Try again
      </button>
    </div>
  )
}
```

`error.js` 会用一个 [React 错误边界](https://react.dev/reference/react/Component#catching-rendering-errors-with-an-error-boundary)包裹一个路由段及其嵌套子级。当边界内抛出错误时，`error` 组件会作为后备 UI 显示。

![error.js 的工作方式](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/error-overview.png)

> **Good to know:**
>
> - [React DevTools](https://react.dev/learn/react-developer-tools) 允许你切换错误边界来测试错误状态。
> - 如果你希望错误向上冒泡到父错误边界，可以在渲染 `error` 组件时 `throw`。
> - 对于不与 [`error.js`](./error.md) 这类路由段绑定的组件级错误恢复，请使用 [`catchError`](../functions/catchError.md) 函数。

在[组件层级](../../getting-started/project-structure.md#component-hierarchy)中，`error.js` 会用一个 React 错误边界包裹 `loading.js`、`not-found.js`、`page.js` 以及嵌套的 `layout.js` 文件。它**不会**包裹同一段中位于其上的 `layout.js` 或 `template.js`。要处理根布局中的错误，请使用 [`global-error.js`](./error.md#global-error)。

## 参考

### Props

#### `error`

被抛出的值，会转发给 `error.js` 客户端组件。来自服务器组件的错误会以 [`Error`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Error) 实例的形式到达，而在客户端组件中抛出的值会按原样传递，可能不是 `Error`。在读取 `message` 或 `digest` 等属性之前，请先收窄类型，例如使用 `instanceof Error`。

> **Good to know:**
>
> 在开发环境中，转发给客户端的 `Error` 对象会被序列化，并包含原始错误的 `message`，以便更易于调试。然而，**生产环境中的行为不同**，以避免将错误中包含的潜在敏感细节泄漏给客户端。

#### `error.message`

- 从客户端组件转发的错误会显示原始的 `Error` 消息。
- 从服务器组件转发的错误会显示带有标识符的通用消息。这是为了防止泄漏敏感细节。你可以在 `error.digest` 下使用该标识符来匹配相应的服务端日志。

#### `error.digest`

所抛出错误的自动生成哈希值。它可用于在服务端日志中匹配相应的错误。

#### `retry`

错误的成因有时可能是临时的。在这些情况下，重试可能就能解决问题。

error 组件可以使用 `retry()` 函数来提示用户尝试从错误中恢复。执行时，该函数会尝试重新获取并重新渲染错误边界的子级。如果成功，后备错误组件会被重新渲染的结果替换。

**TypeScript**

```tsx title="app/dashboard/error.tsx" 
'use client' // Error boundaries must be Client Components

export default function Error({
  error,
  retry,
}: {
  error: unknown
  retry: () => void
}) {
  return (
    <div>
      <h2>Something went wrong!</h2>
      <button onClick={() => retry()}>Try again</button>
    </div>
  )
}
```

**JavaScript**

```jsx title="app/dashboard/error.js" 
'use client' // Error boundaries must be Client Components

export default function Error({ error, retry }) {
  return (
    <div>
      <h2>Something went wrong!</h2>
      <button onClick={() => retry()}>Try again</button>
    </div>
  )
}
```

#### `reset`

在大多数情况下，你应改用 [`retry()`](#retry)。但是，如果你有特定理由要清除错误状态并在不重新获取内容的情况下重新渲染错误边界的子级，可以使用 `reset()` 函数。

## 示例

### 全局错误

虽然不太常见，但你可以使用位于 app 根目录下的 `global-error.jsx` 来处理根布局或模板中的错误，即使使用了[国际化](../../guides/internationalization.md)也是如此。全局错误 UI 必须定义自己的 `<html>` 和 `<body>` 标签、全局样式、字体或错误页面所需的其他依赖。该文件在生效时会替换根布局或模板。

> **Good to know:**
>
> `global-error` 和内置的 500 页面会渲染自己的文档，并且**不会**包含你的全局样式，因此应用级的主题切换（类名或 `data-theme` 属性）不会作用于它们。默认 UI 会跟随操作系统的配色方案；要与应用的主题保持一致，请在你自己的 `global-error` 组件内部应用该主题。

> **Good to know:**
>
> 错误边界必须是[客户端组件](../../getting-started/server-and-client-components.md#using-client-components)，这意味着 `global-error.jsx` 中不支持 [`metadata` 和 `generateMetadata`](../../getting-started/metadata-and-og-images.md) 导出。作为替代方案，你可以使用 React 的 [`<title>`](https://react.dev/reference/react-dom/components/title) 组件。

**TypeScript**

```tsx title="app/global-error.tsx" 
'use client' // Error boundaries must be Client Components

export default function GlobalError({
  error,
  retry,
}: {
  error: unknown
  retry: () => void
}) {
  return (
    // global-error must include html and body tags
    <html>
      <body>
        <h2>Something went wrong!</h2>
        <button onClick={() => retry()}>Try again</button>
      </body>
    </html>
  )
}
```

**JavaScript**

```jsx title="app/global-error.js" 
'use client' // Error boundaries must be Client Components

export default function GlobalError({ error, retry }) {
  return (
    // global-error must include html and body tags
    <html>
      <body>
        <h2>Something went wrong!</h2>
        <button onClick={() => retry()}>Try again</button>
      </body>
    </html>
  )
}
```

### 使用自定义错误边界优雅地恢复错误

当客户端渲染失败时，显示最后一次已知的服务端渲染 UI 可以带来更好的用户体验。

`GracefullyDegradingErrorBoundary` 是一个自定义错误边界的示例，它会在错误发生前捕获并保留当前 HTML。如果发生渲染错误，它会重新渲染捕获的 HTML，并显示一个常驻通知栏来告知用户。

**TypeScript**

```tsx title="app/dashboard/error.tsx" 
'use client'

import React, { Component, ErrorInfo, ReactNode } from 'react'

interface ErrorBoundaryProps {
  children: ReactNode
  onError?: (error: Error, errorInfo: ErrorInfo) => void
}

interface ErrorBoundaryState {
  hasError: boolean
}

export class GracefullyDegradingErrorBoundary extends Component<
  ErrorBoundaryProps,
  ErrorBoundaryState
> {
  private contentRef: React.RefObject<HTMLDivElement | null>

  constructor(props: ErrorBoundaryProps) {
    super(props)
    this.state = { hasError: false }
    this.contentRef = React.createRef()
  }

  static getDerivedStateFromError(_: Error): ErrorBoundaryState {
    return { hasError: true }
  }

  componentDidCatch(error: Error, errorInfo: ErrorInfo) {
    if (this.props.onError) {
      this.props.onError(error, errorInfo)
    }
  }

  render() {
    if (this.state.hasError) {
      // Render the current HTML content without hydration
      return (
        <>
          <div
            ref={this.contentRef}
            suppressHydrationWarning
            dangerouslySetInnerHTML={{
              __html: this.contentRef.current?.innerHTML || '',
            }}
          />
          <div className="fixed bottom-0 left-0 right-0 bg-red-600 text-white py-4 px-6 text-center">
            <p className="font-semibold">
              An error occurred during page rendering
            </p>
          </div>
        </>
      )
    }

    return <div ref={this.contentRef}>{this.props.children}</div>
  }
}

export default GracefullyDegradingErrorBoundary
```

**JavaScript**

```jsx title="app/dashboard/error.js" 
'use client'

import React, { Component, createRef } from 'react'

class GracefullyDegradingErrorBoundary extends Component {
  constructor(props) {
    super(props)
    this.state = { hasError: false }
    this.contentRef = createRef()
  }

  static getDerivedStateFromError(_) {
    return { hasError: true }
  }

  componentDidCatch(error, errorInfo) {
    if (this.props.onError) {
      this.props.onError(error, errorInfo)
    }
  }

  render() {
    if (this.state.hasError) {
      // Render the current HTML content without hydration
      return (
        <>
          <div
            ref={this.contentRef}
            suppressHydrationWarning
            dangerouslySetInnerHTML={{
              __html: this.contentRef.current?.innerHTML || '',
            }}
          />
          <div className="fixed bottom-0 left-0 right-0 bg-red-600 text-white py-4 px-6 text-center">
            <p className="font-semibold">
              An error occurred during page rendering
            </p>
          </div>
        </>
      )
    }

    return <div ref={this.contentRef}>{this.props.children}</div>
  }
}

export default GracefullyDegradingErrorBoundary
```

## 版本历史

| 版本      | 变更                                      |
| --------- | ----------------------------------------- |
| `v16.3.0` | `retry` prop 稳定。                       |
| `v16.2.0` | 新增 `unstable_retry` prop。              |
| `v15.2.0` | 在开发环境中也显示 `global-error`。       |
| `v13.1.0` | 引入 `global-error`。                     |
| `v13.0.0` | 引入 `error`。                            |

## 进一步了解错误处理

- [错误处理](../../getting-started/error-handling.md)：了解如何显示预期错误并处理未捕获的异常。
