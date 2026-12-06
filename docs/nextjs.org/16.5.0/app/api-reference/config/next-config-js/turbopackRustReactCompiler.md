---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/turbopackRustReactCompiler
source_hash: sha256:cd43b52d08a291f3decb1774b96df87bae28050f5eb07da6585b76c80e228a32
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# turbopackRustReactCompiler

> 此功能目前处于实验阶段，可能发生变化，不建议用于生产环境。欢迎试用并在 [GitHub](https://github.com/vercel/next.js/issues) 上反馈意见。

`experimental.turbopackRustReactCompiler` 选项启用 [React Compiler](./reactCompiler.md) 的原生 Rust 版本，直接在 Turbopack 内部以原生代码运行它，而不是像标准 Babel 版本那样通过 Node.js 运行。这通常会带来明显的性能提升。

该选项以实验性形式发布，以便在它成为默认值之前收集反馈。

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  // Enable the React Compiler
  reactCompiler: true,
  experimental: {
    // Use the Rust port instead of the Babel transform
    turbopackRustReactCompiler: true,
  },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  // Enable the React Compiler
  reactCompiler: true,
  experimental: {
    // Use the Rust port instead of the Babel transform
    turbopackRustReactCompiler: true,
  },
}

module.exports = nextConfig
```

## Good to know

> - 该选项要求启用 [`reactCompiler`](./reactCompiler.md)。它选择运行哪个实现，但本身不会开启编译器。
> - 该选项仅受 Turbopack 支持。与 webpack 一起使用会抛出错误。
> - 启用后，你不需要安装 `babel-plugin-react-compiler`。Rust 编译器在 Turbopack 内部原生运行。

关于如何使用编译器的详细信息，请参阅 [`reactCompiler` 选项文档](./reactCompiler.md)。

## 版本历史

| 版本      | 变更                                                                                                |
| --------- | --------------------------------------------------------------------------------------------------- |
| `v16.3.0` | 为原生 Rust React Compiler 引入实验性的 `turbopackRustReactCompiler` 选项。                         |
