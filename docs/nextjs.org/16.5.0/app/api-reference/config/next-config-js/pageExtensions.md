---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/pageExtensions
source_hash: sha256:30f326f92870f4980e3e6d1cc47b847d515f3ffd2087ad9707f09d587b998e52
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# pageExtensions

默认情况下，Next.js 接受以下扩展名的文件：`.tsx`、`.ts`、`.jsx`、`.js`。可以修改它来允许其他扩展名，例如 markdown（`.md`、`.mdx`）。

```js title="next.config.js"
const withMDX = require('@next/mdx')()

/** @type {import('next').NextConfig} */
const nextConfig = {
  pageExtensions: ['js', 'jsx', 'ts', 'tsx', 'md', 'mdx'],
}

module.exports = withMDX(nextConfig)
```
