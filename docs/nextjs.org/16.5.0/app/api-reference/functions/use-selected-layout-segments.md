---
source_url: https://nextjs.org/docs/app/api-reference/functions/use-selected-layout-segments
source_hash: sha256:5f9fa677f65bd914838bbe1bbe2868600d0c0aaf353b34c263f0150c82d399cb
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# useSelectedLayoutSegments

`useSelectedLayoutSegments` 是一个**客户端组件**钩子，让你读取调用它的布局**之下**的活跃路由段。

它适用于在父布局中创建需要了解活跃子段的 UI，例如面包屑。

**TypeScript**

```tsx title="app/example-client-component.tsx" 
'use client'

import { useSelectedLayoutSegments } from 'next/navigation'

export default function ExampleClientComponent() {
  const segments = useSelectedLayoutSegments()

  return (
    <ul>
      {segments.map((segment, index) => (
        <li key={index}>{segment}</li>
      ))}
    </ul>
  )
}
```

**JavaScript**

```jsx title="app/example-client-component.js" 
'use client'

import { useSelectedLayoutSegments } from 'next/navigation'

export default function ExampleClientComponent() {
  const segments = useSelectedLayoutSegments()

  return (
    <ul>
      {segments.map((segment, index) => (
        <li key={index}>{segment}</li>
      ))}
    </ul>
  )
}
```

> **Good to know:**
>
> - 由于 `useSelectedLayoutSegments` 是[客户端组件](../../getting-started/server-and-client-components.md)钩子，而布局默认是[服务器组件](../../getting-started/server-and-client-components.md)，因此 `useSelectedLayoutSegments` 通常通过导入布局的客户端组件来调用。
> - 返回的段包含[路由组](../file-conventions/route-groups.md)，你可能不希望它们出现在 UI 中。你可以使用 [`filter`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/filter) 数组方法移除以方括号开头的项。
> - 对于[捕获所有段](../file-conventions/dynamic-routes.md#catch-all-segments)路由，匹配的段会作为单个拼接后的字符串出现在数组中。例如，给定 `app/blog/[...slug]/page.js`，访问 `/blog/a/b/c` 时从 `app/layout.js` 调用会返回 `['blog', 'a/b/c']`，而不是 `['blog', 'a', 'b', 'c']`。

## 参数

```tsx
const segments = useSelectedLayoutSegments(parallelRouteKey?: string)
```

`useSelectedLayoutSegments` *可选*接受一个 [`parallelRouteKey`](../file-conventions/parallel-routes.md#with-useselectedlayoutsegments)，让你读取该插槽内的活跃路由段。

## 返回值

`useSelectedLayoutSegments` 返回一个字符串数组，包含调用该钩子的布局下一层的活跃段。如果不存在，则返回空数组。

例如，给定下面的布局和 URL，返回的段将是：

| 布局 | 访问的 URL | 返回的段 |
| ------------------------- | --------------------- | --------------------------- |
| `app/layout.js`           | `/`                   | `[]`                        |
| `app/layout.js`           | `/dashboard`          | `['dashboard']`             |
| `app/layout.js`           | `/dashboard/settings` | `['dashboard', 'settings']` |
| `app/dashboard/layout.js` | `/dashboard`          | `[]`                        |
| `app/dashboard/layout.js` | `/dashboard/settings` | `['settings']`              |

对于捕获所有路由（`[...slug]`），所有匹配的路径段会作为单个拼接后的字符串出现在数组中：

| 布局 | 访问的 URL | 返回的段 |
| -------------------- | ------------- | ------------------- |
| `app/layout.js`      | `/blog/a/b/c` | `['blog', 'a/b/c']` |
| `app/blog/layout.js` | `/blog/a/b/c` | `['a/b/c']`         |

## 行为

### Cache Components

启用 [`cacheComponents`](../config/next-config-js/cacheComponents.md) 时，`useSelectedLayoutSegments` 可能需要一个 [`Suspense`](https://react.dev/reference/react/Suspense) 边界。这取决于活跃段能否在预渲染期间解析。

- **静态路由以及使用 [`generateStaticParams`](./generate-static-params.md) 的路由**：每个路由段（包括动态参数）在构建时都是已知的。活跃段可以在预渲染期间解析，因此 `useSelectedLayoutSegments` 在服务端解析，不需要 `Suspense` 边界。
- **带有 `generateStaticParams` 未覆盖的动态参数的路由**：该参数是[回退参数](./generate-static-params.md#all-paths-at-build-time)，要到请求时才已知。活跃段无法在预渲染期间解析，因此 `useSelectedLayoutSegments` 会挂起。请用 `Suspense` 边界包裹该组件（或其父组件），以便在预渲染期间渲染其回退内容；否则构建会失败。

即使调用 `useSelectedLayoutSegments` 的组件本身是静态的，这也同样适用。例如，在父布局中渲染的面包屑组件，在其下方任何具有未知动态参数的页面上都会挂起。为了让布局的其余部分保持预渲染，请用带回退内容的 `Suspense` 边界包裹调用 `useSelectedLayoutSegments` 的组件（或其父组件）。

关于完整的修复选项和取舍，参见 [Next.js 在 Suspense 之外的客户端组件中遇到了 URL 数据](https://nextjs.org/docs/messages/blocking-prerender-client-hook)。

## 版本历史

| 版本 | 变更 |
| --------- | --------------------------------------- |
| `v13.0.0` | `useSelectedLayoutSegments` introduced. |
