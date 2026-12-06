---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/generateEtags
source_hash: sha256:f0355d4c1e8f8bbceace3ac4abc3d548f94c0c17dae6684375ae1b32716a7e47
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# generateEtags

默认情况下，Next.js 会为每个页面生成 [etag](https://en.wikipedia.org/wiki/HTTP_ETag)。根据你的缓存策略，你可能希望禁用 HTML 页面的 etag 生成。

打开 `next.config.js` 并禁用 `generateEtags` 选项：

```js title="next.config.js"
module.exports = {
  generateEtags: false,
}
```
