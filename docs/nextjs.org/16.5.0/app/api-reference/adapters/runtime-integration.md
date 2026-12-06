---
source_url: https://nextjs.org/docs/app/api-reference/adapters/runtime-integration
source_hash: sha256:4621da10857b3affebec358c07a2fe3c9b3f858544b200234b0a0cbcbb671d2a
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 运行时集成

Deployment Adapter API 是一个**构建时**接口。它告诉你的平台构建了什么以及如何路由请求。**运行时**行为（请求处理、流式渲染、缓存）由 Next.js 服务器本身以及缓存接口 [`cacheHandler`](../config/next-config-js/incrementalCacheHandlerPath.md) 和 [`cacheHandlers`](../config/next-config-js/cacheHandlers.md) 处理。

适配器接口和缓存接口共同构成了完整的平台集成面：

- **适配器**（构建时）：处理构建产物、配置路由，并搭建平台特定的基础设施。
- **缓存接口**（运行时）：`cacheHandler` 管理 ISR/服务器缓存的存储以及跨实例的重新验证；`cacheHandlers` 配置 `'use cache'` 指令的后端和标签协调。

## 处理器上下文

调用入口点时，适配器会向 Next.js 处理器传递一个 `ctx` 对象。关键字段包括：

- **`ctx.waitUntil`**：一个接受 promise 的函数。使用它可以让无服务器函数在响应发送后继续保持存活，以便完成缓存重新验证等后台工作。
- **`requestMeta.onCacheEntryV2`**（通过 `addRequestMeta` 设置）：当缓存条目被生成或查找时触发的回调。使用它可以观察所有缓存操作（不仅仅是 PPR），并将缓存更新传播到平台的存储后端。该回调在处理请求的实例上触发。对于多实例部署，你的适配器应将更新传播到共享存储。协调模式参见[重新验证的工作方式](../../guides/how-revalidation-works.md)。

## PPR 链请求头

在 [prerenders 输出类型](./output-types.md#prerenders-outputsprerenders)中，`pprChain.headers` 包含[恢复协议](./implementing-ppr-in-an-adapter.md)所需的请求头。具体来说，它包含 `{ 'next-resume': '1' }`。

当你的适配器检测到某个启用了 PPR 的路由带有缓存的静态外壳时：

1. 在发往 Next.js 处理器的内部请求上设置 `pprChain.headers`。
2. 以 **POST** 方式发送请求，并将 `postponedState` 作为请求体。
3. 处理器只会渲染被延迟的 Suspense 边界并流式返回结果。

> **Good to know:**
>
> 在标准的 `next start` 中，服务器会自动在一次处理中完成外壳和动态渲染。恢复协议适用于希望单独提供外壳的基于适配器的部署和 CDN 到源站架构。完整的实现背景参见 [PPR 平台指南](../../guides/ppr-platform-guide.md)。
