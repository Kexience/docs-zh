---
source_url: https://nextjs.org/docs/app/api-reference/functions/use-search-params
source_hash: sha256:9cb0823a913fd49af97ec98244455a6f598cc29b6d171ee55595c82c968c982b
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# useSearchParams

`useSearchParams` 是一个**客户端组件**钩子，让你读取当前 URL 的**查询字符串**。

`useSearchParams` 返回 [`URLSearchParams`](https://developer.mozilla.org/docs/Web/API/URLSearchParams) 接口的**只读**版本。

**TypeScript**

```tsx title="app/dashboard/search-bar.tsx" 
'use client'

import { useSearchParams } from 'next/navigation'

export default function SearchBar() {
  const searchParams = useSearchParams()

  const search = searchParams.get('search')

  // URL -> `/dashboard?search=my-project`
  // `search` -> 'my-project'
  return <>Search: {search}</>
}
```

**JavaScript**

```jsx title="app/dashboard/search-bar.js" 
'use client'

import { useSearchParams } from 'next/navigation'

export default function SearchBar() {
  const searchParams = useSearchParams()

  const search = searchParams.get('search')

  // URL -> `/dashboard?search=my-project`
  // `search` -> 'my-project'
  return <>Search: {search}</>
}
```

## 参数

```tsx
const searchParams = useSearchParams()
```

`useSearchParams` 不接受任何参数。

## 返回值

`useSearchParams` 返回 [`URLSearchParams`](https://developer.mozilla.org/docs/Web/API/URLSearchParams) 接口的**只读**版本，其中包含用于读取 URL 查询字符串的实用方法：

- [`URLSearchParams.get()`](https://developer.mozilla.org/docs/Web/API/URLSearchParams/get)：返回与搜索参数关联的第一个值。例如：

  | URL                  | `searchParams.get("a")`                                                                                         |
  | -------------------- | --------------------------------------------------------------------------------------------------------------- |
  | `/dashboard?a=1`     | `'1'`                                                                                                           |
  | `/dashboard?a=`      | `''`                                                                                                            |
  | `/dashboard?b=3`     | `null`                                                                                                          |
  | `/dashboard?a=1&a=2` | `'1'` *- 使用 [`getAll()`](https://developer.mozilla.org/docs/Web/API/URLSearchParams/getAll) 获取所有值* |

- [`URLSearchParams.has()`](https://developer.mozilla.org/docs/Web/API/URLSearchParams/has)：返回一个布尔值，指示给定参数是否存在。例如：

  | URL              | `searchParams.has("a")` |
  | ---------------- | ----------------------- |
  | `/dashboard?a=1` | `true`                  |
  | `/dashboard?b=3` | `false`                 |

- 进一步了解 [`URLSearchParams`](https://developer.mozilla.org/docs/Web/API/URLSearchParams) 的其他**只读**方法，包括 [`getAll()`](https://developer.mozilla.org/docs/Web/API/URLSearchParams/getAll)、[`keys()`](https://developer.mozilla.org/docs/Web/API/URLSearchParams/keys)、[`values()`](https://developer.mozilla.org/docs/Web/API/URLSearchParams/values)、[`entries()`](https://developer.mozilla.org/docs/Web/API/URLSearchParams/entries)、[`forEach()`](https://developer.mozilla.org/docs/Web/API/URLSearchParams/forEach) 和 [`toString()`](https://developer.mozilla.org/docs/Web/API/URLSearchParams/toString)。

> **Good to know:**
>
> - `useSearchParams` 是[客户端组件](../../getting-started/server-and-client-components.md)钩子，在[服务器组件](../../getting-started/server-and-client-components.md)中**不受支持**，以避免在[部分渲染](../../getting-started/linking-and-navigating.md#client-side-transitions)期间出现陈旧值。
> - 如果你想在服务器组件中基于搜索参数获取数据，通常更好的做法是读取对应页面的 [`searchParams` prop](../file-conventions/page.md#searchparams-optional)。然后你可以通过 props 把它传递给该页面内的任何组件（服务器组件或客户端组件）。
> - 如果应用包含 `/pages` 目录，`useSearchParams` 将返回 `ReadonlyURLSearchParams | null`。`null` 值是为了迁移期间的兼容性，因为在未使用 `getServerSideProps` 的页面预渲染期间无法得知搜索参数

## 行为

### 预渲染

如果路由是[预渲染](../../glossary.md#prerendering)的，调用 `useSearchParams` 会导致客户端组件树一直到最近的 [`Suspense` 边界](../file-conventions/loading.md#examples)都被客户端渲染。

这允许路由的一部分被预渲染，而使用 `useSearchParams` 的动态部分被客户端渲染。

使用 [Cache Components](../config/next-config-js/cacheComponents.md) 时，只有当路由的其余部分被预渲染时，该边界才会被客户端渲染。如果路由上的任何组件读取请求数据，例如 [`cookies()`](./cookies.md)，Next.js 会在请求时于服务端用真实的搜索参数渲染该边界。要让读取浏览器专属 API（例如 `sessionStorage`）的组件不进入服务端渲染，请使用 [`use(browser())`](../../guides/single-page-applications.md#rendering-components-only-in-the-browser)，而不要依赖 `useSearchParams` 边界。

我们建议用 `<Suspense/>` 边界包裹使用 `useSearchParams` 的客户端组件。这样它上层的任何客户端组件都能被预渲染，并作为初始 HTML 的一部分发送。

关于完整的修复选项和取舍，参见 [Next.js 在 Suspense 之外的客户端组件中遇到了 URL 数据](https://nextjs.org/docs/messages/blocking-prerender-client-hook)。

例如：

**TypeScript**

```tsx title="app/dashboard/search-bar.tsx" 
'use client'

import { useSearchParams } from 'next/navigation'

export default function SearchBar() {
  const searchParams = useSearchParams()

  const search = searchParams.get('search')

  // This will not be logged on the server during prerendering
  console.log(search)

  return <>Search: {search}</>
}
```

```tsx title="app/dashboard/page.tsx" 
import { Suspense } from 'react'
import SearchBar from './search-bar'

// This component passed as a fallback to the Suspense boundary
// will be rendered in place of the search bar in the initial HTML.
// When the value is available during React hydration the fallback
// will be replaced with the `<SearchBar>` component.
function SearchBarFallback() {
  return <>placeholder</>
}

export default function Page() {
  return (
    <>
      <nav>
        <Suspense fallback={<SearchBarFallback />}>
          <SearchBar />
        </Suspense>
      </nav>
      <h1>Dashboard</h1>
    </>
  )
}
```

**JavaScript**

```jsx title="app/dashboard/search-bar.js" 
'use client'

import { useSearchParams } from 'next/navigation'

export default function SearchBar() {
  const searchParams = useSearchParams()

  const search = searchParams.get('search')

  // This will not be logged on the server during prerendering
  console.log(search)

  return <>Search: {search}</>
}
```

```jsx title="app/dashboard/page.js" 
import { Suspense } from 'react'
import SearchBar from './search-bar'

// This component passed as a fallback to the Suspense boundary
// will be rendered in place of the search bar in the initial HTML.
// When the value is available during React hydration the fallback
// will be replaced with the `<SearchBar>` component.
function SearchBarFallback() {
  return <>placeholder</>
}

export default function Page() {
  return (
    <>
      <nav>
        <Suspense fallback={<SearchBarFallback />}>
          <SearchBar />
        </Suspense>
      </nav>
      <h1>Dashboard</h1>
    </>
  )
}
```

> **Good to know:**
>
> - 在开发环境中，路由按需渲染，因此 `useSearchParams` 不会挂起，即使没有 `Suspense` 也可能看起来正常工作。
> - 在生产构建期间，从客户端组件调用 `useSearchParams` 的静态页面必须被包裹在 `Suspense` 边界中，否则构建会失败并报出 [Missing Suspense boundary with useSearchParams](https://nextjs.org/docs/messages/missing-suspense-with-csr-bailout) 错误。
> - 如果你希望该路由被动态渲染，更推荐先在服务器组件中使用 [`connection`](./connection.md) 函数等待传入的请求，这样其下所有内容都不会被预渲染。关于什么让路由变为动态，参见[动态渲染指南](../../glossary.md#dynamic-rendering)。
> - 如果你已经在服务器组件页面中，可以考虑使用 [`searchParams` prop](../file-conventions/page.md#searchparams-optional) 并把值传给客户端组件。
> - 你也可以直接把页面的 [`searchParams` prop](../file-conventions/page.md#searchparams-optional) 传给客户端组件，并用 React 的 `use()` 解包它。不过这会导致挂起，因此该客户端组件应被包裹在 `Suspense` 边界中。

### 动态渲染

如果路由是动态渲染的，`useSearchParams` 在客户端组件首次服务端渲染期间于服务端可用。

例如：

**TypeScript**

```tsx title="app/dashboard/search-bar.tsx" 
'use client'

import { useSearchParams } from 'next/navigation'

export default function SearchBar() {
  const searchParams = useSearchParams()

  const search = searchParams.get('search')

  // This will be logged on the server during the initial render
  // and on the client on subsequent navigations.
  console.log(search)

  return <>Search: {search}</>
}
```

```tsx title="app/dashboard/page.tsx" 
import { connection } from 'next/server'
import SearchBar from './search-bar'

export default async function Page() {
  await connection()
  return (
    <>
      <nav>
        <SearchBar />
      </nav>
      <h1>Dashboard</h1>
    </>
  )
}
```

**JavaScript**

```jsx title="app/dashboard/search-bar.js" 
'use client'

import { useSearchParams } from 'next/navigation'

export default function SearchBar() {
  const searchParams = useSearchParams()

  const search = searchParams.get('search')

  // This will be logged on the server during the initial render
  // and on the client on subsequent navigations.
  console.log(search)

  return <>Search: {search}</>
}
```

```jsx title="app/dashboard/page.js" 
import { connection } from 'next/server'
import SearchBar from './search-bar'

export default async function Page() {
  await connection()
  return (
    <>
      <nav>
        <SearchBar />
      </nav>
      <h1>Dashboard</h1>
    </>
  )
}
```

> **Good to know:**
>
> - 以前，在页面上设置 `export const dynamic = 'force-dynamic'` 可用于强制动态渲染。现在更推荐使用 [`connection()`](./connection.md)，因为它在语义上把动态渲染与传入请求绑定起来。

### 服务器组件

#### 页面

要在[页面](../file-conventions/page.md)（服务器组件）中访问搜索参数，请使用 [`searchParams`](../file-conventions/page.md#searchparams-optional) prop。

#### 布局

与页面不同，[布局](../file-conventions/layout.md)（服务器组件）**不会**接收 `searchParams` prop。这是因为共享布局在[导航期间不会被重新渲染](../../getting-started/linking-and-navigating.md#client-side-transitions)，这可能导致导航之间出现陈旧的 `searchParams`。查看[详细说明](../file-conventions/layout.md#query-params)。

请改用页面的 [`searchParams`](../file-conventions/page.md) prop，或在客户端组件中使用 [`useSearchParams`](./use-search-params.md) 钩子，后者会在客户端用最新的 `searchParams` 重新渲染。

## 示例

### 更新 `searchParams`

你可以使用 [`useRouter`](./use-router.md) 或 [`Link`](../components/link.md) 设置新的 `searchParams`。执行导航后，当前 [`page.js`](../file-conventions/page.md) 会收到更新后的 [`searchParams` prop](../file-conventions/page.md#searchparams-optional)。

**TypeScript**

```tsx title="app/example-client-component.tsx" 
'use client'

export default function ExampleClientComponent() {
  const router = useRouter()
  const pathname = usePathname()
  const searchParams = useSearchParams()

  // Get a new searchParams string by merging the current
  // searchParams with a provided key/value pair
  const createQueryString = useCallback(
    (name: string, value: string) => {
      const params = new URLSearchParams(searchParams.toString())
      params.set(name, value)

      return params.toString()
    },
    [searchParams]
  )

  return (
    <>
      <p>Sort By</p>

      {/* using useRouter */}
      <button
        onClick={() => {
          // <pathname>?sort=asc
          router.push(pathname + '?' + createQueryString('sort', 'asc'))
        }}
      >
        ASC
      </button>

      {/* using <Link> */}
      <Link
        href={
          // <pathname>?sort=desc
          pathname + '?' + createQueryString('sort', 'desc')
        }
      >
        DESC
      </Link>
    </>
  )
}
```

**JavaScript**

```jsx title="app/example-client-component.js" 
'use client'

export default function ExampleClientComponent() {
  const router = useRouter()
  const pathname = usePathname()
  const searchParams = useSearchParams()

  // Get a new searchParams string by merging the current
  // searchParams with a provided key/value pair
  const createQueryString = useCallback(
    (name, value) => {
      const params = new URLSearchParams(searchParams)
      params.set(name, value)

      return params.toString()
    },
    [searchParams]
  )

  return (
    <>
      <p>Sort By</p>

      {/* using useRouter */}
      <button
        onClick={() => {
          // <pathname>?sort=asc
          router.push(pathname + '?' + createQueryString('sort', 'asc'))
        }}
      >
        ASC
      </button>

      {/* using <Link> */}
      <Link
        href={
          // <pathname>?sort=desc
          pathname + '?' + createQueryString('sort', 'desc')
        }
      >
        DESC
      </Link>
    </>
  )
}
```

## 版本历史

| 版本 | 变更 |
| --------- | ----------------------------- |
| `v13.0.0` | `useSearchParams` introduced. |
