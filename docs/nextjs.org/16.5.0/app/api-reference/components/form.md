---
source_url: https://nextjs.org/docs/app/api-reference/components/form
source_hash: sha256:8129d5080d2a01cf9a8691dcd1d97eddeee9477dd0708635a0a0e89998ac1c98
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# Form 组件

`<Form>` 组件扩展了 HTML 的 `<form>` 元素，提供对[加载 UI](../file-conventions/loading.md) 的[**预取**](../../getting-started/linking-and-navigating.md#prefetching)、提交时的**客户端导航**以及**渐进增强**。

它适用于会更新 URL 搜索参数的表单，因为它减少了实现上述能力所需的样板代码。

基础用法：

**TypeScript**

```tsx title="/app/ui/search.tsx" 
import Form from 'next/form'

export default function Page() {
  return (
    <Form action="/search">
      {/* On submission, the input value will be appended to
          the URL, e.g. /search?query=abc */}
      <input name="query" />
      <button type="submit">Submit</button>
    </Form>
  )
}
```

**JavaScript**

```jsx title="/app/ui/search.js" 
import Form from 'next/form'

export default function Search() {
  return (
    <Form action="/search">
      {/* On submission, the input value will be appended to
          the URL, e.g. /search?query=abc */}
      <input name="query" />
      <button type="submit">Submit</button>
    </Form>
  )
}
```

## 参考

`<Form>` 组件的行为取决于 `action` prop 接收的是 `string` 还是 `function`。

- 当 `action` 是**字符串**时，`<Form>` 的行为类似使用 **`GET`** 方法的原生 HTML 表单。表单数据会被编码为搜索参数写入 URL，提交表单时会导航到指定的 URL。此外，Next.js 还会：
  - 在表单进入可见状态时[预取](../../getting-started/linking-and-navigating.md#prefetching)该路径，从而预加载共享 UI（例如 `layout.js` 和 `loading.js`），加快导航速度。
  - 提交表单时执行[客户端导航](../../getting-started/linking-and-navigating.md#client-side-transitions)，而不是整页刷新。这样可以保留共享 UI 和客户端状态。
- 当 `action` 是**函数**（服务器操作）时，`<Form>` 的行为类似 [React 表单](https://react.dev/reference/react-dom/components/form)，在提交表单时执行该操作。

### `action`（字符串）的 Props

当 `action` 是字符串时，`<Form>` 组件支持以下 props：

| Prop       | 示例            | 类型                            | 是否必需 |
| ---------- | ------------------ | ------------------------------- | -------- |
| `action`   | `action="/search"` | `string`（URL 或相对路径） | 是      |
| `replace`  | `replace={false}`  | `boolean`                       | -        |
| `scroll`   | `scroll={true}`    | `boolean`                       | -        |
| `prefetch` | `prefetch={true}`  | `boolean`                       | -        |

- **`action`**：提交表单时要导航到的 URL 或路径。
  - 空字符串 `""` 会导航到同一路由并带上更新后的搜索参数。
- **`replace`**：替换当前的历史记录状态，而不是向[浏览器历史](https://developer.mozilla.org/en-US/docs/Web/API/History_API)栈压入新的状态。默认为 `false`。
- **`scroll`**：控制导航过程中的滚动行为。默认为 `true`，表示会滚动到新路由的顶部，并在前进和后退导航时保持滚动位置。
- **`prefetch`**：控制当表单在用户视口中可见时是否应预取该路径。默认为 `true`。

### `action`（函数）的 Props

当 `action` 是函数时，`<Form>` 组件支持以下 prop：

| Prop     | 示例             | 类型                       | 是否必需 |
| -------- | ------------------- | -------------------------- | -------- |
| `action` | `action={myAction}` | `function`（服务器操作） | 是      |

- **`action`**：提交表单时要调用的服务器操作。更多内容请参阅 [React 文档](https://react.dev/reference/react-dom/components/form#props)。

> **Good to know:**
>
> 当 `action` 是函数时，`replace` 和 `scroll` props 会被忽略。

### 注意事项

- **`formAction`**：可在 `<button>` 或 `<input type="submit">` 字段中使用，以覆盖 `action` prop。Next.js 会执行客户端导航，不过这种方式不支持预取。
  - 使用 [`basePath`](../config/next-config-js/basePath.md) 时，你也必须在 `formAction` 路径中包含它。例如 `formAction="/base-path/search"`。

- **`key`**：不支持向字符串 `action` 传递 `key` prop。如果你希望触发重渲染或执行变更，请考虑改用函数 `action`。

- **`onSubmit`**：可用于处理表单提交逻辑。不过，调用 `event.preventDefault()` 会覆盖 `<Form>` 的行为，例如导航到指定 URL。

- **[`method`](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/form#method)、[`encType`](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/form#enctype)、[`target`](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/form#target)**：不受支持，因为它们会覆盖 `<Form>` 的行为。
  - 类似地，`formMethod`、`formEncType` 和 `formTarget` 可用于分别覆盖 `method`、`encType` 和 `target` props，使用它们会回退到原生浏览器行为。
  - 如果你需要使用这些 props，请改用 HTML 的 `<form>` 元素。

- **`<input type="file">`**：当 `action` 是字符串时使用这种输入类型，会像浏览器行为一样提交文件名而不是文件对象。

## 示例

### 跳转到搜索结果的搜索表单

你可以通过把路径作为 `action` 传入，创建一个会跳转到搜索结果的搜索表单：

**TypeScript**

```tsx title="/app/page.tsx" 
import Form from 'next/form'

export default function Page() {
  return (
    <Form action="/search">
      <input name="query" />
      <button type="submit">Submit</button>
    </Form>
  )
}
```

**JavaScript**

```jsx title="/app/page.js" 
import Form from 'next/form'

export default function Page() {
  return (
    <Form action="/search">
      <input name="query" />
      <button type="submit">Submit</button>
    </Form>
  )
}
```

当用户修改查询输入框并提交表单时，表单数据会被编码为搜索参数写入 URL，例如 `/search?query=abc`。

> **Good to know:**
>
> 如果你给 `action` 传入空字符串 `""`，表单会导航到同一路由并带上更新后的搜索参数。

在结果页中，你可以通过 `page.js` 的 [`searchParams`](../file-conventions/page.md#searchparams-optional) prop 访问查询内容，并用它从外部数据源获取数据。

**TypeScript**

```tsx title="/app/search/page.tsx" 
import { getSearchResults } from '@/lib/search'

export default async function SearchPage({
  searchParams,
}: {
  searchParams: Promise<{ [key: string]: string | string[] | undefined }>
}) {
  const results = await getSearchResults((await searchParams).query)

  return <div>...</div>
}
```

**JavaScript**

```jsx title="/app/search/page.js" 
import { getSearchResults } from '@/lib/search'

export default async function SearchPage({ searchParams }) {
  const results = await getSearchResults((await searchParams).query)

  return <div>...</div>
}
```

当 `<Form>` 在用户视口中可见时，`/search` 页面上的共享 UI（例如 `layout.js` 和 `loading.js`）会被预取。提交时，表单会立即导航到新路由，并在获取结果期间显示加载 UI。你可以使用 [`loading.js`](../file-conventions/loading.md) 设计回退 UI：

**TypeScript**

```tsx title="/app/search/loading.tsx" 
export default function Loading() {
  return <div>Loading...</div>
}
```

**JavaScript**

```jsx title="/app/search/loading.js" 
export default function Loading() {
  return <div>Loading...</div>
}
```

为了覆盖共享 UI 尚未加载完成的情况，你可以使用 [`useFormStatus`](https://react.dev/reference/react-dom/hooks/useFormStatus) 给用户即时反馈。

首先，创建一个在表单处于待处理状态时显示加载状态的组件：

**TypeScript**

```tsx title="/app/ui/search-button.tsx" 
'use client'
import { useFormStatus } from 'react-dom'

export default function SearchButton() {
  const status = useFormStatus()
  return (
    <button type="submit">{status.pending ? 'Searching...' : 'Search'}</button>
  )
}
```

**JavaScript**

```jsx title="/app/ui/search-button.js" 
'use client'
import { useFormStatus } from 'react-dom'

export default function SearchButton() {
  const status = useFormStatus()
  return (
    <button type="submit">{status.pending ? 'Searching...' : 'Search'}</button>
  )
}
```

然后，更新搜索表单页面以使用 `SearchButton` 组件：

**TypeScript**

```tsx title="/app/page.tsx" 
import Form from 'next/form'
import SearchButton from '@/ui/search-button'

export default function Page() {
  return (
    <Form action="/search">
      <input name="query" />
      <SearchButton />
    </Form>
  )
}
```

**JavaScript**

```jsx title="/app/page.js" 
import Form from 'next/form'
import SearchButton from '@/ui/search-button'

export default function Page() {
  return (
    <Form action="/search">
      <input name="query" />
      <SearchButton />
    </Form>
  )
}
```

### 使用服务器操作进行变更

你可以通过向 `action` prop 传入函数来执行变更。

**TypeScript**

```tsx title="/app/posts/create/page.tsx" 
import Form from 'next/form'
import { createPost } from '@/posts/actions'

export default function Page() {
  return (
    <Form action={createPost}>
      <input name="title" />
      {/* ... */}
      <button type="submit">Create Post</button>
    </Form>
  )
}
```

**JavaScript**

```jsx title="/app/posts/create/page.js" 
import Form from 'next/form'
import { createPost } from '@/posts/actions'

export default function Page() {
  return (
    <Form action={createPost}>
      <input name="title" />
      {/* ... */}
      <button type="submit">Create Post</button>
    </Form>
  )
}
```

变更之后，通常会重定向到新资源。你可以使用 `next/navigation` 的 [`redirect`](../../guides/redirecting.md) 函数导航到新的文章页面。

> **Good to know:**
>
> 由于表单提交的“目的地”要等操作执行后才知道，`<Form>` 无法自动预取共享 UI。

**TypeScript**

```tsx title="/app/posts/actions.ts" 
'use server'
import { redirect } from 'next/navigation'

export async function createPost(formData: FormData) {
  // Create a new post
  // ...

  // Redirect to the new post
  redirect(`/posts/${data.id}`)
}
```

**JavaScript**

```jsx title="/app/posts/actions.js" 
'use server'
import { redirect } from 'next/navigation'

export async function createPost(formData) {
  // Create a new post
  // ...

  // Redirect to the new post
  redirect(`/posts/${data.id}`)
}
```

然后，在新页面中你可以使用 `params` prop 获取数据：

**TypeScript**

```tsx title="/app/posts/[id]/page.tsx" 
import { getPost } from '@/posts/data'

export default async function PostPage({
  params,
}: {
  params: Promise<{ id: string }>
}) {
  const { id } = await params
  const data = await getPost(id)

  return (
    <div>
      <h1>{data.title}</h1>
      {/* ... */}
    </div>
  )
}
```

**JavaScript**

```jsx title="/app/posts/[id]/page.js" 
import { getPost } from '@/posts/data'

export default async function PostPage({ params }) {
  const { id } = await params
  const data = await getPost(id)

  return (
    <div>
      <h1>{data.title}</h1>
      {/* ... */}
    </div>
  )
}
```

更多示例请参阅[数据变更](../../getting-started/mutating-data.md)。
