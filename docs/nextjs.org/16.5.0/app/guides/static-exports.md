---
source_url: https://nextjs.org/docs/app/guides/static-exports
source_hash: sha256:500d93bb83ba0afec2f80f89c8c559735443bad4ace726665c8431ee42d1f12d
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何创建 Next.js 应用的静态导出

Next.js 支持从静态站点或单页应用（SPA）起步，之后再选择性地升级到需要服务器的特性。

运行 `next build` 时，Next.js 会为每条路由生成一个 HTML 文件。通过把严格 SPA 拆分为一个个独立 HTML 文件，Next.js 可以避免在客户端加载不必要的 JavaScript 代码，减小打包体积并加快页面加载。

由于 Next.js 支持这种静态导出，它可以被部署和托管在任何能提供 HTML/CSS/JS 静态资源的 Web 服务器上。

## 配置

要启用静态导出，请在 `next.config.js` 中修改输出模式：

```js highlight={5} title="next.config.js"
/**
 * @type {import('next').NextConfig}
 */
const nextConfig = {
  output: 'export',

  // Optional: Change links `/me` -> `/me/` and emit `/me.html` -> `/me/index.html`
  // trailingSlash: true,

  // Optional: Prevent automatic `/me` -> `/me/`, instead preserve `href`
  // skipTrailingSlashRedirect: true,

  // Optional: Change the output directory `out` -> `dist`
  // distDir: 'dist',
}

module.exports = nextConfig
```

运行 `next build` 之后，Next.js 会创建一个 `out` 文件夹，包含你的应用的 HTML/CSS/JS 资源。

## 支持的特性

Next.js 的核心在设计上就支持静态导出。

### 服务器组件

当你运行 `next build` 生成静态导出时，`app` 目录内使用的服务器组件会在构建期间运行，类似传统的静态站点生成。

生成的组件会被渲染为用于首次页面加载的静态 HTML，以及用于路由间客户端导航的静态 payload。使用静态导出时，服务器组件无需任何改动，除非它们使用了[动态服务器函数](#unsupported-features)。

```tsx title="app/page.tsx" 
export default async function Page() {
  // This fetch will run on the server during `next build`
  const res = await fetch('https://api.example.com/...')
  const data = await res.json()

  return <main>...</main>
}
```

### 客户端组件

如果你想在客户端进行数据获取，可以使用客户端组件配合 [SWR](https://github.com/vercel/swr) 来记忆化请求。

**TypeScript**

```tsx title="app/other/page.tsx" 
'use client'

import useSWR from 'swr'

const fetcher = (url: string) => fetch(url).then((r) => r.json())

export default function Page() {
  const { data, error } = useSWR(
    `https://jsonplaceholder.typicode.com/posts/1`,
    fetcher
  )
  if (error) return 'Failed to load'
  if (!data) return 'Loading...'

  return data.title
}
```

**JavaScript**

```jsx title="app/other/page.js" 
'use client'

import useSWR from 'swr'

const fetcher = (url) => fetch(url).then((r) => r.json())

export default function Page() {
  const { data, error } = useSWR(
    `https://jsonplaceholder.typicode.com/posts/1`,
    fetcher
  )
  if (error) return 'Failed to load'
  if (!data) return 'Loading...'

  return data.title
}
```

由于路由过渡发生在客户端，这种表现就像传统的 SPA。例如，下面的 index 路由允许你在客户端导航到不同的文章：

**TypeScript**

```tsx title="app/page.tsx" 
import Link from 'next/link'

export default function Page() {
  return (
    <>
      <h1>Index Page</h1>
      <hr />
      <ul>
        <li>
          <Link href="/post/1">Post 1</Link>
        </li>
        <li>
          <Link href="/post/2">Post 2</Link>
        </li>
      </ul>
    </>
  )
}
```

**JavaScript**

```jsx title="app/page.js" 
import Link from 'next/link'

export default function Page() {
  return (
    <>
      <h1>Index Page</h1>
      <hr />
      <ul>
        <li>
          <Link href="/post/1">Post 1</Link>
        </li>
        <li>
          <Link href="/post/2">Post 2</Link>
        </li>
      </ul>
    </>
  )
}
```

### 图片优化

在 `next.config.js` 中定义自定义图片加载器后，通过 `next/image` 提供的[图片优化](../api-reference/components/image.md)就可以用于静态导出。例如，你可以用 Cloudinary 之类的服务来优化图片：

```js title="next.config.js"
/** @type {import('next').NextConfig} */
const nextConfig = {
  output: 'export',
  images: {
    loader: 'custom',
    loaderFile: './my-loader.ts',
  },
}

module.exports = nextConfig
```

这个自定义加载器会定义如何从远程来源获取图片。例如，下面的加载器会为 Cloudinary 构造 URL：

**TypeScript**

```ts title="my-loader.ts" 
export default function cloudinaryLoader({
  src,
  width,
  quality,
}: {
  src: string
  width: number
  quality?: number
}) {
  const params = ['f_auto', 'c_limit', `w_${width}`, `q_${quality || 'auto'}`]
  return `https://res.cloudinary.com/demo/image/upload/${params.join(
    ','
  )}${src}`
}
```

**JavaScript**

```js title="my-loader.js" 
export default function cloudinaryLoader({ src, width, quality }) {
  const params = ['f_auto', 'c_limit', `w_${width}`, `q_${quality || 'auto'}`]
  return `https://res.cloudinary.com/demo/image/upload/${params.join(
    ','
  )}${src}`
}
```

然后你可以在应用中使用 `next/image`，并指定图片在 Cloudinary 中的相对路径：

**TypeScript**

```tsx title="app/page.tsx" 
import Image from 'next/image'

