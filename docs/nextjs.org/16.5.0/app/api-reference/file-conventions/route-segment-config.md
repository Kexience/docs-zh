---
source_url: https://nextjs.org/docs/app/api-reference/file-conventions/route-segment-config
source_hash: sha256:d8afad282d44c9cda24c5808ff2651f8ab49d42f7a4d305e662d8c640a240d49
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 路由段配置

路由段配置选项允许你通过直接导出以下变量来配置[页面](./page.md)、[布局](./layout.md)或[路由处理器](./route.md)的行为：

| 选项                                                                                               | 类型                                                              | 默认值                     |
| -------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------- | -------------------------- |
| [`dynamicParams`](route-segment-config/dynamicParams.md)     | `boolean`                                                         | `true`                     |
| [`runtime`](route-segment-config/runtime.md)                 | `'nodejs' \| 'edge' (deprecated)`                                 | `'nodejs'`                 |
| [`preferredRegion`](route-segment-config/preferredRegion.md) | `'auto' \| 'global' \| 'home' \| string \| string[] (deprecated)` | `'auto'`                   |
| [`maxDuration`](route-segment-config/maxDuration.md)         | `number`                                                          | 由部署平台设置             |

启用 [Cache Components](../config/next-config-js/cacheComponents.md) 后，页面和布局还支持以下选项：

| 选项                                                                                         | 类型                                                               | 默认值   |
| -------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ | -------- |
| [`ensureStatic`](route-segment-config/ensureStatic.md) | `'auto'` \| `'shell'` \| `'prefetch'` \| `'navigation'` \| `false` | `'auto'` |

## 版本历史

| 版本         |                                                                                                                                                                                                                                                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `v16.0.0`    | 启用 [Cache Components](../config/next-config-js/cacheComponents.md) 时，移除了 `dynamic`、`dynamicParams`、`revalidate` 和 `fetchCache`。参见[缓存与重新验证（旧模型）](../../guides/caching-without-cache-components.md#route-segment-config)。                     |
| `v16.0.0`    | 移除了 `export const experimental_ppr = true`。可使用[转换脚本](../../guides/upgrading/codemods.md#remove-experimental_ppr-route-segment-config-from-app-router-pages-and-layouts)。                                                                                                          |
| `v15.0.0-RC` | `export const runtime = "experimental-edge"` 已弃用。可使用[转换脚本](../../guides/upgrading/codemods.md#transform-app-router-route-segment-config-runtime-value-from-experimental-edge-to-edge)。                                                                                            |

- [dynamicParams](route-segment-config/dynamicParams.md)：dynamicParams 路由段配置选项的 API 参考。
- [ensureStatic](route-segment-config/ensureStatic.md)：使用 ensureStatic 路由段配置要求所选路由输出保持静态，而不是按请求渲染。
- [instant](route-segment-config/instant.md)：为路由段配置即时导航校验。
- [maxDuration](route-segment-config/maxDuration.md)：maxDuration 路由段配置选项的 API 参考。
- [preferredRegion（已弃用）](route-segment-config/preferredRegion.md)：preferredRegion 路由段配置选项的 API 参考。
- [prefetch 配置](route-segment-config/prefetch.md)：配置客户端导航期间路由段的预取方式。
- [runtime](route-segment-config/runtime.md)：runtime 路由段配置选项的 API 参考。
