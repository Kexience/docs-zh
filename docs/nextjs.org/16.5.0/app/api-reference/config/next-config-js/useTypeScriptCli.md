---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/useTypeScriptCli
source_hash: sha256:151df938546ac20f751d392679e7bb3f22d7d97fe66e9ff1f554621b2f92735a
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# useTypeScriptCli

> 此功能目前处于实验阶段，可能随时变更，不建议用于生产环境。欢迎试用并在 [GitHub](https://github.com/vercel/next.js/issues) 上分享你的反馈。

默认情况下，`next build` 运行项目本地的 `tsc` 命令，而不是加载 TypeScript JavaScript 编译器 API。这支持 TypeScript 6，并在 [TypeScript 7](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/) 的 JavaScript API 尚不可用时启用它。

在你的项目中安装 TypeScript 7：

**pnpm**

```bash
pnpm add -D typescript@^7
```

**npm**

```bash
npm install -D typescript@^7
```

**yarn**

```bash
yarn add -D typescript@^7
```

**bun**

```bash
bun add -D typescript@^7
```

CLI 检查器默认启用。要改用 TypeScript JavaScript 编译器 API，请将 `experimental.useTypeScriptCli` 设为 `false`：

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  experimental: {
    useTypeScriptCli: false,
  },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  experimental: {
    useTypeScriptCli: false,
  },
}

module.exports = nextConfig
```

如果你在使用 TypeScript 7 时选择退出，`next build` 会因为 TypeScript JavaScript 编译器 API 不可用而退出。

## 行为

- Next.js 仍会在运行检查器之前生成 `next-env.d.ts` 和路由类型，并应用其推荐的 `tsconfig` 设置。
- TypeScript 诊断信息直接从 `tsc` 输出。不会应用 Next.js 特有的代码帧和错误重写。
- 由所配置的 `tsconfig` 文件选中的整个项目都会被检查，包括包含在内的测试文件和 `.next/dev/types`。[`--debug-build-paths`](../../cli/next.md#next-build-options) 选项不会限制这个集合，与 CLI 检查器一起使用时还会产生警告。
- [`typescript.tsconfigPath`](../typescript.md#custom-tsconfig-path) 选择传递给 `tsc` 的项目。
- [`typescript.ignoreBuildErrors`](../typescript.md#disabling-typescript-errors-in-production) 跳过类型检查步骤，包括 CLI 检查器。

了解更多关于[在 Next.js 中使用 TypeScript 7](../typescript.md#using-typescript-7)的内容。
