---
source_url: https://nextjs.org/docs/app/guides/server-and-client-boundary
source_hash: sha256:ddb1e4bf5fc73b600577bf3f32c77e273245edf3978c24637d1ba1460b47620b
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 服务器与客户端边界

React 服务器组件（RSC）把组件树拆分到服务器和客户端两个模块图中。这条边界决定了组件代码在哪里运行，以及该代码是否会发送到浏览器。RSC 把服务器组件完全保留在服务器上，并为交互式 UI 保留客户端组件。两者可以组合在同一棵树中，由服务器渲染成 [RSC Payload](../glossary.md#rsc-payload)——一种描述 UI 的序列化数据，其中携带了对树内客户端组件的引用。

在 RSC 之前，React 组件遵循的是 RSC 现在称为客户端组件模型的那套方式。React 可以在服务器上把这些组件渲染成 HTML，但同一份代码也会发送到浏览器，用来[水合](https://react.dev/reference/react-dom/client/hydrateRoot#hydrating-server-rendered-html)那段 HTML。水合让初始 HTML 具备交互性，并要求组件在服务器和浏览器上产出匹配的输出。完全在客户端渲染的应用则可以改为从空外壳开始，在浏览器中挂载组件树。

```txt
Server Component
├─ Server Component
└─ Client Component
   └─ Client Component
```

每个组件的模块属于服务器[模块图](../glossary.md#module-graph)、客户端模块图，或同时属于两者。对于两个图都会用到的模块，Next.js 会针对各自环境分别编译。

在渲染期间，服务器图产生对客户端组件的引用，并序列化传给它们的 props。客户端图不导入服务器图。客户端图通过 RSC Payload 接收这些引用和序列化后的 props。

## 渲染环境

组件名称暗示服务器与浏览器之间有干净的分工，但渲染在两个地方都会发生。在服务器上，服务器组件树产生 RSC Payload。Next.js 使用该 payload 和客户端组件，在构建时或处理请求时渲染 HTML。

在决定一个组件在哪里运行时，既要考虑它的服务器渲染，也要考虑它的代码是否在浏览器中运行：

|                      | 在服务器上 | 在浏览器中 |
| -------------------- | ------------- | -------------- |
| **服务器组件** | 是         | 否         |
| **客户端组件** | 是         | 是         |

"Client"一词表示客户端组件除服务器渲染之外，也会在浏览器中运行。

在直接访问时，下面的客户端组件会在服务器上渲染，并在水合期间在浏览器中再次渲染。它的日志会出现在终端和浏览器控制台中。在客户端导航时，服务器发送 RSC Payload，组件在浏览器中渲染，没有服务端渲染的 HTML。

**TypeScript**

```tsx title="app/hello.tsx" 
'use client'

export default function Hello() {
  console.log('Hello rendered') // on a direct visit: server, then browser
  return <p>Hello</p>
}
```

**JavaScript**

```jsx title="app/hello.js" 
'use client'

export default function Hello() {
  console.log('Hello rendered') // on a direct visit: server, then browser
  return <p>Hello</p>
}
```

在服务器上渲染客户端组件会产出 HTML，但该组件仍然是客户端组件。

把客户端组件渲染为 HTML 早于 RSC。取决于路由，Next.js 可以生成或重新生成 HTML：

- 在构建时通过[静态站点生成（SSG）](../glossary.md#prerendering)。
- 在构建之后通过[增量静态再生成（ISR）](../glossary.md#incremental-static-regeneration-isr)。
- 每次请求时通过服务端渲染（SSR）。

RSC 是一个独立的过程，它把服务器组件代码保留在服务器上，并输出 RSC Payload 而不是发送该代码。"Server-rendered"描述的是 Next.js 如何产出 HTML。"服务器组件"描述的是组件代码在哪里运行，以及该代码是否会发送到浏览器。

> **服务器组件与 SEO**
>
> 只读取 HTML 的爬虫看到的是第一个响应，不会运行你的任何 JavaScript。服务器组件和客户端组件都会为那个响应贡献 HTML。
>
> SEO 取决于服务器渲染是否触及内容。被用户交互或事件门控的内容不会出现在不运行 JavaScript 的爬虫所能获得的 HTML 中。

关于组件何时渲染（构建时还是每次请求，静态还是动态）的细节，请参阅[渲染哲学](./rendering-philosophy.md)。

## 数据如何进入组件树

在 RSC 之前，Next.js 应用通常用 `getStaticProps` 或 `getServerSideProps` 之类的函数收集服务器数据，然后把它作为 props 传给组件树。数据获取发生在树渲染之前。树接收数据，而不是在渲染期间获取数据。

```txt
Data
  ↓
Loader or API
  ↓
Props
  ↓
Component tree
```

由于服务器组件只在服务器上运行，它可以访问数据库、文件系统、内部服务或密钥等资源。组件在自己的渲染过程中读取这些资源，无需先通过一个 API 路由把数据暴露给客户端。

**TypeScript**

```tsx title="app/page.tsx" 
import { PostList } from '@/app/ui/post-list'
import { getPosts } from '@/lib/data'

export default async function Page() {
  const posts = await getPosts() // runs on the server, during render
  return <PostList posts={posts} />
}
```

**JavaScript**

```jsx title="app/page.js" 
import { PostList } from '@/app/ui/post-list'
import { getPosts } from '@/lib/data'

export default async function Page() {
  const posts = await getPosts() // runs on the server, during render
  return <PostList posts={posts} />
}
```

有了 RSC，服务器组件可以在渲染的同时获取数据。不需要单独的数据加载步骤把初始 props 传给组件树。

> **Good to know:**
>
> 由于服务器组件可以直接读取密钥和仅限服务器的数据，把什么传给客户端组件需要慎重考虑。
>
> Props 会被序列化并发送到浏览器。请参阅[数据安全](./data-security.md#passing-data-from-server-to-client)。

服务器组件不必等所有数据就绪才返回 UI。要把服务器获取的数据流式传入客户端组件，请在服务器组件中发起请求，并把待处理的 promise 作为 prop 传入。

客户端组件用 [`use`](https://react.dev/reference/react/use#streaming-data-from-server-to-client) 把该 promise 作为资源读取。promise 处于待处理状态时，最近的 [Suspense](../glossary.md#suspense-boundary) 边界会显示其回退内容。promise 解析后客户端组件就会渲染。

由于请求在客户端运行之前就已开始，客户端组件无需在挂载后再获取相同数据。当所请求的数据依赖仅限客户端的状态或用户交互时，你仍然可能需要在浏览器中发起获取。

相同的 `fetch` 请求会[在服务器渲染期间被记忆化](../api-reference/functions/fetch.md#memoization)。借助 [Cache Components](../getting-started/caching.md)，你可以缓存一个数据函数或组件，并独立于页面其余部分重新验证该条目。实现模式请参阅[数据获取](../getting-started/fetching-data.md)。

## 状态与交互性

服务器组件的代码永远不会到达浏览器。当 Next.js 渲染该路由时（例如导航、刷新或重新验证之后），组件可以再次渲染。

客户端组件的代码确实会到达浏览器。React 在首次加载时水合该组件，客户端侧的更新可以在浏览器中重新渲染它。

> **Good to know:**
>
> 在首次加载时，RSC Payload 随 HTML 一起下发。
>
> 直接修改服务器组件的 DOM 节点会使 DOM 与 React 的组件树失去同步。
>
> 要更新服务器组件的输出，请在服务器上再次渲染该组件。当浏览器收到新的 RSC Payload 时，React 会协调组件树并更新 DOM。请参阅[流式渲染](./streaming.md#the-component-payload)。

`useState`、`useEffect` 和事件处理器需要能在浏览器中运行并响应更新的代码。服务器组件代码永远不会到达浏览器，因此无法使用这些客户端 API。

内置的浏览器与 HTML 行为可以在没有客户端组件的情况下提供交互性。例如：

- `<details>` 元素可以展开和收起。
- `<form>` 可以通过传给其 `action` prop 的[服务器函数](./server-actions.md)提交。
- `<video controls>` 元素可以播放和暂停。

当行为需要随时间变化的浏览器状态时（例如受控输入、实时筛选或拖拽手柄），请使用客户端组件。当浏览器已提供所有必需行为时，按钮或表单不需要客户端组件。

关于每种环境中实际应放什么的实用清单，请参阅[何时使用服务器组件和客户端组件](../getting-started/server-and-client-components.md#when-to-use-server-and-client-components)。

## 跨越边界

在文件顶部、任何导入之前添加 [`'use client'`](../api-reference/directives/use-client.md) 指令，即可把模块标记为客户端入口点。该指令在模块图中划出一条边界，有两条规则决定什么可以跨越它：

- **代码**通过导入跨越。客户端组件导入的任何内容都会被打进[客户端打包产物](../glossary.md#client-bundles)。
- **数据**通过 props 跨越，并且必须[可序列化](../getting-started/server-and-client-components.md#passing-data-from-server-to-client-components)，因此事件处理器之类的函数无法跨越。

> **Good to know:**
>
> 把函数作为 prop 从服务器组件传给客户端组件会抛错。像 `onClick` 这样的事件处理器无法跨越。标记了 `'use server'` 的[服务器函数](./server-actions.md)会以引用的形式跨越。
>
> 服务器函数无法通过类型与普通函数区分。当客户端组件的函数类型 prop 名为 `action` 或以 `Action` 结尾时，TypeScript 插件会允许它。插件会标记其他函数类型的 props。

已渲染的 React 元素可以跨越边界，因为它是可序列化的数据。把渲染输出作为 `children` 传入，可以让服务器组件嵌套在客户端组件内部，而无需把服务器组件的代码导入客户端图。

**TypeScript**

```tsx title="app/page.tsx" 
import { Cart } from '@/app/ui/cart'
import { Modal } from '@/app/ui/modal'

// Page and Cart are Server Components. Modal is a Client Component
export default function Page() {
  return (
    <Modal title={<div>Your cart</div>}>
      <Cart />
    </Modal>
  )
}
```

**JavaScript**

```jsx title="app/page.js" 
import { Cart } from '@/app/ui/cart'
import { Modal } from '@/app/ui/modal'

// Page and Cart are Server Components. Modal is a Client Component
export default function Page() {
  return (
    <Modal title={<div>Your cart</div>}>
      <Cart />
    </Modal>
  )
}
```

`children` prop 的行为与任何其他 prop 一样。`Modal` 以序列化后的 React 元素接收 `title` 和 `children`，然后在其实现定义的位置渲染它们。

**TypeScript**

```tsx title="app/ui/modal.tsx" 
'use client'

import { useState, type ReactNode } from 'react'

export function Modal({
  title,
  children,
}: {
  title: ReactNode
  children: ReactNode
}) {
  const [open, setOpen] = useState(true)
  if (!open) return null

  return (
    <div role="dialog">
      <header>
        {title}
        <button onClick={() => setOpen(false)}>Close</button>
      </header>
      {children}
    </div>
  )
}
```

**JavaScript**

```jsx title="app/ui/modal.js" 
'use client'

import { useState } from 'react'

export function Modal({ title, children }) {
  const [open, setOpen] = useState(true)
  if (!open) return null

  return (
    <div role="dialog">
      <header>
        {title}
        <button onClick={() => setOpen(false)}>Close</button>
      </header>
      {children}
    </div>
  )
}
```

这里 `Cart` 在服务器上运行，而 `Modal` 只能看到它的输出，永远看不到它的代码。

**所有者与父级**

在这个示例中，`Page` 展示了 React 保持区分的两个角色：

- **所有者**是源码中包含某个子元素 JSX 的组件。`Page` 是 `Modal` 和 `Cart` 的所有者。
- **父级**是在渲染树中直接包含该子元素的组件。`Modal` 是 `Cart` 的父级。

由于 `Cart` 的所有者是服务器组件，`Cart` 在服务器上渲染。`Modal` 只是父级，因此 `Modal` 接收到的是 `Cart` 的输出用于放置，而不是其代码用于执行。这种分离让客户端组件可以显示它从未导入过的服务器组件。

**跨越边界的复合组件**

复合组件可以把子组件作为静态属性暴露，例如 `Menu.Item` 或 `Tabs.Panel`。当所有部分都是服务器组件或都是客户端组件时，这种模式在单个图内有效。

当静态成员跨越边界时，这种模式就会失效。导入客户端组件的服务器组件收到的是客户端引用而不是该函数。结果 `Menu.Item` 为 `undefined`，React 会抛出 "Element type is invalid."

请从另一个客户端组件中使用复合客户端组件。要从服务器组件中使用它的各个部分，请把它们作为具名导出而不是静态属性暴露。

你只需在客户端子树的入口处使用 `'use client'`，而不必在该子树内的每个文件上都加。从该入口导入的每个模块都会成为客户端模块图的一部分。

要让一个共享组件保持原样，可以创建一个导入它的客户端组件包装器，并把指令放在该包装器上。包装器让共享模块保持不变，并把边界放在更靠近应用代码的位置。它也避免了给每个调用 `useState` 或 `useEffect` 的共享组件都加上该指令。

如果客户端代码在没有边界的情况下进入服务器图，编译器会指出你需要加指令的位置。

更多模式请参阅[交错使用服务器组件和客户端组件](../getting-started/server-and-client-components.md#interleaving-server-and-client-components)。

Next.js 中使用的其他指令请参阅[指令](../api-reference/directives.md)文档。

## 后续步骤

了解如何应用这个模型，以及边界在哪里定义。

- [服务器组件与客户端组件](../getting-started/server-and-client-components.md)：了解如何使用 React 服务器组件和客户端组件在服务器或客户端渲染应用的部分内容。
- [use client](../api-reference/directives/use-client.md)：了解如何使用 use client 指令在客户端渲染组件。
- [数据获取](../getting-started/fetching-data.md)：了解如何获取数据并流式输出依赖数据的内容。
- [渲染哲学](./rendering-philosophy.md)：了解 Next.js 如何在组件层面把静态与动态渲染视为一段光谱，以及这对部署意味着什么。
