---
source_url: https://nextjs.org/docs/app/guides/deploying-to-platforms
source_hash: sha256:edbe97c542a9cf9ca696d788aaa045ae5fa9f5f12f688feeb352bfb4be7d8729
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 把 Next.js 部署到不同平台

Next.js 在组件层面[把静态内容和动态内容视为一个连续谱系](./rendering-philosophy.md)。这一模型中的不同特性需要不同的平台能力。本文帮助你了解你的平台需要支持哪些内容，以及如何配置部署。

## 最低要求

要运行 Next.js，你的平台需要**一个 Node.js 服务器**。仅此而已。

单个 `next start` 进程即可正确处理 Next.js 的所有特性：服务器组件、ISR、PPR、Cache Components、服务器操作、代理和 `after()`。像 PPR 和服务器组件这类需要逐步交付内容的特性需要流式渲染支持（没有它，响应会被缓冲并整体发送，虽然仍可工作，但失去了流式渲染的性能优势）。额外的基础设施（CDN 缓存、边缘计算、共享缓存）主要提升性能和多实例一致性。在多实例部署中，共享缓存和标签协调可以减少实例之间的陈旧数据分歧。唯一额外的依赖是 `sharp` 包，它是[图片优化](../api-reference/components/image.md)所必需的。

## 功能保真度与性能保真度

在评估平台对 Next.js 的支持时，区分两个层次会很有帮助：

**功能保真度**意味着每个 Next.js 特性都能正确工作。[适配器测试套件](../api-reference/adapters/testing-adapters.md)就是契约：如果某个平台的适配器通过了测试，它就支持 Next.js。这是二元判断：要么通过，要么不通过。

**性能保真度**意味着各特性达到其最优的性能表现。例如 PPR 的静态外壳以 CDN 延迟而非源站延迟提供，或 ISR 立即返回陈旧内容并在亚秒级内传播重新验证。性能保真度是一个连续谱系，每个平台会基于自身架构达到不同水平。

达到功能保真度的平台就是 Next.js 完全支持的部署目标。性能保真度是平台之间形成差异的地方，并且会随时间逐步提升。

请以这个视角来看下面的功能矩阵：“需要流式渲染”和“建议使用共享缓存”描述的是实现功能保真度所需的条件。“边缘拼接”则是一项性能保真度优化。

## 功能支持矩阵

不同特性需要不同的基础设施能力。“边缘拼接”列是一项**性能优化**，而不是正确性要求。所有特性在单个源站服务器上都能正确工作。

