---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/onDemandEntries
source_hash: sha256:0e4b5fe195bf011ba3f61bd6d9ebced9f8a603d364a9a6097782b5439d048ec6
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# onDemandEntries

Next.js 提供了一些选项，让你可以控制服务器在开发环境中如何释放或保留已构建的页面。

要更改默认值，请打开 `next.config.js` 并添加 `onDemandEntries` 配置：

```js title="next.config.js"
module.exports = {
  onDemandEntries: {
    // period (in ms) where the server will keep pages in the buffer
    maxInactiveAge: 25 * 1000,
    // number of pages that should be kept simultaneously without being disposed
    pagesBufferLength: 2,
  },
}
```
