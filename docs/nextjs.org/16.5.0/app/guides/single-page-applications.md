---
source_url: https://nextjs.org/docs/app/guides/single-page-applications
source_hash: sha256:400dda29f5d518ffac3837976b2216dc1afda9807a5b7edff4f7469bd60724fa
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何使用 Next.js 构建单页应用

构建具备客户端导航和数据获取的单页应用（SPA）。Next.js 支持在同一个应用中同时使用客户端和服务端模式，已有的 SPA 也能在不完全重写的情况下迁移过来。

## 什么是单页应用？

SPA 的定义各有不同。我们把"严格 SPA"定义为：

- **客户端渲染（CSR）**：应用由一个 HTML 文件提供（例如 `index.html`）。每条路由、每次页面过渡和每次数据获取都由浏览器中的 JavaScript 处理。
- **没有整页重新加载**：客户端 JavaScript 不去为每条路由请求新文档，而是操作当前页面的 DOM 并按需获取数据。

严格 SPA 往往需要先加载大量 JavaScript 页面才能具备交互性。此外，客户端数据瀑布流也难以管理。用 Next.js 构建 SPA 可以解决这些问题。

## 为什么用 Next.js 构建 SPA？

Next.js 可以自动对你的 JavaScript 打包产物做代码分割，并生成多个 HTML 入口点指向不同路由。这避免了在客户端加载不必要的 JavaScript 代码，减小打包体积并加快页面加载。

