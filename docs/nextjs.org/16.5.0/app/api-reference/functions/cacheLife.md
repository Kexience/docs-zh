---
source_url: https://nextjs.org/docs/app/api-reference/functions/cacheLife
source_hash: sha256:8ae401b9f2e249471f20e85991b487d330a23bfb39334dcf59d2b64cf9ed766b
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# cacheLife

`cacheLife` 函数用于设置函数或组件的缓存生命周期。它应当与 [`use cache`](../directives/use-cache.md) 指令配合使用，并且位于该函数或组件的作用域内。

## 用法

### 基本设置

要使用 `cacheLife`，先在 `next.config.js` 文件中启用 [`cacheComponents` 标志](../config/next-config-js/cacheComponents.md)：

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  cacheComponents: true,
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
const nextConfig = {
  cacheComponents: true,
}

module.exports = nextConfig
```

`cacheLife` 只能在缓存指令作用域内使用。

在文件级别或异步函数、组件的顶部添加缓存指令（例如 `use cache`）。

`cacheLife` 不能在模块作用域中使用。在文件的顶层调用它会抛出错误。

> **Good to know:**
>
> - 我们建议在每个 `use cache` 作用域内都设置 `cacheLife`，这样在调用处就能清楚知道它的行为。省略它会让生命周期变成隐式的（应用 `default` 预设），从而更难推断，例如在[嵌套缓存作用域](#nested-caching-behavior)中。
> - 在定义缓存的同一个函数或组件中调用 `cacheLife`。不要把它抽象到共享工具函数里，这样才能让缓存行为保持显式且易于推断。
> - 如果调用 `cacheLife`，请确保每次函数调用只执行一次。你可以在不同的控制流分支中调用它，但每个请求只应执行一次。参见[条件式缓存生命周期](#conditional-cache-lifetimes)示例。

### 使用预设配置

Next.js 提供了覆盖常见缓存需求的预设缓存配置。每个配置在三方面取得平衡：

- 用户在多长时间内看到缓存内容而无需检查更新（客户端）
- 服务器多久生成一次新内容
- 旧内容何时彻底过期

根据内容的变化频率选择配置：

- **`seconds`** - 实时数据（股价、实时比分）
- **`minutes`** - 频繁更新（社交动态、新闻）
- **`hours`** - 每天多次更新（商品库存、天气）
- **`days`** - 每天更新（博客文章、资讯）
- **`weeks`** - 每周更新（播客、新闻通讯）
- **`max`** - 极少变化（法律页面、归档内容）

导入 `cacheLife` 并传入配置名：

```tsx highlight={1,5} title="app/blog/page.tsx"
'use cache'
import { cacheLife } from 'next/cache'

