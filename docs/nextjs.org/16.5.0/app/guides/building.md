---
source_url: https://nextjs.org/docs/app/guides/building
source_hash: sha256:24cab48488fa6e364509bc9746600deb1c350cf9b524baae8ae648954dee8c54
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 构建你的应用

运行 `next build` 会为生产环境编译你的应用，[预渲染](../glossary.md#prerendering)符合条件的路由，并打印一张路由表，展示每个路由是如何被提供的。

## `next build` 做了什么

当你运行 `next build` 时，构建会经历以下阶段：

1. **准备。** 加载[环境变量](./environment-variables.md)（`.env` 文件），校验你的 [`next.config`](../api-reference/config/next-config-js.md)，并生成[构建 ID](../api-reference/config/next-config-js/generateBuildId.md)。
2. **路由发现。** 扫描 `app/` 和 `pages/` 目录以查找路由，并检测 [`proxy`](../api-reference/file-conventions/proxy.md) 和 [`instrumentation`](../api-reference/file-conventions/instrumentation.md) 这类根级约定文件。生成 TypeScript 路由定义。
3. **编译。** 用 [Turbopack](../api-reference/turbopack.md)（或 webpack）打包客户端、服务端和边缘代码。转译 TypeScript 和 JSX，对未使用的代码做 tree-shaking，并优化 CSS 和字体。
4. **静态分析。** 对每个路由分类，判断是预渲染还是按需渲染。收集 [`generateStaticParams`](../api-reference/functions/generate-static-params.md) 的输出。启用 Cache Components 时，检查是否存在[阻塞预渲染的错误](https://nextjs.org/docs/messages/blocking-prerender-dynamic)。
5. **预渲染。** 把静态页面和 PPR 外壳预渲染为 HTML。为客户端导航生成 [RSC 负载](../getting-started/server-and-client-components.md#on-the-server)。
6. **输出。** 把构建结果写入 `.next/`。对于 [`output: 'standalone'`](./self-hosting.md)，只打包运行时所需的文件。对于 [`output: 'export'`](./static-exports.md)，生成完整的静态站点。打印路由表。

除非启用了 [`typescript.ignoreBuildErrors`](../api-reference/config/next-config-js/typescript.md)，否则构建会检查 TypeScript。

`next dev` 会把运行中的开发服务器状态和增量编译缓存存放在 `.next/dev`。删除或移动 `.next` 会丢弃这些状态，因此开发服务器必须重新生成它们。要运行一个隔离的生产构建，请配置单独的 [`distDir`](../api-reference/config/next-config-js/distDir.md)。

## 解读构建输出

构建命令取决于你的包管理器：

**pnpm**

```bash
pnpm build
```

**npm**

```bash
npm run build
```

**yarn**

```bash
yarn build
```

**bun**

```bash
bun run build
```

构建成功后，Next.js 会打印一张路由表，每个路由旁边带有一个符号。

这些符号会因是否启用 Cache Components 而不同。

### 未启用 Cache Components

未启用 Cache Components 时，App Router 页面和 Pages Router 路由使用以下渲染分类：

| 符号 | 名称    | 行为                                                                         |
| ---- | ------- | ---------------------------------------------------------------------------- |
| `○`  | 静态    | Next.js 把整个路由预渲染为 HTML。                                            |
| `●`  | SSG     | Next.js 把 `generateStaticParams` 或 `getStaticProps` 给出的路径预渲染为 HTML。 |
| `ƒ`  | 动态    | Next.js 按需渲染该路由。                                                     |

### 启用 Cache Components

启用 [Cache Components](../api-reference/config/next-config-js/cacheComponents.md) 后，[部分预渲染](../getting-started/caching.md#static-cached-and-streaming)是 App Router 页面唯一的渲染模型。对于这些页面，符号描述的是构建产出了多少 HTML：

| 符号 | 名称        | 行为                                                                          |
| ---- | ----------- | ----------------------------------------------------------------------------- |
| `○`  | 静态        | Next.js 把整个路由预渲染为 HTML。                                             |
| `◐`  | 部分预渲染  | Next.js 预渲染一个静态 HTML 外壳，并按需渲染其余内容。                        |
| `ƒ`  | 动态        | Next.js 按需渲染该路由。                                                      |

对于启用了 Cache Components 的页面，`ƒ` 表示构建接受了空的 HTML 预渲染结果。Next.js 会在请求时渲染该路由。动态路由还可以为 `generateStaticParams` 未返回的路径名包含一个回退。

### 其他路由条目

依赖请求的[路由处理器](../api-reference/file-conventions/route.md)（API 端点）、代理（Middleware）以及 `icon`、`opengraph-image`、`twitter-image` 这类动态元数据路由使用 `ƒ`。这些条目按需渲染，不使用 PPR。

### 预渲染校验

启用 Cache Components 后，`next build` 会校验每个 App Router 页面能否产出静态外壳。在 `<Suspense>` 之外使用 `params`、`cookies()`、`headers()` 等请求时值会产生[运行时数据错误](https://nextjs.org/docs/messages/blocking-prerender-runtime)。未缓存的数据会产生[未缓存数据错误](https://nextjs.org/docs/messages/blocking-prerender-dynamic)。每个错误都会链接到适用于该数据源的修复方法。

### 调试预渲染错误

生产构建默认会压缩服务端代码，并省略服务端 source map。使用 [`--debug-prerender`](../api-reference/cli/next.md#debugging-prerender-errors) 可获得更详细的堆栈跟踪和代码帧：

```bash title="Terminal"
next build --debug-prerender
```

该选项会禁用服务端压缩、启用服务端 source map，并防止某个路由失败就中断其余构建。

> **警告：**
>
> 不要部署用 `--debug-prerender` 生成的构建。这些构建包含调试选项，未针对生产环境优化。

### 只构建特定路由

在调试大型应用时，使用 [`--debug-build-paths`](../api-reference/cli/next.md#building-specific-routes) 只编译和预渲染选中的路由。该选项接受以逗号分隔的路径和 glob 模式。在模式前加 `!` 可将其排除。你也可以把它与 `--debug-prerender` 组合使用。

只有匹配的路由会出现在路由表中。当你选中某个 App Router 路由时，Next.js 还会包含内置的 `/_not-found` 路由。

## 示例

> **Good to know:**
>
> 下面的示例使用 [Cache Components](../api-reference/config/next-config-js/cacheComponents.md) 和[部分预取](../api-reference/config/next-config-js/partialPrefetching.md)，通过在 `next.config.ts` 中设置 `cacheComponents: true` 和 `partialPrefetching: true` 启用。未启用 Cache Components 时，路由符号和预渲染错误会有所不同。配置方法请参阅[启用 Cache Components](../getting-started/caching.md#enabling-cache-components)。

### 找出阻塞的工作

在这个示例中，一个商店应用有一个商品页面，带有动态的 `[id]` 段：

```txt
app/
├── layout.tsx
├── page.tsx
└── products/
    └── [id]/
        └── page.tsx
```

页面读取 `id` 参数以获取商品：

**TypeScript**

```tsx title="app/products/[id]/page.tsx" 
export default async function Page(props: PageProps<'/products/[id]'>) {
  const { id } = await props.params
  const res = await fetch(`https://api.example.com/products/${id}`)
  const product = await res.json()
  return <div>{product.name}</div>
}
```

**JavaScript**

```jsx title="app/products/[id]/page.js" 
export default async function Page({ params }) {
  const { id } = await params
  const res = await fetch(`https://api.example.com/products/${id}`)
  const product = await res.json()
  return <div>{product.name}</div>
}
```

运行 `next build`。Next.js 会尽可能预渲染每个路由，然后打印构建输出。在这个例子中，构建失败了：

```bash title="Terminal"
Error: Route "/products/[id]": Next.js encountered uncached or runtime data during prerendering.

`fetch(...)`, `cookies()`, `headers()`, `params`, `searchParams`, or `connection()` accessed outside of `<Suspense>` prevents the route from being prerendered, blocking the page load and leading to a slower user experience.

Ways to fix this:
  - [stream] Provide a placeholder with `<Suspense fallback={...}>` around the data access
  - [cache] For uncached data (`fetch`, database calls): cache the access with `"use cache"` (does not apply to `connection()`)
  - [block] Set `export const instant = false` to allow a blocking route

Learn more: https://nextjs.org/docs/messages/blocking-prerender-dynamic
    at body (<anonymous>)
    at html (<anonymous>)
To get a more detailed stack trace and pinpoint the issue, try one of the following:
  - Start the app in development mode by running `next dev`, then open "/products/[id]" in your browser to investigate the error.
  - Rerun the production build with `next build --debug-prerender` to generate better stack traces.
Error occurred prerendering page "/products/[id]".
```

错误显示请求时的工作阻塞了预渲染，但堆栈只指向 `body` 和 `html`，没有指出源码行。把两个调试选项组合使用，可以为商品路由生成详细的堆栈跟踪：

```bash title="Terminal"
next build --debug-prerender --debug-build-paths="app/products/[id]/page.tsx"
```

现在堆栈指向页面中第一个被阻塞的访问，即读取 `params`：

```bash title="Terminal"
Error: Route "/products/[id]": Next.js encountered uncached or runtime data during prerendering.
  ...
    at Page (app/products/[id]/page.tsx:2:30)
  1 | export default async function Page(props: PageProps<'/products/[id]'>) {
> 2 |   const { id } = await props.params
    |                              ^
  3 |   const res = await fetch(`https://api.example.com/products/${id}`)
  4 |   const product = await res.json()
```

详细的堆栈把 [`params`](../api-reference/file-conventions/page.md#params-optional) 的读取标识为第一个被阻塞的访问。

开发期间，`next dev` 会在开发覆盖层和终端中显示所有校验错误，并提供能解析到你源码的堆栈帧。你编辑时它会重新运行校验。开发工作流请参阅[确保即时导航](./instant-navigation.md)。

本指南后续部分使用生产构建，以便你对比每次改动对路由表的影响。

该错误会基于请求时的工作能否流式处理、能否缓存、或必须阻塞路由，给出三个选项。第一种做法会流式传输回退 UI。

### 流式渲染的商品页面

当路由有可用的 UI 可在请求时数据加载期间展示时，选择错误中的 `[stream]` 选项。Next.js 会预渲染该回退内容，随后在 params 和商品数据解析完成后用商品页面替换它。在这个路由中，[`loading.js`](../api-reference/file-conventions/loading.md) 文件提供回退内容：

**TypeScript**

```tsx title="app/products/[id]/loading.tsx" 
export default function Loading() {
  return <div>Loading...</div>
}
```

**JavaScript**

```jsx title="app/products/[id]/loading.js" 
export default function Loading() {
  return <div>Loading...</div>
}
```

`loading.js` 会把页面包在一个 `<Suspense>` 边界中，并使用 loading 组件作为其回退内容。Next.js 会把这个回退内容预渲染为商品路由的静态外壳。页面在请求时读取 params 并获取商品，然后用完成的内容替换回退内容。

要获得更细粒度的流式渲染，请只在需要请求时数据的组件周围添加显式的 `<Suspense>` 边界。这样页面中更多内容可以留在静态外壳里。请参阅[流式渲染](./streaming.md)。

构建应用：

```bash title="Terminal"
next build
```

构建通过了：

```bash title="Terminal"
Route (app)
┌ ○ /
├ ○ /_not-found
└ ◐ /products/[id]

○  (Static)             prerendered as static content
◐  (Partial Prerender)  prerendered as static HTML with dynamic server-streamed content
```

`◐` 符号表示该路由提供一个静态外壳，并流式传输其余内容。

### 预渲染的商品页面

该路由现在有了来自 `loading.js` 的整段回退内容。要为已知商品预渲染页面，请保留 `loading.js`，并使用 [`generateStaticParams`](../api-reference/functions/generate-static-params.md) 提供它们的 ID：

**TypeScript**

```tsx title="app/products/[id]/page.tsx" 
export async function generateStaticParams() {
  const res = await fetch('https://api.example.com/products')
  const products = await res.json()
  return products.slice(0, 12).map((product) => ({ id: product.id }))
}

export default async function Page(props: PageProps<'/products/[id]'>) {
  const { id } = await props.params
  const res = await fetch(`https://api.example.com/products/${id}`)
  const product = await res.json()
  return <div>{product.name}</div>
}
```

**JavaScript**

```jsx title="app/products/[id]/page.js" 
export async function generateStaticParams() {
  const res = await fetch('https://api.example.com/products')
  const products = await res.json()
  return products.slice(0, 12).map((product) => ({ id: product.id }))
}

export default async function Page({ params }) {
  const { id } = await params
  const res = await fetch(`https://api.example.com/products/${id}`)
  const product = await res.json()
  return <div>{product.name}</div>
}
```

重新构建应用：

```bash title="Terminal"
next build
```

Next.js 现在会尝试为每个商品 ID 预渲染一个页面：

```bash title="Terminal"
Route (app)
┌ ○ /
├ ○ /_not-found
└   /products/[id]      # Route pattern group
  ├ ◐ /products/[id]    # Fallback row
  ├ ◐ /products/1       # Product content streams into the static shell
  ├ ◐ /products/2
  └ ◐ [+10 more paths]

○  (Static)             prerendered as static content
◐  (Partial Prerender)  prerendered as static HTML with dynamic server-streamed content
```

未标记的 `/products/[id]` 行把该路由的输出归组在它下面。当预渲染的路径多到表格放不下时，Next.js 会打印一个简短的列表，并以 `[+N more paths]` 结尾。每个缩进的行仍然是 `◐`。`loading.js` 回退内容会被预渲染，随后商品在请求时加载并流入该外壳。

> **Good to know:**
>
> `generateStaticParams` 是可选的。当一组路径名在构建时已知且值得预渲染时使用它。启用 Cache Components 后，它必须至少返回一个参数。返回空数组会导致[构建错误](https://nextjs.org/docs/messages/empty-generate-static-params)。

### 缓存商品数据

当商品查询可以跨请求复用、而不必为每位访问者执行时，选择错误中的 `[cache]` 选项。缓存让 Next.js 在预渲染已知商品时把商品数据一并包含进去，从而为这些路径产出完整的 HTML。给查询加上 `use cache`：

**TypeScript**

```tsx title="app/products/[id]/page.tsx" 
export async function generateStaticParams() {
  const res = await fetch('https://api.example.com/products')
  const products = await res.json()
  return products.slice(0, 12).map((product) => ({ id: product.id }))
}

async function getProduct(id: string) {
  'use cache'
  const res = await fetch(`https://api.example.com/products/${id}`)
  return res.json()
}

export default async function Page(props: PageProps<'/products/[id]'>) {
  const { id } = await props.params
  const product = await getProduct(id)
  return <div>{product.name}</div>
}
```

**JavaScript**

```jsx title="app/products/[id]/page.js" 
export async function generateStaticParams() {
  const res = await fetch('https://api.example.com/products')
  const products = await res.json()
  return products.slice(0, 12).map((product) => ({ id: product.id }))
}

async function getProduct(id) {
  'use cache'
  const res = await fetch(`https://api.example.com/products/${id}`)
  return res.json()
}

export default async function Page({ params }) {
  const { id } = await params
  const product = await getProduct(id)
  return <div>{product.name}</div>
}
```

重新构建应用后，列出的参数会显示为 `○`。它们的参数已知且数据已缓存，因此 Next.js 会把每个页面完整预渲染。回退行仍然是 `◐`：

```bash title="Terminal"
Route (app)
┌ ○ /
├ ○ /_not-found
└   /products/[id]      # Route pattern group
  ├ ◐ /products/[id]    # Fallback row
  ├ ○ /products/1       # Full HTML prerender
  ├ ○ /products/2
  └ ○ [+10 more paths]

○  (Static)             prerendered as static content
◐  (Partial Prerender)  prerendered as static HTML with dynamic server-streamed content
```

`/products/[id]` 回退代表 `generateStaticParams` 未返回的商品 ID。它保持 `◐`，因为构建并不知道每一个商品 ID。首次访问未列出的商品时，[部分预取](../api-reference/config/next-config-js/partialPrefetching.md)会立即提供 `loading.js` 回退内容，同时 Next.js 为该 ID 渲染页面并将其存入 [ISR 缓存](../glossary.md#incremental-static-regeneration-isr)。之后的访问会收到已完成的页面，而不是回退内容。完整的升级流程请参阅[使用 Cache Components 的 ISR](./incremental-static-regeneration-cache-components.md)。

包含已缓存函数或组件的路由还可能显示 `Revalidate` 和 `Expire` 列。路由会报告它包含的所有缓存中最短的 `revalidate` 和 `expire`。当没有显式调用 [`cacheLife`](../api-reference/functions/cacheLife.md) 时，缓存使用 [`default` 配置](../api-reference/functions/cacheLife.md#preset-cache-profiles)。一个渲染相同缓存数据的 `/products` 列表页会产生如下输出：

```bash title="Terminal"
Route (app)           Revalidate  Expire
┌ ○ /
├ ○ /_not-found
├ ○ /products                15m      1y
└   /products/[id]
  ├ ◐ /products/[id]
  ├ ○ /products/1            15m      1y
  ├ ○ /products/2            15m      1y
  └ ○ [+10 more paths]
```

默认的 [`use cache` 配置](../api-reference/functions/cacheLife.md#preset-cache-profiles)会在 15 分钟后重新验证。该路由默认的 [`expireTime`](../api-reference/config/next-config-js/expireTime.md) 是一年，因此表格显示 `15m` 和 `1y`。你可以在 `next.config.ts` 中配置这两个值。

### 阻塞的商品页面

当等待请求时工作对这条路由来说是正确的行为时，选择错误中的 `[block]` 选项。该路由可能需要在响应前拿到完整结果，或者你可能希望在[逐步采用 Cache Components](./migrating-to-cache-components.md#adopting-incrementally)期间推迟一次困难的重构。

假设这条商品路由暂时需要保持阻塞。保留 `generateStaticParams`，删除 `loading` 文件和 `use cache` 指令，然后设置 `instant = false`：

**TypeScript**

```tsx title="app/products/[id]/page.tsx" 
import { notFound } from 'next/navigation'

export const instant = false

export async function generateStaticParams() {
  const res = await fetch('https://api.example.com/products')
  const products = await res.json()
  return products.slice(0, 12).map((product) => ({ id: product.id }))
}

export default async function Page(props: PageProps<'/products/[id]'>) {
  const { id } = await props.params
  const res = await fetch(`https://api.example.com/products/${id}`)
  if (!res.ok) {
    notFound()
  }
  const product = await res.json()
  return <div>{product.name}</div>
}
```

**JavaScript**

```jsx title="app/products/[id]/page.js" 
import { notFound } from 'next/navigation'

export const instant = false

export async function generateStaticParams() {
  const res = await fetch('https://api.example.com/products')
  const products = await res.json()
  return products.slice(0, 12).map((product) => ({ id: product.id }))
}

export default async function Page({ params }) {
  const { id } = await params
  const res = await fetch(`https://api.example.com/products/${id}`)
  if (!res.ok) {
    notFound()
  }
  const product = await res.json()
  return <div>{product.name}</div>
}
```

去掉 `loading` 边界后，页面在等待 `params` 和商品查询期间无法渲染任何回退内容。移除 `use cache` 意味着该查询也会针对每个请求执行。客户端导航期间，当前页面会一直可见，直到商品页面或未找到 UI 就绪。

[`instant = false`](../api-reference/file-conventions/route-segment-config/instant.md) 会为该路由禁用即时导航校验，包括静态外壳非空检查。这让导航可以等待商品页面或未找到 UI，同时路由仍可预渲染。

构建输出现在显示：

```bash title="Terminal"
Route (app)
┌ ○ /
├ ○ /_not-found
└   /products/[id]      # Route pattern group
  ├ ƒ /products/[id]    # Empty fallback for unlisted IDs
  ├ ƒ /products/1       # Rendered on request with no HTML prerender
  ├ ƒ /products/2
  └ ƒ [+10 more paths]

○  (Static)   prerendered as static content
ƒ  (Dynamic)  server-rendered on demand
```

缩进的 `/products/[id]` 行是 `generateStaticParams` 未返回的 ID 的回退。其他缩进的行是生成的商品路径。商品查询在生成的路径产出 HTML 之前阻塞它们，而 `params` 先阻塞回退。每次预渲染都是空的，因而使用 `ƒ`。当共享布局把 `children` 包在 `<Suspense>` 中时，Next.js 会保留其回退内容作为静态外壳，并改用 `◐`。

[`Math.random()`](https://nextjs.org/docs/messages/blocking-prerender-random)、[`new Date()`](https://nextjs.org/docs/messages/blocking-prerender-current-time) 和 [`crypto.randomUUID()`](https://nextjs.org/docs/messages/blocking-prerender-crypto) 这类同步值仍然会导致预渲染错误。

## 下一步

进一步了解部署、缓存以及配置生产构建。

- [部署](../getting-started/deploying.md)：了解如何部署你的 Next.js 应用。
- [缓存](../getting-started/caching.md)：了解如何在 Next.js 中缓存数据和 UI
- [使用 Cache Components 的 ISR](./incremental-static-regeneration-cache-components.md)：了解如何预渲染一部分动态路由，为其余路由提供 App Shell，并在首次访问后升级它们。
- [CI 构建缓存](./ci-build-caching.md)：了解如何配置 CI 以缓存 Next.js 构建
