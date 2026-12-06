---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/staticGeneration
source_hash: sha256:bc13b1a672dcdf95abc4205ffe4c2252f36ff8b8ed5cc90bf8a59b2c9b1a3be5
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# staticGeneration*

> 此功能目前处于实验阶段，可能发生变化，不建议用于生产环境。欢迎试用并在 [GitHub](https://github.com/vercel/next.js/issues) 上反馈意见。

`staticGeneration*` 选项允许你为高级用例配置静态生成流程。

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  experimental: {
    staticGenerationRetryCount: 1,
    staticGenerationMaxConcurrency: 8,
    staticGenerationMinPagesPerWorker: 25,
  },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
const nextConfig = {
  experimental: {
    staticGenerationRetryCount: 1,
    staticGenerationMaxConcurrency: 8,
    staticGenerationMinPagesPerWorker: 25,
  },
}

module.exports = nextConfig
```

## 配置选项

以下选项可用：

- `staticGenerationRetryCount`：在构建失败前重试失败页面生成的次数。
- `staticGenerationMaxConcurrency`：每个 worker 处理的最大页面数。
- `staticGenerationMinPagesPerWorker`：在启动新 worker 之前处理的最小页面数。