export default async function BlogPage() {
  cacheLife('days') // Blog content updated daily

  const posts = await getBlogPosts()
  return <div>{/* render posts */}</div>
}
```

配置名告诉 Next.js 如何缓存整个函数的输出。如果不调用 `cacheLife`，就会使用 `default` 配置。时序细节参见[预设缓存配置](#preset-cache-profiles)。

## 参考

### 缓存配置属性

缓存配置通过三个时序属性控制缓存行为：

- **[`stale`](#stale)**：客户端在多长时间内可以使用缓存数据而无需向服务器检查
- **[`revalidate`](#revalidate)**：超过这个时间后，下一次请求会触发后台刷新
- **[`expire`](#expire)**：在这个时间内没有请求的话，下一次请求会等待新内容

#### `stale`

**客户端：** 客户端在多长时间内可以使用缓存数据而无需向服务器检查。

在这段时间内，客户端路由器会立即显示缓存内容，不发任何网络请求。这段时间过后，路由器必须在下次导航或请求时向服务器检查。这能让页面从客户端缓存瞬时加载，但数据可能已经过时。

- 若省略，默认为 `default` 配置的 `stale` 值（5 分钟，参见 [`staleTimes`](../config/next-config-js/staleTimes.md)）
- 它还决定内容能否成为路由 [App Shell](../../glossary.md#app-shell) 的一部分。参见[预渲染行为](#prerendering-behavior)。

```tsx
cacheLife({ stale: 300 }) // 5 minutes
```

#### `revalidate`

服务器在后台重新生成缓存内容的频率。

- 当请求在这段时间之后到达时，服务器会：
  1. 立即返回缓存版本（如果有）
  2. 在后台重新生成内容
  3. 用新内容更新缓存
- 类似于[增量静态再生成（ISR）](../../guides/incremental-static-regeneration.md)
- 若省略，默认为 `default` 配置的 `revalidate` 值（15 分钟）

```tsx
cacheLife({ revalidate: 900 }) // 15 minutes
```

#### `expire`

服务器必须重新生成缓存内容之前的最长时间。

- 在这段时间内没有流量后，服务器会在下一次请求时同步重新生成内容
- 同时设置 `revalidate` 和 `expire` 时，`expire` 必须大于 `revalidate`。Next.js 会校验这一点，并对无效配置抛出错误。
- 若省略，默认为 `default` 配置的 `expire` 值（永不过期）

```tsx
cacheLife({ expire: 3600 }) // 1 hour
```

### 预设缓存配置

如果未指定配置，Next.js 会使用 `default` 配置。我们建议显式设置配置，让缓存行为保持清晰。

| **配置**  | **使用场景**       | `stale` | `revalidate` | `expire` |
| ----------- | -------------------------------------- | ---------- | ------------ | -------- |
| `default`   | 标准内容                       | 5 分钟  | 15 分钟   | 永不    |
| `seconds`   | 实时数据                         | 30 秒 | 1 秒     | 1 分钟 |
| `minutes`   | 频繁更新的内容             | 5 分钟  | 1 分钟     | 1 小时   |
| `hours`     | 每天多次更新的内容 | 5 分钟  | 1 小时       | 1 天   |
| `days`      | 每天更新的内容                  | 5 分钟  | 1 天        | 1 周   |
| `weeks`     | 每周更新的内容                 | 5 分钟  | 1 周       | 30 天  |
| `max`       | 极少变化的稳定内容     | 5 分钟  | 30 天      | 1 年   |

### 覆盖默认缓存配置

预设配置对应到熟悉的时间单位（`seconds`、`minutes`、`hours`、`days`、`weeks`），此外还有 `default` 和 `max`。你可以直接按原样使用，也可以在 `next.config.ts` 中重新定义其中任意一个，包括 `default` 和 `max`。内置名称在编辑器自动补全中仍然可用。

重新定义内置配置是受支持的用法，但请在项目中记录这一点，以便 `cacheLife('hours')` 这样的调用反映你设置的值，而不是预设值。以时间命名的配置带有直觉预期（`days` 读起来就是大约 24 小时），所以重新定义它们比重新定义 `default` 或 `max` 更容易让读者意外，因为后两者并不暗示具体时长。同样合理的做法是定义你自己的[自定义配置](#custom-cache-profiles)，而不是重载内置名称。

重新定义 `default` 还会改变 `use cache` 作用域未调用 `cacheLife` 时应用的生命周期。下面的示例把 `default` 设置为 1 小时重新验证：

```ts title="next.config.ts"
const nextConfig = {
  cacheComponents: true,
  cacheLife: {
    // Redefine the 'default' profile
    default: {
      stale: 300, // 5 minutes
      revalidate: 3600, // 1 hour
      expire: 86400, // 1 day
    },
  },
}

export default nextConfig
```

> **Good to know:**
>
> `cacheLife` 函数的类型签名会在 `next dev`、`next build` 或 [`next typegen`](../cli/next.md#next-typegen-options) 期间依据 `next.config.ts` 生成，因此被覆盖的配置在编辑器中的自动补全和 JSDoc 提示会反映你设置的值，而不是预设值。

### 自定义缓存配置

在 `next.config.ts` 中用自己的名称定义可复用的缓存配置：

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  cacheComponents: true,
  cacheLife: {
    biweekly: {
      stale: 60 * 60 * 24 * 14, // 14 days
      revalidate: 60 * 60 * 24, // 1 day
      expire: 60 * 60 * 24 * 14, // 14 days
    },
  },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
const nextConfig = {
  cacheComponents: true,
  cacheLife: {
    biweekly: {
      stale: 60 * 60 * 24 * 14, // 14 days
      revalidate: 60 * 60 * 24, // 1 day
      expire: 60 * 60 * 24 * 14, // 14 days
    },
  },
}

module.exports = nextConfig
```

上面的示例缓存 14 天，每天检查更新，并在 14 天后让缓存过期。之后你可以在整个应用中按名称引用这个配置：

> **Good to know:**
>
> 自定义配置中省略的任何属性都继承自 `default` 配置。直接传给 `cacheLife()` 的内联配置对象同样如此。

```tsx highlight={5} title="app/page.tsx"
'use cache'
import { cacheLife } from 'next/cache'

export default async function Page() {
  cacheLife('biweekly')
  return <div>Page</div>
}
```

### 内联缓存配置

