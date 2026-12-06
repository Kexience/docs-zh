---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/productionBrowserSourceMaps
source_hash: sha256:db0b5cdf85b1436cbbe672174134c00cb071cd29860039bce5002172f77d959b
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# productionBrowserSourceMaps

在开发期间，Source Map 默认启用。在生产构建期间，它们默认被禁用，以免在客户端泄露源码，除非你通过配置标志显式启用。

Next.js 提供了一个配置标志，可用于在生产构建期间启用浏览器 source map 生成：

```js title="next.config.js"
module.exports = {
  productionBrowserSourceMaps: true,
}
```

启用 `productionBrowserSourceMaps` 选项后，source map 会输出到与 JavaScript 文件相同的目录中。Next.js 会在被请求时自动提供这些文件。

- 添加 source map 会增加 `next build` 的时间
- 增加 `next build` 期间的内存占用
