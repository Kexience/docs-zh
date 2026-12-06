---
source_url: https://nextjs.org/docs/app/guides/memory-usage
source_hash: sha256:8276d19eb976392d7490745c3e1b584326221b5cfbd5f3181d2ded20bd112e22
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何优化内存占用

随着应用增长、功能变得丰富，它们在本地开发或创建生产构建时可能占用更多资源。

让我们来探讨一些优化内存、解决 Next.js 中常见内存问题的策略与技巧。

## 减少依赖数量

依赖数量庞大的应用会使用更多内存。

[Bundle Analyzer](./package-bundling.md) 可以帮助你排查应用中体积较大的依赖，这些依赖或许可以被移除以提升性能和降低内存占用。

## 尝试 `experimental.webpackMemoryOptimizations`

从 `v15.0.0` 开始，你可以在 `next.config.js` 文件中添加 `experimental.webpackMemoryOptimizations: true`，以改变 Webpack 的行为，从而降低最大内存占用，但可能会略微增加编译时间。

> **Good to know：**
>
> 此功能目前是实验性的，以便先在更多项目中测试，但它被认为是低风险的。

## 用 `--experimental-debug-memory-usage` 运行 `next build`

从 `14.2.0` 开始，你可以运行 `next build --experimental-debug-memory-usage`，在这种模式下 Next.js 会在整个构建过程中持续输出内存使用信息，例如堆使用量和垃圾回收统计。当内存使用接近配置的上限时，还会自动生成堆快照。

> **Good to know：**
>
> 此功能与 Webpack 构建 worker 选项不兼容，除非你有自定义 webpack 配置，否则该选项会自动启用。

## 记录堆分析文件

要排查内存问题，你可以从 Node.js 记录堆分析文件，并在 Chrome DevTools 中加载它，以找出内存泄漏的可能来源。

在终端中，启动 Next.js 构建时向 Node.js 传入 `--heap-prof` 标志：

```sh
node --heap-prof node_modules/next/dist/bin/next build
```

构建结束时，Node.js 会生成一个 `.heapprofile` 文件。

在 Chrome DevTools 中，你可以打开 Memory 标签页并点击“Load Profile”按钮来可视化该文件。

## 分析堆快照

你可以使用检查器工具来分析应用的内存使用情况。

运行 `next build` 或 `next dev` 命令时，在命令开头加上 `NODE_OPTIONS=--inspect`。这会在默认端口暴露检查器代理。
如果你希望在用户代码开始运行之前就中断，可以改为传入 `--inspect-brk`。进程运行期间，你可以使用 Chrome DevTools 等工具连接到调试端口，记录并分析堆快照，查看哪些内存被保留。

从 `14.2.0` 开始，你还可以用 `--experimental-debug-memory-usage` 标志运行 `next build`，以便更容易地获取堆快照。

在此模式下运行时，你可以在任意时刻向进程发送 `SIGUSR2` 信号，进程会生成一个堆快照。

堆快照会保存到 Next.js 应用的项目根目录，并可以在任意堆分析器（例如 Chrome DevTools）中加载，以查看哪些内存被保留。此模式目前与 Webpack 构建 worker 不兼容。

更多信息请参阅[如何记录和分析堆快照](https://developer.chrome.com/docs/devtools/memory-problems/heap-snapshots)。

## Webpack 构建 worker

Webpack 构建 worker 允许你在单独的 Node.js worker 中运行 Webpack 编译，从而降低构建期间应用的内存占用。

从 `v14.1.0` 开始，如果你的应用没有自定义 Webpack 配置，此选项默认启用。

如果你使用的是旧版 Next.js，或者有自定义 Webpack 配置，可以在 `next.config.js` 中设置 `experimental.webpackBuildWorker: true` 来启用此选项。

> **Good to know：**
>
> 此功能可能与某些自定义 Webpack 插件不兼容。

## 禁用 Webpack 缓存

[Webpack 缓存](https://webpack.js.org/configuration/cache/)会把生成的 Webpack 模块保存在内存和/或磁盘中，以提升构建速度。这有助于提升性能，但存储缓存数据也会增加应用的内存占用。

你可以通过向应用添加[自定义 Webpack 配置](../api-reference/config/next-config-js/webpack.md)来禁用此行为：

```js title="next.config.mjs"
/** @type {import('next').NextConfig} */
const nextConfig = {
  webpack: (
    config,
    { buildId, dev, isServer, defaultLoaders, nextRuntime, webpack }
  ) => {
    if (config.cache && !dev) {
      config.cache = Object.freeze({
        type: 'memory',
      })
    }
    // Important: return the modified config
    return config
  },
}

export default nextConfig
```

## 禁用静态分析

类型检查可能需要大量内存，尤其是在大型项目中。
不过，大多数项目都有专门的 CI runner 已经处理这些任务。
如果构建在“Running TypeScript”步骤产生内存不足问题，你可以在构建期间禁用此任务：

```js title="next.config.mjs"
/** @type {import('next').NextConfig} */
const nextConfig = {
  typescript: {
    // !! WARN !!
    // Dangerously allow production builds to successfully complete even if
    // your project has type errors.
    // !! WARN !!
    ignoreBuildErrors: true,
  },
}

export default nextConfig
```

- [忽略 TypeScript 错误](../api-reference/config/typescript.md#disabling-typescript-errors-in-production)

请记住，这可能因类型错误而产生有问题的部署。
我们强烈建议只有在静态分析完成后才把构建提升到生产环境。
如果你部署到 Vercel，可以参考[暂存部署指南](https://vercel.com/docs/deployments/managing-deployments#staging-and-promoting-a-production-deployment)，了解如何在自定义任务成功后把构建提升到生产环境。

## 禁用 source map

生成 source map 会在构建过程中消耗额外内存。

你可以通过在 Next.js 配置中添加 `productionBrowserSourceMaps: false` 和 `experimental.serverSourceMaps: false` 来禁用 source map 生成。

默认情况下，Next.js 会在 `next build` 的预渲染阶段使用 source map。
如果你在该阶段（“Generating static pages”之后）持续遇到内存问题，可以在 Next.js 配置中添加 `enablePrerenderSourceMaps: false`，尝试在该阶段禁用 source map。

> **Good to know：**
>
> 某些插件可能会开启 source map，并可能需要自定义配置才能禁用。

## Edge 内存问题

Next.js `v14.1.3` 修复了使用 Edge 运行时的一个内存问题。请升级到该版本（或更高版本），看看是否能解决你的问题。

## 预加载入口

Next.js 服务器启动时，会把每个页面的 JavaScript 模块预加载到内存中，而不是在请求时才加载。

这种优化带来更快的响应时间，代价是更大的初始内存占用。

要禁用这种优化，请把 `experimental.preloadEntriesOnStart` 标志设为 `false`。

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const config: NextConfig = {
  experimental: {
    preloadEntriesOnStart: false,
  },
}

export default config
```

**JavaScript**

```js title="next.config.mjs" 
/** @type {import('next').NextConfig} */
const config = {
  experimental: {
    preloadEntriesOnStart: false,
  },
}

export default config
```

Next.js 不会卸载这些 JavaScript 模块，这意味着即使禁用了这项优化，如果所有页面最终都被请求，你的 Next.js 服务器内存占用最终也会相同。
