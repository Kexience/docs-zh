---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/exposeTestingApiInProductionBuild
source_hash: sha256:85d7e6d901205d36223c98d4fc502c22e27fb6312056dd22d6b23a2e14a71b94
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# exposeTestingApiInProductionBuild

> 此功能目前处于实验阶段，可能会发生变化，不建议用于生产环境。你可以试用并到 [GitHub](https://github.com/vercel/next.js/issues) 上分享反馈。

使用 `experimental.exposeTestingApiInProductionBuild` 可以在生产构建中包含 Instant Navigation 测试 API。来自 [`@next/playwright` 的 `instant()` 辅助函数](../../../guides/testing/playwright.md#testing-instant-navigations)使用该 API，在端到端测试对可立即使用的 UI 进行断言时暂停请求时内容。

只为专用的测试构建启用该选项：

**TypeScript**

```ts highlight={3,8} title="next.config.ts" 
import type { NextConfig } from 'next'

const exposeTestingApi = process.env.EXPOSE_TESTING_API === '1'

const nextConfig: NextConfig = {
  cacheComponents: true,
  experimental: {
    exposeTestingApiInProductionBuild: exposeTestingApi,
  },
}

export default nextConfig
```

**JavaScript**

```js highlight={1,7} title="next.config.js" 
const exposeTestingApi = process.env.EXPOSE_TESTING_API === '1'

/** @type {import('next').NextConfig} */
const nextConfig = {
  cacheComponents: true,
  experimental: {
    exposeTestingApiInProductionBuild: exposeTestingApi,
  },
}

module.exports = nextConfig
```

在构建并启动测试服务器时设置 `EXPOSE_TESTING_API=1`。

```bash title="Terminal"
EXPOSE_TESTING_API=1 pnpm build
EXPOSE_TESTING_API=1 pnpm start
```

服务器在启动时会重新加载 `next.config`，因此运行 `next start` 时请保持该选项处于启用状态。如果你在启动时禁用该选项，`instant()` 会允许初始页面加载渲染请求时内容，同时继续暂停客户端导航。

只为 `next start` 设置该条件不会把测试 API 添加到已有的构建中。

## 参考

| 值            | 行为                                                              |
| ---------------- | --------------------------------------------------------------------- |
| `false` 或未设置 | 在生产构建中排除测试 API。这是默认值。 |
| `true`           | 在生产构建中包含测试 API。                     |

该选项需要 [`cacheComponents`](./cacheComponents.md)。启用 Cache Components 时，开发构建会自动暴露测试 API。

> **Good to know:**
>
> 不要面向用户的生产部署中启用此选项。请仅将其限制在本地生产构建、预览部署或其他用于端到端测试的环境。

## 版本历史

| 版本   | 变更                                                      |
| --------- | ------------------------------------------------------------ |
| `v16.2.0` | 引入 `experimental.exposeTestingApiInProductionBuild`。 |

## 相关内容

了解如何检查和测试瞬时导航。

- [instant](../../file-conventions/route-segment-config/instant.md)：为路由段配置瞬时导航校验。
- [瞬时导航](../../../guides/instant-navigation.md)：了解如何构建应用以预取并预渲染更多内容，从而提供瞬时页面加载和客户端导航。
- [Playwright](../../../guides/testing/playwright.md)：了解如何在 Next.js 中配置 Playwright 以进行端到端（E2E）测试。
