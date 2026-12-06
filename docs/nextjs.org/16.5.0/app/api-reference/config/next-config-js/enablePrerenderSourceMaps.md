---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/enablePrerenderSourceMaps
source_hash: sha256:353a769f0c8c0e9fd17223acbb4c549ffe5fbb712b794601f0c31433b47d1cbf
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# enablePrerenderSourceMaps

`enablePrerenderSourceMaps` 选项让 Node.js 在 `next build` 的预渲染阶段使用已有的 source map。当 source map 可用时，错误堆栈跟踪会指向原始源代码。默认值为 `true`。

该选项不会生成 source map。Webpack 默认不生成服务端 source map。要在排查预渲染错误时生成它们，请使用 [`next build --debug-prerender`](../../cli/next.md#debugging-prerender-errors)。

要禁用它，请把 `enablePrerenderSourceMaps` 设为 `false`：

**TypeScript**

```ts highlight={4} title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  enablePrerenderSourceMaps: false,
}

export default nextConfig
```

**JavaScript**

```js highlight={3} title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  enablePrerenderSourceMaps: false,
}

module.exports = nextConfig
```

## 参考

| 选项                      | 类型      | 默认值 |
| --------------------------- | --------- | ------- |
| `enablePrerenderSourceMaps` | `boolean` | `true`  |

在预渲染期间禁用 source map 可以减少[构建内存占用](../../../guides/memory-usage.md#disable-source-maps)，但会让预渲染错误更难调试。

## 版本历史

| 版本   | 变更                                                                                                                              |
| --------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| `v16.3.0` | 无论是否启用 `cacheComponents`，默认值都改为 `true`。                                                   |
| `v16.0.0` | `enablePrerenderSourceMaps` 从 `experimental.enablePrerenderSourceMaps` 移至顶层 `enablePrerenderSourceMaps` 选项。 |

- [内存占用](../../../guides/memory-usage.md)：优化应用在开发和生产环境中使用的内存。
- [productionBrowserSourceMaps](./productionBrowserSourceMaps.md)：在生产构建期间启用浏览器 source map 生成。
