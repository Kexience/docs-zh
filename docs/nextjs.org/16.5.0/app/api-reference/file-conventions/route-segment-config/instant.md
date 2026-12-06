---
source_url: https://nextjs.org/docs/app/api-reference/file-conventions/route-segment-config/instant
source_hash: sha256:29e74a89ce0d34b28385fd3351603dbc7bf2caf2be80aff6218a7034193ac440
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# instant

`instant` 路由段配置控制 Next.js 如何校验导航到此段是否能产生即时 UI。

Next.js 使用预取来为当前页面上的所有应用内链接预加载导航。然而，客户端数据获取或来自服务器的部分预渲染结果，可能导致导航无法立即更新 UI。为了帮助你构建使用起来很快的导航，`instant` 让你可以告诉 Next.js：通过所配置的段进行导航时应该期待什么。例如，你可以表明导航到该段应当产生一个无需等待任何外部加载数据即可立即渲染的 UI。你也可以表明不期望导航是即时的。

当某个段被配置为期望即时 UI 时，Next.js 会暴露应用中任何会阻止导航立即更新 UI 的代码。端到端演练请参见[即时导航指南](../../../guides/instant-navigation.md)。

> **Good to know:**
>
> - `instant` 导出仅在启用 [`cacheComponents`](../../config/next-config-js/cacheComponents.md) 时有效。
> - `instant` 不能在客户端组件中使用。否则会抛出错误。
> - Next.js 在开发环境中不执行预取，因此导航的即时感可能不如生产环境。校验反映的是 `next start` 期间会发生的情况，此时预取已启用。

**TypeScript**

```tsx title="layout.tsx | page.tsx" 
export const instant = true

export default function Page() {
  return <div>...</div>
}
```

**JavaScript**

```jsx title="layout.js | page.js" 
export const instant = true

export default function Page() {
  return <div>...</div>
}
```

## 参考

该导出接受：

