---
source_url: https://nextjs.org/docs/app/guides/lazy-loading
source_hash: sha256:333837eed088e977d60fdac8dadca02d3d19d02bcc439fbd69c9f016f3d403e4
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何懒加载客户端组件和库

Next.js 中的[懒加载](https://developer.mozilla.org/docs/Web/Performance/Lazy_loading)通过减少渲染路由所需的 JavaScript 数量，帮助提升应用的初始加载性能。

它允许你推迟加载**客户端组件**和导入的库，只在需要时才把它们纳入客户端包。例如，你可能希望等到用户点击打开某个模态框时才加载它。

在 Next.js 中实现懒加载有两种方式：

1. 使用 `next/dynamic` 的[动态导入](#nextdynamic)
2. 使用 [`React.lazy()`](https://react.dev/reference/react/lazy) 搭配 [Suspense](https://react.dev/reference/react/Suspense)

默认情况下，服务器组件会自动进行[代码分割](https://developer.mozilla.org/docs/Glossary/Code_splitting)，你可以使用[流式渲染](./streaming.md)把 UI 片段逐步从服务器发送到客户端。懒加载适用于客户端组件。

## `next/dynamic`

`next/dynamic` 是 [`React.lazy()`](https://react.dev/reference/react/lazy) 与 [Suspense](https://react.dev/reference/react/Suspense) 的组合。它在 `app` 和 `pages` 目录中的行为一致，便于增量迁移。

## 选择要懒加载的内容

Next.js 已经按路由对客户端组件代码做了分割，因此一条路由只加载它渲染的组件对应的代码。懒加载则是在一条路由内部再分割代码。把它用于页面首次加载时并不在屏幕上的 UI，例如点击后才打开的模态框，这样它的代码会与路由的其余部分分开请求。

每个懒加载组件都会新增一个网络请求，而请求即使文件很小也有额外开销。请懒加载体积较大或只有少数访客需要的代码，小体积组件则正常导入。想了解 Next.js 如何在请求数量与下载体积之间取得平衡，请参阅 [Turbopack 如何划分 JavaScript 代码块](https://nextjs.org/blog/turbopack-chunking)。

| 组件的情况                                                                     | 做法                                                                                         |
| ------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------- |
| 页面加载时可见                                                                 | 正常导入，让它随页面一起预渲染                                                               |
| 页面加载时可见，但只能在浏览器中渲染                                           | 在 `<Suspense>` 内使用 [`use(browser())`](./single-page-applications.md#rendering-components-only-in-the-browser) |
| 大概率会被打开，例如回复框或下一个标签页                                       | [在交互前预加载](#preloading-before-interaction)                                             |
| 少数访客才会打开，例如模态框或聊天框                                           | [在交互时加载](#loading-on-interaction)                                                      |
| 页面加载时可见，且依赖的模块在导入时会读取 `window` 或 `document`              | [`next/dynamic` 配合 `ssr: false`](#skipping-ssr)                                            |

是否预加载取决于访客打开该组件的频率。可以用你的分析数据来判断。

> **Good to know：**
>
> - 只在交互之后、或基于仅存在于浏览器中的状态渲染的组件不参与预渲染。不使用 `use(browser())` 或 `ssr: false` 时，它也不会出现在服务器渲染中。
> - 要确保组件无论以何种方式加条件都只在浏览器中渲染，请参阅[仅在浏览器中渲染组件](./single-page-applications.md#rendering-components-only-in-the-browser)。
> - 使用 `loading` 或 `ssr: false` 时，`next/dynamic` 会在组件周围渲染自己的 `<Suspense>` 边界，并以 `loading` 作为 fallback，因此你无需自己添加。React 会在下一批挂起内容就绪时揭示 fallback 之下的内容，所以需要占位符时再设置这些选项。

## 示例

### 导入客户端组件

```jsx title="app/page.js"
'use client'

import { useState } from 'react'
import dynamic from 'next/dynamic'

// Client Components:
const ComponentA = dynamic(() => import('../components/A'))
const ComponentB = dynamic(() => import('../components/B'))
const ComponentC = dynamic(() => import('../components/C'), { ssr: false })

export default function ClientComponentExample() {
  const [showMore, setShowMore] = useState(false)

  return (
    <div>
      {/* Load immediately, but in a separate client bundle */}
      <ComponentA />

      {/* Load on demand, only when/if the condition is met */}
      {showMore && <ComponentB />}
      <button onClick={() => setShowMore(!showMore)}>Toggle</button>

      {/* Load only on the client side */}
      <ComponentC />
    </div>
  )
}
```

> **Note:**
>
> 当服务器组件动态导入客户端组件时，目前**不**支持自动[代码分割](https://developer.mozilla.org/docs/Glossary/Code_splitting)。

### 跳过 SSR

使用 `React.lazy()` 和 Suspense 时，客户端组件默认会被[预渲染](https://github.com/reactwg/server-components/discussions/4)（SSR）。

> **Note:**
>
> `ssr: false` 选项只对客户端组件有效，请把它放到客户端组件中以确保客户端代码分割正常工作。

要懒加载客户端组件并跳过预渲染，请把 `ssr` 选项设为 `false`。这样 Next.js 会把该组件的模块排除在服务器渲染之外，适合那些在导入时读取 `window` 或 `document` 的库：

```jsx
const ComponentC = dynamic(() => import('../components/C'), { ssr: false })
```

如果只想让组件在浏览器中渲染而不懒加载其代码，请参阅[仅在浏览器中渲染组件](./single-page-applications.md#rendering-components-only-in-the-browser)。

### 导入服务器组件

如果你动态导入一个服务器组件，只有作为该服务器组件子级的客户端组件会被懒加载，服务器组件本身不会。
当你在服务器组件中使用它时，它也会帮助预加载 CSS 等静态资源。

```jsx title="app/page.js"
import dynamic from 'next/dynamic'

// Server Component:
const ServerComponent = dynamic(() => import('../components/ServerComponent'))

export default function ServerComponentExample() {
  return (
    <div>
      <ServerComponent />
    </div>
  )
}
```

> **Note:**
>
> 服务器组件中不支持 `ssr: false` 选项。如果在服务器组件中使用它，你会看到错误。
> 服务器组件中不允许对 `next/dynamic` 使用 `ssr: false`。请把它移到客户端组件中。

### 加载外部库

外部库可以使用 [`import()`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Operators/import) 函数按需加载。这个示例使用外部库 `fuse.js` 做模糊搜索。只有在用户于搜索输入框中输入后，该模块才会在客户端加载。

```jsx title="app/page.js"
'use client'

import { useState } from 'react'

const names = ['Tim', 'Joe', 'Bel', 'Lee']

export default function Page() {
  const [results, setResults] = useState()

  return (
    <div>
      <input
        type="text"
        placeholder="Search"
        onChange={async (e) => {
          const { value } = e.currentTarget
          // Dynamically load fuse.js
          const Fuse = (await import('fuse.js')).default
          const fuse = new Fuse(names)

          setResults(fuse.search(value))
        }}
      />
      <pre>Results: {JSON.stringify(results, null, 2)}</pre>
    </div>
  )
}
```

### 添加自定义加载组件

```jsx title="app/page.js"
'use client'

import dynamic from 'next/dynamic'

const WithCustomLoading = dynamic(
  () => import('../components/WithCustomLoading'),
  {
    loading: () => <p>Loading...</p>,
  }
)

export default function Page() {
  return (
    <div>
      {/* The loading component will be rendered while  <WithCustomLoading/> is loading */}
      <WithCustomLoading />
    </div>
  )
}
```

### 在交互时加载

条件渲染的组件会在第一次渲染时加载其代码，例如当用户打开聊天框时。用 `next/dynamic` 加载它，并在 [transition](https://react.dev/reference/react/useTransition) 中更新状态。React 会在组件就绪之前保持当前 UI 显示在屏幕上，而 `isPending` 可以让你标示点击已被响应：

```jsx title="app/page.js"
'use client'

import { useState, useTransition } from 'react'
import dynamic from 'next/dynamic'

const ChatBox = dynamic(() => import('../components/chat-box'))

export default function Page() {
  const [open, setOpen] = useState(false)
  const [isPending, startTransition] = useTransition()

  return (
    <div>
      <button
        disabled={isPending}
        onClick={() => startTransition(() => setOpen(true))}
      >
        {isPending ? 'Opening…' : 'Open chat'}
      </button>
      {open && <ChatBox />}
    </div>
  )
}
```

如果没有 transition，组件上方最近的 `<Suspense>` 边界会在代码加载期间显示其 fallback。

> **Good to know：**
>
> 即使组件上方目前没有边界，也请使用 transition。否则，当用户打开组件时，之后在树中更高层添加的 [`loading.js`](../api-reference/file-conventions/loading.md) 文件或 `<Suspense>` 边界会用其 fallback 替换它所包裹的 UI。

该示例既没有设置 `loading` 也没有设置 `ssr: false`。只要设置了其中任一选项，`next/dynamic` 就会在组件周围渲染自己的 `<Suspense>` 边界，并以 `loading` 作为 fallback。React 会立刻显示该 fallback，并在下一批挂起内容就绪时揭示组件。React 会把这些揭示在时间上错开，以免内容一段段出现，这意味着组件可能比其代码加载完成更晚出现。时序细节请参阅 [Suspense 的注意事项](https://react.dev/reference/react/Suspense#caveats)。

在交互之后才首次渲染的组件不参与服务器渲染，因此不需要 `ssr: false`，即使它依赖的模块在导入时会读取 `window` 或 `document`。如果这个条件在预渲染期间可能为真，组件就会像其他组件一样在服务器上渲染。无论条件如何都要把它排除在服务器渲染之外，请参阅[仅在浏览器中渲染组件](./single-page-applications.md#rendering-components-only-in-the-browser)。

### 在交互前预加载

当组件很可能被打开时，在交互之前就加载它的代码，这样它出现时无需等待。

把组件渲染在隐藏的 [`<Activity>`](https://react.dev/reference/react/Activity) 中。React 会在后台准备隐藏内容，从而加载代码，并在 `mode` 变为 `visible` 时显示该组件：

```jsx title="app/page.js"
'use client'

import { Activity, useState } from 'react'
import dynamic from 'next/dynamic'

const ReplyBox = dynamic(() => import('../components/reply-box'))

export default function Page() {
  const [open, setOpen] = useState(false)

  return (
    <div>
      <button onClick={() => setOpen(true)}>Reply</button>
      <Activity mode={open ? 'visible' : 'hidden'}>
        <ReplyBox />
      </Activity>
    </div>
  )
}
```

无论用户是否打开该组件，代码都会在每次访问时、页面水合后不久下载。

要只在用户表现出意图时才下载代码，可以在他们悬停或聚焦触发元素时开始下载。让预加载和 `next/dynamic` 共用同一个 loader 函数：

```jsx title="app/page.js"
'use client'

import { startTransition, useState } from 'react'
import dynamic from 'next/dynamic'

const loadReplyBox = () => import('../components/reply-box')
const ReplyBox = dynamic(loadReplyBox)

export default function Page() {
  const [open, setOpen] = useState(false)

  return (
    <div>
      <button
        onMouseEnter={loadReplyBox}
        onFocus={loadReplyBox}
        onClick={() => startTransition(() => setOpen(true))}
      >
        Reply
      </button>
      {open && <ReplyBox />}
    </div>
  )
}
```

同一个 loader 也可以在其他时机运行，例如页面加载后不久。可以在 `setTimeout` 中调用它，或在支持该 API 的浏览器中通过 [`requestIdleCallback`](https://developer.mozilla.org/docs/Web/API/Window/requestIdleCallback) 调用。

### 导入命名导出

要动态导入命名导出，可以从 [`import()`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Operators/import) 函数返回的 Promise 中返回它：

```jsx title="components/hello.js"
'use client'

export function Hello() {
  return <p>Hello!</p>
}
```

```jsx title="app/page.js"
import dynamic from 'next/dynamic'

const ClientComponent = dynamic(() =>
  import('../components/hello').then((mod) => mod.Hello)
)
```

## 魔法注释

Next.js 支持 Magic Comments 来控制打包工具如何处理动态导入。这些注释适用于动态 `import()`、`require()`、`require.resolve()`、`new Worker()` 和 `new URL()` 表达式。

> **Good to know：**
>
> Magic Comments 不适用于静态 `import` 语句（`import x from 'y'`）。它们只适用于动态表达式。

### `webpackIgnore` / `turbopackIgnore`

用这些注释跳过对某个动态导入的打包。导入表达式会原样保留在输出中，这对仅在运行时使用的模块很有用：

```js
// Skip bundling - import happens at runtime
const runtime = await import(/* webpackIgnore: true */ 'runtime-module')

// Turbopack-specific variant
const plugin = await import(/* turbopackIgnore: true */ pluginPath)

// Also works with require
const mod = require(/* webpackIgnore: true */ 'runtime-module')
```

### `turbopackOptional`（仅 Turbopack）

当模块可能不存在时，用这个注释抑制构建错误。如果模块缺失，导入在运行时仍会抛出错误：

```js
// No build error if './optional-feature' doesn't exist
// Runtime will throw MODULE_NOT_FOUND if executed
const feature = await import(/* turbopackOptional: true */ './optional-feature')

// Also works with require
const mod = require(/* turbopackOptional: true */ './optional-module')
```

它适用于：

- 可能未安装的条件功能
- 模块可选的插件系统
- 部分文件可能尚不存在的渐进式迁移

> **Good to know：**
>
> 不支持 `webpackOptional`。使用 Turbopack 时请改用 `turbopackOptional`。

### `new URL()` 和 `new Worker()`

Turbopack 会把 `new URL('./file', import.meta.url)` 视为对项目中某个文件的引用。它会把该文件包含进构建输出，并重写 URL 指向它。对于 `new Worker(new URL(...))`，它还会打包 worker 脚本。

要让单个表达式不参与，可以在第一个参数前放置 magic comment。使用 `turbopackIgnore` 时，Turbopack 会原样保留该表达式，因此文件不会包含在输出中，也不会在构建时被检查。使用 `turbopackOptional` 时，无法解析的文件不会导致构建错误。当路径只有在运行时才知道，或文件不属于你的源码时，这很有用：

```js
// Resolved at runtime, the file is not included in the build output
const url = new URL(/* turbopackIgnore: true */ './data.txt', import.meta.url)

// No build error if './maybe-missing.txt' doesn't exist
const optional = new URL(
  /* turbopackOptional: true */ './maybe-missing.txt',
  import.meta.url
)

// The worker script is not bundled
const worker = new Worker(
  /* turbopackIgnore: true */ new URL('./worker.js', import.meta.url)
)
```

在 `new Worker()` 上的注释只作用于该 worker。嵌套的 `new URL()` 仍会把 `./worker.js` 作为资源包含进来，除非它有自己的注释。
