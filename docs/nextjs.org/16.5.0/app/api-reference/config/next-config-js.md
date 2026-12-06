---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js
source_hash: sha256:5f13dc5c09f710d262bdf8ee676c24c5c921246b23b759e26052548feb905800
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# next.config.js

Next.js 可以通过项目目录根部的 `next.config.js` 文件（例如与 `package.json` 同级）进行配置，使用默认导出。

```js title="next.config.js"
// @ts-check

/** @type {import('next').NextConfig} */
const nextConfig = {
  /* config options here */
}

module.exports = nextConfig
```

## ECMAScript 模块

`next.config.js` 是一个普通的 Node.js 模块，而不是 JSON 文件。它会被 Next.js 服务端和构建阶段使用，且不会包含在浏览器构建中。

如果你需要 [ECMAScript 模块](https://nodejs.org/api/esm.html)，可以使用 `next.config.mjs`：

```js title="next.config.mjs"
// @ts-check

/**
 * @type {import('next').NextConfig}
 */
const nextConfig = {
  /* config options here */
}

export default nextConfig
```

> **Good to know:**
>
> 目前**不**支持使用 `.cjs` 或 `.cts` 扩展名的 `next.config`。

## 以函数形式配置

你也可以使用函数：

```js title="next.config.mjs"
// @ts-check

export default (phase, { defaultConfig }) => {
  /**
   * @type {import('next').NextConfig}
   */
  const nextConfig = {
    /* config options here */
  }
  return nextConfig
}
```

### 异步配置

从 Next.js 12.1.0 起，你可以使用异步函数：

```js title="next.config.js"
// @ts-check

module.exports = async (phase, { defaultConfig }) => {
  /**
   * @type {import('next').NextConfig}
   */
  const nextConfig = {
    /* config options here */
  }
  return nextConfig
}
```

### Phase

`phase` 是加载配置时所处的当前上下文。你可以查看[可用的 phase](https://github.com/vercel/next.js/blob/5e6b008b561caf2710ab7be63320a3d549474a5b/packages/next/shared/lib/constants.ts#L19-L23)。Phase 可以从 `next/constants` 导入：

```js title="next.config.js"
// @ts-check

const { PHASE_DEVELOPMENT_SERVER } = require('next/constants')

module.exports = (phase, { defaultConfig }) => {
  if (phase === PHASE_DEVELOPMENT_SERVER) {
    return {
      /* development only config options here */
    }
  }

  return {
    /* config options for all phases except development here */
  }
}
```

## TypeScript

如果你在项目中使用 TypeScript，可以用 `next.config.ts` 在配置中使用 TypeScript：

```ts title="next.config.ts"
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  /* config options here */
}

export default nextConfig
```

注释的行是你放置 `next.config.js` 所允许配置的位置，这些配置[在此文件中定义](https://github.com/vercel/next.js/blob/canary/packages/next/src/server/config-shared.ts)。

不过，没有任何配置是必需的，也不必理解每个配置的作用。相反，请在本节中搜索你需要启用或修改的功能，它们会告诉你该怎么做。

> 避免使用目标 Node.js 版本中不可用的新 JavaScript 特性。`next.config.js` 不会由 Webpack 或 Babel 解析。

本页记录了所有可用的配置选项：

## 单元测试（实验性）

从 Next.js 15.1 起，`next/experimental/testing/server` 包包含用于帮助对 `next.config.js` 文件进行单元测试的工具。

`unstable_getResponseFromNextConfig` 函数会使用提供的请求信息运行 `next.config.js` 中的 [`headers`](next-config-js/headers.md)、[`redirects`](next-config-js/redirects.md) 和 [`rewrites`](next-config-js/rewrites.md) 函数，并返回带有路由结果的 `NextResponse`。

> `unstable_getResponseFromNextConfig` 的响应只考虑 `next.config.js` 中的字段，不考虑代理或文件系统路由，因此生产环境的结果可能与单元测试不同。

```js
import {
  getRedirectUrl,
  unstable_getResponseFromNextConfig,
} from 'next/experimental/testing/server'

const response = await unstable_getResponseFromNextConfig({
  url: 'https://nextjs.org/test',
  nextConfig: {
    async redirects() {
      return [{ source: '/test', destination: '/test2', permanent: false }]
    },
  },
})
expect(response.status).toEqual(307)
expect(getRedirectUrl(response)).toEqual('https://nextjs.org/test2')
```

- [adapterPath](next-config-js/adapterPath.md)：为 Next.js 配置自定义适配器以接入构建过程。
- [agentFeedback](next-config-js/agentFeedback.md)：为 AI 编码代理准备的 Next.js issue 报告启用审查流程。
- [agentRules](next-config-js/agentRules.md)：配置 Next.js 是否为 AI 编码代理生成指令。
- [agentUpgrade](next-config-js/agentUpgrade.md)：配置编码代理的升级与提醒。
- [allowedDevOrigins](next-config-js/allowedDevOrigins.md)：使用 `allowedDevOrigins` 配置可以请求开发服务器的其他来源。
- [appDir](next-config-js/appDir.md)：启用 App Router 以使用布局、流式渲染等。
- [assetPrefix](next-config-js/assetPrefix.md)：了解如何使用 assetPrefix 配置项来配置你的 CDN。
- [authInterrupts](next-config-js/authInterrupts.md)：了解如何启用实验性的 `authInterrupts` 配置项以使用 `forbidden` 和 `unauthorized`。
- [basePath](next-config-js/basePath.md)：使用 `basePath` 把 Next.js 应用部署到域名的子路径下。
- [cacheComponents](next-config-js/cacheComponents.md)：了解如何在 Next.js 中启用 cacheComponents 标志。
- [cacheHandlers](next-config-js/cacheHandlers.md)：为 Next.js 中的 use cache 指令配置自定义缓存处理器。
- [cacheLife](next-config-js/cacheLife.md)：了解如何在 Next.js 中配置 cacheLife。
- [cacheMaxMemorySize](next-config-js/cacheMaxMemorySize.md)：配置 Next.js 在每个服务端实例中保留的内存缓存大小。
- [compress](next-config-js/compress.md)：Next.js 提供 gzip 压缩来压缩渲染内容和静态文件，它仅对 server 目标有效。在此了解更多。
- [crossOrigin](next-config-js/crossOrigin.md)：使用 `crossOrigin` 选项为 `next/script` 生成的 `script` 标签添加 crossOrigin 属性。
- [cssChunking](next-config-js/cssChunking.md)：使用 `cssChunking` 选项控制 Next.js 应用中 CSS 文件的分块方式。
- [deploymentId](next-config-js/deploymentId.md)：配置用于版本偏差保护和缓存失效的部署标识符。
- [devIndicators](next-config-js/devIndicators.md)：使用 devIndicators 配置 Next.js 开发指示器的位置和可见性。
- [distDir](next-config-js/distDir.md)：设置自定义构建目录以替代默认的 .next 目录。
- [enablePrerenderSourceMaps](next-config-js/enablePrerenderSourceMaps.md)：为 next build 期间预渲染中的错误启用 source map。
- [env](next-config-js/env.md)：了解如何在构建时为你的 Next.js 应用添加和访问环境变量。
- [expireTime](next-config-js/expireTime.md)：为启用 ISR 的页面自定义陈旧内容再验证的过期时间。
- [exportPathMap](next-config-js/exportPathMap.md)：自定义使用 `next export` 时将被导出为 HTML 文件的页面。
- [exposeTestingApiInProductionBuild](next-config-js/exposeTestingApiInProductionBuild.md)：在生产构建中暴露 Instant Navigation 测试 API，用于端到端测试。
- [generateBuildId](next-config-js/generateBuildId.md)：配置构建 id，用于标识你的应用当前所服务的构建版本。
- [generateEtags](next-config-js/generateEtags.md)：默认情况下 Next.js 会为每个页面生成 etag。在此了解如何禁用 etag 生成。
- [headers](next-config-js/headers.md)：为你的 Next.js 应用添加自定义 HTTP 头。
- [htmlLimitedBots](next-config-js/htmlLimitedBots.md)：指定应接收阻塞式元数据的 user agent 列表。
- [httpAgentOptions](next-config-js/httpAgentOptions.md)：默认情况下 Next.js 会自动使用 HTTP Keep-Alive。在此了解如何禁用 HTTP Keep-Alive。
- [images](next-config-js/images.md)：next/image 加载器的自定义配置
- [cacheHandler](next-config-js/incrementalCacheHandlerPath.md)：配置用于存储和重新验证数据的 Next.js 缓存，以使用 Redis、Memcached 等任何外部服务。
- [inlineCss](next-config-js/inlineCss.md)：启用内联 CSS 支持。
- [instrumentationClientInject](next-config-js/instrumentationClientInject.md)：在用户的 `instrumentation-client.\{js,ts}` 文件之前注入额外的客户端插桩模块。
- [logging](next-config-js/logging.md)：在开发模式下运行 Next.js 时配置终端日志行为，包括 fetch 日志、传入请求以及把浏览器控制台日志转发到终端。
- [mdxRs](next-config-js/mdxRs.md)：使用新的 Rust 编译器在 App Router 中编译 MDX 文件。
- [onDemandEntries](next-config-js/onDemandEntries.md)：配置 Next.js 如何处置和保留开发环境中创建的页面。
- [optimizePackageImports](next-config-js/optimizePackageImports.md)：optimizePackageImports 这个 Next.js 配置选项的 API 参考
- [output](next-config-js/output.md)：Next.js 会自动追踪每个页面所需的文件，以便轻松部署你的应用。在此了解其工作方式。
- [outputHashSalt](next-config-js/outputHashSalt.md)：了解如何把自定义盐字符串纳入内容寻址的输出文件名。
- [pageExtensions](next-config-js/pageExtensions.md)：扩展 Pages Router 中解析页面时 Next.js 使用的默认页面扩展名。
- [partialPrefetching](next-config-js/partialPrefetching.md)：配置默认的链接预取行为，只获取每个路由的静态部分。
- [poweredByHeader](next-config-js/poweredByHeader.md)：默认情况下 Next.js 会添加 `x-powered-by` 头。在此了解如何退出该行为。
- [prefetchInlining](next-config-js/prefetchInlining.md)：覆盖 App Router 打包小的预取响应内容的方式。
- [productionBrowserSourceMaps](next-config-js/productionBrowserSourceMaps.md)：在生产构建期间启用浏览器 source map 生成。
- [proxyClientMaxBodySize](next-config-js/proxyClientMaxBodySize.md)：配置使用代理时的最大请求体大小。
- [reactCompiler](next-config-js/reactCompiler.md)：启用 React Compiler 以自动优化组件渲染。
- [reactMaxHeadersLength](next-config-js/reactMaxHeadersLength.md)：React 发出并添加到响应中的头的最大长度。
- [reactStrictMode](next-config-js/reactStrictMode.md)：完整的 Next.js 运行时现在已符合 Strict Mode 要求，了解如何启用
- [redirects](next-config-js/redirects.md)：为你的 Next.js 应用添加重定向。
- [rewrites](next-config-js/rewrites.md)：为你的 Next.js 应用添加重写。
- [sassOptions](next-config-js/sassOptions.md)：配置 Sass 选项。
- [serverActions](next-config-js/serverActions.md)：在 Next.js 应用中配置服务器操作的行为。
- [serverComponentsHmrCache](next-config-js/serverComponentsHmrCache.md)：配置服务器组件中的 fetch 响应是否在 HMR 刷新请求之间缓存。
- [serverExternalPackages](next-config-js/serverExternalPackages.md)：让特定依赖退出服务器组件打包，改用原生 Node.js `require`。
- [skipProxyUrlNormalize](next-config-js/skipProxyUrlNormalize.md)：让代理看到原始请求，而不是 Next.js 归一化后的版本。原名为 skipMiddlewareUrlNormalize。
- [skipTrailingSlashRedirect](next-config-js/skipTrailingSlashRedirect.md)：禁用自动的尾斜杠重定向，以便你在代理中自行处理尾斜杠。
- [staleTimes](next-config-js/staleTimes.md)：了解如何覆盖客户端缓存的失效时间。
- [staticGeneration\*](next-config-js/staticGeneration.md)：了解如何在你的 Next.js 应用中配置静态生成。
- [supportsImmutableAssets](next-config-js/supportsImmutableAssets.md)：配置对不可变静态资源的支持
- [taint](next-config-js/taint.md)：启用对象和值的污染标记（taint）。
- [trailingSlash](next-config-js/trailingSlash.md)：配置 Next.js 页面解析时是否使用尾斜杠。
- [transpilePackages](next-config-js/transpilePackages.md)：转译并打包来自 monorepo 工作区包或随附 TypeScript、JSX 或现代语法的 `node\_modules` 库的依赖。
- [turbopack](next-config-js/turbopack.md)：使用 Turbopack 专属选项配置 Next.js
- [turbopackChunking](next-config-js/turbopackChunking.md)：配置 Turbopack 在生产环境中如何把客户端和服务端 JavaScript 拆分成块。
- [turbopackFileSystemCache](next-config-js/turbopackFileSystemCache.md)：了解如何为 Turbopack 构建启用和配置文件系统缓存
- [turbopackGc](next-config-js/turbopackGc.md)：配置 Turbopack 从内存和持久缓存中移除不可达的工作。
- [turbopack.ignoreIssue](next-config-js/turbopackIgnoreIssue.md)：从 CLI 输出和错误浮层中屏蔽特定的 Turbopack 错误和警告。
- [turbopackLazyDynamicImports](next-config-js/turbopackLazyDynamicImports.md)：在开发环境中首次请求时才编译客户端动态导入。
- [turbopackLazyDynamicImportsSSR](next-config-js/turbopackLazyDynamicImportsSSR.md)：在开发环境中服务端渲染首次到达时才编译动态导入。
- [turbopackLocalPostcssConfig](next-config-js/turbopackLocalPostcssConfig.md)：在 Turbopack 中启用按目录解析 PostCSS 配置，使最接近每个 CSS 文件的配置优先于项目根配置。
- [turbopackMemoryEviction](next-config-js/turbopackMemoryEviction.md)：了解如何控制 Turbopack 针对持久缓存的内存驱逐策略。
- [turbopackPluginRuntimeStrategy](next-config-js/turbopackPluginRuntimeStrategy.md)：选择 Turbopack 如何为 webpack loader、Babel 和 PostCSS 运行 Node.js 求值。
- [turbopackRustReactCompiler](next-config-js/turbopackRustReactCompiler.md)：在 Turbopack 中使用 React Compiler 的原生 Rust 移植版本，而不是 Babel 转换。
- [typedRoutes](next-config-js/typedRoutes.md)：启用对静态类型链接的支持。
- [typescript](next-config-js/typescript.md)：配置 Next.js 在生产构建期间如何处理 TypeScript 错误，并指定自定义 tsconfig 文件。
- [urlImports](next-config-js/urlImports.md)：配置 Next.js 允许从外部 URL 导入模块。
- [useLightningcss](next-config-js/useLightningcss.md)：启用对 Lightning CSS 的实验性支持。
- [useOffline](next-config-js/useOffline.md)：了解如何启用实验性的 `useOffline` 配置项，以检测连接状态并自动重试失败的请求。
- [useTypeScriptCli](next-config-js/useTypeScriptCli.md)：在生产构建期间运行项目本地的 TypeScript CLI 进行类型检查。
- [webVitalsAttribution](next-config-js/webVitalsAttribution.md)：了解如何使用 webVitalsAttribution 选项定位 Web Vitals 问题的来源。
- [webpack](next-config-js/webpack.md)：了解如何自定义 Next.js 使用的 webpack 配置
