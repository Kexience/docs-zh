---
source_url: https://nextjs.org/docs/app/api-reference/file-conventions/route-segment-config/ensureStatic
source_hash: sha256:ed3293081d6e169a225657a7a8763009d0df8b9d69e1f27edc2282538394613c
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# ensureStatic

`ensureStatic` 路由段配置要求所选路由输出保持静态，而不是按请求渲染。从[页面](../page.md)或[布局](../layout.md)中导出它，即可对 [App Shell](../../../glossary.md#app-shell)、按链接的预取或完整的服务器渲染路由强制此要求。

使用它，后续变更就无法为必须保持静态的导航阶段添加请求时服务器渲染。关于每个层级的完整示例，请参见[保持页面静态](../../../guides/keeping-pages-static.md)。

> **Good to know:**
>
> - `ensureStatic` 导出仅在启用 [`cacheComponents`](../../config/next-config-js/cacheComponents.md) 时有效。否则构建会失败。
> - 从客户端组件导出 `ensureStatic` 会抛出错误。

**TypeScript**

```tsx highlight={1} title="app/blog/layout.tsx" 
export const ensureStatic = 'navigation'

export default function Layout({ children }: { children: React.ReactNode }) {
  return <>{children}</>
}
```

**JavaScript**

```jsx highlight={1} title="app/blog/layout.js" 
export const ensureStatic = 'navigation'

export default function Layout({ children }) {
  return <>{children}</>
}
```

## 参考

该导出接受 `'auto'`、`'shell'`、`'prefetch'`、`'navigation'` 或 `false`。默认值是 `'auto'`，等同于省略该导出。

`ensureStatic` 控制哪些服务器渲染输出必须是静态的。使用部分预取时，该输出可以是 App Shell、可选的按链接预取，或导航期间渲染的完整路由。这些输出被称为[导航阶段](../../../glossary.md#navigation-stages)。每个更严格的层级也都包含更早的阶段。

| 值                 | 必须是静态的输出                 |
| ------------------ | -------------------------------- |
| `'auto'`（默认）   | 没有额外的静态要求               |
| `'shell'`          | App Shell                        |
| `'prefetch'`       | App Shell 和按链接预取           |
| `'navigation'`     | 完整的服务器渲染路由             |

`false` 不选择任何静态层级。它保留正常的渲染行为，并阻止其他段对该路由应用 `'shell'`、`'prefetch'` 或 `'navigation'`。参见 [`false`](#false)。

### `'shell'`

要求默认 `<Link>` 加载的 [App Shell](../../../glossary.md#app-shell) 是静态的。没有[部分预取](../../config/next-config-js/partialPrefetching.md)时就不存在 App Shell，因此该值不起作用，Next.js 会记录一条警告。

Shell 可以包含静态或缓存的内容以及 `<Suspense>` 回退内容。`<Suspense>` 之后与请求相关的内容，可以在后续的按链接预取（使用 [`<Link prefetch={true}>`](../../components/link.md#prefetch)）或导航期间渲染。

对于单个子树，[`await prefetch()`](../../functions/prefetch.md) 通过把调用下方的代码推迟到按链接预取或导航，提供了类似的行为。设置 `'shell'` 会在整条路由上强制该阶段边界，而无需为每个与请求相关的子树添加 `await prefetch()`。关于按子树的控制方式，请参见[把工作推迟到后续阶段](../../../guides/optimizing-prefetching.md#defer-work-to-a-later-stage)。

> **Good to know:**
>
> `'shell'` 并不要求按链接的预取是静态的。如果路由在 [`await navigation()`](../../functions/navigation.md) 之前读取 `cookies()`、`headers()` 或 URL 数据，那么每个可见的 [`<Link prefetch={true}>`](../../components/link.md#prefetch) 仍可能触发服务器渲染。当按链接的预取也必须来自静态输出时，请使用 [`'prefetch'`](#prefetch)。

### `'prefetch'`

要求 App Shell 和按链接预取都必须是静态的。没有[部分预取](../../config/next-config-js/partialPrefetching.md)时，该值不会增加任何要求，链接仍保持其正常的完整预取行为。完整预取可以包含与请求相关的数据，并不保证是静态的。

在使用者点击链接之前，来自 [`<Link prefetch={true}>`](../../components/link.md#prefetch) 的按链接预取可以加载静态或缓存的[与 URL 相关的内容](../../../guides/optimizing-prefetching.md#resolve-url-data-at-prefetch-time)。`<Suspense>` 之后与请求相关的内容会在导航完成该路由时渲染。

[静态 HTML shell](../../../glossary.md#static-shell) 也可以包含这种静态或缓存的按链接内容。与按链接预取不同，它不能包含与请求相关的数据，因为 HTML shell 是预渲染的。

对于单个子树，[`await navigation()`](../../functions/navigation.md) 通过把调用下方的代码推迟到导航时，提供了类似的行为。设置 `'prefetch'` 会在整条路由上强制该阶段边界，而无需为每个与请求相关的子树添加 `await navigation()`。关于以这种方式塑造单条路由的方法，请参见[保持预取为静态](../../../guides/optimizing-prefetching.md#keep-the-prefetch-static)。

### `'navigation'`

要求完整的服务器渲染路由在预渲染期间生成，因此初始加载和客户端导航都使用静态输出。该值仅配合 Cache Components 即可生效，不需要部分预取。

指向该路由的 [`<Link prefetch="navigation">`](../../components/link.md#prefetch) 也只加载静态输出，即使某个参数并未被预渲染。使用 `ensureStatic = 'shell'` 或 `'prefetch'` 时，同一个链接会先加载静态输出，然后在服务器上为该用户渲染读取请求数据（如 `cookies()`）的内容。

要为整个应用要求静态服务器输出，请在根布局上设置 `'navigation'`。关于层级如何跨路由生效，请参见[跨布局和页面组合层级](#combining-levels-across-layouts-and-pages)。

#### 校验

使用 `'shell'` 和 `'prefetch'` 时，`<Suspense>` 内与请求相关的工作可以移到后续的导航阶段。这些值不会添加构建校验。启用[即时导航校验](https://nextjs.org/docs/messages/instant-navigation-validation)时，它可以报告 `<Suspense>` 之外与请求相关的工作，因为那会阻塞导航。

`'navigation'` 是服务器渲染的最后阶段，因此不存在更晚的阶段。Next.js 会在 `next dev` 和 `next build` 期间校验其完整的静态输出要求。在开发环境中，错误会包含随编辑更新的源码映射堆栈信息。构建输出则较为简略，因此你可能需要运行 [`next build --debug-prerender`](../../../guides/building.md#debug-prerender-errors) 以获取详细的堆栈信息和代码帧。关于开发工作流，请参见[确保即时导航](../../../guides/instant-navigation.md)。

使用 `ensureStatic = 'navigation'` 时，以下服务器内容无法通过校验，即使它被包裹在 `<Suspense>` 中，或该段设置了 [`instant = false`](./instant.md#disabling-instant)：

- [未缓存的数据](https://nextjs.org/docs/messages/static-route-dynamic)，包括未使用 [`use cache`](../../directives/use-cache.md) 的 `fetch` 或数据库调用，以及 [`connection()`](../../functions/connection.md)。
- [运行时数据](https://nextjs.org/docs/messages/static-route-runtime)，例如 `cookies()`、`headers()` 和服务器端的 `searchParams`。
- 一个 `use cache` 作用域，其 [`expire`](../../functions/cacheLife.md#expire) 低于五分钟、[`stale`](../../functions/cacheLife.md#stale) 低于 30 秒，或 [`revalidate`](../../functions/cacheLife.md#revalidate) 为 `0`。`stale` 时间在 30 秒到五分钟之间是允许的。
- 传给客户端组件的、与请求相关的服务器数据 Promise，无论该组件是否读取它。

这些限制同样适用于 [`generateMetadata`](../../functions/generate-metadata.md) 和 [`generateViewport`](../../functions/generate-viewport.md)。

用 `use cache` 缓存的数据可以被预渲染。[`prefetch()`](../../functions/prefetch.md) 和 [`navigation()`](../../functions/navigation.md) 也是允许的，因为静态预渲染会继续穿过它们的阶段边界。

#### 动态路由参数

使用 `'navigation'` 时，动态路由必须导出 [`generateStaticParams()`](../../functions/generate-static-params.md) 并返回至少一组完整的参数。每个结果都必须包含路由中的每个动态参数，即使该参数未被使用或只在客户端组件中读取。

`generateStaticParams()` 返回的值在预渲染期间可用。当请求使用的值未在构建时预渲染时，Next.js 会先等待生成该静态结果，然后再提供服务。

使用 `'shell'` 或 `'prefetch'` 时，未被预渲染的值会改为提供该路由的回退 shell，用 `<Suspense>` 回退内容替代其内容，同时 Next.js 在后台生成页面。参见[配合 Cache Components 的 ISR](../../../guides/incremental-static-regeneration-cache-components.md#at-runtime)。

当 `generateStaticParams()` 缺失或返回不完整的参数集时，构建会失败。参见 [`generateStaticParams` 错误指南](https://nextjs.org/docs/messages/generate-static-params#with-ensurestatic)。

#### 客户端组件

客户端组件可以在浏览器中加载与请求相关的内容。在 `<Suspense>` 内，允许使用 `use(browser())` 和 [`use(io())`](../../functions/io.md)。预渲染会包含该延迟内容的回退内容。参见[仅在浏览器中渲染组件](../../../guides/single-page-applications.md#rendering-components-only-in-the-browser)。

诸如 [`useParams()`](../../functions/use-params.md) 和 [`useSearchParams()`](../../functions/use-search-params.md) 之类的客户端 Hook 也是允许的。动态路由仍然需要 `generateStaticParams()`。从服务器组件传递与请求相关的 Promise 仍然需要服务器工作，并会产生错误。

### `false`

在部分预取下，`false` 保留路由的正常渲染行为，并在其他段设置了 `'shell'`、`'prefetch'` 或 `'navigation'` 时使构建失败。用它来表示某个段不应被静态优化。

## `ensureStatic` 与 `instant` 的区别

`ensureStatic` 要求所选服务器渲染输出避免请求时工作。当 App Shell、按链接预取或完整路由必须是静态的时候使用它。

[`instant`](./instant.md) 校验一次导航能否立即更新 UI。缓存或预渲染的 UI 可以满足该要求，同时与请求相关的内容稍后在 `<Suspense>` 之后流式传输。

设置 `instant = false` 会为该路由禁用即时导航校验。`'shell'` 和 `'prefetch'` 值仍会让客户端请求相应的静态输出，但这两个值都不会添加单独的构建校验。即使页面 UI 只在使用者点击链接之后才渲染，静态预取仍可以包含父布局、元数据和客户端组件预加载提示。`'navigation'` 值使用单独的完整静态输出校验，`instant = false` 不会放宽该校验。

## 跨布局和页面组合层级

在根布局上设置的层级会应用于应用中的每条路由。在其他布局上设置的层级会应用于渲染它的每条路由，包括其嵌套布局、页面和[并行路由](../parallel-routes.md)。在一条路由内，该层级覆盖每个段，包括设置它的那个布局之上的布局。

不设置该导出或将其设置为 `'auto'` 与任何层级兼容，并保留其他段的设置。后代可以设置更严格的静态层级，但不能设置更宽松的层级：

```tsx title="app/blog/layout.tsx"
export const ensureStatic = 'prefetch'
```

```tsx title="app/blog/[slug]/page.tsx"
export const ensureStatic = 'navigation' // allowed, stricter than 'prefetch'
```

子段上更宽松的层级会导致构建失败：

```text title="Terminal"
A child segment cannot override a parent segment with a less-constrained `ensureStatic`.
```

父段和子段中混用 `false` 与 `'shell'`、`'prefetch'` 或 `'navigation'` 会失败，错误为：

```text title="Terminal"
A child segment cannot override a parent segment with an incompatible `ensureStatic`.
```

一起渲染的并行路由必须设置相同的值、不设置该导出，或使用 `'auto'`。冲突的值会失败，错误为：

```text title="Terminal"
Parallel slots cannot have incompatible `ensureStatic`.
```

## TypeScript

```tsx title="app/blog/layout.tsx"
type EnsureStatic = 'auto' | 'shell' | 'prefetch' | 'navigation' | false

export const ensureStatic: EnsureStatic = 'navigation'
```

## 版本历史

| 版本      | 变更                       |
| --------- | -------------------------- |
| `v16.4.0` | 引入 `ensureStatic`。      |

## 后续步骤

选择一个静态层级，或把选定的子树推迟到后续导航阶段。

- [保持页面静态](../../../guides/keeping-pages-static.md)：在应用变化过程中让所选路由输出保持静态。
- [优化预取](../../../guides/optimizing-prefetching.md)：解析按链接的 URL 数据、在 App Shell 中包含会话数据，或把昂贵的工作推迟到后续导航阶段。
- [prefetch](../../functions/prefetch.md)：使用 prefetch 函数把运行时工作推迟到按链接预取或导航时。
- [navigation](../../functions/navigation.md)：使用 navigation 函数把运行时工作推迟到用户导航时。
