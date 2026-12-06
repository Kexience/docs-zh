---
source_url: https://nextjs.org/docs/app/api-reference/file-conventions/not-found
source_hash: sha256:de11335f865140b6901828755c0b7fcb1ac364c9486c7c9694ff30c947664d6f
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# not-found.js

Next.js 提供了两种约定来处理未找到的情况：

- **`not-found.js`**：当你在某个路由段中调用 [`notFound`](../functions/not-found.md) 函数时使用。
- **`global-not-found.js`**：用于为整个应用中未匹配的路由定义全局 404 页面。它在路由层面处理，不依赖于渲染某个布局或页面。

## `not-found.js`

当某个路由段中抛出 [`notFound`](../functions/not-found.md) 函数时，**not-found** 文件会渲染 UI。

在流式渲染开始之前，Next.js 返回 `404` 状态码。流式渲染开始之后，状态码保持 `200`，not-found UI 会在响应中渲染。两种情况下 Next.js 都会注入 `<meta name="robots" content="noindex" />` 标签。详情请参见[状态码](./loading.md#status-codes)。

**TypeScript**

```tsx title="app/not-found.tsx" 
import Link from 'next/link'

export default function NotFound() {
  return (
    <div>
      <h2>Not Found</h2>
      <p>Could not find requested resource</p>
      <Link href="/">Return Home</Link>
    </div>
  )
}
```

**JavaScript**

```jsx title="app/not-found.js" 
import Link from 'next/link'

export default function NotFound() {
  return (
    <div>
      <h2>Not Found</h2>
      <p>Could not find requested resource</p>
      <Link href="/">Return Home</Link>
    </div>
  )
}
```

在[组件层级](../../getting-started/project-structure.md#component-hierarchy)中，`not-found.js` 渲染在 `loading.js` 与 `page.js` 之间。它被同一段中 `loading.js` 的 `<Suspense>` 边界和 `error.js` 的错误边界包裹。

> **Good to know:**
>
> 默认的 not found UI 通过 `prefers-color-scheme` 跟随操作系统的配色方案，并且不读取应用级别的主题（例如 `<html>` 上的 class 或 `data-theme` 属性）。由于它渲染在你的根布局内部，匹配显式主题最快的方式是在全局样式表中添加一对优先级更高的规则，并作用域限定到你的主题选择器，例如 `html[data-theme='light'] body` 和 `html[data-theme='dark'] body`。如果希望对标记有完全控制，请提供自己的 `not-found.js`。

## `global-not-found.js`（实验性）

`global-not-found.js` 文件让你为整个应用定义 404 页面。与在路由层面工作的 `not-found.js` 不同，它用于请求的 URL 完全匹配不到任何路由的情况。Next.js 会**跳过渲染**，直接返回这个全局页面。

`global-not-found.js` 文件会绕过应用的正常渲染流程，这意味着你需要导入 404 页面所需的任何全局样式、字体或其他依赖。这包括你的主题：因为 `global-not-found.js` 绕过了布局，操作系统配色方案是默认 UI 能看到的唯一信号，所以请在该文件内部应用你的主题（class 或属性）。

> **Good to know:**
>
> 使用精简版的全局样式和更简单的字体族可以提升该页面的性能。

当你无法通过 `layout.js` 与 `not-found.js` 的组合构建 404 页面时，`global-not-found.js` 会很有用。这可能出现于两种情况：

- 你的应用有多个根布局（例如 `app/(admin)/layout.tsx` 和 `app/(shop)/layout.tsx`），因此没有单一布局可以组合出全局 404。
- 你的根布局定义在顶层动态段之下（例如 `app/[country]/layout.tsx`），这使得组合出一致的 404 页面更加困难。

要启用它，请在 `next.config.ts` 中添加 `globalNotFound` 标志：

```tsx title="next.config.ts"
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  experimental: {
    globalNotFound: true,
  },
}

export default nextConfig
```

然后，在 `app` 目录根下创建文件 `app/global-not-found.js`：

**TypeScript**

```tsx title="app/global-not-found.tsx" 
// Import global styles and fonts
import './globals.css'
import { Inter } from 'next/font/google'
import type { Metadata } from 'next'

const inter = Inter({ subsets: ['latin'] })

export const metadata: Metadata = {
  title: '404 - Page Not Found',
  description: 'The page you are looking for does not exist.',
}

export default function GlobalNotFound() {
  return (
    <html lang="en" className={inter.className}>
      <body>
        <h1>404 - Page Not Found</h1>
        <p>This page does not exist.</p>
      </body>
    </html>
  )
}
```

**JavaScript**

```jsx title="app/global-not-found.js" 
// Import global styles and fonts
import './globals.css'
import { Inter } from 'next/font/google'

const inter = Inter({ subsets: ['latin'] })

export const metadata = {
  title: '404 - Page Not Found',
  description: 'The page you are looking for does not exist.',
}

export default function GlobalNotFound() {
  return (
    <html lang="en" className={inter.className}>
      <body>
        <h1>404 - Page Not Found</h1>
        <p>This page does not exist.</p>
      </body>
    </html>
  )
}
```

与 `not-found.js` 不同，该文件必须返回完整的 HTML 文档，包括 `<html>` 和 `<body>` 标签。

## 参考

### Props

`not-found.js` 或 `global-not-found.js` 组件不接受任何 props。

> **Good to know:**
>
> - 除了捕获预期的 `notFound()` 错误之外，根级的 `app/not-found.js` 和 `app/global-not-found.js` 文件还会为整个应用处理所有未匹配的 URL。这意味着访问应用未处理的 URL 的用户会看到导出的 UI。
> - Next.js 会把每个 `not-found.js` 文件随其段下的每条路由一起发送，而不只是随未找到的页面发送，并在那些页面上加载它导入的客户端组件。对于根级的 `app/not-found.js`，那就是应用中的每一个页面，因此在那里优先使用服务器组件和 [`<Link>`](../components/link.md)，而不是交互式 UI。

## 示例

### 数据获取

默认情况下，`not-found` 是服务器组件。你可以把它标记为 `async` 来获取并显示数据：

**TypeScript**

```tsx title="app/not-found.tsx" 
import Link from 'next/link'
import { headers } from 'next/headers'

export default async function NotFound() {
  const headersList = await headers()
  const domain = headersList.get('host')
  const data = await getSiteData(domain)
  return (
    <div>
      <h2>Not Found: {data.name}</h2>
      <p>Could not find requested resource</p>
      <p>
        View <Link href="/blog">all posts</Link>
      </p>
    </div>
  )
}
```

**JavaScript**

```jsx title="app/not-found.jsx" 
import Link from 'next/link'
import { headers } from 'next/headers'

export default async function NotFound() {
  const headersList = await headers()
  const domain = headersList.get('host')
  const data = await getSiteData(domain)
  return (
    <div>
      <h2>Not Found: {data.name}</h2>
      <p>Could not find requested resource</p>
      <p>
        View <Link href="/blog">all posts</Link>
      </p>
    </div>
  )
}
```

如果你需要像 `usePathname` 这样的客户端组件 hook 来根据路径显示内容，则必须在客户端获取数据。

### 元数据

根级的 `app/not-found.js` 和 `app/global-not-found.js` 都支持导出 `metadata` 对象或 [`generateMetadata`](../functions/generate-metadata.md) 函数，以自定义 404 页面的 `<title>`、`<meta>` 及其他 head 标签：

> **Good to know:**
>
> 对于返回 404 状态码的页面（包括 `global-not-found.js` 页面），Next.js 会自动注入 `<meta name="robots" content="noindex" />`。

**TypeScript**

```tsx title="app/global-not-found.tsx" 
import type { Metadata } from 'next'

export const metadata: Metadata = {
  title: 'Not Found',
  description: 'The page you are looking for does not exist.',
}

export default function GlobalNotFound() {
  return (
    <html lang="en">
      <body>
        <div>
          <h1>Not Found</h1>
          <p>The page you are looking for does not exist.</p>
        </div>
      </body>
    </html>
  )
}
```

**JavaScript**

```jsx title="app/global-not-found.js" 
export const metadata = {
  title: 'Not Found',
  description: 'The page you are looking for does not exist.',
}

export default function GlobalNotFound() {
  return (
    <html lang="en">
      <body>
        <div>
          <h1>Not Found</h1>
          <p>The page you are looking for does not exist.</p>
        </div>
      </body>
    </html>
  )
}
```

## 版本历史

| 版本      | 变更                                                |
| --------- | --------------------------------------------------- |
| `v15.4.0` | 引入 `global-not-found.js`（实验性）。              |
| `v13.3.0` | 根级 `app/not-found` 处理全局未匹配的 URL。         |
| `v13.0.0` | 引入 `not-found`。                                  |
