---
source_url: https://nextjs.org/docs/app/guides/migrating-to-cache-components
source_hash: sha256:84809bc73217da09173cbf949943f97489ba26d5c0da9f22fea559f333b5c69e
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 迁移到 Cache Components

启用 [Cache Components](../api-reference/config/next-config-js/cacheComponents.md) 后，`dynamic`、`revalidate` 和 `fetchCache` 之类的路由段配置会被 [`use cache`](../api-reference/directives/use-cache.md) 和 [`cacheLife`](../api-reference/functions/cacheLife.md) 取代。

迁移由**即时导航验证**驱动。启用 Cache Components 后，Next.js 会在开发环境中验证导航进入每个路由时是否能立即渲染，并把会阻塞渲染的代码以错误或提示的形式呈现出来。

## 使用采用 skill（推荐）

[`next-cache-components-adoption`](./ai-agents.md#next-cache-components-adoption) skill 会结合编码代理来推进这次迁移，一次处理一个功能，并在每个功能边界处与你确认。它支持两种模式：

- **增量式。** 先开一个机械式的 PR，让每个路由退出验证，然后以跟进 PR 的形式逐个交付功能。这样可以把下文[增量采用](#adopting-incrementally)的流程自动化。
- **直接式。** 在一个分支上就地采用所有路由。

安装该 skill：

```bash title="Terminal"
npx skills add vercel/next.js --skill next-cache-components-adoption
```

然后把这个提示词交给代理：

在这个项目中使用 next-cache-components-adoption skill 采用 Cache Components。

## 或者手动迁移

手动迁移现有应用需要按顺序执行以下几个步骤：

1. 在 `next.config.ts` 中[启用 Cache Components](#enable-cache-components)。
2. 决定你的策略：现在就转换所有路由，还是先[让路由退出验证](#opting-out-of-validation)、再逐个转换，从而[增量采用](#adopting-incrementally)。
3. [跟随它呈现的验证错误和提示](#following-validation)，用 Cache Components 的等价方案替换每个路由段配置，并用 [`use cache`](../api-reference/directives/use-cache.md) 缓存未缓存的数据，或把运行时数据包裹在 [`<Suspense>`](https://react.dev/reference/react/Suspense) 中。下面按配置项和 API 分节的内容涵盖了每一项。

你现有的 `fetch` 和 `unstable_cache` 缓存仍然有效。迁移 `unstable_cache` 是可选的，可以之后再做。

有些场景有各自的步骤：

- 对于带有动态参数的路由，请遵循 [`generateStaticParams`](#generatestaticparams-and-dynamicparams) 的指引。
- 对于元数据，请遵循 [`generateMetadata` 和 `generateViewport`](#generatemetadata-and-generateviewport) 的指引。

下面的各节涵盖了每一项配置和 API，以及在 Cache Components 下应当如何处理它。

## 启用 Cache Components

Cache Components 需要 Next.js 16。如果你使用的是 Next.js 15 或更早版本，请先按照[版本 16 升级指南](upgrading/version-16.md)升级。如果来自更早的版本，请依次完成[升级指南](./upgrading.md)到达 16 之后再继续。

然后在 `next.config.ts` 中启用 [`cacheComponents`](../api-reference/config/next-config-js/cacheComponents.md) 标志：

```ts title="next.config.ts"
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  cacheComponents: true,
}

export default nextConfig
```

> **Good to know：**
>
> 如果你之前在使用 `experimental.dynamicIO` 或 `experimental.useCache`，`cacheComponents` 会取代它们。参见[版本 16 升级指南](upgrading/version-16.md#experimentaldynamicio-and-experimentalusecache)。

启用该标志后，仍然导出 `dynamic`、`revalidate` 或 `fetchCache` 的路由段会报错。先替换这些配置。下面各节说明了每一项应当如何处理。

## 退出验证

一条验证提示或错误会告诉你某个路由无法立即渲染。按建议解决它：用 [`use cache`](../api-reference/directives/use-cache.md) 缓存数据，或把它包裹在 [`<Suspense>`](https://react.dev/reference/react/Suspense) 中。如果暂时还没准备好处理，可以在报出问题的段（布局、页面或并行插槽）上把 [`instant`](../api-reference/file-conventions/route-segment-config/instant.md) 配置设为 `false`，之后再回来处理。

```tsx title="app/dashboard/layout.tsx"
export const instant = false
```

> **Good to know：**
>
> `instant = false` 把一个段标记为*允许阻塞*。它不会强制路由变为动态，因此真正可预渲染的路由仍会产出静态 shell。它也不会清除同步 IO 构建错误：`new Date()`、`Math.random()` 和 `crypto.randomUUID()` 这类调用仍然会使预渲染失败。参见[增量采用](#adopting-incrementally)。

## 增量采用

你不必一次性迁移所有路由。`instant = false` 让你先让整个应用能构建并运行起来，然后逐个转换路由：

1. **启用该标志并迁移每个路由段配置。** 按下面相关小节处理 [`dynamic = "force-dynamic"`](#dynamic--force-dynamic)、[`dynamic = "force-static"`](#dynamic--force-static)、[`dynamic = "error"`](#dynamic--error)、[`revalidate`](#revalidate) 和 [`fetchCache`](#fetchcache)。对于带有动态参数的路由，还要遵循 [`generateStaticParams`](#generatestaticparams-and-dynamicparams) 的指引。仍能立即渲染的路由无需进一步处理。

2. **让尚未准备好的路由退出验证。** 在出现提示或错误的地方，在报出问题的段上设置 `instant = false`。要在整个应用中一次完成，可以运行 [`cache-components-instant-false`](upgrading/codemods.md#cache-components-instant-false) codemod，它会为每个尚未声明 `instant` 的 `page`、`layout` 和 `default` 添加退出配置：

   ```bash title="Terminal"
   npx @next/codemod@canary cache-components-instant-false ./app
   ```

   > **Good to know：**
   >
   > 在 `src/` 项目中请传入 `./src/app`。路径写错会报告 `0 ok` 而不会报错，所以请核对文件数量。

   应用可以继续构建和提供服务，只是被退出的路由暂时推迟了验证。

3. **修复同步 IO 错误。** 设置 `instant = false` 不会清除 [`Date.now()` 或 `new Date()`](https://nextjs.org/docs/messages/blocking-prerender-current-time)、[`Math.random()`](https://nextjs.org/docs/messages/blocking-prerender-random) 或 [crypto API](https://nextjs.org/docs/messages/blocking-prerender-crypto) 导致的预渲染错误。如果服务器组件需要一个最新值，请把该组件包裹在 `<Suspense>` 中，并在读取之前 [await `io()`](../api-reference/functions/io.md)。如果该值可以共享，则改为缓存它。如果客户端组件在渲染期间读取该值，请[把它包裹在 Suspense 中](https://nextjs.org/docs/messages/blocking-prerender-current-time-client#wrap-in-or-move-into-suspense)。

4. **逐个转换路由。** 从某个路由移除 `instant = false`，然后通过用 [`use cache`](../api-reference/directives/use-cache.md) 缓存数据或把运行时数据包裹在 [`<Suspense>`](https://react.dev/reference/react/Suspense) 中来解决它的提示。重复此过程，直到没有路由再退出验证。

## 跟随验证

Cache Components 会在开发环境中验证你的路由，并在开发浮层中呈现错误和提示。其中一些看起来像下面这样，会指出受影响的组件并给出修复方向：

缓存：[缓存该组件或数据](https://nextjs.org/docs/messages/blocking-prerender-dynamic#cache-the-component-or-data)

```
async function Posts() {
  "use cache"
  return <List items={…} />
}
```

流式渲染：[用 Suspense 包裹或移入 Suspense](https://nextjs.org/docs/messages/blocking-prerender-dynamic#wrap-in-or-move-into-suspense)

```
<Suspense fallback={…}>
  <DataChild />
</Suspense>
```

每张卡片都可以点击，打开后会有模式说明、代码示例和权衡分析。逐一处理这些提示和错误，直到它们消失。关于完整的验证流程、DevTools 和 CI 测试，请参阅[即时导航指南](./instant-navigation.md)。

提示不会出现在 HTTP 响应中。在开发环境中，有问题的路由仍会返回 `200` 和渲染好的 HTML。提示只会出现在开发浮层、开发服务器日志或 [MCP `get_errors` 工具](./mcp.md)中。要查看它们，请读取浮层（或查询 MCP）。

## `dynamic = "force-dynamic"`

**移除该配置。** 在没有 Cache Components 时，`dynamic = 'force-dynamic'` 会为每个请求渲染整个路由，并使其 `fetch` 请求不被缓存。使用 Cache Components 后，未缓存的数据和[请求时 API](../glossary.md#request-time-apis)本来就在请求时运行。Next.js 会预渲染它们周围的任何静态或缓存 UI。

移除该配置后，[跟随出现的任何验证错误或提示](#following-validation)。

**TypeScript**

```tsx title="app/page.tsx" 
// Before
export const dynamic = 'force-dynamic'

export default function Page() {
  return <div>...</div>
}
```

```tsx title="app/page.tsx" 
// After
export default function Page() {
  return <div>...</div>
}
```

**JavaScript**

```jsx title="app/page.js" 
// Before
export const dynamic = 'force-dynamic'

export default function Page() {
  return <div>...</div>
}
```

```jsx title="app/page.js" 
// After
export default function Page() {
  return <div>...</div>
}
```

## `dynamic = "force-static"`

**移除该配置，然后显式声明其缓存。** 在没有 Cache Components 时，`dynamic = 'force-static'` 会强制路由预渲染、缓存其数据，并使 `cookies()`、`headers()` 和 `useSearchParams()` 返回空值。

用 [`use cache`](../api-reference/directives/use-cache.md) 和合适的 [`cacheLife`](../api-reference/functions/cacheLife.md) 缓存应当复用的数据。移除该配置后，请求时 API 会读取真实的请求值。如果路由必须保持完全预渲染，请移除这些依赖。

**TypeScript**

```tsx title="app/page.tsx" 
// Before
export const dynamic = 'force-static'

export default async function Page() {
  const data = await fetch('https://api.example.com/data')
  return <div>...</div>
}
```

```tsx title="app/page.tsx" 
import { cacheLife } from 'next/cache'

// After
export default async function Page() {
  'use cache'
  cacheLife('max')
  const data = await fetch('https://api.example.com/data')
  return <div>...</div>
}
```

**JavaScript**

```jsx title="app/page.js" 
// Before
export const dynamic = 'force-static'

export default async function Page() {
  const data = await fetch('https://api.example.com/data')
  return <div>...</div>
}
```

```jsx title="app/page.js" 
import { cacheLife } from 'next/cache'

// After
export default async function Page() {
  'use cache'
  cacheLife('max')
  const data = await fetch('https://api.example.com/data')
  return <div>...</div>
}
```

### 强制静态输出

> **Good to know：**
>
> `ensureStatic` 在 Next.js 16.4 及以后版本可用。此步骤是可选的。只有在迁移之后路由仍有静态输出要求时，才添加它。

要要求路由完全静态，请在迁移其缓存之后添加 [`ensureStatic = 'navigation'`](../api-reference/file-conventions/route-segment-config/ensureStatic.md#navigation)：

**TypeScript**

```tsx title="app/page.tsx" 
export const ensureStatic = 'navigation'
```

**JavaScript**

```jsx title="app/page.js" 
export const ensureStatic = 'navigation'
```

与 `dynamic = 'force-static'` 不同，`ensureStatic` 不会让请求时 API 返回空值。如果有请求专属的服务器工作导致路由无法预渲染，它会报错。如果只需 App Shell 或按链接预取保持静态，请选择限制更宽松的级别。参见[保持页面静态](./keeping-pages-static.md)。

## `dynamic = "error"`

**移除该配置。** 在没有 Cache Components 时，`dynamic = 'error'` 要求路由预渲染，并把 `fetch` 请求默认视为已缓存。只有当未缓存的数据或请求时 API 阻碍预渲染时，它才会报错。

移除该配置后，`fetch` 不再继承那个默认的缓存行为。要保留路由现有的缓存行为，请把这些请求包裹在 [`use cache`](../api-reference/directives/use-cache.md) 中，并用 [`cacheLife`](../api-reference/functions/cacheLife.md) 设置其生命周期。如果该路由并不依赖该默认值，则无需替代方案。

### 强制静态验证

> **Good to know：**
>
> `ensureStatic` 在 Next.js 16.4 及以后版本可用。此步骤是可选的。只有在迁移之后路由仍有静态输出要求时，才添加它。

要要求路由完全静态，请先把路由的缓存显式化，然后添加 [`ensureStatic = 'navigation'`](../api-reference/file-conventions/route-segment-config/ensureStatic.md#navigation)：

**TypeScript**

```tsx title="app/page.tsx" 
export const ensureStatic = 'navigation'
```

**JavaScript**

```jsx title="app/page.js" 
export const ensureStatic = 'navigation'
```

如果只需 App Shell 或按链接预取保持静态，请使用限制更宽松的级别。关于如何选择级别，请参阅[保持页面静态](./keeping-pages-static.md)。

## `revalidate`

**把大于零的重新验证时间替换为 `cacheLife`。** 在没有 Cache Components 时，`revalidate` 为整个路由设置默认的重新验证时间。使用 Cache Components 后，请把 [`use cache`](../api-reference/directives/use-cache.md) 放在应当缓存的数据或 UI 周围，然后用 [`cacheLife`](../api-reference/functions/cacheLife.md) 设置其生命周期。

**TypeScript**

```tsx title="app/page.tsx" 
// Before
export const revalidate = 3600 // 1 hour

export default async function Page() {
  return <div>...</div>
}
```

```tsx title="app/page.tsx" 
// After
import { cacheLife } from 'next/cache'

export default async function Page() {
  'use cache'
  cacheLife('hours')
  return <div>...</div>
}
```

**JavaScript**

```jsx title="app/page.js" 
// Before
export const revalidate = 3600 // 1 hour

export default async function Page() {
  return <div>...</div>
}
```

```jsx title="app/page.js" 
// After
import { cacheLife } from 'next/cache'

export default async function Page() {
  'use cache'
  cacheLife('hours')
  return <div>...</div>
}
```

> **Good to know：**
>
> 如果你的 `revalidate` 值与内置的 [`cacheLife`](../api-reference/functions/cacheLife.md) 预设（`'seconds'`、`'minutes'`、`'hours'`、`'days'`、`'weeks'`、`'max'`）不匹配，请选择最接近的一个，或定义[自定义预设](../api-reference/functions/cacheLife.md#custom-cache-profiles)来匹配你的约定。当内置预设（包括 `default`）的时间不符合应用的缓存需求时，你也可以[重新定义内置预设](../api-reference/functions/cacheLife.md#overriding-the-default-cache-profiles)。

对于 `revalidate = 0`，移除该配置。使用 Cache Components 时，未缓存的数据本来就在请求时运行。当数据必须为每个请求运行时，请把它留在 `use cache` 作用域之外。

## `fetchCache`

**移除该配置，并在数据源处设置缓存。** 在没有 Cache Components 时，`fetchCache` 会改变或限制路由中每个 `fetch` 请求的 `cache` 选项。使用 Cache Components 后，fetch 默认不缓存，除非它们在 `use cache` 作用域内运行。

对于 `default-cache`、`only-cache` 或 `force-cache`，请把应当保持缓存的数据包裹在 [`use cache`](../api-reference/directives/use-cache.md) 中。对于 `default-no-store`、`only-no-store` 或 `force-no-store`，请把数据留在缓存作用域之外。如果 `force-no-store` 之前覆盖了某个显式的缓存选项，也请一并移除该选项。

**TypeScript**

```tsx title="app/page.tsx" 
// Before
export const fetchCache = 'force-cache'
```

```tsx title="app/page.tsx" 
// After
export default async function Page() {
  'use cache'
  // All fetches here are cached
  return <div>...</div>
}
```

**JavaScript**

```jsx title="app/page.js" 
// Before
export const fetchCache = 'force-cache'
```

```jsx title="app/page.js" 
// After
export default async function Page() {
  'use cache'
  // All fetches here are cached
  return <div>...</div>
}
```

## `fetch` 的缓存选项

**把 `cache` 和 `next` 选项移到 `use cache`。**

在没有 Cache Components 时，你用 `cache: 'force-cache'` 缓存请求，并用 `next: { revalidate, tags }` 调整它。

使用 Cache Components 后，请把该 fetch 包裹在 [`use cache`](../api-reference/directives/use-cache.md) 函数中。该作用域内的 fetch 会自动被缓存，而 `revalidate` 和 `tags` 则分别变成 [`cacheLife`](../api-reference/functions/cacheLife.md) 和 [`cacheTag`](../api-reference/functions/cacheTag.md)。

**TypeScript**

```tsx title="app/page.tsx" 
// Before
export default async function Page() {
  const res = await fetch('https://api.example.com/data', {
    cache: 'force-cache',
    next: { revalidate: 3600, tags: ['data'] },
  })
  const data = await res.json()
  return <div>...</div>
}
```

```tsx title="app/page.tsx" 
// After
import { cacheLife, cacheTag } from 'next/cache'

async function getData() {
  'use cache'
  cacheLife('hours')
  cacheTag('data')
  const res = await fetch('https://api.example.com/data')
  return res.json()
}

export default async function Page() {
  const data = await getData()
  return <div>...</div>
}
```

**JavaScript**

```jsx title="app/page.js" 
// Before
export default async function Page() {
  const res = await fetch('https://api.example.com/data', {
    cache: 'force-cache',
    next: { revalidate: 3600, tags: ['data'] },
  })
  const data = await res.json()
  return <div>...</div>
}
```

```jsx title="app/page.js" 
// After
import { cacheLife, cacheTag } from 'next/cache'

async function getData() {
  'use cache'
  cacheLife('hours')
  cacheTag('data')
  const res = await fetch('https://api.example.com/data')
  return res.json()
}

export default async function Page() {
  const data = await getData()
  return <div>...</div>
}
```

注意持久性上的差异。`fetch` 数据缓存会跨部署和跨无服务器实例持久保存缓存的响应。

`use cache` 默认使用内存存储，因此其条目在无服务器实例被销毁时会丢失。如果需要能经受实例销毁的存储，请使用 [`use cache: remote`](../api-reference/directives/use-cache-remote.md) 或[缓存处理器](../api-reference/config/next-config-js/cacheHandlers.md)。使用持久化存储时，只要缓存函数的代码没有变化，条目还可以[跨部署持久保存](../api-reference/directives/use-cache-remote.md#persistence-across-deploys)。

## `unstable_cache`

**无需改动。**

`unstable_cache` 在 Cache Components 下仍然可用。你可以保留它，之后再迁移。

如果你选择迁移，请把被包裹的函数改为带有 `'use cache'` 指令的函数。缓存键会自动从参数派生，因此不再需要键片段数组，而 `options` 对象则对应 [`cacheLife`](../api-reference/functions/cacheLife.md) 和 [`cacheTag`](../api-reference/functions/cacheTag.md)。

**TypeScript**

```tsx title="app/lib/data.ts" 
// Before
import { unstable_cache } from 'next/cache'
import { db } from '@/lib/db'

export const getUser = unstable_cache(
  async (id: string) => {
    return db.query.users.findFirst({ where: eq(users.id, id) })
  },
  ['user'], // cache key prefix
  { tags: ['users'], revalidate: 3600 }
)
```

```tsx title="app/lib/data.ts" 
// After
import { cacheLife, cacheTag } from 'next/cache'
import { db } from '@/lib/db'

export async function getUser(id: string) {
  'use cache'
  cacheLife('hours')
  cacheTag('users')
  return db.query.users.findFirst({ where: eq(users.id, id) })
}
```

**JavaScript**

```js title="app/lib/data.js" 
// Before
import { unstable_cache } from 'next/cache'
import { db } from '@/lib/db'

export const getUser = unstable_cache(
  async (id) => {
    return db.query.users.findFirst({ where: eq(users.id, id) })
  },
  ['user'], // cache key prefix
  { tags: ['users'], revalidate: 3600 }
)
```

```js title="app/lib/data.js" 
// After
import { cacheLife, cacheTag } from 'next/cache'
import { db } from '@/lib/db'

export async function getUser(id) {
  'use cache'
  cacheLife('hours')
  cacheTag('users')
  return db.query.users.findFirst({ where: eq(users.id, id) })
}
```

与 `fetch` 数据缓存一样，`unstable_cache` 会跨部署和无服务器实例持久保存缓存值。使用 `use cache` 时，要实现同样的持久性需要持久化存储。存储细节请参阅上面的 [`fetch` 缓存选项](#fetch-cache-options)。

## `React.cache`

**通常无需改动。** `React.cache` 仍然会在一次 React 渲染内去重相同的调用。

不过，每个缓存函数都有独立的 React 缓存作用域。来自不同缓存函数的调用不会共享 `React.cache` 的结果，例如一个缓存函数预加载数据、另一个缓存函数使用该数据的情况。

当某个辅助函数读取请求数据，且相同的调用需要在不同缓存函数作用域之间共享工作时，请把 React 包装替换为 [`'use cache: private'`](../api-reference/directives/use-cache-private.md)。如果该函数只需要请求范围内的去重，请使用 `cacheLife({ stale: Infinity })`，这样它就不会降低路由的过期时间。私有缓存函数的结果在生产环境的请求之间不会存储在服务器缓存中。

## 按需重新验证（`revalidateTag`、`revalidatePath`、`updateTag`）

按需失效仍然通过给缓存数据打标签并在事件之后使其过期来工作。请在 `use cache` 函数内用 [`cacheTag`](../api-reference/functions/cacheTag.md) 给数据打标签，而不是使用 `fetch` 的 `next.tags` 选项，然后根据你想要的行为选择失效 API：

- [`updateTag`](../api-reference/functions/updateTag.md)：用于用户必须立即看到结果的修改（读己之写）。从服务器操作中调用时，它会让标签过期，使下一个请求等待新数据，而不是返回过期内容。
- [`revalidateTag`](../api-reference/functions/revalidateTag.md)：用于 stale-while-revalidate。第二个参数**必须**提供缓存预设，例如使用 `'max'` 在后台刷新的同时继续提供缓存数据。可在服务器操作和路由处理器中使用。
- [`revalidatePath`](../api-reference/functions/revalidatePath.md)：与之前的缓存模型相同。

`updateTag` 并非 Cache Components 独有（它在之前的缓存模型下也能用），但迁移是采用它的好时机。在服务器操作中完成修改之后，当用户应当立即看到自己的改动时，就用它。

**TypeScript**

```tsx title="app/actions.ts" 
'use server'
import { updateTag } from 'next/cache'

export async function createPost(formData: FormData) {
  // Create the post, then show it immediately on the next request
  updateTag('posts')
}
```

**JavaScript**

```js title="app/actions.js" 
'use server'
import { updateTag } from 'next/cache'

export async function createPost(formData) {
  // Create the post, then show it immediately on the next request
  updateTag('posts')
}
```

> **Good to know：**
>
> `updateTag` 只能从服务器操作中调用；在其他地方调用会抛错。在路由处理器或 webhook 中，请改用带缓存预设的 `revalidateTag`。

把 `'max'` 作为第二个参数传给 `revalidateTag`，即可用 stale-while-revalidate 语义使标签过期：

**TypeScript**

```tsx title="app/api/webhook/route.ts" 
// Before
import { revalidateTag } from 'next/cache'

export async function POST() {
  revalidateTag('posts')
  return Response.json({ ok: true })
}
```

```tsx title="app/api/webhook/route.ts" 
// After - Pass a cache profile
import { revalidateTag } from 'next/cache'

export async function POST() {
  revalidateTag('posts', 'max')
  return Response.json({ ok: true })
}
```

**JavaScript**

```js title="app/api/webhook/route.js" 
// Before
import { revalidateTag } from 'next/cache'

export async function POST() {
  revalidateTag('posts')
  return Response.json({ ok: true })
}
```

```js title="app/api/webhook/route.js" 
// After - Pass a cache profile
import { revalidateTag } from 'next/cache'

export async function POST() {
  revalidateTag('posts', 'max')
  return Response.json({ ok: true })
}
```

## `unstable_noStore`

**不再需要。** `unstable_noStore`（`noStore()`）让组件退出缓存。使用 Cache Components 后，除非你添加 `use cache`，否则什么都不会被缓存，因此你可以移除它。如果某个组件必须在请求时运行，请在该工作之前调用 [`connection()`](../api-reference/functions/connection.md) 并把它包裹在 `<Suspense>` 中。

**TypeScript**

```tsx title="app/page.tsx" 
// Before
import { unstable_noStore as noStore } from 'next/cache'

export default async function Page() {
  noStore()
  const data = await db.query('...')
  return <div>...</div>
}
```

```tsx title="app/page.tsx" 
// After - uncached by default, just remove noStore()
export default async function Page() {
  const data = await db.query('...')
  return <div>...</div>
}
```

**JavaScript**

```jsx title="app/page.js" 
// Before
import { unstable_noStore as noStore } from 'next/cache'

export default async function Page() {
  noStore()
  const data = await db.query('...')
  return <div>...</div>
}
```

```jsx title="app/page.js" 
// After - uncached by default, just remove noStore()
export default async function Page() {
  const data = await db.query('...')
  return <div>...</div>
}
```

## `generateStaticParams` 和 `dynamicParams`

Cache Components 改变了[动态路由](../api-reference/file-conventions/dynamic-routes.md)处理参数的方式。

### `generateStaticParams` 必须至少返回一个参数

**现在返回空数组会报错。** 在没有 Cache Components 时，返回 `[]` 会把每个路径都推迟到首次运行时访问。使用 Cache Components 后，[`generateStaticParams`](../api-reference/functions/generate-static-params.md) 必须至少返回一个参数，这样 Next.js 才能预渲染该路由，并验证它产出的[静态 shell](../glossary.md#static-shell)非空。空数组会引发 [`empty-generate-static-params`](https://nextjs.org/docs/messages/empty-generate-static-params)。

保留 `generateStaticParams` 并至少返回一个真实参数。移除该导出会让路由退出 ISR，于是 Next.js 会在每个请求时渲染它，即使它对数据使用了 `use cache`。阅读[使用 Cache Components 的 ISR](./incremental-static-regeneration-cache-components.md) 了解 `generateStaticParams` 如何预渲染动态路由，以及未列出的路径会有怎样的行为。

**TypeScript**

```tsx title="app/blog/[slug]/page.tsx" 
// Before - defer all paths to runtime
export async function generateStaticParams() {
  return []
}
```

```tsx title="app/blog/[slug]/page.tsx" 
// After - return at least one param to prerender
export async function generateStaticParams() {
  const posts = await fetch('https://.../posts').then((res) => res.json())
  return posts.slice(0, 1).map((post) => ({ slug: post.slug }))
}
```

**JavaScript**

```jsx title="app/blog/[slug]/page.js" 
// Before - defer all paths to runtime
export async function generateStaticParams() {
  return []
}
```

```jsx title="app/blog/[slug]/page.js" 
// After - return at least one param to prerender
export async function generateStaticParams() {
  const posts = await fetch('https://.../posts').then((res) => res.json())
  return posts.slice(0, 1).map((post) => ({ slug: post.slug }))
}
```

你没有返回的路径仍会在请求时提供服务。

> **Good to know：**
>
> 在未启用部分预取的情况下使用 `generateStaticParams` 时，请在 `<Suspense>` 之外 await `params`，以为未列出的路径保留 ISR。要在未列出的路径渲染时提供兜底内容，请启用[部分预取](../api-reference/config/next-config-js/partialPrefetching.md) 并在 `<Suspense>` 内 await `params`。详情请参阅[使用 Cache Components 的 ISR](./incremental-static-regeneration-cache-components.md)。

### 不支持 `dynamicParams`

启用 Cache Components 时，请移除 `dynamicParams` 导出。关于如何处理缺失的内容，请参阅[配合 Cache Components 使用 `dynamicParams`](../api-reference/file-conventions/route-segment-config/dynamicParams.md#with-cache-components)。

### 在 `<Suspense>` 内 await `params`

对于不使用 `generateStaticParams` 的路由，请把 `params` promise 传入 [`<Suspense>`](../api-reference/file-conventions/loading.md) 边界，而不是在组件顶部 await 它。这让 Next.js 可以在参数仍未知的情况下预渲染静态 shell。对于使用 `generateStaticParams` 的路由，请遵循上面的 ISR 指引。

**TypeScript**

```tsx title="app/blog/[slug]/page.tsx" 
// Before - awaiting params at the top blocks the shell
export default async function Page({
  params,
}: {
  params: Promise<{ slug: string }>
}) {
  const { slug } = await params
  return <Post slug={slug} />
}
```

```tsx title="app/blog/[slug]/page.tsx" 
import { Suspense } from 'react'

// After - await inside Suspense so the shell can prerender
export default function Page({ params }: PageProps<'/blog/[slug]'>) {
  return (
    <Suspense fallback={<div>Loading...</div>}>
      <Post params={params} />
    </Suspense>
  )
}

async function Post({ params }: Pick<PageProps<'/blog/[slug]'>, 'params'>) {
  const { slug } = await params
  // ...
}
```

**JavaScript**

```jsx title="app/blog/[slug]/page.js" 
// Before - awaiting params at the top blocks the shell
export default async function Page({ params }) {
  const { slug } = await params
  return <Post slug={slug} />
}
```

```jsx title="app/blog/[slug]/page.js" 
import { Suspense } from 'react'

// After - await inside Suspense so the shell can prerender
export default function Page({ params }) {
  return (
    <Suspense fallback={<div>Loading...</div>}>
      <Post params={params} />
    </Suspense>
  )
}

async function Post({ params }) {
  const { slug } = await params
  // ...
}
```

读取路由的客户端 hook 遵循相同的 Suspense 模式。当路由的路径名完全已知时，它们在预渲染期间就会解析，无需边界。当路径名依赖尚不已知的动态参数时，这些 hook 会在组件所在的位置挂起。例如，共享布局中的导航或面包屑会在 Next.js 为其下方任何带动态参数的路由生成静态 shell 时挂起。请把读取该 hook 的组件包裹在 `<Suspense>` 中（把读取下推到最小的叶子节点，以便其余部分保持预渲染），否则构建会失败：

- [`usePathname`](../api-reference/functions/use-pathname.md)
- [`useParams`](../api-reference/functions/use-params.md)
- [`useSelectedLayoutSegment`](../api-reference/functions/use-selected-layout-segment.md)
- [`useSelectedLayoutSegments`](../api-reference/functions/use-selected-layout-segments.md)

[`useSearchParams`](../api-reference/functions/use-search-params.md) hook 始终需要 `<Suspense>` 边界，因为搜索参数只有在请求时才知道。修复方法请参阅[Next.js 在 Suspense 之外的客户端组件中遇到了 URL 数据](https://nextjs.org/docs/messages/blocking-prerender-client-hook)。

## `cookies`、`headers` 和 `searchParams`

**把运行时数据访问包裹在 `<Suspense>` 中。** 在没有 Cache Components 时，读取 [`cookies()`](../api-reference/functions/cookies.md)、[`headers()`](../api-reference/functions/headers.md) 或 [`searchParams`](../api-reference/file-conventions/page.md#searchparams-optional) 会让整个路由进入动态渲染。使用 Cache Components 后，在 [`<Suspense>`](https://react.dev/reference/react/Suspense) 边界之外访问它们会触发 [**blocking-prerender-runtime** 提示](https://nextjs.org/docs/messages/blocking-prerender-runtime)。请把该访问移入被 `<Suspense>` 包裹的组件，这样页面其余部分会作为静态 shell 预渲染，而动态部分在请求时以流式方式送达。

**TypeScript**

```tsx title="app/page.tsx" 
import { cookies } from 'next/headers'

// Before - reading cookies at the top makes the whole route dynamic
export default async function Page() {
  const theme = (await cookies()).get('theme')?.value
  return <Dashboard theme={theme} />
}
```

```tsx title="app/page.tsx" 
import { cookies } from 'next/headers'
import { Suspense } from 'react'

// After - the page prerenders; only Dashboard streams at request time
export default function Page() {
  return (
    <Suspense fallback={<p>Loading...</p>}>
      <Dashboard />
    </Suspense>
  )
}

async function Dashboard() {
  const theme = (await cookies()).get('theme')?.value
  // ...
}
```

**JavaScript**

```jsx title="app/page.js" 
import { cookies } from 'next/headers'

// Before - reading cookies at the top makes the whole route dynamic
export default async function Page() {
  const theme = (await cookies()).get('theme')?.value
  return <Dashboard theme={theme} />
}
```

```jsx title="app/page.js" 
import { cookies } from 'next/headers'
import { Suspense } from 'react'

// After - the page prerenders; only Dashboard streams at request time
export default function Page() {
  return (
    <Suspense fallback={<p>Loading...</p>}>
      <Dashboard />
    </Suspense>
  )
}

async function Dashboard() {
  const theme = (await cookies()).get('theme')?.value
  // ...
}
```

你的页面以 props 形式接收 `params` 和 `searchParams`，两者都是 promise。应用同样的模式：把 promise 直接作为 prop 传给被 `<Suspense>` 包裹的组件，并在那里 `await` 它，而不是在页面顶部。你也可以用 `.then()` 就地解包该 promise 并向下传递普通值；类似模式请参阅[流式渲染](./streaming.md#push-dynamic-access-down)。

**TypeScript**

```tsx title="app/page.tsx" 
import { Suspense } from 'react'

export default function Page({ searchParams }: PageProps<'/'>) {
  return (
    <Suspense fallback={<p>Loading...</p>}>
      <Results searchParams={searchParams} />
    </Suspense>
  )
}

async function Results({ searchParams }: Pick<PageProps<'/'>, 'searchParams'>) {
  const { query } = await searchParams
  // ...
}
```

**JavaScript**

```jsx title="app/page.js" 
import { Suspense } from 'react'

export default function Page({ searchParams }) {
  return (
    <Suspense fallback={<p>Loading...</p>}>
      <Results searchParams={searchParams} />
    </Suspense>
  )
}

async function Results({ searchParams }) {
  const { query } = await searchParams
  // ...
}
```

> **Good to know：**
>
> 当 cookie 或 header 的值决定根布局中 `<html>` 元素的属性（`lang`、`dir`、`data-theme` 等）时，在服务器上读取它会使整个子树绑定到请求，因此没有可以包裹在 `<Suspense>` 中的子元素。在 `<head>` 中用内联 `<script>` 在绘制之前设置该属性可以保持 shell 静态；该模式请参阅[防止水合前的闪烁](./preventing-flash-before-hydration.md)。

## 路由处理器（`GET`）

**用 `use cache` 和 `cacheLife` 替换 `dynamic = 'force-static'` 和 `revalidate`。**

使用 Cache Components 后，`GET` [路由处理器](../api-reference/file-conventions/route.md)与页面遵循相同的模型：当它们不访问未缓存的数据或运行时数据时就会预渲染。移除 `dynamic` 和 `revalidate` 配置，并把应当被缓存的数据访问移入一个标记了 `use cache` 的独立函数。用 [`cacheLife`](../api-reference/functions/cacheLife.md) 设置其重新验证时间。该指令不能用于 `GET` 导出本身，因此处理器需要调用一个被缓存的辅助函数。

**TypeScript**

```ts title="app/api/products/route.ts" 
// Before
export const dynamic = 'force-static'

export async function GET() {
  const products = await db.query('SELECT * FROM products')
  return Response.json(products)
}
```

```ts title="app/api/products/route.ts" 
// After
import { cacheLife } from 'next/cache'

export async function GET() {
  const products = await getProducts()
  return Response.json(products)
}

async function getProducts() {
  'use cache'
  cacheLife('hours')
  return db.query('SELECT * FROM products')
}
```

**JavaScript**

```js title="app/api/products/route.js" 
// Before
export const dynamic = 'force-static'

export async function GET() {
  const products = await db.query('SELECT * FROM products')
  return Response.json(products)
}
```

```js title="app/api/products/route.js" 
// After
import { cacheLife } from 'next/cache'

export async function GET() {
  const products = await getProducts()
  return Response.json(products)
}

async function getProducts() {
  'use cache'
  cacheLife('hours')
  return db.query('SELECT * FROM products')
}
```

> **Good to know：**
>
> 在 `GET` 处理器中读取未缓存或运行时数据会通过**抛出**来退出预渲染。你之前围绕其他操作写的 `try/catch` 会捕获这次退出。如果 `catch` 块会记录该错误，就会给构建输出增加噪音。设置 `experimental.hideLogsAfterAbort: true` 可以隐藏退出之后产生的日志。

### 读取当前时间或随机值的 sitemap

**为用 `new Date()` 设置 `lastModified` 的 `sitemap` 函数添加 `use cache` 和 `cacheLife`。**

与 `GET` 导出不同，[`sitemap.js`](../api-reference/file-conventions/metadata/sitemap.md) 文件中的 `sitemap` 函数可以直接接受 `use cache` 指令，因此请把该函数改为 `async` 并为其添加该指令。示例请参阅[使用 Cache Components 预渲染 sitemap](../api-reference/file-conventions/metadata/sitemap.md#prerendering-with-cache-components)。

在 Cache Components 之前，读取当前时间的 sitemap 会在构建时预渲染。使用 Cache Components 且不加该指令时，sitemap 会在每个请求时生成，而构建不会报错。其他[随机值和时间戳](../getting-started/caching.md#random-values-and-timestamps)（例如 `Math.random()` 和 `crypto.randomUUID()`）也是如此。要确认结果，请查看 `next build` 打印的路由表，其中已预渲染的 sitemap 会标记为 `○`（Static）。

## `generateMetadata` 和 `generateViewport`

**用 `use cache` 缓存外部数据，或标记有意动态的页面。** 在 Cache Components 下，[`generateMetadata`](../api-reference/functions/generate-metadata.md) 和 [`generateViewport`](../api-reference/functions/generate-viewport.md) 遵循与组件相同的规则。如果它们在页面其余部分本来可预渲染的情况下读取运行时数据（`cookies()`、`headers()`、`params`、`searchParams`）或获取未缓存的数据，Next.js 会报错，使这一选择变得明确。如果元数据依赖外部数据而非运行时数据，请添加 `use cache`。

```tsx title="app/page.tsx" 
// Before
export async function generateMetadata() {
  const { title, description } = await db.query('site-metadata')
  return { title, description }
}
```

```tsx title="app/page.tsx" 
// After - cache external data
export async function generateMetadata() {
  'use cache'
  const { title, description } = await db.query('site-metadata')
  return { title, description }
}
```

如果元数据确实需要运行时数据，你不能把 `generateMetadata` 包裹在 `<Suspense>` 中。此时应改为在页面上添加一个动态标记组件，这样静态内容仍会预渲染，而元数据则以流式方式送达。

```tsx title="app/page.tsx" 
import { Suspense } from 'react'
import { connection } from 'next/server'

export async function generateMetadata() {
  // reads runtime data
  return { title: 'Personalized Title' }
}

async function DynamicMarker() {
  return (
    <Suspense fallback={null}>
      <Connection />
    </Suspense>
  )
}

async function Connection() {
  await connection()
  return null
}

export default function Page() {
  return (
    <>
      <article>Static content</article>
      <DynamicMarker />
    </>
  )
}
```

该标记不渲染任何 UI，因此它使用[空的兜底内容](./streaming.md#choosing-a-fallback)。

完整的修复选项和权衡分析，请参阅[配合 Cache Components 使用 `generateMetadata`](../api-reference/functions/generate-metadata.md#with-cache-components) 以及[配合 Cache Components 使用 `generateViewport`](../api-reference/functions/generate-viewport.md#with-cache-components)。

## `runtime = 'edge'`

**移除 `runtime` 导出。** Cache Components 需要 Node.js 运行时（这也是默认值），并且不支持 [`runtime` 路由段配置](../api-reference/file-conventions/route-segment-config/runtime.md)。即使设置为 `runtime = 'nodejs'`，也要移除该导出。如果路由使用了[已废弃](https://nextjs.org/docs/messages/edge-runtime-deprecated)的 `runtime = 'edge'` 导出，请移除它，并在需要边缘行为时使用[代理](../api-reference/file-conventions/proxy.md)。

## `experimental_ppr`

**已移除。请改为启用 `cacheComponents`。** Next.js 16 移除了实验性的部分预渲染标志（`experimental.ppr`）以及 `experimental_ppr` 路由段配置。部分预渲染现在已是 [Cache Components](../api-reference/config/next-config-js/cacheComponents.md) 的一部分，因此请从 `next.config` 中移除 `experimental.ppr`，并从各段中移除 `experimental_ppr`。有一个 [codemod](upgrading/codemods.md#remove-experimental_ppr-route-segment-config-from-app-router-pages-and-layouts) 可以帮你移除该段配置。

**TypeScript**

```tsx title="app/page.tsx" 
// Before - no longer needed
export const experimental_ppr = true

export default function Page() {
  return <div>...</div>
}
```

```tsx title="app/page.tsx" 
// After - remove it; cacheComponents enables Partial Prerendering
export default function Page() {
  return <div>...</div>
}
```

**JavaScript**

```jsx title="app/page.js" 
// Before - no longer needed
export const experimental_ppr = true

export default function Page() {
  return <div>...</div>
}
```

```jsx title="app/page.js" 
// After - remove it; cacheComponents enables Partial Prerendering
export default function Page() {
  return <div>...</div>
}
```

## UI 状态保留

**组件状态现在会跨导航保留。** 使用 Cache Components 后，Next.js 会以 React [`<Activity>`](https://react.dev/reference/react/Activity) 组件的 [`"hidden"`](https://react.dev/reference/react/Activity#activity) 模式保留路由，而不是卸载它们。副作用会正常清理并重新运行，但 `useState` 的值、表单输入和滚动位置在离开再返回时不再被重置。

如果你的代码依赖卸载来清除状态，你可能需要添加显式的重置逻辑：

- **下拉菜单和浮层**：返回导航时保持打开。请在 `useLayoutEffect` 的清理函数中关闭它们。
- **带有初始化逻辑的对话框**：如果状态被保留，依赖对话框状态的副作用（例如聚焦某个输入框）不会重新触发。请改为从 URL 派生对话框状态。
- **提交后的表单**：返回时输入值和 `useActionState` 的结果（成功/错误消息）会保留。尽可能在提交处理器或用户操作中重置，否则使用清理副作用。

每种模式的详细示例请参阅[跨导航保留 UI 状态](./preserving-ui-state.md)。

## 后续步骤

了解启用 Cache Components 后的其他行为变化。

- [优化静态 shell](./optimizing-the-static-shell.md)：了解如何使用 Cache Components 在请求时内容以流式渲染的同时，保持布局、导航和有用的加载状态可用。
- [即时导航](./instant-navigation.md)：了解如何组织应用以预取和预渲染更多内容，实现即时的页面加载和客户端导航。
- [保留 UI 状态](./preserving-ui-state.md)：了解 React 的 Activity 组件如何在 Next.js 中跨导航保留 UI 状态，以及如何控制哪些内容会被重置。
- [使用 Cache Components 的 ISR](./incremental-static-regeneration-cache-components.md)：了解如何预渲染动态路由的一个子集，为其余路由提供 App Shell，并在首次访问后升级它们。
- [缓存](../getting-started/caching.md)：了解如何在 Next.js 中缓存数据和 UI
