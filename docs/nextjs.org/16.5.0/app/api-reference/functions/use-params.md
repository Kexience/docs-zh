---
source_url: https://nextjs.org/docs/app/api-reference/functions/use-params
source_hash: sha256:1a2ccb8c85c2761bfaffd840ca2bf0e6d7c5f859c3a0ecf34de7137ff2254161
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# useParams

`useParams` 是一个**客户端组件**钩子，让你读取当前 URL 填充的路由[动态参数](../file-conventions/dynamic-routes.md)。

**TypeScript**

```tsx title="app/example-client-component.tsx" 
'use client'

import { useParams } from 'next/navigation'

export default function ExampleClientComponent() {
  const params = useParams<{ tag: string; item: string }>()

  // Route -> /shop/[tag]/[item]
  // URL -> /shop/shoes/nike-air-max-97
  // `params` -> { tag: 'shoes', item: 'nike-air-max-97' }
  console.log(params)

  return '...'
}
```

**JavaScript**

```jsx title="app/example-client-component.js" 
'use client'

import { useParams } from 'next/navigation'

export default function ExampleClientComponent() {
  const params = useParams()

  // Route -> /shop/[tag]/[item]
  // URL -> /shop/shoes/nike-air-max-97
  // `params` -> { tag: 'shoes', item: 'nike-air-max-97' }
  console.log(params)

  return '...'
}
```

## 参数

```tsx
const params = useParams()
```

`useParams` 不接受任何参数。

## 返回值

`useParams` 返回一个对象，其中包含当前路由已填充的[动态参数](../file-conventions/dynamic-routes.md)。

- 对象中的每个属性都是一个活跃的动态段。
- 属性名是段的名称，属性值是段被填充的内容。
- 属性值要么是 `string`，要么是 `string` 数组，取决于[动态段的类型](../file-conventions/dynamic-routes.md)。
- 如果路由不包含动态参数，`useParams` 返回空对象。
- 如果在 Pages Router 中使用，`useParams` 在首次渲染时会返回 `null`，并在路由就绪后按照上述规则更新属性。

例如：

| 路由 | URL | `useParams()` |
| ------------------------------- | ----------- | ------------------------- |
| `app/shop/page.js`              | `/shop`     | `{}`                      |
| `app/shop/[slug]/page.js`       | `/shop/1`   | `{ slug: '1' }`           |
| `app/shop/[tag]/[item]/page.js` | `/shop/1/2` | `{ tag: '1', item: '2' }` |
| `app/shop/[...slug]/page.js`    | `/shop/1/2` | `{ slug: ['1', '2'] }`    |

## 行为

### Cache Components

启用 [`cacheComponents`](../config/next-config-js/cacheComponents.md) 时，`useParams` 可能需要一个 [`Suspense`](https://react.dev/reference/react/Suspense) 边界。这取决于参数能否在预渲染期间解析。

- **静态路由以及使用 [`generateStaticParams`](./generate-static-params.md) 的路由**：每个动态参数在构建时都是已知的。`useParams` 在服务端解析，不需要 `Suspense` 边界。
- **带有 `generateStaticParams` 未覆盖的动态参数的路由**：参数要到请求时才已知。`useParams` 会挂起。请用 `Suspense` 边界包裹该组件（或其父组件），以便在预渲染期间渲染其回退内容；否则构建会失败。

关于完整的修复选项和取舍，参见 [Next.js 在 Suspense 之外的客户端组件中遇到了 URL 数据](https://nextjs.org/docs/messages/blocking-prerender-client-hook)。

## 版本历史

| 版本 | 变更 |
| --------- | ----------------------- |
| `v13.3.0` | `useParams` introduced. |
