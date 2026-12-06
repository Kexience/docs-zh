---
source_url: https://nextjs.org/docs/app/guides/self-hosting
source_hash: sha256:8254bf20f07edd850269dc086f01ca36d5ceb01a79947674bece795d211f5ea6
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何自托管 Next.js 应用

在[部署](../getting-started/deploying.md) Next.js 应用时，你可能希望根据基础设施来配置各特性的处理方式。

> **🎥 观看：**
>
> 进一步了解如何自托管 Next.js → [YouTube（45 分钟）](https://www.youtube.com/watch?v=sIVL4JMqRfc)。

## 反向代理

自托管时，建议在 Next.js 服务器前面使用反向代理（例如 nginx），而不是把它直接暴露在互联网上。反向代理可以处理畸形请求、慢连接攻击、负载大小限制、速率限制以及其他安全事项，把这些任务从 Next.js 服务器上卸载下来。这样服务器就能把资源专注于渲染，而不是请求校验。

## 图片优化

使用 `next start` 部署时，通过 `next/image` 提供的[图片优化](../api-reference/components/image.md)在自托管环境下零配置即可工作。如果你更希望用单独的服务来优化图片，可以[配置图片加载器](../api-reference/components/image.md#loader)。

在 `next.config.js` 中定义自定义图片加载器后，图片优化也可以用于[静态导出](./static-exports.md#image-optimization)。注意图片是在运行时优化，而不是在构建期间。

> **Good to know:**
>
> - 在基于 glibc 的 Linux 系统上，图片优化可能需要[额外配置](https://sharp.pixelplumbing.com/install#linux-memory-allocator)以防止内存占用过高。
> - 进一步了解[优化后图片的缓存行为](../api-reference/components/image.md#minimumcachettl)以及如何配置 TTL。
> - 如果愿意，你也可以[禁用图片优化](../api-reference/components/image.md#unoptimized)，同时保留使用 `next/image` 的其他好处。例如你自己另外单独优化图片的情况。

## 代理

使用 `next start` 部署时，[代理](../api-reference/file-conventions/proxy.md)在自托管环境下零配置即可工作。由于它需要访问传入请求，因此在使用[静态导出](./static-exports.md)时不受支持。

如果你想添加需要所有 Node.js API 的逻辑（或使用外部包），或许可以把这些逻辑移到[布局](../api-reference/file-conventions/layout.md)中作为[服务器组件](../getting-started/server-and-client-components.md)。例如检查[请求头](../api-reference/functions/headers.md)并进行[重定向](../api-reference/functions/redirect.md)。你也可以通过 `next.config.js` 使用请求头、cookie 或查询参数来进行[重定向](../api-reference/config/next-config-js/redirects.md#header-cookie-and-query-matching)或[重写](../api-reference/config/next-config-js/rewrites.md#header-cookie-and-query-matching)。如果这些都不行，你还可以使用[自定义服务器](https://nextjs.org/docs/pages/guides/custom-server)。

## 环境变量

Next.js 同时支持构建时和运行时环境变量。

**默认情况下，环境变量只在服务器上可用**。要把环境变量暴露给浏览器，必须加上 `NEXT_PUBLIC_` 前缀。不过这些公开的环境变量会在 `next build` 期间被内联进 JavaScript 打包产物。

你可以在动态渲染期间安全地在服务器上读取环境变量。

**TypeScript**

```tsx title="app/page.tsx" 
import { connection } from 'next/server'

export default async function Component() {
  await connection()
  // cookies, headers, and other Request-time APIs
  // will also opt into dynamic rendering, meaning
  // this env variable is evaluated at runtime
  const value = process.env.MY_VALUE
  // ...
}
```

**JavaScript**

```jsx title="app/page.js" 
import { connection } from 'next/server'

export default async function Component() {
  await connection()
  // cookies, headers, and other Request-time APIs
  // will also opt into dynamic rendering, meaning
  // this env variable is evaluated at runtime
  const value = process.env.MY_VALUE
  // ...
}
```

这让你可以使用单个 Docker 镜像，并在不同取值环境下逐级推广。

> **Good to know:**
>
> - 你可以使用 [`register` 函数](./instrumentation.md)在服务器启动时运行代码。

## 缓存与 ISR

Next.js 可以缓存响应、生成的静态页面、构建产物以及其他静态资源，例如图片、字体和脚本。

缓存与重新验证页面（借助[增量静态再生成](./incremental-static-regeneration.md)）使用**同一个 Next.js 服务器缓存**。默认情况下，该缓存存储在每台 Next.js 服务器实例的本地文件系统（磁盘）上。

对于使用持久本地磁盘的单个自托管 `next start` 实例，这可以自动工作。如果你运行多个实例或使用临时计算资源，请参阅[配置缓存](#configuring-caching)。如果你使用 CDN 或反向代理，请查看 [Next.js 设置的缓存头](#automatic-caching)。

另请参阅[多实例缓存协调](#multi-instance-cache-coordination)和[与 CDN 一起使用](#usage-with-cdns)。

如果你想把缓存的页面和数据持久化到持久存储，或在多个容器或 Next.js 应用实例之间共享缓存，可以配置 Next.js 缓存位置。

### 自动缓存

- Next.js 对真正不可变的资源设置 `Cache-Control` 头为 `public, max-age=31536000, immutable`。该头无法被覆盖。这些不可变文件的文件名中含有 SHA 哈希，因此可以安全地永久缓存。例如[静态图片导入](../getting-started/images.md#local-images)。你可以为图片[配置 TTL](../api-reference/components/image.md#minimumcachettl)。
- 增量静态再生成（ISR）把 `Cache-Control` 头设置为 `s-maxage: <revalidate in getStaticProps>, stale-while-revalidate`。这个重新验证时间在你[`getStaticProps` 函数](https://nextjs.org/docs/pages/building-your-application/data-fetching/get-static-props)中以秒为单位定义。如果设置为 `revalidate: false`，则默认为一年的缓存时长。要在 CDN 层利用这一点，你的 CDN/反向代理必须遵守这些指令和 cache-key 可变性（[CDN 缓存](./cdn-caching.md)）；否则响应可能绕过 CDN 缓存，或在客户端导航期间提供过期/不匹配的变体。
- 动态渲染的页面把 `Cache-Control` 头设置为 `private, no-cache, no-store, max-age=0, must-revalidate`，以防用户特定数据被缓存。这同时适用于 App Router 和 Pages Router。这也包括[草稿模式](./draft-mode.md)。

### 静态资源

如果你想把静态资源托管在其他域名或 CDN 上，可以在 `next.config.js` 中使用 `assetPrefix` [配置](../api-reference/config/next-config-js/assetPrefix.md)。Next.js 在获取 JavaScript 或 CSS 文件时会使用这个资源前缀。把资源分离到其他域名确实带有额外 DNS 和 TLS 解析时间的缺点。

[进一步了解 `assetPrefix`](../api-reference/config/next-config-js/assetPrefix.md)。

### 配置缓存

默认情况下，生成的缓存资源会存储在内存（默认 50mb）和磁盘上。在临时计算平台上（常见的 serverless 部署），本地磁盘往往不持久或不可用，因此该缓存实际上是短生命周期的，且按实例隔离。如果你使用 Kubernetes 之类的容器编排平台托管 Next.js，每个 pod 都会有一份缓存副本。由于默认情况下缓存不在 pod 之间共享，为防止展示过期数据，你可以配置 Next.js 缓存以提供缓存处理器并禁用内存缓存。

要在自托管时配置缓存位置，请在 `next.config.js` 文件中设置自定义处理器：

```jsx title="next.config.js"
module.exports = {
  cacheHandler: require.resolve('./cache-handler.js'),
  cacheMaxMemorySize: 0, // disable default in-memory caching
}
```

处理器文件导出一个类，实现 `get`、`set`、`revalidateTag` 和 `resetRequestCache`。各方法的签名见 [`cacheHandler`](../api-reference/config/next-config-js/incrementalCacheHandlerPath.md)，可用的实现见 [Redis `cacheHandler` 示例](https://github.com/vercel/next.js/tree/canary/examples/cache-handler-redis)。

对于生产部署，处理器必须：

- **把条目存储在每个实例都能访问的地方**，例如 [Redis](https://github.com/vercel/next.js/tree/canary/examples/cache-handler-redis) 或 AWS S3。进程内部的存储（例如 `Map`）会让每个 pod 重新拥有自己的一份缓存副本。
- **限制存储的大小。** 使用 TTL 或基于大小的淘汰机制，清除不再被请求的路径和 `fetch` 键对应的条目。
- **序列化条目。** 进程外的任何存储都需要这一步。条目可能包含 `Buffer`（例如 `rscData`）和 `Map`（例如 `segmentData`）值，这些`JSON.stringify`/`JSON.parse` 无法自行序列化和还原。不处理这种序列化会导致客户端导航或预取（RSC）请求时出现 `segmentData.get is not a function` 或 `failed to pipe response` 之类的错误。
- **按 tag 索引条目。** `APP_PAGE`、`APP_ROUTE` 和 `PAGES` 条目在 `x-next-cache-tags` 响应头（`data.headers`）中携带各自的 tag，而 `ctx.tags` 携带 `fetch` 条目的 tag。把索引放在共享存储中，这样在一个实例上调用 `revalidateTag` 就能使每个实例上的条目失效。
- **处理存储错误**，例如超时和连接中断。

> **Good to know:**
>
> - `revalidatePath` 是缓存 tag 之上的一层便利封装。调用 `revalidatePath` 会以所提供页面的一个特殊默认 tag 调用 `revalidateTag` 函数。
> - 如果你在配置 `'use cache'` 指令的后端，请使用 [`cacheHandlers`](../api-reference/config/next-config-js/cacheHandlers.md)。
> - 面向生产的社区 Redis 处理器（GET 超时、内存合并、多实例 tag 协调）列在 [Redis 示例 README](https://github.com/vercel/next.js/blob/canary/examples/cache-handler-redis/README.md#production-community-handlers) 中，包括 [`@trieb.work/nextjs-turbo-redis-cache`](https://github.com/trieb-work/nextjs-turbo-redis-cache) 和 [`@mrjasonroy/cache-components-cache-handler`](https://github.com/mrjasonroy/cache-components-cache-handler)。

## 构建缓存

Next.js 在 `next build` 期间生成一个 ID，用来标识正在提供的应用版本。应当使用同一个构建并启动多个容器。

如果你要针对环境的每个阶段重新构建，就需要生成一个在各容器之间一致使用的构建 ID。请在 `next.config.js` 中使用 `generateBuildId` 命令：

```jsx title="next.config.js"
module.exports = {
  generateBuildId: async () => {
    // This could be anything, using the latest git hash
    return process.env.GIT_HASH
  },
}
```

> **Good to know:**
>
> 设置了 [`deploymentId`](../api-reference/config/next-config-js/deploymentId.md) 时，Next.js 会使用固定不变的构建 ID，除非你显式配置了 `generateBuildId`。此时[版本偏移](#version-skew)是从部署 ID 检测的。

## 多服务器部署

当在多个服务器实例上运行 Next.js 时（例如负载均衡器后面的容器），还有一些额外事项需要考虑以确保行为一致。

### 服务器函数加密密钥

Next.js 在把[服务器函数](../getting-started/mutating-data.md)的闭包变量发送到客户端之前会先加密。默认情况下，每次构建都会生成一个唯一的加密密钥。

当运行多个服务器实例时，所有实例必须使用相同的加密密钥。否则，由一个实例加密的服务器函数无法被另一个实例解密，从而出现 "Failed to find Server Action" 错误。

使用 `NEXT_SERVER_ACTIONS_ENCRYPTION_KEY` 环境变量设置一致的加密密钥。该密钥必须是 base64 编码的值，且长度符合有效的 AES 密钥长度（16、24 或 32 字节）。Next.js 默认生成 32 字节密钥。

```bash
NEXT_SERVER_ACTIONS_ENCRYPTION_KEY=your-generated-key next build
```

该密钥会被嵌入构建产物并在运行时自动使用。进一步了解请参阅[数据安全指南](./data-security.md#overwriting-encryption-keys-advanced)。

### 部署标识符

配置 [`deploymentId`](../api-reference/config/next-config-js/deploymentId.md) 以在滚动部署期间启用版本偏移保护。这确保客户端始终从一致的部署版本获取资源。

### 共享缓存

默认情况下，Next.js 使用不在实例之间共享的内存缓存。要获得一致的缓存行为，请把 [`'use cache: remote'`](../api-reference/directives/use-cache-remote.md) 与把数据存储在外部存储中的[自定义缓存处理器](../api-reference/config/next-config-js/cacheHandlers.md)配合使用。

## 版本偏移

当在多个实例上自托管或进行滚动部署时，[版本偏移](../glossary.md#version-skew)可能导致：

- **资源缺失**：客户端请求的 JavaScript 或 CSS 文件在服务器上已不存在
- **服务器函数不匹配**：客户端使用上一个构建的 ID 调用服务器函数，而服务器已不再识别该 ID
- **导航失败**：来自旧部署的预取页面数据与新服务器不兼容

Next.js 使用 [`deploymentId`](../api-reference/config/next-config-js/deploymentId.md) 来检测并处理版本偏移。配置了部署 ID 时：

- 静态资源包含 `?dpl=<deploymentId>` 查询参数
- 客户端导航请求包含 `x-deployment-id` 请求头
- 服务器会把客户端的部署 ID 与自己的进行比较

如果检测到不匹配，Next.js 会触发硬导航（整页重新加载）而不是客户端导航。这确保客户端从一致的部署版本获取资源。

```js title="next.config.js"
module.exports = {
  deploymentId: process.env.DEPLOYMENT_VERSION,
}
```

> **Good to know:**
>
> 应用重新加载时，如果它没有按在页面导航之间保持状态来设计，可能会有应用状态丢失。URL 状态或本地存储会保留，但像 `useState` 这样的组件状态会丢失。

### 不可变资源

使用[不可变静态资源](../api-reference/config/next-config-js/supportsImmutableAssets.md)时，防止版本偏移会容易得多：

资源可以在多次部署之间共享，所以如果你只是不断把它们加入现有的静态文件夹（或 CDN bucket），就不会出现版本偏移（也无需在反向代理中跟踪部署 ID，或做蓝绿部署）。

## 流式渲染与 Suspense

Next.js App Router 在自托管时支持[流式响应](../api-reference/file-conventions/loading.md)。如果你使用 nginx 或类似的代理，需要将它配置为禁用缓冲以启用流式渲染。

例如，你可以在 nginx 中把 `X-Accel-Buffering` 设置为 `no` 来禁用缓冲：

```js title="next.config.js"
module.exports = {
  async headers() {
    return [
      {
        source: '/:path*{/}?',
        headers: [
          {
            key: 'X-Accel-Buffering',
            value: 'no',
          },
        ],
      },
    ]
  },
}
```

除 nginx 之外，还要确保整个基础设施端到端支持流式渲染：

- **负载均衡器**必须支持分块传输编码或 HTTP/2 流。某些云负载均衡器（例如与 Lambda 集成的 AWS ALB）可能默认缓冲响应。
- **负载均衡器与 Next.js 之间的反向代理**也必须在不缓冲的情况下透传分块响应。
- 如果使用 [Partial Prerendering](./ppr-platform-guide.md)，则必须支持流式渲染。否则静态外壳和动态内容会在完整渲染结束后一起下发，从而抹掉 PPR 在首字节时间上的优势。

## 多实例缓存协调

除了上面提到的[多服务器配置](./self-hosting.md#multi-server-deployments)（加密密钥、部署 ID、共享缓存），App Router 的多实例部署还需要缓存 tag 协调。

默认情况下，在一个实例上调用 [`revalidateTag()`](../api-reference/functions/revalidateTag.md) 只会使该实例上的缓存失效。其他实例会继续提供过期内容，直到它们各自独立发现该失效。

要在多个实例之间协调 tag 失效，请在你的[自定义缓存处理器](../api-reference/config/next-config-js/cacheHandlers.md)中实现 [`refreshTags()`](../api-reference/config/next-config-js/cacheHandlers.md#refreshtags) 方法。该方法会在每个请求之前被调用，并应从共享存储（例如 Redis）同步 tag 状态，让所有实例都能及时获知失效。

关于 tag 架构的详细说明，请参阅[重新验证如何工作](./how-revalidation-works.md)。

## Cache Components

[Cache Components](../getting-started/caching.md)默认即可与 Next.js 一起工作，并不是仅限 CDN 的特性。这包括部署为 Node.js 服务器（通过 `next start`）以及与 Docker 容器一起使用的情况。

## 与 CDN 一起使用

在 Next.js 应用前使用 CDN 时，当访问动态 API，页面会包含 `Cache-Control: private` 响应头。这确保生成的 HTML 页面被标记为不可缓存。如果页面被完全预渲染为静态，则会包含 `Cache-Control: public`，以允许页面在 CDN 上缓存。

如果你不需要静态与动态组件混合，可以把整条路由设为静态，并把输出的 HTML 缓存在 CDN 上。这就是自动静态优化的默认行为：在运行 `next build` 且未使用动态 API 时生效。

关于 CDN 缓存行为、优雅降级和缓存可变性的详细说明，请参阅 [CDN 缓存](./cdn-caching.md)。关于不同平台上的 Partial Prerendering 支持，请参阅 [PPR 平台指南](./ppr-platform-guide.md)和[部署适配器 API](../api-reference/config/next-config-js/adapterPath.md)。

## `after`

使用 `next start` 自托管时，[`after`](../api-reference/functions/after.md) 得到完全支持。

停止服务器时，请通过发送 `SIGINT` 或 `SIGTERM` 信号并等待，来确保优雅关闭。Next.js 服务器会完成进行中的请求，并执行任何待处理的 `after()` 回调后再退出。平台应允许一个可配置的排空期（建议 10-30 秒），以确保所有后台工作完成。

排空期结束时仍在运行的回调会丢失。对于必须完成的工作，请参阅[后台任务](./background-jobs.md)。
