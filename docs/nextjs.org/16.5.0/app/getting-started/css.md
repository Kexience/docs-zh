---
source_url: https://nextjs.org/docs/app/getting-started/css
source_hash: sha256:ff823ec233a1ea31b51a5c96b989aeedba4dfde31e717b3334b7c36f170bb71b
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# CSS

Next.js 提供多种使用 CSS 为应用添加样式的方式，包括：

- [Tailwind CSS](#tailwind-css)
- [CSS Modules](#css-modules)
- [全局 CSS](#global-css)
- [外部样式表](#external-stylesheets)
- [Sass](../guides/sass.md)
- [CSS-in-JS](../guides/css-in-js.md)

## Tailwind CSS

[Tailwind CSS](https://tailwindcss.com/) 是一个 utility-first 的 CSS 框架，提供底层工具类来构建自定义设计。

安装 Tailwind CSS 及其 Turbopack loader：

**pnpm**

```bash
pnpm add -D tailwindcss @tailwindcss/turbopack
```

**npm**

```bash
npm install -D tailwindcss @tailwindcss/turbopack
```

**yarn**

```bash
yarn add -D tailwindcss @tailwindcss/turbopack
```

**bun**

```bash
bun add -D tailwindcss @tailwindcss/turbopack
```

在 `next.config` 文件的 [`turbopack.rules`](../api-reference/config/next-config-js/turbopack.md#configuring-webpack-loaders) 中添加该 loader：

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  turbopack: {
    rules: {
      '*.css': {
        loaders: ['@tailwindcss/turbopack'],
      },
    },
  },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  turbopack: {
    rules: {
      '*.css': {
        loaders: ['@tailwindcss/turbopack'],
      },
    },
  },
}

module.exports = nextConfig
```

如果你使用 webpack（`--webpack`）或 Rspack 构建，请安装 `@tailwindcss/postcss` 而不是 `@tailwindcss/turbopack`，跳过 `turbopack.rules` 配置，并把 PostCSS 插件添加到 `postcss.config.mjs` 文件中：

```js title="postcss.config.mjs"
export default {
  plugins: {
    '@tailwindcss/postcss': {},
  },
}
```

> **Good to know:**
>
> `create-next-app` 默认生成 Turbopack 配置，当你选择 Rspack 时则生成 PostCSS 配置。

在你的全局 CSS 文件中导入 Tailwind：

```css title="app/globals.css"
@import 'tailwindcss';
```

在根布局中导入该 CSS 文件：

**TypeScript**

```tsx title="app/layout.tsx" 
import './globals.css'

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}
```

**JavaScript**

```jsx title="app/layout.js" 
import './globals.css'

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}
```

现在你可以在应用中使用 Tailwind 的工具类了：

**TypeScript**

```tsx title="app/page.tsx" 
export default function Page() {
  return (
    <main className="flex min-h-screen flex-col items-center justify-between p-24">
      <h1 className="text-4xl font-bold">Welcome to Next.js!</h1>
    </main>
  )
}
```

**JavaScript**

```jsx title="app/page.js" 
export default function Page() {
  return (
    <main className="flex min-h-screen flex-col items-center justify-between p-24">
      <h1 className="text-4xl font-bold">Welcome to Next.js!</h1>
    </main>
  )
}
```

> **Good to know:**
>
> 如果你需要支持非常老的浏览器，请参阅 [Tailwind CSS v3 配置说明](../guides/tailwind-v3-css.md)。

## CSS Modules

CSS Modules 通过生成唯一的类名来为 CSS 提供局部作用域。这样你可以在不同文件中使用相同的类名，而不必担心命名冲突。

要开始使用 CSS Modules，请创建一个扩展名为 `.module.css` 的新文件，并把它导入 `app` 目录下的任意组件：

```css title="app/blog/blog.module.css"
.blog {
  padding: 24px;
}
```

**TypeScript**

```tsx title="app/blog/page.tsx" 
import styles from './blog.module.css'

export default function Page() {
  return <main className={styles.blog}></main>
}
```

**JavaScript**

```jsx title="app/blog/page.js" 
import styles from './blog.module.css'

export default function Page() {
  return <main className={styles.blog}></main>
}
```

## 全局 CSS

你可以使用全局 CSS 在整个应用中应用样式。

创建一个 `app/global.css` 文件并在根布局中导入它，即可把样式应用到应用中的**每个路由**：

```css title="app/global.css"
body {
  padding: 20px 20px 60px;
  max-width: 680px;
  margin: 0 auto;
}
```

**TypeScript**

```tsx title="app/layout.tsx" 
// These styles apply to every route in the application
import './global.css'

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}
```

**JavaScript**

```jsx title="app/layout.js" 
// These styles apply to every route in the application
import './global.css'

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}
```

> **Good to know:**
>
> 全局样式可以导入 `app` 目录下的任意布局、页面或组件。不过，由于 Next.js 使用 React 内置的样式表支持来与 Suspense 集成，目前这不会在你于路由之间导航时移除样式表，因此可能导致冲突。我们建议把全局样式用于*真正*全局的 CSS（例如 Tailwind 的基础样式），组件样式使用 [Tailwind CSS](#tailwind-css)，需要自定义作用域 CSS 时使用 [CSS Modules](#css-modules)。

## 外部样式表

由外部包发布的样式表可以在 `app` 目录中的任意位置导入，包括同目录放置的组件：

**TypeScript**

```tsx title="app/layout.tsx" 
import 'bootstrap/dist/css/bootstrap.css'

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body className="container">{children}</body>
    </html>
  )
}
```

**JavaScript**

```jsx title="app/layout.js" 
import 'bootstrap/dist/css/bootstrap.css'

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body className="container">{children}</body>
    </html>
  )
}
```

> **Good to know:**
>
> 在 React 19 中，也可以使用 `<link rel="stylesheet" href="..." />`。更多信息请参阅 [React `link` 文档](https://react.dev/reference/react-dom/components/link)。

## 排序与合并

Next.js 在生产构建期间通过自动分块（合并）样式表来优化 CSS。**CSS 的顺序**取决于**你在代码中导入样式的顺序**。

例如，`base-button.module.css` 会排在 `page.module.css` 之前，因为 `<BaseButton>` 在 `page.module.css` 之前导入：

**TypeScript**

```tsx title="page.tsx" 
import { BaseButton } from './base-button'
import styles from './page.module.css'

