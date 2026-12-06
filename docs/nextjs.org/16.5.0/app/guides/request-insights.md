---
source_url: https://nextjs.org/docs/app/guides/request-insights
source_hash: sha256:888c6a9e471ea03512493e37daa03dbdab4bb7a35f8506f43d9295c66db217b5
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 使用 Request Insights 诊断缓慢的开发请求

> 该特性目前处于实验阶段且可能发生变化，不建议用于生产环境。欢迎试用并在 [GitHub](https://github.com/vercel/next.js/issues) 上反馈。

Request Insights 展示你的 Next.js 应用在开发环境中处理请求时时间都花在哪里。它会为每个已完成的 App Router 请求记录一条时间线，包括编译、模块加载、数据获取和渲染。

本指南走一遍典型性能审计流程，你可以把它套用到自己的应用上。

## 示例

假设对 `/reports` 的某个请求耗时数秒。我们会在开发浮层中找到它并检查其时间线。

### 第 1 步：复现缓慢的请求

在 `next.config.ts` 中启用 Request Insights，然后启动开发服务器：

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  experimental: {
    requestInsights: true,
  },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  experimental: {
    requestInsights: true,
  },
}

module.exports = nextConfig
```

该选项会同时启用开发浮层中的 **Request Insights** 面板和 `next experimental-request-insights` CLI。如果开发服务器已在运行，请先重启再继续。

打开 `http://localhost:3000/reports` 并复现变慢现象。开发服务器最多在内存中保留 500 个已完成的请求，包括最新的 RSC 和 HTML 页面请求，直到它重启为止。

### 第 2 步：在浮层中找到该请求

在浏览器中打开 Next.js 开发者工具并选择 **Request Insights**。面板会列出已完成的请求及其路由、耗时、类型和状态。

选择耗时数秒的那个 `/reports` 请求。用路由、耗时、类型和状态把它与加载页面期间产生的其他请求区分开。

### 第 3 步：检查请求时间线

选择一个请求会打开它的概览、跟踪和已记录的 fetch。跟踪会把每个操作放在请求时间线上并显示其耗时。Span 之间可以重叠或相互包含，所以要结合它们的位置和嵌套关系来区分嵌套的工作与各自独立的延迟。每个 fetch 还会显示其 URL、缓存状态和耗时。

在这个示例中，`ResolveMetadata.generateMetadata` 包含一次耗时 3.53 秒的 `/metadata` fetch，在整个 3.65 秒的请求中占据了 3.54 秒。编译和渲染都在毫秒级完成，因此它们无法解释这次变慢。下一步就是检查 `generateMetadata` 以及它等待的数据。

![Request Insights 高亮显示一次耗时 3.53 秒的 metadata fetch](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/request-insights-slow-request.png)

### 第 4 步：从命令行检查请求

Request Insights 还提供了面向终端工作流和自动化的 CLI。列出某条路由的请求：

```bash
next experimental-request-insights list --route /reports
```

要按时间顺序查看并发情况，请一并输出相对的开始和结束时间：

```bash
next experimental-request-insights list --sort start
```

然后用完整 ID 或无歧义的前缀检查匹配的请求：

```bash
next experimental-request-insights get 4f83d912
```

给 `get` 加上 `--json` 可获取带 span 属性的完整请求，给 `list` 加上则获取机器可读的摘要。如果自动发现服务器失败，请用 `--url http://localhost:3000` 传入当前生效的源。

## 后续步骤

现在你可以在开发浮层中检查缓慢的开发请求，并用 CLI 处理终端工作流或自动化。

接下来了解如何：

- 使用 [`next experimental-request-insights` CLI 选项](../api-reference/cli/next.md#next-experimental-request-insights-options)。
- [调试 Next.js 应用](./debugging.md)。

* [next CLI](../api-reference/cli/next.md)：了解如何使用 Next.js CLI 运行和构建应用。
