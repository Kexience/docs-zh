---
source_url: https://nextjs.org/docs/app/guides/optimizing-the-static-shell
source_hash: sha256:0d5af15a62414fe5663d1052147c6dc20143d31c4b91ef6f19d2e060b0ed4c05
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 优化静态 shell

[Cache Components](../getting-started/caching.md) 可以在请求时内容以流式渲染的同时预渲染出静态 shell。该 shell 可以让路由的布局、导航、标题以及聚焦的加载状态保持可见，而不是用一整块兜底内容替换整个页面。

在 Cache Components 出现之前编写的应用，往往在布局或页面靠顶部的位置就 await 请求数据。启用 Cache Components 后，这些路由可能已经有一个小型的静态 shell，有时它只由一整块加载状态构成。

本指南将教你如何扩展这个 shell：把每次数据读取追溯到需要它的 UI、缓存可复用的工作，并把请求时的工作移到聚焦的 `<Suspense>` 边界之后。这些模式让重要内容更早可用，并在页面其余部分以流式渲染时为其预留空间。

> **Good to know：**
>
> 本指南聚焦于 Cache Components，它启用了下文所述的静态 shell 和即时导航验证。其中许多底层模式（例如把数据访问移到更靠近需要它的 UI、用聚焦的 `<Suspense>` 边界进行流式渲染、避免请求瀑布，以及设计稳定的加载状态）在其他的 App Router 应用中同样有用。缓存指令和验证流程则需要 Cache Components。

## 使用优化器 skill（推荐）