对于一次性场景，直接把配置对象传给 `cacheLife`：

```tsx title="app/page.tsx"
'use cache'
import { cacheLife } from 'next/cache'

export default async function Page() {
  cacheLife({
    stale: 3600,
    revalidate: 900,
    expire: 86400,
  })

  return <div>Page</div>
}
```

内联配置只对特定的函数或组件生效。若需可复用的配置，请在 `next.config.ts` 中定义自定义配置。

使用 `cacheLife({})` 传入空对象会应用 `default` 配置的值。

### 客户端缓存行为

`stale` 属性控制的是[客户端缓存](../../glossary.md#client-cache)，而不是 `Cache-Control` 响应头：

- 服务器通过 `x-nextjs-stale-time` 响应头发送 stale 时间
- 客户端路由器使用这个值来决定何时重新验证
- **强制要求至少 30 秒**，以确保预取的链接仍然可用

这 30 秒的下限可以防止预取的数据在用户点击链接之前就过期。它只适用于基于时间的过期。

在服务器操作中调用重新验证函数，可以在达到 `stale` 时间之前清除客户端缓存条目：

- [`revalidatePath`](./revalidatePath.md)、[`updateTag`](./updateTag.md) 和 [`revalidateTag`](./revalidateTag.md) 配合解析为 `expire: 0` 的缓存配置（包括内联的 `{ expire: 0 }`）使用时，会清除预取的路由以及为前进/后退导航保留的页面。
- [`refresh`](./refresh.md) 会清除为前进/后退导航保留的页面，并保留其他预取的路由。
- `revalidateTag` 配合解析为非零 `expire` 值（例如 `'max'`）的缓存配置使用时，不会改变客户端缓存。

> **Good to know:**
>
> `cacheLife` 中的 `stale` 属性与 [`staleTimes`](../config/next-config-js/staleTimes.md) 不同。`staleTimes` 是影响所有路由的全局设置，而 `cacheLife` 允许按函数或按路由配置。更新 `staleTimes.static` 也会更新 `default` 缓存配置的 `stale` 值。

### 预渲染行为

较短的缓存生命周期会改变缓存内容可以被从哪里投递：

- **`revalidate` 为 `0`，或 `expire` 小于 5 分钟**：不参与预渲染，成为在请求时解析的“动态空洞”。
- **`stale` 小于 30 秒**：不参与预渲染，因为预取会在用户点击之前就过期。
- **`stale` 至少 30 秒但小于 5 分钟**：参与预渲染，但不包含在路由的 [App Shell](../../glossary.md#app-shell) 中。

在所有预设中，只有 `seconds` 会落入上述任一阈值：它 1 分钟的 `expire` 使其不参与预渲染。

这一行为让你可以在同一个页面中混合静态和动态内容。静态部分会被预渲染，而短生命周期缓存会形成边界，在这些边界处数据在请求时而非构建时获取。用 `<Suspense>` 边界包裹动态缓存，以便在内容加载时提供回退。

## 示例

### 使用预设配置

配置缓存最简单的方式是使用预设配置。选择一个与内容的更新模式相匹配的配置：

```tsx title="app/blog/[slug]/page.tsx"
import { cacheLife } from 'next/cache'

export default async function BlogPost() {
  'use cache'
  cacheLife('days') // Blog posts updated daily

  const post = await fetchBlogPost()
  return <article>{post.content}</article>
}
```

```tsx title="app/products/[id]/page.tsx"
import { cacheLife } from 'next/cache'

export default async function ProductPage() {
  'use cache'
  cacheLife('hours') // Product data updated multiple times per day

  const product = await fetchProduct()
  return <div>{product.name}</div>
}
```

### 针对特定需求的自定义配置

当预设选项不满足需求时，定义自定义配置：

```ts title="next.config.ts"
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  cacheComponents: true,
  cacheLife: {
    editorial: {
      stale: 600, // 10 minutes
      revalidate: 3600, // 1 hour
      expire: 86400, // 1 day
    },
    marketing: {
      stale: 300, // 5 minutes
      revalidate: 1800, // 30 minutes
      expire: 43200, // 12 hours
    },
  },
}

export default nextConfig
```

然后在应用中随处使用这些配置：

```tsx title="app/editorial/page.tsx"
import { cacheLife } from 'next/cache'

export default async function EditorialPage() {
  'use cache'
  cacheLife('editorial')
  // ...
}
```

### 针对独特场景的内联配置

当某个特定函数需要一次性缓存行为时，使用内联配置：

```tsx title="app/api/limited-offer/route.ts"
import { cacheLife } from 'next/cache'
import { getDb } from '@lib/db'

async function getLimitedOffer() {
  'use cache'

  cacheLife({
    stale: 60, // 1 minute
    revalidate: 300, // 5 minutes
    expire: 3600, // 1 hour
  })

  const offer = await getDb().offer.findFirst({
    where: { type: 'limited' },
    orderBy: { created_at: 'desc' },
  })

  return offer
}

export async function GET() {
  const offer = await getLimitedOffer()

  return Response.json(offer)
}
```

### 缓存单个函数

把缓存应用到工具函数上以实现更细粒度的控制：

```tsx title="lib/api.ts"
import { cacheLife } from 'next/cache'

export async function getSettings() {
  'use cache'
  cacheLife('max') // Settings rarely change

  return await fetchSettings()
}
```

```tsx title="lib/stats.ts"
import { cacheLife } from 'next/cache'

export async function getRealtimeStats() {
  'use cache'
  cacheLife('seconds') // Stats update constantly

  return await fetchStats()
}
```

### 嵌套缓存行为

当你嵌套 `use cache` 指令时（一个已缓存的函数或组件使用另一个已缓存的函数或组件），外层缓存的行为取决于它是否有显式的 `cacheLife`。

#### 外层有显式 cacheLife

外层缓存使用自己的生命周期，与内层缓存的生命周期无关。当外层缓存命中时，它返回包含所有嵌套数据的完整输出。显式的 `cacheLife` 始终优先，无论它比内层生命周期更长还是更短。

```tsx title="app/dashboard/page.tsx"
import { cacheLife } from 'next/cache'
import { Widget } from './widget'

export default async function Dashboard() {
  'use cache'
  cacheLife('hours') // Outer scope sets its own lifetime

  return (
    <div>
      <h1>Dashboard</h1>
      <Widget /> {/* Inner scope has 'minutes' lifetime */}
    </div>
  )
}
```

#### 外层没有显式 cacheLife

如果外层缓存中不调用 `cacheLife`，它就使用 `default` 配置（15 分钟重新验证）。生命周期较短的内层缓存可以缩短外层的 `default` 生命周期。生命周期较长的内层缓存则无法把它延长到默认值之外。Next.js 会分别比较 `stale`、`revalidate` 和 `expire`，因此内层缓存可以缩短 `expire`，而 `revalidate` 仍保持默认值。

```tsx title="app/dashboard/page.tsx"
import { Widget } from './widget'

export default async function Dashboard() {
  'use cache'
  // No cacheLife call - uses default (15 min revalidate, never expires)
  // If Widget uses 'minutes' → revalidate becomes 1 min, expire becomes 1 hour
  // If Widget uses 'hours' → revalidate stays 15 min, expire becomes 1 day

  return (
    <div>
      <h1>Dashboard</h1>
      <Widget />
    </div>
  )
}
```

**建议显式指定 `cacheLife`。** 有了显式的生命周期值，你查看一个已缓存的函数或组件就能立刻知道它的行为，无需追踪嵌套缓存。没有显式的生命周期值，行为就取决于内层缓存的生命周期，更难以推断。

#### 嵌套的短生命周期缓存

如[预渲染行为](#prerendering-behavior)所述，短生命周期缓存（`revalidate` 为零或 `expire` 小于 5 分钟）会成为被排除在预渲染之外的动态空洞。

当短生命周期缓存嵌套在没有显式 `cacheLife` 的另一个 `use cache` 中时，外层缓存的生命周期会通过传播悄然变短。为防止这种意外的错误配置，Next.js 会在预渲染期间抛出错误。

注意，嵌套的缓存可能并不显眼——它可能位于某个导入的模块中，甚至是第三方依赖里：

```tsx highlight={5} title="components/short-lived-widget.tsx"
import { cacheLife } from 'next/cache'

export async function ShortLivedWidget() {
  'use cache'
  cacheLife('seconds')
  const data = await fetchRealtimeData()
  return <div>{data}</div>
}
```

在另一个没有显式 `cacheLife` 的 `use cache` 中使用这个组件，会在预渲染期间报错：

```tsx title="app/page.tsx"
import { ShortLivedWidget } from '@/components/short-lived-widget'

export default async function Page() {
  'use cache'
  // Error: no explicit cacheLife on outer cache
  return (
    <div>
      <h1>Dashboard</h1>
      <p>Last updated: {new Date().toISOString()}</p>
      <ShortLivedWidget />
    </div>
  )
}
```

要修复该错误，给外层的 `use cache` 添加显式的 `cacheLife()`：

**如果你希望外层缓存保持静态（预渲染）**，设置更长的缓存生命周期：

```tsx highlight={6} title="app/page.tsx"
import { cacheLife } from 'next/cache'
import { ShortLivedWidget } from '@/components/short-lived-widget'

export default async function Page() {
  'use cache'
  cacheLife('default') // Explicit cacheLife prevents the error
  return (
    <div>
      <h1>Dashboard</h1>
      <p>Last updated: {new Date().toISOString()}</p>
      <ShortLivedWidget />
    </div>
  )
}
```

**如果你希望外层缓存也是短生命周期的**，显式设置一个较短的缓存生命周期来确认这是有意为之。用 `<Suspense>` 边界包裹该组件，以便在内容加载时提供回退：

```tsx highlight={7,17-19} title="app/page.tsx"
import { Suspense } from 'react'
import { cacheLife } from 'next/cache'
import { ShortLivedWidget } from '@/components/short-lived-widget'

async function Content() {
  'use cache: remote'
  cacheLife('seconds') // Explicit cacheLife confirms this is intentionally short-lived
  return (
    <>
      <p>Last updated: {new Date().toISOString()}</p>
      <ShortLivedWidget />
    </>
  )
}

export default function Page() {
  return (
    <div>
      <h1>Dashboard</h1>
      <Suspense fallback={<p>Loading...</p>}>
        <Content />
      </Suspense>
    </div>
  )
}
```

> **注意：**
>
> 这个示例使用 `"use cache: remote"`，因为在 serverless 部署中，运行时缓存配合默认的内存缓存不会跨请求持久化。对于自托管环境，`"use cache"` 可能已经足够。详见[运行时缓存注意事项](../directives/use-cache.md#runtime-caching-considerations)。

### 条件式缓存生命周期

你可以根据应用逻辑在不同代码路径中条件式地调用 `cacheLife`，从而设置不同的缓存时长：

```tsx highlight={14,19} title="lib/posts.ts"
import { cacheLife, cacheTag } from 'next/cache'

async function getPostContent(slug: string) {
  'use cache'

  const post = await fetchPost(slug)

  // Tag the cache entry for targeted revalidation
  cacheTag(`post-${slug}`)

  if (!post) {
    // Content may not be published yet or could be in draft
    // Cache briefly to reduce database load
    cacheLife('minutes')
    return null
  }

  // Published content can be cached longer
  cacheLife('days')

  // Return only the necessary data to keep cache size minimal
  return post.data
}
```

当不同结果需要不同的缓存时长时，这种模式很有用，例如某个条目缺失但之后很可能会出现。

在这个示例中，每次调用只执行一次 `cacheLife` 调用。如果执行了多次调用，Next.js 会使用这些调用中最短的 `stale`、`revalidate` 和 `expire` 值，与它们的顺序无关。

#### 使用来自数据的动态缓存生命周期

如果你想在运行时计算缓存生命周期，例如从获取到的数据中读取，请使用[内联缓存配置](#inline-cache-profiles)对象：

```tsx highlight={15,16,17,18} title="lib/posts.ts"
import { cacheLife, cacheTag } from 'next/cache'

async function getPostContent(slug: string) {
  'use cache'

  const post = await fetchPost(slug)
  cacheTag(`post-${slug}`)

  if (!post) {
    cacheLife('minutes')
    return null
  }

  // Use cache timing from CMS data directly as an object
  cacheLife({
    // Ensure post.revalidateSeconds is a number in seconds
    // stale and expire inherit from 'default' profile
    revalidate: post.revalidateSeconds ?? 3600,
  })

  return post.data
}
```

## 版本历史

| 版本   | 变更                                                  |
| --------- | -------------------------------------------------------- |
| `v16.0.0` | `cacheLife` 稳定。`unstable_cacheLife` 已废弃。 |

参见 [Next.js 16 升级指南](../../guides/upgrading/version-16.md#cachelife-and-cachetag)，把 `unstable_cacheLife` 的导入更新为 `cacheLife`。

## 相关

查看相关的 API 参考。

- [cacheComponents](../config/next-config-js/cacheComponents.md)：了解如何在 Next.js 中启用 cacheComponents 标志。
- [use cache](../directives/use-cache.md)：了解如何使用 "use cache" 指令在 Next.js 应用中缓存数据。
- [revalidateTag](./revalidateTag.md)：revalidateTag 函数的 API 参考。
- [cacheTag](./cacheTag.md)：了解如何使用 cacheTag 函数在 Next.js 应用中管理缓存失效。
