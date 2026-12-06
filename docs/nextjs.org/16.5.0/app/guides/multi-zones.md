---
source_url: https://nextjs.org/docs/app/guides/multi-zones
source_hash: sha256:928a3dbb30ef8109a7209082320c1b545ffd301722508436acd26b9168ff6fbd
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何使用多区域（Multi-Zones）和 Next.js 构建微前端

**示例**

- [With Zones](https://github.com/vercel/next.js/tree/canary/examples/with-zones)

多区域（Multi-Zones）是一种构建微前端的方式，它把一个域名上的大型应用拆分为若干个更小的 Next.js 应用，每个应用提供一组路径。当应用中存在一批与其他页面无关的页面时，这种方式很有用。把这些页面移到独立的区域（即独立的应用）中，可以减小每个应用的体积，从而改善构建时间，并移除仅某个区域才需要的代码。由于应用之间相互解耦，多区域还允许域名上的其他应用自行选择框架。

例如，假设你有以下一组页面想要拆分：

- `/blog/*` 用于所有博客文章
- `/dashboard/*` 用于用户登录仪表盘后的所有页面
- `/*` 用于网站上未被其他区域覆盖的其余部分

借助多区域支持，你可以创建三个应用，它们都在同一个域名下提供服务，对用户而言看起来是一样的，但你可以独立地开发和部署每个应用。

![三个区域：A、B、C。展示了不同区域的路由之间进行硬导航，同一区域内的路由之间进行软导航。](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/multi-zones.png)

在同一区域的页面之间导航会执行软导航，即不需要重新加载页面的导航。例如，在此图中，从 `/` 导航到 `/products` 就是软导航。

从一个区域的页面导航到另一个区域的页面（例如从 `/` 导航到 `/dashboard`）会执行硬导航，卸载当前页面的资源并加载新页面的资源。经常被一起访问的页面应放在同一个区域中，以避免硬导航。

## 如何定义一个区域

区域就是一个普通的 Next.js 应用，你还需要为它配置 [assetPrefix](../api-reference/config/next-config-js/assetPrefix.md)，以避免与其他区域中的页面和静态文件发生冲突。

```js title="next.config.js"
/** @type {import('next').NextConfig} */
const nextConfig = {
  assetPrefix: '/blog-static',
}
```

Next.js 的资源（例如 JavaScript 和 CSS）会加上 `assetPrefix` 前缀，以确保它们不会与其他区域的资源冲突。这些资源会通过 `/assetPrefix/_next/...` 在每个区域下提供服务。

处理所有未路由到其他更具体区域的路径的默认应用不需要 `assetPrefix`。

在低于 Next.js 15 的版本中，你可能还需要额外的重写来处理静态资源。在 Next.js 15 中不再需要这样做。

```js title="next.config.js"
/** @type {import('next').NextConfig} */
const nextConfig = {
  assetPrefix: '/blog-static',
  async rewrites() {
    return {
      beforeFiles: [
        {
          source: '/blog-static/_next/:path+',
          destination: '/_next/:path+',
        },
      ],
    }
  },
}
```

## 如何将请求路由到正确的区域

使用多区域配置后，由于这些路径由不同的应用提供服务，你需要把路径路由到正确的区域。你可以使用任意 HTTP 代理来完成这件事，但也可以使用其中一个 Next.js 应用为整个域名路由请求。

要使用 Next.js 应用路由到正确的区域，可以使用 [`rewrites`](../api-reference/config/next-config-js/rewrites.md)。对于由不同区域提供服务的每个路径，你需要添加一条重写规则，把该路径发送到另一个区域的域名，同时还需要为静态资源重写请求。例如：

```js title="next.config.js"
async rewrites() {
    return [
        {
            source: '/blog',
            destination: `${process.env.BLOG_DOMAIN}/blog`,
        },
        {
            source: '/blog/:path+',
            destination: `${process.env.BLOG_DOMAIN}/blog/:path+`,
        },
        {
            source: '/blog-static/:path+',
            destination: `${process.env.BLOG_DOMAIN}/blog-static/:path+`,
        }
    ];
}
```

`destination` 应当是该区域提供服务的 URL，包含协议和域名。它应指向该区域的生产域名，但在本地开发时也可以用于把请求路由到 `localhost`。

> **Good to know：**
>
> URL 路径应当在各区域之间保持唯一。例如，两个区域都试图提供 `/blog` 就会产生路由冲突。

### 使用代理路由请求

建议通过 [`rewrites`](../api-reference/config/next-config-js/rewrites.md) 路由请求，以尽量减少请求的延迟开销，但当路由时需要进行动态判断，也可以使用代理。例如，如果你使用功能开关来决定某个路径应路由到哪里（比如在迁移期间），就可以使用代理。

```js title="proxy.js"
export async function proxy(request) {
  const { pathname, search } = request.nextUrl
  if (pathname === '/your-path' && myFeatureFlag.isEnabled()) {
    return NextResponse.rewrite(`${rewriteDomain}${pathname}${search}`)
  }
}
```

## 区域之间的链接

指向其他区域路径的链接应使用 `a` 标签，而不是 Next.js 的 [`<Link>`](../api-reference/components/link.md) 组件。这是因为 Next.js 会尝试对 `<Link>` 组件中的任何相对路径进行预取和软导航，而这在跨区域时无法工作。

## 共享代码

组成不同区域的 Next.js 应用可以位于任何仓库中。不过，通常方便的做法是把这些区域放在一个[单体仓库](https://en.wikipedia.org/wiki/Monorepo)中以更轻松地共享代码。对于位于不同仓库的区域，也可以通过公有或私有的 NPM 包共享代码。

由于不同区域中的页面可能在不同时间发布，功能开关可以用于在不同的区域之间统一启用或禁用功能。

## 服务器操作

在多区域中使用[服务器操作](../getting-started/mutating-data.md)时，你必须显式允许面向用户的源（origin），因为面向用户的域名可能会为多个应用提供服务。在你的 `next.config.js` 文件中，添加以下内容：

```js title="next.config.js"
const nextConfig = {
  experimental: {
    serverActions: {
      allowedOrigins: ['your-production-domain.com'],
    },
  },
}
```

更多信息请参阅 [`experimental.serverActions.allowedOrigins`](../api-reference/config/next-config-js/serverActions.md#allowedorigins)。
