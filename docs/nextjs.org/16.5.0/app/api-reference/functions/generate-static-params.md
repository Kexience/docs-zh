---
source_url: https://nextjs.org/docs/app/api-reference/functions/generate-static-params
source_hash: sha256:72ba24c4128afc8fc4156e381db323563100c6eb8bb99d7650ef1d76108c4458
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# generateStaticParams

`generateStaticParams` 函数可以与[动态路由段](../file-conventions/dynamic-routes.md)配合，在构建时而不是在请求时按需[**静态生成**](../../glossary.md#prerendering)路由。

`generateStaticParams` 可用于：

- [页面](../file-conventions/page.md)（`page.tsx`/`page.js`）
- [布局](../file-conventions/layout.md)（`layout.tsx`/`layout.js`）
- [路由处理器](../file-conventions/route.md)（`route.ts`/`route.js`）

**TypeScript**

```tsx title="app/blog/[slug]/page.tsx" 
// Return a list of `params` to populate the [slug] dynamic segment
export async function generateStaticParams() {
  const posts = await fetch('https://.../posts').then((res) => res.json())

  return posts.map((post) => ({
    slug: post.slug,
  }))
}

// Multiple versions of this page will be statically generated
// using the `params` returned by `generateStaticParams`
export default async function Page({
  params,
}: {
  params: Promise<{ slug: string }>
}) {
  const { slug } = await params
  // ...
}
```

**JavaScript**

```jsx title="app/blog/[slug]/page.js" 
// Return a list of `params` to populate the [slug] dynamic segment
export async function generateStaticParams() {
  const posts = await fetch('https://.../posts').then((res) => res.json())

  return posts.map((post) => ({
    slug: post.slug,
  }))
}

// Multiple versions of this page will be statically generated
// using the `params` returned by `generateStaticParams`
export default async function Page({ params }) {
  const { slug } = await params
  // ...
}
```

> **Good to know:**
>
> - [`dynamicParams`](../file-conventions/route-segment-config/dynamicParams.md) 选项控制是否渲染构建时未生成的路径。它仅在未使用 Cache Components 时可用。
> - 使用 [`ensureStatic = 'navigation'`](../file-conventions/route-segment-config/ensureStatic.md#navigation) 的动态路由必须返回至少一个 params 对象，且每个对象都必须包含该路由的所有动态参数。参见 [`generateStaticParams` 错误指南](https://nextjs.org/docs/messages/generate-static-params#with-ensurestatic)。
> - 你必须[从 `generateStaticParams` 返回空数组](#all-paths-at-runtime)，或者使用 [`export const dynamic = 'force-static'`](../../guides/caching-without-cache-components.md#dynamic)，才能在[运行时](#all-paths-at-runtime)重新验证（ISR）路径。
> - 在 `next dev` 期间，导航到某个路由时会调用 `generateStaticParams`。
> - 在 `next build` 期间，`generateStaticParams` 会在生成对应的布局或页面之前运行。
> - 在重新验证（ISR）期间，不会再次调用 `generateStaticParams`。
> - `generateStaticParams` 取代了 Pages Router 中的 [`getStaticPaths`](https://nextjs.org/docs/pages/api-reference/functions/get-static-paths) 函数。

## 参数

`options.params`（可选）

如果路由中有多个动态段使用 `generateStaticParams`，子级 `generateStaticParams` 函数会针对父级生成的每一组 `params` 执行一次。

`params` 对象包含父级 `generateStaticParams` 填充的 `params`，可用于[在子段中生成 `params`](#multiple-dynamic-segments-in-a-route)。

## 返回值

`generateStaticParams` 应返回一个对象数组，其中每个对象代表单个路由中已填充的动态段。

- 对象中的每个属性都是该路由需要填充的一个动态段。
- 属性名是段名，属性值是该段应被填充的内容。

| 示例路由                         | `generateStaticParams` 返回类型            |
| -------------------------------- | ----------------------------------------- |
| `/product/[id]`                  | `{ id: string }[]`                        |
| `/products/[category]/[product]` | `{ category: string, product: string }[]` |
| `/products/[...slug]`            | `{ slug: string[] }[]`                    |

## 单个动态段

**TypeScript**

```tsx title="app/product/[id]/page.tsx" 
export function generateStaticParams() {
  return [{ id: '1' }, { id: '2' }, { id: '3' }]
}

// Three versions of this page will be statically generated
// using the `params` returned by `generateStaticParams`
// - /product/1
// - /product/2
// - /product/3
export default async function Page({
  params,
}: {
  params: Promise<{ id: string }>
}) {
  const { id } = await params
  // ...
}
```

**JavaScript**

```jsx title="app/product/[id]/page.js" 
export function generateStaticParams() {
  return [{ id: '1' }, { id: '2' }, { id: '3' }]
}

// Three versions of this page will be statically generated
// using the `params` returned by `generateStaticParams`
// - /product/1
// - /product/2
// - /product/3
export default async function Page({ params }) {
  const { id } = await params
  // ...
}
```

## 多个动态段

**TypeScript**

```tsx title="app/products/[category]/[product]/page.tsx" 
export function generateStaticParams() {
  return [
    { category: 'a', product: '1' },
    { category: 'b', product: '2' },
    { category: 'c', product: '3' },
  ]
}

// Three versions of this page will be statically generated
// using the `params` returned by `generateStaticParams`
// - /products/a/1
// - /products/b/2
// - /products/c/3
export default async function Page({
  params,
}: {
  params: Promise<{ category: string; product: string }>
}) {
  const { category, product } = await params
  // ...
}
```

**JavaScript**

```jsx title="app/products/[category]/[product]/page.js" 
export function generateStaticParams() {
  return [
    { category: 'a', product: '1' },
    { category: 'b', product: '2' },
    { category: 'c', product: '3' },
  ]
}

// Three versions of this page will be statically generated
// using the `params` returned by `generateStaticParams`
// - /products/a/1
// - /products/b/2
// - /products/c/3
export default async function Page({ params }) {
  const { category, product } = await params
  // ...
}
```

## Catch-all 动态段

**TypeScript**

```tsx title="app/product/[...slug]/page.tsx" 
export function generateStaticParams() {
  return [{ slug: ['a', '1'] }, { slug: ['b', '2'] }, { slug: ['c', '3'] }]
}

// Three versions of this page will be statically generated
// using the `params` returned by `generateStaticParams`
// - /product/a/1
// - /product/b/2
// - /product/c/3
export default async function Page({
  params,
}: {
  params: Promise<{ slug: string[] }>
}) {
  const { slug } = await params
  // ...
}
```

**JavaScript**

```jsx title="app/product/[...slug]/page.js" 
export function generateStaticParams() {
  return [{ slug: ['a', '1'] }, { slug: ['b', '2'] }, { slug: ['c', '3'] }]
}

// Three versions of this page will be statically generated
// using the `params` returned by `generateStaticParams`
// - /product/a/1
// - /product/b/2
// - /product/c/3
export default async function Page({ params }) {
  const { slug } = await params
  // ...
}
```

## 示例

### 预渲染

#### 在构建时生成所有路径

要在构建时静态渲染所有路径，请把完整的路径列表传给 `generateStaticParams`：

**TypeScript**

```tsx title="app/blog/[slug]/page.tsx" 
export async function generateStaticParams() {
  const posts = await fetch('https://.../posts').then((res) => res.json())

  return posts.map((post) => ({
    slug: post.slug,
  }))
}
```

**JavaScript**

```jsx title="app/blog/[slug]/page.js" 
export async function generateStaticParams() {
  const posts = await fetch('https://.../posts').then((res) => res.json())

  return posts.map((post) => ({
    slug: post.slug,
  }))
}
```

#### 在构建时生成部分路径

要在构建时静态渲染一部分路径，其余路径在运行时首次访问时渲染，请返回部分路径列表：

**TypeScript**

```tsx title="app/blog/[slug]/page.tsx" 
export async function generateStaticParams() {
  const posts = await fetch('https://.../posts').then((res) => res.json())

  // Render the first 10 posts at build time
  return posts.slice(0, 10).map((post) => ({
    slug: post.slug,
  }))
}
```

**JavaScript**

```jsx title="app/blog/[slug]/page.js" 
export async function generateStaticParams() {
  const posts = await fetch('https://.../posts').then((res) => res.json())

  // Render the first 10 posts at build time
  return posts.slice(0, 10).map((post) => ({
    slug: post.slug,
  }))
}
```

然后，通过 [`dynamicParams`](../file-conventions/route-segment-config/dynamicParams.md) 段配置项，你可以控制访问一个未由 `generateStaticParams` 生成的动态段时会发生什么。

**TypeScript**

```tsx title="app/blog/[slug]/page.tsx" 
// All posts besides the top 10 will be a 404
export const dynamicParams = false

export async function generateStaticParams() {
  const posts = await fetch('https://.../posts').then((res) => res.json())
  const topPosts = posts.slice(0, 10)

  return topPosts.map((post) => ({
    slug: post.slug,
  }))
}
```

**JavaScript**

```jsx title="app/blog/[slug]/page.js" 
// All posts besides the top 10 will be a 404
export const dynamicParams = false

export async function generateStaticParams() {
  const posts = await fetch('https://.../posts').then((res) => res.json())
  const topPosts = posts.slice(0, 10)

  return topPosts.map((post) => ({
    slug: post.slug,
  }))
}
```

#### 在运行时生成所有路径

要在所有路径首次被访问时静态渲染它们，请返回空数组（构建时不会渲染任何路径），或者使用 [`export const dynamic = 'force-static'`](../../guides/caching-without-cache-components.md#dynamic)：

```jsx title="app/blog/[slug]/page.js"
export async function generateStaticParams() {
  return []
}
```

> **Good to know:**
>
> - 你必须始终从 `generateStaticParams` 返回一个数组，即使它是空的。否则，该路由会被动态渲染。

```jsx title="app/changelog/[slug]/page.js"
export const dynamic = 'force-static'
```

#### 配合 Cache Components

在动态路由中使用 [Cache Components](../../getting-started/caching.md) 时，`generateStaticParams` 必须返回**至少一个 param**。空数组会导致[构建错误](https://nextjs.org/docs/messages/empty-generate-static-params)。这样 Cache Components 才能验证你的路由不会在运行时错误地访问 `cookies()`、`headers()` 或 `searchParams`。

> **Good to know:**
>
> 如果你在构建时不知道实际的 param 值，可以返回一个占位 param（例如 `[{ slug: '__placeholder__' }]`）用于验证，然后在页面中用 `notFound()` 处理它。不过这会削弱构建时验证的效果，并可能导致运行时错误。

详细的逐步说明参见[动态路由一节](../file-conventions/dynamic-routes.md#with-cache-components)，或者参见[配合 Cache Components 的 ISR](../../guides/incremental-static-regeneration-cache-components.md)了解如何预渲染一部分路由、其余路由提供 App Shell。

### 配合路由处理器

你可以把 `generateStaticParams` 与[路由处理器](../file-conventions/route.md)一起使用，在构建时静态生成 API 响应：

**TypeScript**

```ts title="app/api/posts/[id]/route.ts" 
export async function generateStaticParams() {
  return [{ id: '1' }, { id: '2' }, { id: '3' }]
}

export async function GET(
  request: Request,
  { params }: RouteContext<'/api/posts/[id]'>
) {
  const { id } = await params
  // This will be statically generated for IDs 1, 2, and 3
  return Response.json({ id, title: `Post ${id}` })
}
```

**JavaScript**

```js title="app/api/posts/[id]/route.js" 
export async function generateStaticParams() {
  return [{ id: '1' }, { id: '2' }, { id: '3' }]
}

export async function GET(request, { params }) {
  const { id } = await params
  // This will be statically generated for IDs 1, 2, and 3
  return Response.json({ id, title: `Post ${id}` })
}
```

### 配合 Cache Components 的路由处理器

使用 [Cache Components](../../getting-started/caching.md) 时，结合 `use cache` 可获得最佳缓存效果：

```ts title="app/api/posts/[id]/route.ts"
export async function generateStaticParams() {
  return [{ id: '1' }, { id: '2' }, { id: '3' }]
}

async function getPost(id: Promise<string>) {
  'use cache'
  const resolvedId = await id
  const response = await fetch(`https://api.example.com/posts/${resolvedId}`)
  return response.json()
}

export async function GET(
  request: Request,
  { params }: RouteContext<'/api/posts/[id]'>
) {
  const post = await getPost(params.then((p) => p.id))
  return Response.json(post)
}
```

更多细节参见[路由处理器文档](../file-conventions/route.md#static-generation-with-generatestaticparams)。

### 禁用未指定路径的渲染

要防止未指定的路径在运行时被预渲染，请在路由段中添加 `export const dynamicParams = false` 选项。使用该配置项时，只会提供 `generateStaticParams` 提供的路径，未指定的路由会返回 404 或匹配到（在 [catch-all 路由](../file-conventions/dynamic-routes.md#catch-all-segments)的情况下）。

### 路由中的多个动态段

你可以为当前布局或页面之上（但**不能在其之下**）的动态段生成 params。例如，对于 `app/products/[category]/[product]` 路由：

- `app/products/[category]/[product]/page.js` 可以为 **`[category]` 和 `[product]` 两者**生成 params。
- `app/products/[category]/layout.js` **只能**为 `[category]` 生成 params。

为包含多个动态段的路由生成 params 有两种方法：

#### 自下而上生成 params

从子路由段开始生成多个动态段。

**TypeScript**

```tsx title="app/products/[category]/[product]/page.tsx" 
// Generate segments for both [category] and [product]
export async function generateStaticParams() {
  const products = await fetch('https://.../products').then((res) => res.json())

  return products.map((product) => ({
    category: product.category.slug,
    product: product.id,
  }))
}

export default function Page({
  params,
}: {
  params: Promise<{ category: string; product: string }>
}) {
  // ...
}
```

**JavaScript**

```jsx title="app/products/[category]/[product]/page.js" 
// Generate segments for both [category] and [product]
export async function generateStaticParams() {
  const products = await fetch('https://.../products').then((res) => res.json())

  return products.map((product) => ({
    category: product.category.slug,
    product: product.id,
  }))
}

export default function Page({ params }) {
  // ...
}
```

#### 自上而下生成 params

先为父段生成 params，再用结果生成子段。

**TypeScript**

```tsx title="app/products/[category]/layout.tsx" 
// Generate segments for [category]
export async function generateStaticParams() {
  const products = await fetch('https://.../products').then((res) => res.json())

  return products.map((product) => ({
    category: product.category.slug,
  }))
}

export default function Layout({
  params,
}: {
  params: Promise<{ category: string }>
}) {
  // ...
}
```

**JavaScript**

```jsx title="app/products/[category]/layout.js" 
// Generate segments for [category]
export async function generateStaticParams() {
  const products = await fetch('https://.../products').then((res) => res.json())

  return products.map((product) => ({
    category: product.category.slug,
  }))
}

export default function Layout({ params }) {
  // ...
}
```

子路由段的 `generateStaticParams` 函数会针对父级 `generateStaticParams` 生成的每个段执行一次。

子级 `generateStaticParams` 函数可以使用父级 `generateStaticParams` 函数返回的 `params` 来动态生成自己的段。

**TypeScript**

```tsx title="app/products/[category]/[product]/page.tsx" 
// Generate segments for [product] using the `params` passed from
// the parent segment's `generateStaticParams` function
export async function generateStaticParams({
  params: { category },
}: {
  params: { category: string }
}) {
  const products = await fetch(
    `https://.../products?category=${category}`
  ).then((res) => res.json())

  return products.map((product) => ({
    product: product.id,
  }))
}

export default function Page({
  params,
}: {
  params: Promise<{ category: string; product: string }>
}) {
  // ...
}
```

**JavaScript**

```jsx title="app/products/[category]/[product]/page.js" 
// Generate segments for [product] using the `params` passed from
// the parent segment's `generateStaticParams` function
export async function generateStaticParams({ params: { category } }) {
  const products = await fetch(
    `https://.../products?category=${category}`
  ).then((res) => res.json())

  return products.map((product) => ({
    product: product.id,
  }))
}

export default function Page({ params }) {
  // ...
}
```

注意，params 参数可以同步访问，且只包含父级段的 params。

> **Good to know:**
>
> 当父级动态段是[根参数](./next-root-params.md)时，你也可以在嵌套的 `generateStaticParams` 中从 `next/root-params` 模块调用它的 getter 来读取它。

为了获得类型补全，你可以结合 [`Page Props helper`](../file-conventions/page.md#page-props-helper) 或 [`Layout Props helper`](../file-conventions/layout.md#layout-props-helper) 使用 TypeScript 的 `Awaited` 辅助类型：

```ts title="app/products/[category]/[product]/page.tsx" 
export async function generateStaticParams({
  params: { category },
}: {
  params: Awaited<LayoutProps<'/products/[category]'>['params']>
}) {
  const products = await fetch(
    `https://.../products?category=${category}`
  ).then((res) => res.json())

  return products.map((product) => ({
    product: product.id,
  }))
}
```

> **Good to know:**
>
> 对于相同的数据，在所有以 `generate` 开头的函数、布局、页面和服务器组件中，`fetch` 请求会自动[记忆化](../../glossary.md#memoization)。如果 `fetch` 不可用，可以使用 React 的 [`cache`](https://react.dev/reference/react/cache)。

## 版本历史

| 版本      | 变更                               |
| --------- | ---------------------------------- |
| `v13.0.0` | 引入 `generateStaticParams`。      |
