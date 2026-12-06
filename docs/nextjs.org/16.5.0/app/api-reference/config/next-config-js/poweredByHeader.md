---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/poweredByHeader
source_hash: sha256:cc7443eaca114ba4d2c6c35c9e57571e6f9e92aff62c1a7c489e9ba506fa08dc
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# poweredByHeader

默认情况下，Next.js 会添加 `x-powered-by` 标头。要将其关闭，请打开 `next.config.js` 并禁用 `poweredByHeader` 配置：

```js title="next.config.js"
module.exports = {
  poweredByHeader: false,
}
```