[`next/link`](../api-reference/components/link.md) 组件会自动[预取](../api-reference/components/link.md#prefetch)路由，让你拥有严格 SPA 那种快速的页面过渡，同时还能把应用路由状态持久化到 URL，便于链接和分享。

Next.js 可以从一个静态站点、甚至一个完全在客户端渲染的严格 SPA 起步。如果项目发展壮大，你可以按需逐步添加更多服务端特性（例如 [React 服务器组件](../getting-started/server-and-client-components.md)、[服务器操作](./server-actions.md)等）。

## 构建常见的 SPA 模式

以下示例涵盖用 Next.js 构建 SPA 的常见模式。配套的[演示](https://next-spa-patterns.labs.vercel.dev)（[源码](https://github.com/nextjs/next-spa-patterns)）展示了每个模式的实际效果。

### 在 Context Provider 中使用 React 的 `use`

你可以使用 React 的 [`use` API](https://react.dev/reference/react/use) 把数据从服务器流式传入客户端组件。在服务器组件（父级或布局）中获取数据，并把 Promise 向下传递。客户端组件用 `use()` 解包它，因为它在渲染期间无法 `await`。

在服务器上、应用其余部分渲染之前就发起请求，可以让响应立即流式输出，并避免客户端侧的请求瀑布流。

你可以把单个 Promise 作为 prop 传入并用 `use()` 解包，也可以把它与 React context provider 配合，让任何客户端组件都能通过自定义 hook 读取该值。

当客户端组件需要聚焦重新验证、轮询、数据变更或请求去重时，请使用 SWR 或 TanStack Query 之类的库。关于直接浏览器获取、从服务器组件提供初始数据，以及协调库缓存与 Next.js 服务器和客户端缓存，请参阅[客户端数据获取](./client-side-data-fetching.md)。

在服务器组件（这里是根布局）中发起请求但不等待它，并把 Promise 传给 provider：

**TypeScript**

```tsx title="app/layout.tsx" 
import { UserProvider } from './user-provider'
import { getUser } from './user' // some server-side function

export default function RootLayout({ children }: LayoutProps<'/'>) {
  let userPromise = getUser() // do NOT await

  return (
    <html lang="en">
      <body>
        <UserProvider userPromise={userPromise}>{children}</UserProvider>
      </body>
    </html>
  )
}
```

**JavaScript**

```jsx title="app/layout.js" 
import { UserProvider } from './user-provider'
import { getUser } from './user' // some server-side function

export default function RootLayout({ children }) {
  let userPromise = getUser() // do NOT await

  return (
    <html lang="en">
      <body>
        <UserProvider userPromise={userPromise}>{children}</UserProvider>
      </body>
    </html>
  )
}
```

> **Good to know:**
>
> 重新获取设置在树较高位置的 Promise 会重新执行设置它的服务器组件，所以对于只有部分应用需要的数据，请把 provider 放在该子树上，而不是根布局。请参阅 React 的[从 context 读取 Promise 的注意事项](https://react.dev/reference/react/use#reading-a-promise-from-context)。

如果多个组件在一次请求中读取相同数据，请用 React 的 [`cache`](https://react.dev/reference/react/cache) 包裹 `getUser`，让它们共享同一次调用。关于这种模式的更多内容，请参阅[用 `React.cache` 复用数据](../getting-started/fetching-data.md#reusing-data-with-reactcache)。

provider 通过 context 转发该 Promise：

**TypeScript**

```tsx title="app/user-provider.tsx" 
'use client'

import { createContext, useContext } from 'react'

type User = { id: string; name: string }

const UserContext = createContext<Promise<User> | null>(null)

export function useUser() {
  const userPromise = useContext(UserContext)
  if (!userPromise) {
    throw new Error('useUser must be used within a UserProvider')
  }
  return userPromise
}

export function UserProvider({
  children,
  userPromise,
}: {
  children: React.ReactNode
  userPromise: Promise<User>
}) {
  return (
    <UserContext.Provider value={userPromise}>{children}</UserContext.Provider>
  )
}
```

**JavaScript**

```jsx title="app/user-provider.js" 
'use client'

import { createContext, useContext } from 'react'

const UserContext = createContext(null)

export function useUser() {
  const userPromise = useContext(UserContext)
  if (!userPromise) {
    throw new Error('useUser must be used within a UserProvider')
  }
  return userPromise
}

export function UserProvider({ children, userPromise }) {
  return (
    <UserContext.Provider value={userPromise}>{children}</UserContext.Provider>
  )
}
```

最后，在任何客户端组件中调用 `useUser()` hook 并用 `use()` 解包 Promise，这会让组件挂起直到数据就绪：

**TypeScript**

```tsx title="app/profile.tsx" 
'use client'

import { use } from 'react'
import { useUser } from './user-provider'

export function Profile() {
  const userPromise = useUser()
  const user = use(userPromise)

  return <p>{user.name}</p>
}
```

**JavaScript**

```jsx title="app/profile.js" 
'use client'

import { use } from 'react'
import { useUser } from './user-provider'

export function Profile() {
  const userPromise = useUser()
  const user = use(userPromise)

  return <p>{user.name}</p>
}
```

把消费者包裹在 [`<Suspense>`](https://react.dev/reference/react/Suspense) 边界中，以便在 Promise 解析期间显示回退内容：

**TypeScript**

```tsx title="app/page.tsx" 
import { Suspense } from 'react'
import { Profile } from './profile'

export default function Page() {
  return (
    <Suspense fallback={<p>Loading…</p>}>
      <Profile />
    </Suspense>
  )
}
```

**JavaScript**

```jsx title="app/page.js" 
import { Suspense } from 'react'
import { Profile } from './profile'

export default function Page() {
  return (
    <Suspense fallback={<p>Loading…</p>}>
      <Profile />
    </Suspense>
  )
}
```

消费该 Promise 的组件（例如上面的 `Profile`）在 Promise 解析期间会挂起，因此在 JavaScript 加载完成之前，你看到的是流式输出的预渲染 HTML。

请查看[在线演示](https://next-spa-patterns.labs.vercel.dev/use-context)及其[源代码](https://github.com/nextjs/next-spa-patterns/tree/main/app/use-context)。

### 只在浏览器中渲染组件

客户端组件可以在[预渲染](../glossary.md#prerendering)和请求时渲染期间在服务器上渲染。如果你想禁用某个客户端组件的预渲染并只在浏览器中渲染它，请在组件中调用 `use(browser())` 并把该组件包裹在 `<Suspense>` 边界中。

使用哪个 API 取决于该组件还需要什么：

| 你想跳过预渲染，并且                                     | 使用                                 |
| -------------------------------------------------------------- | ------------------------------------ |
| 组件的代码可以和路由的其余部分一起加载                   | `<Suspense>` 内的 `use(browser())` |
| 它导入的某个模块在被导入时读取 `window` 或 `document`    | 带 `ssr: false` 的 `next/dynamic`     |
| 它的代码应在组件渲染时单独加载                           | 带 `ssr: false` 的 `next/dynamic`     |

只在交互之后渲染的组件本来就不会被预渲染。当组件本来会被预渲染时，或当它无论以何种方式门控都必须只在浏览器中渲染时，请使用这些 API。

要判断组件的代码是否应单独加载，请参阅[选择要懒加载的内容](./lazy-loading.md#choosing-what-to-lazy-load)。

React 19.3 包含 [`browser`](https://react.dev/reference/react-dom/browser) API。只有当客户端组件的首次浏览器渲染无法与服务端渲染的 HTML 匹配时，才使用 `use(browser())`。仅靠 `<Suspense>` 边界并不会禁用服务端渲染；`use(browser())` 会让组件在服务器上挂起。

在预渲染期间，`use(browser())` 会挂起到最近的 `<Suspense>` 边界。回退内容成为该组件的初始 HTML，因此不执行 JavaScript 的爬虫看到的是回退内容而不是该组件。请把应当被索引的内容放在仅限浏览器的边界之外。如果客户端特有的值需要在 React 加载之前就可见，请参阅[防止水合前闪烁](./preventing-flash-before-hydration.md)。

例如，这个编辑器从 `localStorage` 读取已保存的草稿：

```jsx title="app/browser-only-editor.jsx"
'use client'

import { use, useState } from 'react'
import { browser } from 'react-dom'

export default function BrowserOnlyEditor() {
  use(browser('The saved draft is stored in localStorage.'))

  const [draft, setDraft] = useState(() => localStorage.getItem('draft') ?? '')

  function handleChange(event) {
    const nextDraft = event.target.value
    setDraft(nextDraft)
    localStorage.setItem('draft', nextDraft)
  }

  return <textarea value={draft} onChange={handleChange} />
}
```

然后把它包裹在 Suspense 边界中：

```jsx title="app/page.jsx"
import { Suspense } from 'react'
import BrowserOnlyEditor from './browser-only-editor'

export default function Page() {
  return (
    <Suspense fallback={<p>Loading editor…</p>}>
      <BrowserOnlyEditor />
    </Suspense>
  )
}
```

在浏览器中，`browser()` 返回 `undefined`，编辑器会带着已保存的草稿渲染，取代回退内容。

调用 `use(browser())` 守护的是组件的渲染。组件的模块在预渲染期间仍会被导入，所以某些第三方库那样在模块顶层读取 `window` 或 `document` 的代码，会在组件渲染之前就抛错。

要让某个模块不参与预渲染，或懒加载组件的 JavaScript，请使用带 `ssr: false` 的 [`next/dynamic`](./lazy-loading.md#nextdynamic)。它使用 `React.lazy` 搭配你传入的动态 `import()`，因此浏览器只在组件渲染时才下载 JavaScript。使用 `ssr: false` 时，服务器既跳过渲染该组件，也跳过导入其模块：

```jsx
import dynamic from 'next/dynamic'

const ClientOnlyComponent = dynamic(() => import('./component'), {
  ssr: false,
  loading: () => <p>Loading…</p>,
})
```

`loading` 组件会作为占位符包含在初始 HTML 中。没有它，`next/dynamic` 在组件加载完成前什么也不渲染。

组件会在浏览器下载完其 JavaScript 后出现。React 会分批显示挂起的内容，因此几乎同时就绪的组件会一起出现，而不是逐个出现。请参阅 [Suspense 的注意事项](https://react.dev/reference/react/Suspense#caveats)。

如果该组件很可能是页面的 [Largest Contentful Paint](https://web.dev/articles/lcp) 元素，请尽可能预渲染它。移除 `ssr: false` 和 `loading` 选项，让初始 HTML 包含该组件。如果你仍然只想在浏览器中渲染该组件，请提供一个与最终内容相近的 `loading` 组件。

在[在线演示](https://next-spa-patterns.labs.vercel.dev/browser-only)中可以看到这两种做法。[演示源码](https://github.com/nextjs/next-spa-patterns/tree/main/app/browser-only)包含完整示例。

### 客户端上的浅层路由

如果你正在从 [Create React App](migrating/from-create-react-app.md) 或 [Vite](migrating/from-vite.md) 这类严格 SPA 迁移过来，你可能已有通过浅层路由更新 URL 状态的代码。对于应用中*不使用* Next.js 默认文件系统路由的手动视图切换，这可能很有用。

Next.js 允许你使用原生 [`window.history.pushState`](https://developer.mozilla.org/en-US/docs/Web/API/History/pushState) 和 [`window.history.replaceState`](https://developer.mozilla.org/en-US/docs/Web/API/History/replaceState) 方法在不重新加载页面的情况下更新浏览器历史栈。

Next.js 把 `pushState` 和 `replaceState` 调用集成进路由器，因此使用 [`usePathname`](../api-reference/functions/use-pathname.md) 或 [`useSearchParams`](../api-reference/functions/use-search-params.md) 渲染的组件会在 URL 变化时更新。当组件只在事件处理器中需要 URL 时，请在处理器中读取 `window.location`，而不是调用 `usePathname` 或 `useSearchParams`。这两个 hook 都会影响[预渲染](../api-reference/functions/use-search-params.md#prerendering)。

**TypeScript**

```tsx title="app/ui/sort-products.tsx" 
'use client'

export default function SortProducts() {
  function updateSorting(sortOrder: string) {
    const urlSearchParams = new URLSearchParams(window.location.search)
    urlSearchParams.set('sort', sortOrder)
    window.history.pushState(null, '', `?${urlSearchParams.toString()}`)
  }

  return (
    <>
      <button onClick={() => updateSorting('asc')}>Sort Ascending</button>
      <button onClick={() => updateSorting('desc')}>Sort Descending</button>
    </>
  )
}
```

**JavaScript**

```jsx title="app/ui/sort-products.js" 
'use client'

export default function SortProducts() {
  function updateSorting(sortOrder) {
    const urlSearchParams = new URLSearchParams(window.location.search)
    urlSearchParams.set('sort', sortOrder)
    window.history.pushState(null, '', `?${urlSearchParams.toString()}`)
  }

  return (
    <>
      <button onClick={() => updateSorting('asc')}>Sort Ascending</button>
      <button onClick={() => updateSorting('desc')}>Sort Descending</button>
    </>
  )
}
```

进一步了解 Next.js 中[路由与导航](../getting-started/linking-and-navigating.md#how-navigation-works)如何工作。

请查看[在线演示](https://next-spa-patterns.labs.vercel.dev/shallow-routing)及其[源代码](https://github.com/nextjs/next-spa-patterns/tree/main/app/shallow-routing)。

### 使用服务器操作变更数据

交互性往往需要写入数据。客户端组件可以调用[服务器操作](./server-actions.md)在服务器上执行数据变更。客户端数据获取库可以围绕同一个服务器操作协调乐观的浏览器更新，如[客户端数据获取指南](./client-side-data-fetching.md#coordinate-mutations)所示。本节的其余部分则把服务器操作与 React 内置的状态 API 协调起来。

服务器操作需要时间，也可能失败。React 有一些有用的工具能在其运行期间保持 UI 响应，让数据变更像客户端渲染的 SPA 一样即时：[过渡](https://react.dev/reference/react/useTransition)、[`useOptimistic`](https://react.dev/reference/react/useOptimistic)、[`useActionState`](https://react.dev/reference/react/useActionState) 和 [`useFormStatus`](https://react.dev/reference/react-dom/hooks/useFormStatus)。

最简单的情况下，客户端组件在过渡中调用服务器操作，并用待处理状态给出反馈：

**TypeScript**

```tsx title="app/delete-post.tsx" 
'use client'

import { useTransition } from 'react'
import { deletePost } from './actions'

export function DeletePost({ id }: { id: string }) {
  const [isPending, startTransition] = useTransition()

  return (
    <button
      disabled={isPending}
      onClick={() => startTransition(() => deletePost(id))}
    >
      {isPending ? 'Deleting…' : 'Delete'}
    </button>
  )
}
```

**JavaScript**

```jsx title="app/delete-post.js" 
'use client'

import { useTransition } from 'react'
import { deletePost } from './actions'

export function DeletePost({ id }) {
  const [isPending, startTransition] = useTransition()

  return (
    <button
      disabled={isPending}
      onClick={() => startTransition(() => deletePost(id))}
    >
      {isPending ? 'Deleting…' : 'Delete'}
    </button>
  )
}
```

对于每个变更都应立即出现的列表式状态，你可以把 `useActionState` 与 `useOptimistic` 结合使用。下面的示例是一个待办事项列表：一个纯 reducer 定义每个操作如何改变列表，因此客户端和服务器共享同一份逻辑：

**TypeScript**

```ts title="app/todos-reducer.ts" 
export type Todo = { id: string; text: string; done: boolean }

export type TodoAction =
  | { type: 'add'; id: string; text: string }
  | { type: 'toggle'; id: string }
  | { type: 'edit'; id: string; text: string }
  | { type: 'delete'; id: string }

export function todosReducer(todos: Todo[], action: TodoAction): Todo[] {
  switch (action.type) {
    case 'add':
      return [...todos, { id: action.id, text: action.text, done: false }]
    case 'toggle':
      return todos.map((todo) =>
        todo.id === action.id ? { ...todo, done: !todo.done } : todo
      )
    case 'edit':
      return todos.map((todo) =>
        todo.id === action.id ? { ...todo, text: action.text } : todo
      )
    case 'delete':
      return todos.filter((todo) => todo.id !== action.id)
    default:
      return todos
  }
}
```

**JavaScript**

```js title="app/todos-reducer.js" 
export function todosReducer(todos, action) {
  switch (action.type) {
    case 'add':
      return [...todos, { id: action.id, text: action.text, done: false }]
    case 'toggle':
      return todos.map((todo) =>
        todo.id === action.id ? { ...todo, done: !todo.done } : todo
      )
    case 'edit':
      return todos.map((todo) =>
        todo.id === action.id ? { ...todo, text: action.text } : todo
      )
    case 'delete':
      return todos.filter((todo) => todo.id !== action.id)
    default:
      return todos
  }
}
```

服务器操作应用该 reducer、持久化结果，并返回下一个列表：

**TypeScript**

```ts title="app/actions.ts" 
'use server'

import { db } from './db'
import { todosReducer, type Todo, type TodoAction } from './todos-reducer'

export async function saveTodos(
  todos: Todo[],
  action: TodoAction
): Promise<Todo[]> {
  const next = todosReducer(todos, action)
  await db.saveTodos(next)
  return next
}
```

**JavaScript**

```js title="app/actions.js" 
'use server'

import { db } from './db'
import { todosReducer } from './todos-reducer'

export async function saveTodos(todos, action) {
  const next = todosReducer(todos, action)
  await db.saveTodos(next)
  return next
}
```

客户端把同一个 reducer 传给 `useOptimistic`，因此乐观更新与服务器计算出的下一个状态完全一致。一个 `runAction` 辅助函数在同一次过渡中应用乐观变更并派发服务器操作，因此每个变更都会立即显示：

**TypeScript**

```tsx title="app/todo-list.tsx" 
'use client'

import { useActionState, useOptimistic, startTransition } from 'react'
import { saveTodos } from './actions'
import { todosReducer, type Todo, type TodoAction } from './todos-reducer'

export function TodoList({ initialTodos }: { initialTodos: Todo[] }) {
  const [todos, dispatch, isPending] = useActionState(saveTodos, initialTodos)
  const [optimisticTodos, addOptimistic] = useOptimistic(todos, todosReducer)

  function runAction(action: TodoAction) {
    startTransition(() => {
      addOptimistic(action)
      dispatch(action)
    })
  }

  return (
    <>
      <form
        action={(formData) =>
          runAction({
            type: 'add',
            id: crypto.randomUUID(),
            text: String(formData.get('text')),
          })
        }
      >
        <input name="text" />
        <button>Add</button>
      </form>
      <ul>
        {optimisticTodos.map((todo) => (
          <li key={todo.id}>
            <input
              type="checkbox"
              checked={todo.done}
              onChange={() => runAction({ type: 'toggle', id: todo.id })}
            />
            <span
              style={{ textDecoration: todo.done ? 'line-through' : 'none' }}
            >
              {todo.text}
            </span>
            <button onClick={() => runAction({ type: 'delete', id: todo.id })}>
              Delete
            </button>
          </li>
        ))}
      </ul>
      {isPending && <p>Syncing to server…</p>}
    </>
  )
}
```

**JavaScript**

```jsx title="app/todo-list.js" 
'use client'

import { useActionState, useOptimistic, startTransition } from 'react'
import { saveTodos } from './actions'
import { todosReducer } from './todos-reducer'

export function TodoList({ initialTodos }) {
  const [todos, dispatch, isPending] = useActionState(saveTodos, initialTodos)
  const [optimisticTodos, addOptimistic] = useOptimistic(todos, todosReducer)

  function runAction(action) {
    startTransition(() => {
      addOptimistic(action)
      dispatch(action)
    })
  }

  return (
    <>
      <form
        action={(formData) =>
          runAction({
            type: 'add',
            id: crypto.randomUUID(),
            text: String(formData.get('text')),
          })
        }
      >
        <input name="text" />
        <button>Add</button>
      </form>
      <ul>
        {optimisticTodos.map((todo) => (
          <li key={todo.id}>
            <input
              type="checkbox"
              checked={todo.done}
              onChange={() => runAction({ type: 'toggle', id: todo.id })}
            />
            <span
              style={{ textDecoration: todo.done ? 'line-through' : 'none' }}
            >
              {todo.text}
            </span>
            <button onClick={() => runAction({ type: 'delete', id: todo.id })}>
              Delete
            </button>
          </li>
        ))}
      </ul>
      {isPending && <p>Syncing to server…</p>}
    </>
  )
}
```

乐观更新会立即显示，而 `useActionState` 的待处理标志让你可以显示一个细微的提示（例如 `Syncing to server…`），直到服务器操作解析完成。

请查看[在线演示](https://next-spa-patterns.labs.vercel.dev/mutations)及其[源代码](https://github.com/nextjs/next-spa-patterns/tree/main/app/mutations)。

要进一步了解如何在服务端渲染的应用之上添加交互性，让它们用起来像 SPA，请参阅[构建交互式应用](./interactive-apps.md)指南及其可运行的演示。

## 静态导出（可选）

Next.js 也支持生成完全的[静态站点](./static-exports.md)。相比严格 SPA，这有一些优势：

- **自动代码分割**：Next.js 不会只发送一个 `index.html`，而是为每条路由生成一个 HTML 文件，因此访客无需等待客户端 JavaScript 打包产物就能更快拿到内容。
- **改善的用户体验**：你不会只得到适用于所有路由的最小骨架，而是为每条路由得到完整渲染的页面。当用户进行客户端导航时，过渡依然是即时的、像 SPA 一样。

要启用静态导出，请更新你的配置：

```ts title="next.config.ts"
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  output: 'export',
}

export default nextConfig
```

运行 `next build` 之后，Next.js 会创建一个 `out` 文件夹，包含你的应用的 HTML/CSS/JS 资源。

> **Note:**
>
> 静态导出不支持 Next.js 的服务端特性。[进一步了解](./static-exports.md#unsupported-features)。

## 将现有项目迁移到 Next.js

你可以按照我们的指南增量迁移到 Next.js：

- [从 Create React App 迁移](migrating/from-create-react-app.md)
- [从 Vite 迁移](migrating/from-vite.md)

如果你已经在用 Pages Router 的 SPA，可以了解如何[增量采用 App Router](migrating/app-router-migration.md)。

相关指南与参考。

- [客户端数据获取](./client-side-data-fetching.md)：在客户端组件中用数据获取库获取数据，可选地从服务器组件提供初始数据，并协调服务器与客户端缓存。
- [交互式应用](./interactive-apps.md)：了解如何使用服务器函数、过渡、乐观 UI 和待处理反馈构建响应式交互。
- [服务器操作](./server-actions.md)：服务器操作在 Next.js 中如何工作，包括单次往返响应模型、顺序派发、安全性和缓存集成。
- [表单](./forms.md)：了解如何在 Next.js 中使用 React 服务器操作创建表单。
- [流式渲染](./streaming.md)：了解流式渲染在 Next.js 中如何工作，以及如何使用它在数据就绪时渐进式渲染 UI。
- [静态导出](./static-exports.md)：Next.js 支持从静态站点或单页应用（SPA）起步，之后再选择性地升级到需要服务器的特性。
