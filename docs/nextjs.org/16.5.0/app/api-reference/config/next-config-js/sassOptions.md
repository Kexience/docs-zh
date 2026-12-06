---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/sassOptions
source_hash: sha256:78575712c60e3f2bcbce8f8b3b6af4408a805d9e22690a837fe1fd22cf465f50
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# sassOptions

`sassOptions` 允许你配置 Sass 编译器。

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const sassOptions = {
  additionalData: `
    $var: red;
  `,
}

const nextConfig: NextConfig = {
  sassOptions: {
    ...sassOptions,
    implementation: 'sass-embedded',
  },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */

const sassOptions = {
  additionalData: `
    $var: red;
  `,
}

const nextConfig = {
  sassOptions: {
    ...sassOptions,
    implementation: 'sass-embedded',
  },
}

module.exports = nextConfig
```

> **Good to know:**
>
> - `sassOptions` 在 `implementation` 之外没有类型定义，因为 Next.js 并不维护其他可能的属性。
> - 用于定义自定义 Sass 函数的 `functions` 属性仅在使用 webpack 时受支持。使用 Turbopack 时无法使用自定义 Sass 函数，因为 Turbopack 基于 Rust 的架构无法直接执行通过该选项传入的 JavaScript 函数。