export default function Page() {
  return <Image alt="turtles" src="/turtles.jpg" width={300} height={300} />
}
```

**JavaScript**

```jsx title="app/page.js" 
import Image from 'next/image'

export default function Page() {
  return <Image alt="turtles" src="/turtles.jpg" width={300} height={300} />
}
```

### 路由处理器

运行 `next build` 时，路由处理器会渲染出静态响应。仅支持 `GET` HTTP 动词。这可用于从缓存或未缓存的数据生成静态 HTML、JSON、TXT 或其他文件。要确保路由处理器被预渲染，在启用静态导出时必须通过添加 `export const dynamic = 'force-static'` 显式把该处理器标记为静态。例如：

**TypeScript**

```ts title="app/data.json/route.ts" 
export const dynamic = 'force-static'

export async function GET() {
  return Response.json({ name: 'Lee' })
}
```

**JavaScript**

```js title="app/data.json/route.js" 
export const dynamic = 'force-static'

export async function GET() {
  return Response.json({ name: 'Lee' })
}
```

上面的文件 `app/data.json/route.ts` 会在 `next build` 期间渲染成静态文件，生成包含 `{ name: 'Lee' }` 的 `data.json`。

如果你需要从传入请求中读取动态值，则不能使用静态导出。

### 浏览器 API

客户端组件在 `next build` 期间会被预渲染为 HTML。由于像 `window`、`localStorage` 和 `navigator` 这样的 [Web API](https://developer.mozilla.org/docs/Web/API) 在服务器上不可用，你需要在浏览器中运行时才安全地访问它们。例如：

```jsx
'use client';

import { useEffect } from 'react';

export default function ClientComponent() {
  useEffect(() => {
    // You now have access to `window`
    console.log(window.innerHeight);
  }, [])

  return ...;
}
```

## 不支持的特性

需要 Node.js 服务器、或需要构建过程中无法计算的动态逻辑的特性**不**受支持：

- 带 `dynamicParams: true` 的[动态路由](../api-reference/file-conventions/dynamic-routes.md)
- 没有 `generateStaticParams()` 的[动态路由](../api-reference/file-conventions/dynamic-routes.md)
- 依赖 Request 的[路由处理器](../api-reference/file-conventions/route.md)
- [Cookies](../api-reference/functions/cookies.md)
- [重写](../api-reference/config/next-config-js/rewrites.md)
- [重定向](../api-reference/config/next-config-js/redirects.md)
- [请求头](../api-reference/config/next-config-js/headers.md)
- [代理](../api-reference/file-conventions/proxy.md)
- [增量静态再生成](./incremental-static-regeneration.md)
- 使用默认 `loader` 的[图片优化](../api-reference/components/image.md)
- [草稿模式](./draft-mode.md)
- [服务器操作](../getting-started/mutating-data.md)
- [拦截路由](../api-reference/file-conventions/intercepting-routes.md)

在 `next dev` 中尝试使用其中任何特性都会导致错误，类似于在根布局中把 [`dynamic`](./caching-without-cache-components.md#dynamic) 选项设置为 `error`。

```jsx
export const dynamic = 'error'
```

### 配合 Cache Components

静态导出尚不支持 [Cache Components](../api-reference/config/next-config-js/cacheComponents.md) 和 [Partial Prefetching](../api-reference/config/next-config-js/partialPrefetching.md)。使用 `output: 'export'` 时请禁用 `cacheComponents` 和 `partialPrefetching`。

静态导出在请求时没有 Next.js 服务器，因此所有服务端渲染的内容都必须在构建期间生成。

## 部署

使用静态导出时，Next.js 可以被部署和托管在任何能提供 HTML/CSS/JS 静态资源的 Web 服务器上。

运行 `next build` 时，Next.js 会把静态导出生成到 `out` 文件夹。例如，假设你有以下路由：

- `/`
- `/blog/[id]`

运行 `next build` 之后，Next.js 会生成以下文件：

- `/out/index.html`
- `/out/404.html`
- `/out/blog/post-1.html`
- `/out/blog/post-2.html`

如果你使用 Nginx 之类的静态主机，可以配置把传入请求重写到正确的文件：

```nginx title="nginx.conf"
server {
  listen 80;
  server_name acme.com;

  root /var/www/out;

  location / {
      try_files $uri $uri.html $uri/ =404;
  }

  # This is necessary when `trailingSlash: false`.
  # You can omit this when `trailingSlash: true`.
  location /blog/ {
      rewrite ^/blog/(.*)$ /blog/$1.html break;
  }

  error_page 404 /404.html;
  location = /404.html {
      internal;
  }
}
```

要部署到 GitHub Pages，请使用我们的[模板](https://github.com/nextjs/deploy-github-pages)创建新项目，或作为配置现有项目的参考。

## 版本历史

| 版本      | 变更                                                                                                                 |
| --------- | -------------------------------------------------------------------------------------------------------------------- |
| `v14.0.0` | `next export` 已被移除，改用 `"output": "export"`                                                                   |
| `v13.4.0` | App Router（稳定版）增强了静态导出支持，包括使用 React 服务器组件和路由处理器。                                     |
| `v13.3.0` | `next export` 被弃用，替换为 `"output": "export"`                                                                   |