export default function Page() {
  return <BaseButton className={styles.primary} />
}
```

```tsx title="base-button.tsx" 
import styles from './base-button.module.css'

export function BaseButton() {
  return <button className={styles.primary} />
}
```

**JavaScript**

```jsx title="page.js" 
import { BaseButton } from './base-button'
import styles from './page.module.css'

export default function Page() {
  return <BaseButton className={styles.primary} />
}
```

```jsx title="base-button.js" 
import styles from './base-button.module.css'

export function BaseButton() {
  return <button className={styles.primary} />
}
```

### 建议

要让 CSS 顺序可预测：

- 尽量把 CSS 导入集中到单个 JavaScript 或 TypeScript 入口文件。
- 在应用根级导入全局样式和 Tailwind 样式表。
- **使用 Tailwind CSS** 满足大多数样式需求，它用工具类覆盖了常见的设计模式。
- 当 Tailwind 工具类不够用时，使用 CSS Modules 编写组件专属样式。
- 为你的 CSS modules 使用一致的命名约定。例如，使用 `<name>.module.css` 而不是 `<name>.tsx`。
- 把共享样式提取到共享组件中，避免重复导入。
- 关闭会自动排序导入的 linter 或 formatter，例如 ESLint 的 [`sort-imports`](https://eslint.org/docs/latest/rules/sort-imports)。
- 你可以使用 `next.config.js` 中的 [`cssChunking`](../api-reference/config/next-config-js/cssChunking.md) 选项来控制 CSS 的分块方式。

## 开发环境与生产环境

- 在开发环境（`next dev`）中，CSS 更新通过 [Fast Refresh](../../architecture/fast-refresh.md) 立即生效。
- 在生产环境（`next build`）中，所有 CSS 文件会被自动拼接成**许多经过压缩和代码分割的** `.css` 文件，确保路由只加载最少的 CSS。
- 在生产环境中，即使禁用 JavaScript，CSS 仍会加载，但在开发环境中 Fast Refresh 需要 JavaScript。
- 开发环境中的 CSS 顺序可能表现不同，务必检查构建结果（`next build`）来验证最终的 CSS 顺序。

## 后续步骤

进一步了解在你的应用中使用 CSS 的其他方式。

- [Tailwind CSS v3](../guides/tailwind-v3-css.md)：使用 Tailwind CSS v3 为 Next.js 应用添加样式，获得更广的浏览器支持。
- [Sass](../guides/sass.md)：使用 Sass 为 Next.js 应用添加样式。
- [CSS-in-JS](../guides/css-in-js.md)：在 Next.js 中使用 CSS-in-JS 库
