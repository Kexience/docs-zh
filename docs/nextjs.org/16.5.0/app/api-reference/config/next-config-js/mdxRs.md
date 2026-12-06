---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/mdxRs
source_hash: sha256:2f54176c78f310809dc9699448a9a13218070237fcf425996d196ea46138ed98
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# mdxRs

> 此功能目前处于实验阶段，可能会发生变化，不建议用于生产环境。你可以试用并到 [GitHub](https://github.com/vercel/next.js/issues) 上分享反馈。

用于配合 `@next/mdx` 进行实验性使用。使用新的 Rust 编译器编译 MDX 文件。

```js title="next.config.js"
const withMDX = require('@next/mdx')()

/** @type {import('next').NextConfig} */
const nextConfig = {
  pageExtensions: ['ts', 'tsx', 'mdx'],
  experimental: {
    mdxRs: true,
  },
}

module.exports = withMDX(nextConfig)
```
