---
source_url: https://nextjs.org/docs/app/api-reference/file-conventions/page
source_hash: sha256:79177617fa04d8ad122c8a7e2a7883b3ab18bcb5cebd2916ed3241af2771fec1
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# page.js

`page` 文件让你定义**独属于**某条路由的 UI。你可以从该文件默认导出一个组件来创建页面：

**TypeScript**

```tsx title="app/blog/[slug]/page.tsx" 
export default function Page({
  params,
  searchParams,
}: {
  params: Promise<{ slug: string }>
  searchParams: Promise<{ [key: string]: string | string[] | undefined }>
}) {
  return <h1>My Page</h1>
}
```

**JavaScript**

```jsx title="app/blog/[slug]/page.js" 
export default function Page({ params, searchParams }) {
  return <h1>My Page</h1>
}
```

## Good to know

- `page` 可以使用 `.js`、`.jsx` 或 `.tsx` 文件扩展名。
- `page` 始终是路由子树的**叶子节点**。
- 要让某个路由段**可公开访问**，必须有 `page` 文件。
- 页面默认是[服务器组件](https://react.dev/reference/rsc/server-components)，但可以设为[客户端组件](https://react.dev/reference/rsc/use-client)。
- 在[组件层级](../../getting-started/project-structure.md#component-hierarchy)中，`page.js` 是最内层的文件约定。它被同一段中的 `loading.js`（Suspense 边界）、`error.js`（错误边界）、`template.js` 和 `layout.js` 包裹。

## 参考

### Props

#### `params`（可选）

一个 promise，解析为一个包含[动态路由参数](./dynamic-routes.md)的对象，其范围从根段一直到该页面。

**TypeScript**

```tsx title="app/shop/[slug]/page.tsx" 
export default async function Page({
  params,
}: {
  params: Promise<{ slug: string }>
}) {
  const { slug } = await params
}
```

**JavaScript**

```jsx title="app/shop/[slug]/page.js" 
export default async function Page({ params }) {
  const { slug } = await params
}
```

| 示例路由                             | URL         | `params`                                |
| ------------------------------------ | ----------- | --------------------------------------- |
| `app/shop/[slug]/page.js`            | `/shop/1`   | `Promise<{ slug: '1' }>`                |
| `app/shop/[category]/[item]/page.js` | `/shop/1/2` | `Promise<{ category: '1', item: '2' }>` |
| `app/shop/[...slug]/page.js`         | `/shop/1/2` | `Promise<{ slug: ['1', '2'] }>`         |

- 由于 `params` prop 是一个 promise，你必须使用 `async/await` 或 React 的 [`use`](https://react.dev/reference/react/use) 函数来访问这些值。
  - 在 14 及更早版本中，`params` 是同步 prop。为了帮助向后兼容，在 Next.js 15 中你仍可以同步访问它，但这一行为将在未来废弃。

#### `searchParams`（可选）

一个 promise，解析为一个包含当前 URL 的[搜索参数](https://developer.mozilla.org/docs/Learn/Common_questions/What_is_a_URL#parameters)的对象。例如：

**TypeScript**

```tsx title="app/shop/page.tsx" 
export default async function Page({
  searchParams,
}: {
  searchParams: Promise<{ [key: string]: string | string[] | undefined }>
}) {
  const filters = (await searchParams).filters
}
```

**JavaScript**

```jsx title="app/shop/page.js" 
export default async function Page({ searchParams }) {
  const filters = (await searchParams).filters
}
```

客户端组件**页面**也可以使用 React 的 [`use`](https://react.dev/reference/react/use) hook 访问 `searchParams`：

**TypeScript**

```tsx title="app/shop/page.tsx" 
'use client'
import { use } from 'react'

export default function Page({
  searchParams,
}: {
  searchParams: Promise<{ [key: string]: string | string[] | undefined }>
}) {
  const filters = use(searchParams).filters
}
```

**JavaScript**

```jsx title="app/shop/page.js" 
'use client'
import { use } from 'react'

export default function Page({ searchParams }) {
  const filters = use(searchParams).filters
}
```

| 示例 URL        | `searchParams`                |
| --------------- | ----------------------------- |
| `/shop?a=1`     | `Promise<{ a: '1' }>`         |
| `/shop?a=1&b=2` | `Promise<{ a: '1', b: '2' }>` |
| `/shop?a=1&a=2` | `Promise<{ a: ['1', '2'] }>`  |

- 由于 `searchParams` prop 是一个 promise，你必须使用 `async/await` 或 React 的 [`use`](https://react.dev/reference/react/use) 函数来访问这些值。
  - 在 14 及更早版本中，`searchParams` 是同步 prop。为了帮助向后兼容，在 Next.js 15 中你仍可以同步访问它，但这一行为将在未来废弃。
- `searchParams` 是一个**[请求时 API](../../glossary.md#request-time-apis)**，其值无法提前得知。使用它会让页面在请求时进入**[动态渲染](../../glossary.md#dynamic-rendering)**。
- 启用[缓存组件](../../getting-started/caching.md)时，你在组件树中访问 `searchParams` 的位置决定了页面有多少内容可以被预渲染。参见[最大化静态外壳](../../getting-started/caching.md#maximizing-the-static-shell)。
- `searchParams` 是普通的 JavaScript 对象，不是 `URLSearchParams` 实例。

### 页面 Props 辅助类型

你可以用 `PageProps` 为页面标注类型，从而根据路由字面量获得强类型的 `params` 和 `searchParams`。`PageProps` 是全局可用的辅助类型。

```tsx title="app/blog/[slug]/page.tsx"
export default async function Page(props: PageProps<'/blog/[slug]'>) {
  const { slug } = await props.params
  const query = await props.searchParams
  return <h1>Blog Post: {slug}</h1>
}
```

> **Good to know:**
>
> - 使用路由字面量（例如 `'/blog/[slug]'`）可以为 `params` 启用自动补全和严格的键。
> - 路由字面量不包含[路由组](./route-groups.md)文件夹。`app/(marketing)/blog/[slug]/page.tsx` 处的页面应写作 `PageProps<'/blog/[slug]'>`。
> - 静态路由会把 `params` 解析为 `{}`。
> - 类型在 `next dev`、`next build` 或 `next typegen` 期间生成。
> - 类型生成后，`PageProps` 辅助类型即全局可用，无需导入。

## 示例

### 根据 `params` 显示内容

借助[动态路由段](./dynamic-routes.md)，你可以根据 `params` prop 为该页面显示或获取特定内容。

**TypeScript**

```tsx title="app/blog/[slug]/page.tsx" 
export default async function Page({
  params,
}: {
  params: Promise<{ slug: string }>
}) {
  const { slug } = await params
  return <h1>Blog Post: {slug}</h1>
}
```

**JavaScript**

```jsx title="app/blog/[slug]/page.js" 
export default async function Page({ params }) {
  const { slug } = await params
  return <h1>Blog Post: {slug}</h1>
}
```

### 使用 `searchParams` 处理筛选

你可以使用 `searchParams` prop 根据 URL 的查询字符串处理筛选、分页或排序。

**TypeScript**

```tsx title="app/shop/page.tsx" 
export default async function Page({
  searchParams,
}: {
  searchParams: Promise<{ [key: string]: string | string[] | undefined }>
}) {
  const { page = '1', sort = 'asc', query = '' } = await searchParams

  return (
    <div>
      <h1>Product Listing</h1>
      <p>Search query: {query}</p>
      <p>Current page: {page}</p>
      <p>Sort order: {sort}</p>
    </div>
  )
}
```

**JavaScript**

```jsx title="app/shop/page.js" 
export default async function Page({ searchParams }) {
  const { page = '1', sort = 'asc', query = '' } = await searchParams

  return (
    <div>
      <h1>Product Listing</h1>
      <p>Search query: {query}</p>
      <p>Current page: {page}</p>
      <p>Sort order: {sort}</p>
    </div>
  )
}
```

### 在客户端组件中读取 `searchParams` 和 `params`

要在客户端组件（不能是 `async`）中使用 `searchParams` 和 `params`，你可以用 React 的 [`use`](https://react.dev/reference/react/use) 函数读取该 promise：

**TypeScript**

```tsx title="app/page.tsx" 
'use client'

import { use } from 'react'

export default function Page({
  params,
  searchParams,
}: {
  params: Promise<{ slug: string }>
  searchParams: Promise<{ [key: string]: string | string[] | undefined }>
}) {
  const { slug } = use(params)
  const { query } = use(searchParams)
}
```

**JavaScript**

```js title="app/page.js" 
'use client'

import { use } from 'react'

export default function Page({ params, searchParams }) {
  const { slug } = use(params)
  const { query } = use(searchParams)
}
```

## 版本历史

| 版本         | 变更                                                                                                  |
| ------------ | ----------------------------------------------------------------------------------------------------- |
| `v15.0.0-RC` | `params` 和 `searchParams` 现在都是 promise。提供了[改造工具（codemod）](../../guides/upgrading/codemods.md#150)。 |
| `v13.0.0`    | 引入 `page`。                                                                                         |
