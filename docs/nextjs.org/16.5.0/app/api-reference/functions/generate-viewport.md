---
source_url: https://nextjs.org/docs/app/api-reference/functions/generate-viewport
source_hash: sha256:a8e6baf34d36d0baf69bd31507cb242d35e3d8c40030e2829411fcafaf3ef158
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# generateViewport

你可以用静态的 `viewport` 对象或动态的 `generateViewport` 函数自定义页面的初始视口。

> **Good to know:**
>
> - `viewport` 对象和 `generateViewport` 函数导出**仅在服务器组件中受支持**。
> - 你不能在同一个路由段中同时导出 `viewport` 对象和 `generateViewport` 函数。
> - 如果你正在迁移 `metadata` 导出，可以使用 [metadata-to-viewport-export codemod](../../guides/upgrading/codemods.md#metadata-to-viewport-export) 来完成改动。

## `viewport` 对象

要定义视口选项，从 `layout.jsx` 或 `page.jsx` 文件中导出一个 `viewport` 对象。

**TypeScript**

```tsx title="layout.tsx | page.tsx" 
import type { Viewport } from 'next'

export const viewport: Viewport = {
  themeColor: 'black',
}

export default function Page() {}
```

**JavaScript**

```jsx title="layout.jsx | page.jsx" 
export const viewport = {
  themeColor: 'black',
}

export default function Page() {}
```

## `generateViewport` 函数

`generateViewport` 应返回一个包含一个或多个视口字段的 [`Viewport` 对象](#viewport-fields)。

**TypeScript**

```tsx title="layout.tsx | page.tsx" 
export function generateViewport({ params }) {
  return {
    themeColor: '...',
  }
}
```

**JavaScript**

```jsx title="layout.js | page.js" 
export function generateViewport({ params }) {
  return {
    themeColor: '...',
  }
}
```

在 TypeScript 中，`params` 参数可以根据 `generateViewport` 定义的位置，通过 [`PageProps<'/route'>`](../file-conventions/page.md#page-props-helper) 或 [`LayoutProps<'/route'>`](../file-conventions/layout.md#layout-props-helper) 标注类型。

> **Good to know:**
>
> - 如果视口不依赖请求信息，应该用静态的 [`viewport` 对象](#the-viewport-object)定义，而不要用 `generateViewport`。

## 视口字段

视口字段用于配置 viewport、主题色和配色方案相关的 meta 标签。

### `themeColor`

`themeColor` 设置 `theme-color` meta 标签。可以用媒体查询为不同条件提供不同的颜色。

进一步了解 [`theme-color`](https://developer.mozilla.org/docs/Web/HTML/Element/meta/name/theme-color)。

**简单主题色**

**TypeScript**

```tsx title="layout.tsx | page.tsx" 
import type { Viewport } from 'next'

export const viewport: Viewport = {
  themeColor: 'black',
}
```

**JavaScript**

```jsx title="layout.jsx | page.jsx" 
export const viewport = {
  themeColor: 'black',
}
```

```html title="<head> output"
<meta name="theme-color" content="black" />
```

**带 media 属性**

**TypeScript**

```tsx title="layout.tsx | page.tsx" 
import type { Viewport } from 'next'

export const viewport: Viewport = {
  themeColor: [
    { media: '(prefers-color-scheme: light)', color: 'cyan' },
    { media: '(prefers-color-scheme: dark)', color: 'black' },
  ],
}
```

**JavaScript**

```jsx title="layout.jsx | page.jsx" 
export const viewport = {
  themeColor: [
    { media: '(prefers-color-scheme: light)', color: 'cyan' },
    { media: '(prefers-color-scheme: dark)', color: 'black' },
  ],
}
```

```html title="<head> output"
<meta name="theme-color" media="(prefers-color-scheme: light)" content="cyan" />
<meta name="theme-color" media="(prefers-color-scheme: dark)" content="black" />
```

`themeColor` 接受颜色字符串、`{ color: string, media?: string }` 描述对象，或描述对象数组。

### `width`、`initialScale`、`maximumScale` 和 `userScalable`

Next.js 默认设置 `width: 'device-width'` 和 `initialScale: 1`。`viewport` 导出或 `generateViewport` 的返回值只会覆盖它提供的字段，省略的字段保留继承值或默认值。要移除默认的 `initial-scale` 指令，请设置 `initialScale: undefined`。

**TypeScript**

```tsx title="layout.tsx | page.tsx" 
import type { Viewport } from 'next'

export const viewport: Viewport = {
  width: 'device-width',
  initialScale: 1,
  maximumScale: 1,
  userScalable: false,
}
```

**JavaScript**

```jsx title="layout.jsx | page.jsx" 
export const viewport = {
  width: 'device-width',
  initialScale: 1,
  maximumScale: 1,
  userScalable: false,
}
```

```html title="<head> output"
<meta
  name="viewport"
  content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no"
/>
```

Next.js 接受以下布局字段。各指令的含义与浏览器支持情况参见 [`viewport` 参考](https://developer.mozilla.org/docs/Web/HTML/Reference/Elements/meta/name/viewport)。

| 字段                                           | 可接受的输入                                                     |
| ---------------------------------------------- | ---------------------------------------------------------------- |
| `width`、`height`                              | `string` 或 `number`                                             |
| `initialScale`、`minimumScale`、`maximumScale` | `number`                                                         |
| `userScalable`                                 | `boolean`（输出 `yes` 或 `no`）                                  |
| [`viewportFit`](#viewportfit)                  | `'auto'`、`'contain'` 或 `'cover'`                               |
| `interactiveWidget`                            | `'resizes-visual'`、`'resizes-content'` 或 `'overlays-content'`  |

### `viewportFit`

`viewportFit` 设置 viewport meta 标签中的 `viewport-fit` 指令。

使用 `'cover'` 填满设备显示区域。使用 CSS [安全区域内边距变量](https://developer.mozilla.org/docs/Web/CSS/env#parameters)让内容避开显示区域的缺口。

**TypeScript**

```tsx title="layout.tsx | page.tsx" 
import type { Viewport } from 'next'

export const viewport: Viewport = {
  viewportFit: 'cover',
}
```

**JavaScript**

```jsx title="layout.jsx | page.jsx" 
export const viewport = {
  viewportFit: 'cover',
}
```

默认的 `width` 和 `initialScale` 值会保留：

```html title="<head> output"
<meta
  name="viewport"
  content="width=device-width, initial-scale=1, viewport-fit=cover"
/>
```

### `colorScheme`

`colorScheme` 设置 `color-scheme` meta 标签。

进一步了解 [`color-scheme`](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/meta/name#:~:text=color%2Dscheme%3A%20specifies,of%20the%20following%3A)。

**TypeScript**

```tsx title="layout.tsx | page.tsx" 
import type { Viewport } from 'next'

export const viewport: Viewport = {
  colorScheme: 'dark',
}
```

**JavaScript**

```jsx title="layout.jsx | page.jsx" 
export const viewport = {
  colorScheme: 'dark',
}
```

```html title="<head> output"
<meta name="color-scheme" content="dark" />
```

`colorScheme` 接受 `'normal'`、`'light'`、`'dark'`、`'light dark'`、`'dark light'` 或 `'only light'`。

## 配合 Cache Components

启用 [Cache Components](../../getting-started/caching.md) 时，`generateViewport` 遵循与其他组件相同的规则。如果视口访问运行时数据（`cookies()`、`headers()`、`params`、`searchParams`）或执行未缓存的数据获取，它会推迟到请求时。

与 metadata 不同，视口无法流式渲染，因为它影响页面初始加载的 UI。如果 `generateViewport` 推迟到请求时，页面就必须阻塞直到它解析完成。

如果视口依赖外部数据但不依赖运行时数据，请使用 `use cache`：

```tsx highlight={2} title="app/layout.tsx"
export async function generateViewport() {
  'use cache'
  const { width, initialScale } = await db.query('viewport-size')
  return { width, initialScale }
}
```

如果视口确实需要运行时数据，请用 [`<Suspense>`](https://react.dev/reference/react/Suspense) 边界包裹文档的 `<body>`，以接受完全动态的渲染：

```tsx highlight={1,13,17} title="app/layout.tsx"
import { Suspense } from 'react'
import { cookies } from 'next/headers'

export async function generateViewport() {
  const cookieJar = await cookies()
  return {
    themeColor: cookieJar.get('theme-color')?.value,
  }
}

export default function RootLayout({ children }) {
  return (
    <Suspense fallback={null}>
      <html>
        <body>{children}</body>
      </html>
    </Suspense>
  )
}
```

该边界的[空回退](../../guides/streaming.md#choosing-a-fallback)允许在视口解析期间呈现空白的初始加载状态。

或者，用 [`instant = false`](../file-conventions/route-segment-config/instant.md) 让该段退出即时导航校验。该路由会在每次请求时渲染，导航会阻塞直到渲染完成：

```tsx highlight={1,3} title="app/dashboard/layout.tsx"
import { cookies } from 'next/headers'

export const instant = false

export async function generateViewport() {
  const cookieJar = await cookies()
  return {
    themeColor: cookieJar.get('theme-color')?.value,
  }
}

export default function DashboardLayout({ children }) {
  return <section>{children}</section>
}
```

设置 `instant = false` 只会让导出它的那个段退出校验。后代段仍受全局默认值校验。完整的修复选项、取舍以及整棵子树的退出方式，参见 [Next.js 在 `generateViewport()` 中遇到运行时数据](https://nextjs.org/docs/messages/blocking-prerender-viewport-runtime)。

> **Good to know:**
>
> 使用[多个根布局](../file-conventions/layout.md#root-layout)可以把完全动态的视口隔离到特定路由，同时让应用中的其他路由仍然生成静态外壳。

## 类型

你可以使用 `Viewport` 类型为视口对象添加类型安全。如果你在 IDE 中使用了[内置 TypeScript 插件](../config/typescript.md)，则无需手动添加类型，但如果你愿意，仍可以显式添加。

### `viewport` 对象

```tsx
import type { Viewport } from 'next'

export const viewport: Viewport = {
  themeColor: 'black',
}
```

### `generateViewport` 函数

#### 普通函数

```tsx
import type { Viewport } from 'next'

export function generateViewport(): Viewport {
  return {
    themeColor: 'black',
  }
}
```

#### 配合段 props

```tsx
import type { Viewport } from 'next'

type Props = {
  params: Promise<{ id: string }>
  searchParams: Promise<{ [key: string]: string | string[] | undefined }>
}

export function generateViewport({ params, searchParams }: Props): Viewport {
  return {
    themeColor: 'black',
  }
}

export default function Page({ params, searchParams }: Props) {}
```

#### JavaScript 项目

对于 JavaScript 项目，你可以使用 JSDoc 添加类型安全。

```js
/** @type {import("next").Viewport} */
export const viewport = {
  themeColor: 'black',
}
```

## 版本历史

| 版本      | 变更                                          |
| --------- | --------------------------------------------- |
| `v14.0.0` | 引入 `viewport` 和 `generateViewport`。       |

## 后续步骤

查看所有 Metadata API 选项。

- [Metadata 文件](../file-conventions/metadata.md)：metadata 文件约定的 API 文档。
- [缓存](../../getting-started/caching.md)：了解如何在 Next.js 中缓存数据和 UI
- [cacheComponents](../config/next-config-js/cacheComponents.md)：了解如何在 Next.js 中启用 cacheComponents 标志。
