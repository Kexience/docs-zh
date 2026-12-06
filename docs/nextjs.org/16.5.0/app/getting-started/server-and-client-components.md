---
source_url: https://nextjs.org/docs/app/getting-started/server-and-client-components
source_hash: sha256:e3889b78e0f74e6e74899c0fe69c8c794e835b996ba290f90c4e1c1378fd26f5
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 服务器组件与客户端组件

默认情况下，布局和页面是[服务器组件](https://react.dev/reference/rsc/server-components)，它让你可以在服务器上获取数据并渲染部分 UI，可选择缓存结果，然后将其流式发送到客户端。当你需要交互性或浏览器 API 时，可以使用[客户端组件](https://react.dev/reference/rsc/use-client)来叠加功能。

本页说明服务器组件与客户端组件在 Next.js 中的工作方式以及何时使用它们，并附示例展示如何在应用中组合使用它们。

> **Good to know:**
>
> 关于每种组件类型在哪里运行以及边界如何工作的说明，参见[服务器与客户端边界](../guides/server-and-client-boundary.md)。

## 何时使用服务器组件与客户端组件？

客户端和服务器环境的能力不同。服务器组件与客户端组件让你根据用例在各自环境中运行逻辑。

在需要以下内容时使用**客户端组件**：

- [状态](https://react.dev/learn/managing-state)和[事件处理器](https://react.dev/learn/responding-to-events)。例如 `onClick`、`onChange`。
- [生命周期逻辑](https://react.dev/learn/lifecycle-of-reactive-effects)。例如 `useEffect`。
- 仅浏览器可用的 API。例如 `localStorage`、`window`、`navigator.geolocation` 等。
- [自定义 Hook](https://react.dev/learn/reusing-logic-with-custom-hooks)。

在需要以下内容时使用**服务器组件**：

- 从靠近数据源的数据库或 API 获取数据。
- 使用 API key、token 和其他机密，而不将它们暴露给客户端。
- 减少发送到浏览器的 JavaScript 数量。
- 改善[首次内容绘制（FCP）](https://web.dev/fcp/)，并向客户端逐步流式发送内容。

例如，`<Page>` 组件是一个服务器组件，它获取关于文章的数据，并将其作为 props 传给处理客户端交互的 `<LikeButton>`。

**TypeScript**

```tsx highlight={1,17} title="app/[id]/page.tsx" 
import LikeButton from '@/app/ui/like-button'
import { getPost } from '@/lib/data'

export default async function Page({
  params,
}: {
  params: Promise<{ id: string }>
}) {
  const { id } = await params
  const post = await getPost(id)

  return (
    <div>
      <main>
        <h1>{post.title}</h1>
        {/* ... */}
        <LikeButton likes={post.likes} />
      </main>
    </div>
  )
}
```

```tsx highlight={1} title="app/ui/like-button.tsx" 
'use client'

import { useState } from 'react'

export default function LikeButton({ likes }: { likes: number }) {
  // ...
}
```

**JavaScript**

```jsx highlight={1,13} title="app/[id]/page.js" 
import LikeButton from '@/app/ui/like-button'
import { getPost } from '@/lib/data'

export default async function Page({ params }) {
  const { id } = await params
  const post = await getPost(id)

  return (
    <div>
      <main>
        <h1>{post.title}</h1>
        {/* ... */}
        <LikeButton likes={post.likes} />
      </main>
    </div>
  )
}
```

```jsx highlight={1} title="app/ui/like-button.js" 
'use client'

import { useState } from 'react'

export default function LikeButton({ likes }) {
  // ...
}
```

## 服务器组件与客户端组件在 Next.js 中如何工作？

### 在服务器上

在服务器上，Next.js 使用 React 的 API 来编排渲染。渲染工作按各个路由段（[布局与页面](./layouts-and-pages.md)）拆分成块，包括[并行路由插槽](../api-reference/file-conventions/parallel-routes.md)，无论它们是否被展示：

- **服务器组件**被渲染成一种特殊的数据格式，称为 React 服务器组件负载（RSC Payload）。
- **客户端组件**和 RSC Payload 被用于[预渲染](../glossary.md#prerendering) HTML。

> **什么是 React 服务器组件负载（RSC）？**
>
> RSC Payload 是已渲染的 React 服务器组件树的紧凑序列化表示。React 在客户端使用它来更新浏览器的 DOM。RSC Payload 包含：
>
> - 服务器组件的渲染结果
> - 客户端组件应渲染位置的占位符及其 JavaScript 文件的引用
> - 从服务器组件传递给客户端组件的任何 props

### 在客户端（首次加载）

然后，在客户端：

1. **HTML** 用于立即向用户展示路由的快速非交互预览。
2. **RSC Payload** 用于协调客户端组件树和服务器组件树。
3. **JavaScript** 用于水合客户端组件，使应用具备交互性。

> **什么是水合？**
>
> 水合是 React 将[事件处理器](https://react.dev/learn/responding-to-events)附加到 DOM 上的过程，目的是让静态 HTML 变得可交互。

### 后续导航

在后续导航中：

- **RSC Payload** 会被预取并缓存，以实现即时导航。
- **客户端组件**完全在客户端渲染，不使用服务器渲染的 HTML。

## 示例

### 使用客户端组件

你可以在文件顶部、导入语句之上添加 [`"use client"`](https://react.dev/reference/rsc/use-client) 指令来创建客户端组件。

**TypeScript**

```tsx highlight={1} title="app/ui/counter.tsx" 
'use client'

import { useState } from 'react'

export default function Counter() {
  const [count, setCount] = useState(0)

  return (
    <div>
      <p>{count} likes</p>
      <button onClick={() => setCount(count + 1)}>Click me</button>
    </div>
  )
}
```

**JavaScript**

```jsx highlight={1} title="app/ui/counter.js" 
'use client'

import { useState } from 'react'

export default function Counter() {
  const [count, setCount] = useState(0)

  return (
    <div>
      <p>{count} likes</p>
      <button onClick={() => setCount(count + 1)}>Click me</button>
    </div>
  )
}
```

`"use client"` 用于声明服务器模块图与客户端模块图（树）之间的**边界**。

一旦文件被标记为 `"use client"`，**它的所有导入以及它直接渲染的组件都会被包含进客户端包**。这意味着你不需要为每个打算用于客户端的组件都添加该指令。

此行为适用于属于客户端组件[模块图](../glossary.md#module-graph)的组件，其中包括它导入的模块和它直接渲染的组件。它不适用于作为 children 或其他 props 传入的服务器组件。那些组件不会被导入到客户端组件的模块图中，而是在服务器上渲染，并作为渲染结果传递给客户端组件。

关于如何组合服务器组件与客户端组件，参见[交织服务器组件与客户端组件](./server-and-client-components.md#interleaving-server-and-client-components)。

### 减小 JS 包体积

要减小客户端 JavaScript 包的体积，请在定义交互组件的文件顶部添加 `'use client'`，而不是将 UI 的大部分标记为客户端组件。

例如，`<Layout>` 组件包含徽标和导航链接等大多为静态的元素，但也包含一个交互式搜索栏。`<Search />` 需要是客户端组件，而布局的其余部分可以保持为服务器组件。

**TypeScript**

```tsx highlight={12} title="app/layout.tsx" 
// Client Component
import Search from './search'
// Server Component
import Logo from './logo'

// Layout is a Server Component by default
export default function Layout({ children }: { children: React.ReactNode }) {
  return (
    <>
      <nav>
        <Logo />
        <Search />
      </nav>
      <main>{children}</main>
    </>
  )
}
```

```tsx highlight={1} title="app/ui/search.tsx" 
'use client'

export default function Search() {
  // ...
}
```

**JavaScript**

```jsx highlight={12} title="app/layout.js" 
// Client Component
import Search from './search'
// Server Component
import Logo from './logo'

// Layout is a Server Component by default
export default function Layout({ children }) {
  return (
    <>
      <nav>
        <Logo />
        <Search />
      </nav>
      <main>{children}</main>
    </>
  )
}
```

```jsx highlight={1} title="app/ui/search.js" 
'use client'

export default function Search() {
  // ...
}
```

### 从服务器组件向客户端组件传递数据

你可以使用 props 将数据从服务器组件传递给客户端组件。

**TypeScript**

```tsx highlight={1,12} title="app/[id]/page.tsx" 
import LikeButton from '@/app/ui/like-button'
import { getPost } from '@/lib/data'

export default async function Page({
  params,
}: {
  params: Promise<{ id: string }>
}) {
  const { id } = await params
  const post = await getPost(id)

  return <LikeButton likes={post.likes} />
}
```

```tsx highlight={1} title="app/ui/like-button.tsx" 
'use client'

export default function LikeButton({ likes }: { likes: number }) {
  // ...
}
```

**JavaScript**

```jsx highlight={1,8} title="app/[id]/page.js" 
import LikeButton from '@/app/ui/like-button'
import { getPost } from '@/lib/data'

export default async function Page({ params }) {
  const { id } = await params
  const post = await getPost(id)

  return <LikeButton likes={post.likes} />
}
```

```jsx highlight={1} title="app/ui/like-button.js" 
'use client'

export default function LikeButton({ likes }) {
  // ...
}
```

props 会被序列化进 [RSC Payload](../glossary.md#rsc-payload)，在首次加载时内联到页面的 HTML 中，并在客户端导航时获取。只把客户端组件用到的字段传给它，比如本例中的 `post.likes`，而不是整个 `post` 对象。

或者，你可以使用 [`use` API](https://react.dev/reference/react/use)将数据从服务器组件流式发送到客户端组件。参见[示例](./fetching-data.md#streaming-data-with-the-use-api)。

> **Good to know:**
>
> 传给客户端组件的 props 需要能被 React [序列化](https://react.dev/reference/react/use-server#serializable-parameters-and-return-values)。

### 交织服务器组件与客户端组件

你可以将服务器组件作为 prop 传给客户端组件。这让你可以在客户端组件中视觉上嵌套服务器渲染的 UI。

常见的模式是使用 `children` 在 `<ClientComponent>` 中创建一个*插槽*。例如，一个在服务器上获取数据的 `<Cart>` 组件，位于一个使用客户端状态切换可见性的 `<Modal>` 组件内部。

**TypeScript**

```tsx title="app/ui/modal.tsx" 
'use client'

export default function Modal({ children }: { children: React.ReactNode }) {
  return <div>{children}</div>
}
```

**JavaScript**

```jsx title="app/ui/modal.js" 
'use client'

export default function Modal({ children }) {
  return <div>{children}</div>
}
```

然后，在父级服务器组件（例如 `<Page>`）中，你可以将 `<Cart>` 作为 `<Modal>` 的子级传入：

**TypeScript**

```tsx highlight={7} title="app/page.tsx" 
import Modal from './ui/modal'
import Cart from './ui/cart'

export default function Page() {
  return (
    <Modal>
      <Cart />
    </Modal>
  )
}
```

**JavaScript**

```jsx highlight={7} title="app/page.js" 
import Modal from './ui/modal'
import Cart from './ui/cart'

export default function Page() {
  return (
    <Modal>
      <Cart />
    </Modal>
  )
}
```

在这种模式中，服务器组件会提前在服务器上渲染，即使它们是作为 props 传给客户端组件的。React 服务器组件负载包含这些服务器组件的渲染结果，以及客户端组件应渲染位置的占位符和其 JavaScript 文件的引用。

### Context 提供者

[React context](https://react.dev/learn/passing-data-deeply-with-context)常用于共享全局状态，例如当前主题。然而，服务器组件不支持 React context。

要使用 context，请创建一个接受 `children` 的客户端组件：

**TypeScript**

```tsx title="app/theme-provider.tsx" 
'use client'

import { createContext } from 'react'

export const ThemeContext = createContext({})

export default function ThemeProvider({
  children,
}: {
  children: React.ReactNode
}) {
  return <ThemeContext.Provider value="dark">{children}</ThemeContext.Provider>
}
```

**JavaScript**

```jsx title="app/theme-provider.js" 
'use client'

import { createContext } from 'react'

export const ThemeContext = createContext({})

export default function ThemeProvider({ children }) {
  return <ThemeContext.Provider value="dark">{children}</ThemeContext.Provider>
}
```

然后，将它导入到服务器组件（例如 `layout`）中：

**TypeScript**

```tsx title="app/layout.tsx" 
import ThemeProvider from './theme-provider'

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html>
      <body>
        <ThemeProvider>{children}</ThemeProvider>
      </body>
    </html>
  )
}
```

**JavaScript**

```jsx title="app/layout.js" 
import ThemeProvider from './theme-provider'

export default function RootLayout({ children }) {
  return (
    <html>
      <body>
        <ThemeProvider>{children}</ThemeProvider>
      </body>
    </html>
  )
}
```

现在你的服务器组件就能直接渲染你的提供者，应用中所有其他客户端组件都能消费这个 context。

> **Good to know:**
>
> 你应该尽可能在树中更深的位置渲染提供者——注意 `ThemeProvider` 只包裹 `{children}` 而不是整个 `<html>` 文档。这让 Next.js 更容易优化服务器组件中的静态部分。

要通过 context 传递服务器获取的数据，并在客户端组件中用 `use()` 读取，参见[在 Context 提供者中使用 React 的 `use`](../guides/single-page-applications.md#using-reacts-use-within-a-context-provider)。

### 第三方组件

当使用依赖仅客户端功能的第三方组件时，你可以将它包装在客户端组件中以确保它按预期工作。

例如，可以从 `acme-carousel` 包中导入 `<Carousel />`。该组件使用 `useState`，但定义它的模块还没有 `"use client"` 指令。

如果你在客户端组件中使用 `<Carousel />`，它会按预期工作：

**TypeScript**

```tsx title="app/gallery.tsx" 
'use client'

import { useState } from 'react'
import { Carousel } from 'acme-carousel'

export default function Gallery() {
  const [isOpen, setIsOpen] = useState(false)

  return (
    <div>
      <button onClick={() => setIsOpen(true)}>View pictures</button>
      {/* Works, since Carousel is used within a Client Component */}
      {isOpen && <Carousel />}
    </div>
  )
}
```

**JavaScript**

```jsx title="app/gallery.js" 
'use client'

import { useState } from 'react'
import { Carousel } from 'acme-carousel'

export default function Gallery() {
  const [isOpen, setIsOpen] = useState(false)

  return (
    <div>
      <button onClick={() => setIsOpen(true)}>View pictures</button>
      {/*  Works, since Carousel is used within a Client Component */}
      {isOpen && <Carousel />}
    </div>
  )
}
```

然而，如果你尝试直接在服务器组件中使用它，就会看到错误。这是因为 Next.js 不知道 `<Carousel />` 使用了仅客户端功能。

要解决这个问题，你可以将依赖仅客户端功能的第三方组件包装在你自己的客户端组件中：

**TypeScript**

```tsx title="app/carousel.tsx" 
'use client'

import { Carousel } from 'acme-carousel'

export default Carousel
```

**JavaScript**

```jsx title="app/carousel.js" 
'use client'

import { Carousel } from 'acme-carousel'

export default Carousel
```

现在，你可以直接在服务器组件中使用 `<Carousel />`：

**TypeScript**

```tsx title="app/page.tsx" 
import Carousel from './carousel'

export default function Page() {
  return (
    <div>
      <p>View pictures</p>
      {/*  Works, since Carousel is a Client Component */}
      <Carousel />
    </div>
  )
}
```

**JavaScript**

```jsx title="app/page.js" 
import Carousel from './carousel'

export default function Page() {
  return (
    <div>
      <p>View pictures</p>
      {/*  Works, since Carousel is a Client Component */}
      <Carousel />
    </div>
  )
}
```

> **给库作者的建议**
>
> 如果你在构建组件库，请为依赖仅客户端功能的入口点添加 `"use client"` 指令。这样你的用户就可以将组件导入服务器组件，而无需创建包装器。
>
> 值得注意的是，某些打包器可能会移除 `"use client"` 指令。你可以在 [React Wrap Balancer](https://github.com/shuding/react-wrap-balancer/blob/main/tsup.config.ts#L10-L13) 和 [Vercel Analytics](https://github.com/vercel/analytics/blob/main/packages/web/tsup.config.js#L26-L30) 仓库中找到如何配置 esbuild 以包含 `"use client"` 指令的示例。

### 防止环境污染

JavaScript 模块可以在服务器组件模块与客户端组件模块之间共享。这意味着有可能意外地将仅服务器端的代码导入到客户端。例如，考虑以下函数：

**TypeScript**

```ts title="lib/data.ts" 
export async function getData() {
  const res = await fetch('https://external-service.com/data', {
    headers: {
      authorization: process.env.API_KEY,
    },
  })

  return res.json()
}
```

**JavaScript**

```js title="lib/data.js" 
export async function getData() {
  const res = await fetch('https://external-service.com/data', {
    headers: {
      authorization: process.env.API_KEY,
    },
  })

  return res.json()
}
```

该函数包含一个绝不应暴露给客户端的 `API_KEY`。

在 Next.js 中，只有以 `NEXT_PUBLIC_` 为前缀的环境变量会被包含进客户端包。如果变量没有该前缀，Next.js 会用空字符串替换它们。

结果就是，即使 `getData()` 可以被导入并在客户端执行，它也不会按预期工作。

为防止在客户端组件中被意外使用，你可以使用 [`server-only` 包](https://www.npmjs.com/package/server-only)。

然后，将该包导入到包含仅服务器端代码的文件中：

```js title="lib/data.js"
import 'server-only'

export async function getData() {
  const res = await fetch('https://external-service.com/data', {
    headers: {
      authorization: process.env.API_KEY,
    },
  })

  return res.json()
}
```

现在，如果你尝试将该模块导入客户端组件，就会在构建时出错。

对应的 [`client-only` 包](https://www.npmjs.com/package/client-only)可用于标记包含仅客户端逻辑（例如访问 `window` 对象的代码）的模块。

在 Next.js 中，安装 `server-only` 或 `client-only` 是**可选的**。不过，如果你的代码检查规则会将多余依赖标记为问题，你可以安装它们以避免此类问题。

**npm**

```bash
npm install server-only
```

**yarn**

```bash
yarn add server-only
```

**pnpm**

```bash
pnpm add server-only
```

**bun**

```bash
bun add server-only
```

Next.js 在内部处理 `server-only` 和 `client-only` 的导入，以便在模块被用在错误环境时提供更清晰的错误信息。Next.js 不会使用来自 NPM 的这些包的内容。

Next.js 还为 `server-only` 和 `client-only` 提供了自己的类型声明，适用于启用了 [`noUncheckedSideEffectImports`](https://www.typescriptlang.org/tsconfig/#noUncheckedSideEffectImports) 的 TypeScript 配置。

## 后续步骤

进一步了解本页提到的 API。

- [use client](../api-reference/directives/use-client.md)：了解如何使用 use client 指令在客户端渲染组件。
- [服务器与客户端边界](../guides/server-and-client-boundary.md)：了解服务器组件与客户端组件在 App Router 中运行的位置，以及它们之间的边界如何工作。