| 特性                           | 流式渲染 | 共享缓存 | 边缘拼接 | 说明                                                                                             |
| ------------------------------ | -------- | -------- | -------- | ------------------------------------------------------------------------------------------------ |
| 服务器组件                     | 必需     | 否       | 否       | 基础流式渲染支持                                                                                 |
| ISR（基于时间）                | 否       | 建议     | 否       | 无共享缓存时在每个实例上独立工作                                                                 |
| ISR（按需）                    | 否       | 建议     | 否       | [标签传播](./how-revalidation-works.md)需要共享缓存以支持多实例                       |
| 部分预渲染                     | 必需     | 建议     | 可选     | [参阅 PPR 平台指南](./ppr-platform-guide.md)                                          |
| Cache Components（`use cache`） | 必需     | 建议     | 否       | 共享缓存可实现跨实例一致性                                                                       |
| 代理 / Middleware              | 否       | 否       | 否       | 在边缘或源站运行                                                                                 |
| 服务器操作                     | 必需     | 否       | 否       | 带流式响应的 POST 请求                                                                           |
| `after()`                      | 否       | 否       | 否       | 需要[优雅关闭](./self-hosting.md#after)支持                                          |

**需要流式渲染**意味着平台必须支持分块传输编码或 HTTP/2 流式传输，并且不得在发送给客户端之前缓冲响应。

**建议使用共享缓存**意味着多服务器实例可以从共享缓存后端中受益，以进行协调。对于 ISR 和服务端响应缓存，请使用 [`cacheHandler`](../api-reference/config/next-config-js/incrementalCacheHandlerPath.md)。对于 `'use cache'` 条目，请使用 [`cacheHandlers`](../api-reference/config/next-config-js/cacheHandlers.md)。没有共享缓存时，每个实例各自独立维护自己的缓存——各特性在每个实例上仍能正确工作，但重新验证事件不会跨实例传播。

## CDN 基础设施兼容性

下表对应每个主流 CDN 的基础设施原语。这些是可供使用的构建块，而非已完成的集成：

| CDN               | 边缘计算     | 键值 / 标签      | Blob 存储       | PPR 恢复     |
| ----------------- | ------------ | ---------------- | --------------- | ------------ |
| Cloudflare        | Workers      | KV               | R2              | 是（worker） |
| Akamai            | EdgeWorkers  | EdgeKV           | Object Storage  | 是（worker） |
| Amazon CloudFront | Lambda\@Edge | KeyValueStore    | S3              | 是（Lambda） |
| Fastly            | Compute      | KV Store         | Object Storage  | 是（WASM）   |
| Azure             | Functions    | Managed Redis    | Blob Storage    | 是（服务端） |
| Google Cloud      | Cloud Run    | Various KV       | Cloud Storage   | 是（服务端） |

这些是可供使用的构建块，而非已完成的集成。目前大多数社区适配器都把 Next.js 部署为 Docker 容器或 Node.js 服务器，并未利用边缘 KV、PPR 恢复等 CDN 特有的原语。当前的适配器列表请参阅[部署](../getting-started/deploying.md#adapters)页面。关于 CDN 特有的缓存考量（包括自定义响应头上 `Vary` 的已知限制），请参阅 [CDN 缓存](./cdn-caching.md)。

## 适配器

Next.js 提供[部署适配器 API](../api-reference/config/next-config-js/adapterPath.md)，让平台可以定制 Next.js 应用如何针对其基础设施构建和部署。适配器在构建时运行，从标准的 Next.js 构建产物生成平台特定的输出。任何人都可以使用这个公开 API 构建适配器，无需特殊权限。

适配器 API 加上 Next.js 的缓存接口，构成了完整的平台集成面。适配器负责构建时输出，而 `cacheHandler` 和 `cacheHandlers` 覆盖不同的运行时缓存路径。`cacheHandler`（单数）覆盖 ISR、路由处理器、打过补丁的 `fetch`/`unstable_cache` 以及图片优化等服务端缓存路径。`cacheHandlers`（复数）用于配置 `'use cache'` 指令的后端。

### 已认证适配器

**已认证适配器**必须满足两项要求：

1. **开源。** 适配器源代码公开可用，以便社区和 Next.js 团队审查、贡献和验证。
2. **运行兼容性测试套件。** 平台需提供一种方式，针对其适配器运行完整的 [Next.js 兼容性测试套件](../api-reference/adapters/testing-adapters.md)。这样就能看清哪些特性可用、哪些正在开发、哪些仍有缺口。

已认证适配器托管在 [Next.js GitHub 组织](https://github.com/nextjs)下，在 Next.js 文档中被列为受支持的部署目标，并由各自平台团队维护。不存在私有的框架钩子或集成路径：Vercel 的适配器与其他所有适配器使用相同的公开 API。

对于已认证适配器以及正通过[生态工作组](https://nextjs.org/ecosystem-working-group)争取认证状态的平台，Next.js 团队承诺：

- **协同测试。** 在重大版本发布之前，我们会与平台团队一起运行兼容性测试套件，尽早发现问题。
- **提前获取。** 适配器作者可在 RFC 和候选发布阶段提前获知 API 变更。
- **直接支持。** 当适配器契约需要更新时，我们会直接与适配器团队协作。

> **Good to know:**
>
> 平台也可以基于同一套公开 API 和测试套件构建闭源适配器。不过闭源适配器不会被列为已认证，因为 Next.js 团队无法验证自己无法审查的内容。

## 关于基础设施要求的一点说明

Next.js 的[渲染模型](./rendering-philosophy.md)把静态与动态的边界放在组件层面，而非路由层面。更细粒度的边界为开发者提供了更大的灵活性，代价是托管平台需要承担更广泛的要求。这是有意的取舍：本文列出的基础设施要求，正是这一渲染模型所带来的结果。

相关指南与参考。

- [渲染哲学](./rendering-philosophy.md)：了解 Next.js 如何在组件层面把静态渲染和动态渲染视为一个连续谱系，以及这对部署意味着什么。
- [自托管](./self-hosting.md)：了解如何在 Node.js 服务器、Docker 镜像或静态 HTML 文件（静态导出）上自托管你的 Next.js 应用。
- [部署](../getting-started/deploying.md)：了解如何部署你的 Next.js 应用。
- [adapterPath](../api-reference/config/next-config-js/adapterPath.md)：为 Next.js 配置自定义适配器以接入构建流程。