- **`true`**：让该段按全局配置的级别参与校验（参见[配置校验默认值](#configuring-validation-defaults)）。在框架默认值下，校验仅在开发环境运行，并在开发浮层中显示错误。
- **`false`**：让该段退出校验（参见[禁用即时](#disabling-instant)）。
- **一个对象**：带额外选项参与校验。参见 [`level`](#level)。

### `level`

设置该段运行校验的严重级别。

```tsx title="page.tsx"
export const instant = {
  level: 'warning',
}
```

- **`'warning'`**：仅在开发环境校验。错误会出现在开发浮层中；构建不受影响。

将来会支持一种可在构建期间执行校验的校验级别。除非你在启用实验性的校验模式，否则无需指定 level，因为目前唯一可用的级别就是 `"warning"`。

省略 `level` 时（或使用 `instant = true` 时），该段会按全局配置的级别进行校验——参见[配置校验默认值](#configuring-validation-defaults)。

### 禁用即时

在布局或页面上设置 `false`，表示允许在导航到该段时发生阻塞。

当你希望更深的页面是即时的，但某个祖先段做不到时，这很有用。例如，如果共享布局无法即时加载，但你仍想断言该布局下的页面可以即时导航，你可以确保这些页面设置 `instant = true`，而共享布局设置 `instant = false`。

```tsx title="app/tabs/layout.tsx"
export const instant = false
```

```tsx title="app/tabs/[tab]/page.tsx"
export const instant = true
```

从外部导航到某个标签页时允许在布局处阻塞。标签页之间的导航会进行即时 UI 校验。

在布局上设置 `instant = false` 不会禁用所有子页面的导航校验。该共享布局下页面之间的导航仍会被校验，包括默认参与校验的页面。要让某个子页面退出，请从该页面导出 `instant = false`。

你不需要仅仅因为即时页面的祖先做了阻塞性的事情就为它们添加 `false`。上层设置 `instant = true` 不会强制其后代参与校验，让祖先保持未配置也没有问题。只有当你把更深的页面配置为即时，并且需要豁免经过阻塞祖先的导航时，才需要使用 `false`。

`instant = false` 控制的是即时导航校验。该路由仍会使用预渲染和流式渲染。参见[状态码](../loading.md#status-codes)。

#### 客户端组件页面

`instant` 导出不能在[客户端组件](../../directives/use-client.md)模块中使用。如果你的页面带有 `'use client'` 指令，请把其现有组件移到单独的文件中，例如 `app/dashboard/dashboard.tsx`（或 `dashboard.js`），并在该文件中保留 `'use client'`。然后从一个导出 `instant = false` 的服务器组件页面渲染它：

**TypeScript**

```tsx title="app/dashboard/page.tsx" 
import Dashboard from './dashboard'

export const instant = false

export default function Page() {
  return <Dashboard />
}
```

**JavaScript**

```jsx title="app/dashboard/page.js" 
import Dashboard from './dashboard'

export const instant = false

export default function Page() {
  return <Dashboard />
}
```

校验配置由页面持有，而 `Dashboard` 仍是客户端组件。请透传 `Dashboard` 使用的任何页面 props。

### 禁用静态 shell 校验

Cache Components 还会校验应用中的每个页面在预渲染时都会产生非空的静态 shell。要让某条路由退出该校验，请确保该路由树中层级最高的 `instant` 配置为 `false`——对于静态 shell 检查，树中更高层的 `false` 优先于任何更深层的 `true`。

在根布局上设置 `false` 会为整个应用禁用静态 shell 校验。请把 `false` 放在尽可能低的位置——只需高到覆盖你想退出的路由即可——这样应用其余部分仍会继续校验。

## 校验的工作方式

`instant` 会在路由中的每个共享布局边界触发校验。校验在开发期间运行（在页面加载和 HMR 更新时），并在开发错误浮层中显示错误。

每个错误都会指出会阻塞导航的组件。修复方法通常是用 `use cache` 缓存数据，或将其包裹在 `<Suspense>` 边界中。

## `instant` 与 `ensureStatic` 的区别

`instant` 校验一次导航是否能立即显示 UI。[`ensureStatic`](./ensureStatic.md) 则要求所选服务器渲染输出是静态的，而不是为每个请求渲染。一条路由可以完全静态却仍然阻塞导航，例如当客户端组件在浏览器中加载数据时。

## 配置校验默认值

默认情况下（`validationLevel: 'warning'`），Cache Components 应用会在开发环境中校验每个 Page 和 Default 段。`experimental.instantInsights.validationLevel` 配置可以调整这一行为——例如，把校验限制为通过 `instant` 显式参与的段。

```js title="next.config.js"
module.exports = {
  experimental: {
    instantInsights: {
      validationLevel: 'warning',
    },
  },
}
```

支持的级别有：

- **`'warning'`**（框架默认）：每个 Page 和 Default 段都会以 warning 级别隐式校验（仅开发环境）。
- **`'manual-warning'`**：只校验带有显式 `instant` 的段，级别为 warning（仅开发环境）。

在某个段上设置 `instant = false` 会使其完全退出校验。

> **Good to know:**
>
> - 框架默认值在将来的版本中可能会改变，以让用户参与更高级别的校验。由于此功能是实验性的，该变更不被视为破坏性变更。要固定特定行为，请显式设置 `validationLevel`。
> - 框架生成的错误路由（`/_global-error`、`/_not-found`）不参与隐式校验。要校验它们，请通过 `instant` 显式参与。

## 检查加载状态

启用 Cache Components 后可以使用 Navigation Inspector：

```js title="next.config.js"
module.exports = {
  cacheComponents: true,
}
```

打开 Next.js DevTools 并选择 **Navigation Inspector**，然后开启 **Pause on navigations**。开启该开关期间：

- 刷新页面可在任何动态数据流入之前，冻结为该路由生成的初始静态 UI。
- 点击链接可冻结目标路由的预取 UI。

UI 被冻结时，点击 **Resume** 让当前导航完成。该开关会保持开启，因此下一次刷新或点击链接也会暂停。完成后再关闭它。请同时使用页面刷新和链接点击，检查首次访问和导航时的加载状态是否正确。

## 测试即时导航

使用 Cache Components 时，你还可以测试导航之后、动态内容流入之前立即可见的内容。来自 `@next/playwright` 的 `instant()` 辅助函数会在你的测试检查初始加载的静态 shell 或客户端导航的预取 UI 时暂停这些内容。

该辅助函数与 `export const instant` 路由选项是两回事。关于设置和示例，请参见[测试即时导航](../../../guides/testing/playwright.md#testing-instant-navigations)。

## 已知问题：跨项目共享 Cookie

DevTools 使用 `next-instant-navigation-testing` Cookie 来阻止动态内容，并把页面冻结在即时 UI 处。由于 Cookie 的作用域是域名而不是端口，在同一域名（通常是 `localhost`）上运行多个项目时，该 Cookie 会在它们之间共享，可能导致意外行为。在项目之间切换时，请清除该 Cookie 或关闭 Navigation Inspector 面板以避免问题。

> **Good to know:**
>
> 该问题会在此功能稳定化的过程中修复。

## TypeScript

```tsx
type InstantConfig =
  | true
  | false
  | {
      level?: 'warning'
    }

export const instant: InstantConfig = true
```

## 版本历史

| 版本      | 变更                                                                                 |
| --------- | ------------------------------------------------------------------------------------ |
| `v16.3.0` | `instant` 导出已稳定，替代 `unstable_instant`（仅限 Cache Components）。            |

## 后续步骤

了解如何在实践中使用即时导航。

- [即时导航](../../../guides/instant-navigation.md)：了解如何组织应用以预取和预渲染更多内容，从而实现即时页面加载和客户端导航。
- [ensureStatic](./ensureStatic.md)：使用 ensureStatic 路由段配置要求所选路由输出保持静态，而不是按请求渲染。
- [缓存](../../../getting-started/caching.md)：了解如何在 Next.js 中缓存数据和 UI
- [重新验证](../../../getting-started/revalidating.md)：了解如何使用基于时间和按需的策略重新验证缓存数据。
- [use cache](../../directives/use-cache.md)：了解如何使用 "use cache" 指令在 Next.js 应用中缓存数据。