[`next-cache-components-optimizer`](./ai-agents.md#next-cache-components-optimizer) skill 会结合编码代理来应用本指南。它使用下文中的 [`instant()` 验证循环](#step-4-verify-the-instant-ui)来捕获期望的静态 shell、证明当前行为，并保留通过的测试作为回归覆盖。

该 skill 也可以针对一个目标 UI 无法立即提交的客户端导航。它会对发生变化的目标段应用相同的模式，然后通过真实的链接验证该具名导航。如果目标页面已有即时 UI，而你还想在点击之前纳入更多与 URL 相关的内容，请改用[优化预取](./optimizing-prefetching.md)。

安装该 skill：

```bash title="Terminal"
npx skills add vercel/next.js --skill next-cache-components-optimizer
```

然后告诉代理路由以及应当出现在其静态 shell 中的 UI：

使用 next-cache-components-optimizer Skill 优化 /\[team]/settings 的静态外壳。首次加载时，设置框架和标题应立即可用。

## 前置条件

先启用 [`cacheComponents`](../api-reference/config/next-config-js/cacheComponents.md) 并解决路由的阻塞性验证错误。迁移流程请参阅[迁移到 Cache Components](./migrating-to-cache-components.md)。

```ts highlight={4} title="next.config.ts"
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  cacheComponents: true,
}

export default nextConfig
```

对于客户端导航，也建议启用[部分预取](./adopting-partial-prefetching.md)。启用部分预取后，`<Link prefetch={true}>` 可以在点击之前包含缓存的、与 URL 相关的内容，让更多 UI 在导航时立即可用。关于选择哪些内容进行预取，请参阅[优化预取](./optimizing-prefetching.md)。

## 模式

以下模式可以让更多有用的 UI 出现在静态 shell 中：

| 模式                                                       | 何时使用                               | 结果                                    |
| ----------------------------------------------------------- | ------------------------------------------------------ | --------------------------------------------------- |
| [让静态 UI 留在 shell 中](#keep-static-ui-in-the-shell)      | UI 不需要数据                          | 该 UI 可以在静态 shell 中渲染           |
| [以流式渲染请求时工作](#stream-request-time-work)            | 某个区域需要只有在请求时才知道的数据   | 其最近的 `<Suspense>` 兜底内容可以先渲染 |
| [缓存可复用的工作](#cache-reusable-work)                     | 结果可以跨请求复用                     | 完成的结果可以在静态 shell 中渲染       |

### 让静态 UI 留在 shell 中

当子组件挂起时，`<Suspense>` 边界决定其兜底内容替换 UI 的哪一部分。静态 UI 完全可以放在边界内部。不过，如果同一个边界还包含缓慢或请求时的工作，该兜底内容也会暂时替换掉静态 UI。

```tsx title="app/products/page.tsx"
// Before: one loading state replaces the whole page
<Suspense fallback={<ProductsSkeleton />}>
  <h1>Products</h1>
  <p>Browse the latest products.</p>
  <LiveInventory />
</Suspense>
```

为了让标题、导航、缓存内容和其他稳定 UI 保持可见，请把它们从不需要参与的加载状态中移出。然后把边界下移到真正可能挂起的更小区域：

```tsx highlight={3-4} title="app/products/page.tsx"
// After: only inventory uses the loading state
<main>
  <h1>Products</h1>
  <p>Browse the latest products.</p>
  <Suspense fallback={<InventorySkeleton />}>
    <LiveInventory />
  </Suspense>
</main>
```

当主标题或其他 [Largest Contentful Paint 候选元素](./streaming.md#lcp-largest-contentful-paint)依赖可复用数据时，[缓存该数据](#cache-reusable-work)，让完成的内容可以在 shell 中渲染。如果数据必须等到请求时才能获取，请让它的加载状态保持聚焦，以免拖住页面其余部分。

### 以流式渲染请求时工作

有些数据在请求到达之前无法得知、必须为每个请求重新计算，或者缓存生命周期太短无法预渲染。如果布局或页面在靠顶部的位置 await 这类工作，就会阻塞整个页面的渲染。把需要该结果的区域拆分出来，只让该区域挂起，这样页面其余部分就能先渲染。

#### 把数据访问下移

在使用请求时数据的逻辑 UI 区域中解析该数据。这可以是一个 await 数据的服务器组件，也可以是一个解包从服务器传入的 promise 的客户端组件。

**把数据访问移入服务器组件。** 当页面自己解析请求时数据时，它的标题和其他独立 UI 必须等该工作完成才能渲染：

```tsx title="app/products/[slug]/page.tsx"
// Before: request-time work blocks the page
export default async function ProductPage({
  params,
}: PageProps<'/products/[slug]'>) {
  const { slug } = await params
  const product = await db.products.findBySlug(slug)

  return (
    <main>
      <h1>Product</h1>
      <ProductDetails product={product} />
    </main>
  )
}
```

把 `params`、`searchParams` 或其他请求时数据的读取移到代表相关 UI 区域的服务器组件中。把该组件放在 `<Suspense>` 之后，这样它的兄弟组件就能在工作解析期间先渲染：

```tsx title="app/products/[slug]/page.tsx"
// After: only the product region waits
import { Suspense } from 'react'

export default function ProductPage({ params }: PageProps<'/products/[slug]'>) {
  return (
    <main>
      <h1>Product</h1>
      <Suspense fallback={<ProductSkeleton />}>
        <Product params={params} />
      </Suspense>
    </main>
  )
}

async function Product({
  params,
}: Pick<PageProps<'/products/[slug]'>, 'params'>) {
  const { slug } = await params
  const product = await db.products.findBySlug(slug)
  return <ProductDetails product={product} />
}
```

标题和产品兜底内容可以在请求时的产品查询完成之前渲染。`cookies()` 和 `headers()` 这类请求 API 也可以移入聚焦的组件：

```tsx title="app/dashboard/layout.tsx"
import { Suspense } from 'react'
import { cookies } from 'next/headers'

export default function DashboardLayout({ children }) {
  return (
    <DashboardShell>
      <Suspense fallback={<UserMenuSkeleton />}>
        <UserMenu />
      </Suspense>
      {children}
    </DashboardShell>
  )
}

async function UserMenu() {
  const cookieStore = await cookies()
  const menuStyle = cookieStore.get('menu-style')?.value ?? 'compact'

  return <DashboardMenu menuStyle={menuStyle} />
}
```

布局可以在 `UserMenu` 读取传入请求之前就返回 `DashboardShell`。

**就地解析 promise。** 对于较小的区域，你不必仅仅为了 await 一个 promise 就新建一个组件。可以在边界内用 `.then()` 就地解析 `params`、`searchParams` 或其他 promise：

```tsx title="app/products/page.tsx"
<Suspense fallback={<ProductTabsSkeleton />}>
  {searchParams.then(({ tab = 'details' }) => (
    <ProductTabs activeTab={tab} />
  ))}
</Suspense>
```

**把 promise 传给客户端组件。** 交互式的客户端组件可能需要服务器上获取的数据。在其父组件中 await 该数据，同样会拖住父组件的稳定 UI：

```tsx title="app/dashboard/page.tsx"
// Before: the page waits for the chart data
export default async function DashboardPage() {
  const activity = await getActivity()

  return (
    <main>
      <h1>Dashboard</h1>
      <ActivityChart data={activity} />
    </main>
  )
}
```

先不 await 就启动该请求，然后把 promise 传给 `<Suspense>` 之后的客户端组件：

```tsx title="app/dashboard/page.tsx"
// After: the heading can render while the chart waits
import { Suspense } from 'react'
import { getActivity } from '@/app/lib/data'
import { ActivityChart } from './activity-chart'

export default function DashboardPage() {
  const activityPromise = getActivity()

  return (
    <Suspense fallback={<ActivityChartSkeleton />}>
      <ActivityChart dataPromise={activityPromise} />
    </Suspense>
  )
}
```

客户端组件用 React 的 [`use()`](https://react.dev/reference/react/use) 解包该 promise：

```tsx title="app/dashboard/activity-chart.tsx"
'use client'

import { use } from 'react'

type Activity = { date: string; value: number }

export function ActivityChart({
  dataPromise,
}: {
  dataPromise: Promise<Activity[]>
}) {
  const activity = use(dataPromise)

  return <Chart data={activity} />
}
```

对于 URL 数据，客户端组件通常可以调用 [`useParams()`](../api-reference/functions/use-params.md) 或 [`useSearchParams()`](../api-reference/functions/use-search-params.md)，而不必接收 promise。这两个 hook 在客户端导航期间会同步解析，因为路由器已经持有 URL。

更多把请求时工作放到更靠近使用它的 UI 的示例，请参阅[把动态访问下移](./streaming.md#push-dynamic-access-down)。

#### 设计加载状态

在这次重构之前，路由可能依赖一个 [`loading.tsx` 文件](../api-reference/file-conventions/loading.md)覆盖整个段。当页面作为一个整体加载时，这通常已经足够。当你把数据访问下移以显示更多已完成的 UI 时，请使用聚焦的 [`<Suspense>` 边界](./streaming.md#granular-streaming-with-suspense)，并更有意识地选择它们的加载状态。`loading.tsx` 文件可以作为外层兜底内容保留下来，也可以在路由不再需要时删除。

**分别显示相互独立的区域。** 当每个完成的区域尺寸可预测且可以单独出现时，使用并列的边界。每个兜底内容都应预留其完成区域所需的空间：

```tsx title="app/account/page.tsx"
<Suspense fallback={<AccountHeaderSkeleton />}>
  <AccountHeader />
</Suspense>
<Suspense fallback={<ActivitySkeleton />}>
  <Activity />
</Suspense>
```

**分阶段显示相关区域。** 当一组内容应先一起出现、再显示更多细节，或者单独显示一个高度可变的区域会导致下方内容移位时，使用嵌套边界：

```tsx title="app/account/page.tsx"
<Suspense fallback={<AccountSkeleton />}>
  <AccountHeader />
  <Suspense fallback={<ActivitySkeleton />}>
    <Activity />
  </Suspense>
</Suspense>
```

React 仍可以在同一次渲染中启动彼此独立可达的工作。嵌套改变的是显示顺序，并不会让独立的请求变成串行。

对于长度可变的内容，另一种选择是渲染一个可预测的折叠状态，并提供“显示更多”或“加载更多”控件，这样下方内容可以在不产生后续移位的情况下出现。

当路由使用并行插槽时，每个插槽都可以用自己的加载状态进行流式渲染。参见[并行路由的加载与错误 UI](../api-reference/file-conventions/parallel-routes.md#loading-and-error-ui)。

**让加载 UI 与完成后的 UI 使用相同的布局。** 随着组件和响应式布局的变化，兜底内容可能会与完成后的 UI 逐渐不一致。把负责布局的容器放在边界之外。在本例中，骨架卡片和完成后的产品卡片使用相同的响应式网格：

```tsx title="app/products/page.tsx"
<ProductGrid>
  <Suspense fallback={<ProductCardSkeletons />}>
    <ProductCards />
  </Suspense>
</ProductGrid>
```

> **Good to know：**
>
> 在你重构或更新 UI 时，骨架可能不再匹配完成组件的尺寸或响应式布局。把骨架放在组件旁边，或从同一个文件导出，可以在这个组件需要被 `<Suspense>` 包裹时更轻松地更新和复用。

只有当解析后的组件同样没有视觉占位时（例如返回 `null` 的授权网关），才使用空的兜底内容。否则，请提供一个为完成后的 UI 预留空间的兜底内容。

**相关的数据获取模式。** 在把工作拆分为流式区域之后，以下模式可以避免请求本身启动得比必要时间更晚：

- 当多个相互独立的请求必须留在同一个区域中时，使用[并行数据获取](../getting-started/fetching-data.md#parallel-data-fetching)让它们一起开始。
- 当 React 在渲染中较晚才遇到某个数据依赖时，使用[预加载](../getting-started/fetching-data.md#preloading-data)让它更早开始。

### 缓存可复用的工作

在隔离了会阻塞页面的工作之后，考虑每个异步子树是否真的需要为每个请求重新计算。缓存某个函数或组件不会缓存它的父级或兄弟。当结果可以复用时，请缓存该函数或组件，使其完成的 UI 可以在静态 shell 中渲染。根据数据需要的新鲜程度为结果设定生命周期：

```tsx title="app/products/product-list.tsx"
// Before: the query runs for every request
export async function ProductList() {
  const products = await db.products.findMany()
  return <List products={products} />
}
```

```tsx highlight={5-6} title="app/products/product-list.tsx"
// After: the reusable result can render in the shell
import { cacheLife } from 'next/cache'

export async function ProductList() {
  'use cache'
  cacheLife('hours')

  const products = await db.products.findMany()
  return <List products={products} />
}
```

如果应用可能修改缓存结果，请通过[按需重新验证](../getting-started/revalidating.md)把缓存读取与其写入关联起来。

**相关的缓存模式。** 以下模式涉及基于请求派生的值、单次请求内的复用以及动态路由：

- 要使用 `cookies()`、`headers()` 或其他运行时 API 中的值来缓存结果，请[在缓存作用域之外读取该值并作为参数传入](../getting-started/caching.md#passing-runtime-values-to-cached-functions)。
- 要在一次服务器请求期间去重相同的调用、但不跨请求持久化结果，请使用 [React `cache()`](../getting-started/fetching-data.md#reusing-data-with-reactcache)。
- 要预渲染已知的动态路由并为其他路由按需生成，请参阅[使用 Cache Components 的 ISR](./incremental-static-regeneration-cache-components.md)。

更多关于缓存作用域和生命周期的内容，请参阅[缓存](../getting-started/caching.md#usage)。

## 在重构过程中遵循验证

启用 Cache Components 后，[`next dev` 会验证每次页面加载或客户端导航是否具有即时 UI](./instant-navigation.md#validate-instant-navigation)。某个路由可能对某个入口已有即时 UI，却对另一个入口给出提示。例如，共享布局中的兜底内容可能覆盖了页面加载，却没有覆盖该布局内的客户端导航。

如果你在重构过程中看到提示，说明那个特定的页面加载或客户端导航需要一个即时结果或兜底内容。此时可以把它作为上面这些模式或优化器 skill 的目标，即使该路由的另一个入口已经是即时的。建议的修复方式对应上面的模式：

缓存：[缓存该组件或数据](https://nextjs.org/docs/messages/blocking-prerender-dynamic#cache-the-component-or-data)

```
async function Posts() {
  "use cache"
  return <List items={…} />
```

流式渲染：[用 Suspense 包裹或移入 Suspense](https://nextjs.org/docs/messages/blocking-prerender-dynamic#wrap-in-or-move-into-suspense)

```
<Suspense fallback={…}>
  <DataChild />
</Suspense>
```

解决该提示会让那个入口变为即时，但它并不决定哪些 UI 应当立即可用。可以使用[导航检查器](./instant-navigation.md#visualize-loading-states-with-the-nextjs-devtools)查看实际出现的内容，并应用上面的模式纳入更多有用的 UI，或者把路由和期望的即时 UI 交给[优化器 skill](#use-the-optimizer-skill-recommended)。

## 示例

考虑一个团队设置路由，它在布局和页面顶部附近都 await 请求数据。在 Cache Components 之前编写的 App Router 应用中，这种结构可能显得很自然。它也可能是从 [Pages Router](migrating/app-router-migration.md#step-6-migrating-data-fetching-methods) 沿用而来，在那里 `getServerSideProps` 这类路由级函数会在渲染页面前加载数据。而在 App Router 中，同样的结构会让设置 UI 完全无法出现在静态 shell 中。

示例从一个布局和一个页面开始：

```text title="Folder structure"
app/[team]/settings/
├── layout.tsx
└── page.tsx
```

布局在渲染设置框架之前解析认证：

```tsx title="app/[team]/settings/layout.tsx"
import { cookies, headers } from 'next/headers'
import { redirect } from 'next/navigation'

export default async function SettingsLayout({ children }) {
  const cookieStore = await cookies()
  const requestHeaders = await headers()
  const user = await getCurrentUser({ cookieStore, requestHeaders })

  if (!user) redirect('/login')

  return <SettingsShell>{children}</SettingsShell>
}
```

页面随后等待 URL 数据、团队设置以及可复用的套餐描述，然后才渲染标题：

```tsx title="app/[team]/settings/page.tsx"
export default async function SettingsPage({
  params,
  searchParams,
}: PageProps<'/[team]/settings'>) {
  const { team } = await params
  const { section = 'profile' } = await searchParams
  const [settings, plans] = await Promise.all([
    getTeamSettings(team, section),
    db.plan.findMany(),
  ])

  return (
    <main>
      <h1>Settings</h1>
      <SettingsTabs activeSection={section} />
      <PlanList plans={plans} />
      <SettingsForm settings={settings} />
    </main>
  )
}
```

接下来的步骤在保留完整的页面及其授权行为的同时，让其中更多内容出现在静态 shell 中。

### 步骤 1：把依赖 URL 的工作移到 Suspense 之后

当前的页面在渲染任何 UI 之前就解析了两个 URL promise：

```tsx title="app/[team]/settings/page.tsx"
// Before: URL data blocks the page
export default async function SettingsPage({
  params,
  searchParams,
}: PageProps<'/[team]/settings'>) {
  const { team } = await params
  const { section = 'profile' } = await searchParams
  const settings = await getTeamSettings(team, section)

  return (
    <main>
      <h1>Settings</h1>
      <SettingsTabs activeSection={section} />
      <SettingsForm settings={settings} />
    </main>
  )
}
```

设置标签页是交互式的，因此它们可以直接用 `useSearchParams()` 读取 URL。服务器渲染的表单接收 `params` 和 `searchParams` promise，并在需要其值的位置解析它们。

在预渲染期间，这两个区域都依赖 URL，因此由一个外层边界为该组提供单一的兜底内容。URL 可用后，标签页就能渲染。表单还要等待设置查询，因此一个嵌套边界会让它自己的加载状态保持可见，直到服务器工作完成：

```tsx title="app/[team]/settings/page.tsx"
// After: the heading renders before URL-dependent content
import { Suspense } from 'react'

export default function SettingsPage({
  params,
  searchParams,
}: PageProps<'/[team]/settings'>) {
  return (
    <main>
      <h1>Settings</h1>
      <Suspense fallback={<SettingsContentSkeleton />}>
        <SettingsTabs />
        <Suspense fallback={<SettingsFormSkeleton />}>
          <TeamSettings params={params} searchParams={searchParams} />
        </Suspense>
      </Suspense>
    </main>
  )
}
```

标签页从 URL 读取当前分区：

```tsx title="app/[team]/settings/settings-tabs.tsx"
'use client'

import { useSearchParams } from 'next/navigation'

export function SettingsTabs() {
  const section = useSearchParams().get('section') ?? 'profile'

  return <Tabs activeSection={section} />
}
```

表单在启动依赖这两个 URL 值的查询之前，会 await 两个 URL promise：

```tsx title="app/[team]/settings/team-settings.tsx"
export async function TeamSettings({
  params,
  searchParams,
}: PageProps<'/[team]/settings'>) {
  const [{ team }, { section = 'profile' }] = await Promise.all([
    params,
    searchParams,
  ])
  const settings = await getTeamSettings(team, section)

  return <SettingsForm settings={settings} />
}
```

预渲染的 shell 显示 `SettingsContentSkeleton`。URL 可用后，标签页替换该兜底内容，而嵌套的表单边界则保持加载状态，直到设置查询完成。

套餐查询不依赖任何一个 URL 值。把它移入兄弟组件，React 就能在依赖 URL 的分支挂起期间启动它。此时它仍会为每个请求运行，所以保留一个临时边界：

```tsx title="app/[team]/settings/page.tsx"
// After: the independent plan query starts with the page
import { Suspense } from 'react'

export default function SettingsPage({
  params,
  searchParams,
}: PageProps<'/[team]/settings'>) {
  return (
    <main>
      <h1>Settings</h1>
      <Suspense fallback={<PlanOptionsSkeleton />}>
        <PlanOptions />
      </Suspense>
      <Suspense fallback={<SettingsContentSkeleton />}>
        <SettingsTabs />
        <Suspense fallback={<SettingsFormSkeleton />}>
          <TeamSettings params={params} searchParams={searchParams} />
        </Suspense>
      </Suspense>
    </main>
  )
}
```

```tsx title="app/[team]/settings/plan-options.tsx"
export async function PlanOptions() {
  const plans = await db.plan.findMany()
  return <PlanList plans={plans} />
}
```

标题直接渲染。`PlanOptions` 和依赖 URL 的设置分支可以独立开始。

### 步骤 2：把认证移到 Suspense 之后

当前的布局在渲染设置框架之前就解析了请求 API：

```tsx title="app/[team]/settings/layout.tsx"
// Before: authentication blocks the layout
import { cookies, headers } from 'next/headers'
import { redirect } from 'next/navigation'

export default async function SettingsLayout({ children }) {
  const cookieStore = await cookies()
  const requestHeaders = await headers()
  const user = await getCurrentUser({ cookieStore, requestHeaders })

  if (!user) redirect('/login')

  return <SettingsShell>{children}</SettingsShell>
}
```

改为把 `cookies()` 和 `headers()` 的读取移入 `<Suspense>` 之后的认证网关。这样布局就可以在不等待认证的情况下渲染设置框架：

```tsx title="app/[team]/settings/layout.tsx"
// After: only the authorization gate waits for the request
import { Suspense } from 'react'
import { cookies, headers } from 'next/headers'
import { redirect } from 'next/navigation'

export default function SettingsLayout({ children }) {
  return (
    <SettingsShell>
      <Suspense fallback={null}>
        <AuthGate />
      </Suspense>
      {children}
    </SettingsShell>
  )
}

async function AuthGate() {
  const [cookieStore, requestHeaders] = await Promise.all([
    cookies(),
    headers(),
  ])
  const user = await getCurrentUser({ cookieStore, requestHeaders })

  if (!user) redirect('/login')

  return null
}
```

`AuthGate` 是唯一需要请求值的组件，因此由它负责这些读取。它的边界让设置框架和页面留在 shell 中。空的兜底内容适合这个边界，因为已授权的网关同样返回 `null`。

> **Good to know：**
>
> 如果 [`unauthorized()`](../api-reference/functions/unauthorized.md) 或 [`forbidden()`](../api-reference/functions/forbidden.md) 之类的授权中断在流式渲染开始之后运行，它可以渲染其 UI，但响应状态仍为 `200`。如果 HTTP `401` 或 `403` 状态很重要，请在流式渲染开始之前检查访问权限。参见[状态码](../api-reference/file-conventions/loading.md#status-codes)。

布局中的重定向本身并不能保护数据库查询或服务器操作。请把授权检查保留在页面使用的数据访问函数中，并且在认证完成之前只把安全的 UI 放进 shell。完整模式请参阅[配合 Cache Components 的认证](./authentication-with-cache-components.md)。

### 步骤 3：缓存可复用的套餐数据

团队设置必须在每个请求时保持最新且经过授权，因此它们继续作为 `<Suspense>` 之后的请求时工作。套餐描述在各团队之间共享，并按已知的节奏变化，因此 `PlanOptions` 可以缓存它们：

```tsx title="app/[team]/settings/plan-options.tsx"
// Before: the query runs for every request
export async function PlanOptions() {
  const plans = await db.plan.findMany()
  return <PlanList plans={plans} />
}
```

```tsx highlight={5-6} title="app/[team]/settings/plan-options.tsx"
// After: the reusable plans can render in the shell
import { cacheLife } from 'next/cache'

export async function PlanOptions() {
  'use cache'
  cacheLife('hours')

  const plans = await db.plan.findMany()
  return <PlanList plans={plans} />
}
```

`PlanOptions` 没有请求时依赖，因此 Next.js 可以在生成静态 shell 时解析它。它现有的 `<Suspense>` 边界不会妨碍这一点。该路由不需要这个兜底内容，因此可以移除该边界。当缓存组件在请求时数据之后才第一次被访问时，请保留一个边界，以便覆盖冷缓存。

如果某次写入改变了套餐描述，请从对应的修改操作中调用[按需重新验证](../getting-started/revalidating.md)。

```tsx highlight={3} title="app/[team]/settings/page.tsx"
<main>
  <h1>Settings</h1>
  <PlanOptions />
  <Suspense fallback={<SettingsContentSkeleton />}>
    <SettingsTabs />
    <Suspense fallback={<SettingsFormSkeleton />}>
      <TeamSettings params={params} searchParams={searchParams} />
    </Suspense>
  </Suspense>
</main>
```

重构完成后，该路由分三个阶段显示：

1. **在静态 shell 中。** 标题和缓存的套餐选项渲染，同时依赖 URL 的区域显示其兜底内容。

   ```tsx
   <h1>Settings</h1>
   <PlanOptions />
   <SettingsContentSkeleton />
   ```

2. **URL 可用之后。** 标签页替换内容骨架，同时设置查询继续在其嵌套兜底内容之后进行。

   ```tsx
   <h1>Settings</h1>
   <PlanOptions />
   <SettingsTabs />
   <SettingsFormSkeleton />
   ```

3. **设置加载完成后。** 完成的表单替换其骨架。

   ```tsx
   <h1>Settings</h1>
   <PlanOptions />
   <SettingsTabs />
   <TeamSettings />
   ```

现在页面会立即渲染出有用的 UI，而请求相关的内容则以流式方式进入聚焦的兜底内容中。下一步是把这一约定固定下来。

### 步骤 4：验证即时 UI

使用 [`instant()`](testing/playwright.md#testing-instant-navigations) 挂起请求时的服务器内容，并断言页面的哪些部分立即可用。关于水合如何影响这些断言，请参阅[初始页面加载](testing/playwright.md#initial-page-loads)。

```ts highlight={7-10,17,20-21,26-27} title="e2e/settings-navigation.test.ts"
import { expect, test, type Page } from '@playwright/test'
import { instant } from '@next/playwright'

async function expectInstantSettingsUI(page: Page) {
  await expect(page.getByRole('heading', { name: 'Settings' })).toBeVisible()
  await expect(page.getByTestId('plan-options')).toBeVisible()
  await expect(page.getByTestId('settings-tabs')).toBeVisible()
  await expect(page.getByTestId('settings-form-skeleton')).toBeVisible()
  await expect(page.getByTestId('settings-content-skeleton')).toHaveCount(0)
  await expect(page.getByTestId('team-settings-form')).toHaveCount(0)
}

test('shows settings UI before request-time work completes', async ({
  page,
  baseURL,
}) => {
  await instant(
    page,
    async () => {
      await page.goto('/acme/settings')
      await expectInstantSettingsUI(page)
    },
    { baseURL }
  )

  await expect(page.getByTestId('team-settings-form')).toBeVisible()
  await expect(page.getByTestId('settings-form-skeleton')).toHaveCount(0)
})
```

在回调内部，标题和缓存的套餐选项保持可见。水合已经从浏览器 URL 渲染了标签页，而 `instant()` 让请求时的表单停留在 `SettingsFormSkeleton` 之后。最后的断言确认在暂停释放之后，完成的表单替换了其加载状态。

要针对 `next start` 运行测试，请遵循[生产环境设置](testing/playwright.md#production-builds)。

完成后的路由应当与原路由具有相同的设置数据、重定向、错误状态和交互。

### 步骤 5：在即时 UI 中纳入与 URL 相关的内容

由于路由在预渲染期间并不知道 `searchParams`，直接访问会先显示共享的静态 shell 和 `SettingsContentSkeleton`。URL 可用后，标签页替换该兜底内容。

在客户端导航期间，`SettingsTabs` 可以同步读取 URL。其他依赖目标页面 `params` 或 `searchParams` 的服务器内容不属于共享 shell。如果这些工作可缓存，按链接预取可以在点击之前解析它，而不必之后再以流式方式送达。

当与 URL 相关的内容应当在用户点击某个链接之前就绪时，请使用[优化预取](./optimizing-prefetching.md)。该指南还介绍了如何根据工作的开销选择预取策略。

## 了解更多

进一步了解本指南中用到的 API。

- [use cache](../api-reference/directives/use-cache.md)：了解如何使用 "use cache" 指令在 Next.js 应用中缓存数据。
- [use cache: remote](../api-reference/directives/use-cache-remote.md)：了解如何使用 "use cache: remote" 指令，通过远程缓存处理器实现持久化的共享缓存。
- [cacheLife](../api-reference/functions/cacheLife.md)：了解如何使用 cacheLife 函数为缓存函数或组件设置缓存过期时间。
- [loading.js](../api-reference/file-conventions/loading.md)：loading.js 文件的 API 参考。
