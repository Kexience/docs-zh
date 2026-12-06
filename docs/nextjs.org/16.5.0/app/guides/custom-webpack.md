---
source_url: https://nextjs.org/docs/app/guides/custom-webpack
source_hash: sha256:9539c9342330c7c5e5b27b6dd0619a741bcfcf3542bd1d8ca06b5e7246bd3f30
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何在 Next.js 中使用自定义版本的 webpack

默认情况下，`--webpack` 使用 Next.js 内置的 webpack 版本。如果你希望改用应用自身安装的 webpack，请在应用中安装 webpack，并将 `--custom-webpack` 传给 `next dev` 或 `next build`。请分别运行开发和生产命令；`next dev` 会一直保持运行，直到被停止：

**pnpm**

```bash
pnpm add -D webpack@^5.98.0
pnpm next dev --custom-webpack
pnpm next build --custom-webpack
```

**npm**

```bash
npm install -D webpack@^5.98.0
npx next dev --custom-webpack
npx next build --custom-webpack
```

**yarn**

```bash
yarn add -D webpack@^5.98.0
yarn next dev --custom-webpack
yarn next build --custom-webpack
```

**bun**

```bash
bun add -D webpack@^5.98.0
bunx next dev --custom-webpack
bunx next build --custom-webpack
```

**使用自定义版本的 webpack 需自行承担风险。** Next.js 不会校验所安装的 webpack 版本，也不保证与其他版本的兼容性。示例中使用的是 `^5.98.0`；此功能已在 webpack 5.98.0 和 5.111.0 上测试通过。

请在应用目录下运行安装命令。自定义版本在 Next.js 求值 `next.config.js` 时即可用，因此你的 webpack 配置和插件可以导入它。如果应用中没有安装 webpack，`--custom-webpack` 会提示如何安装。

**在受限提升（hoisting）的情况下使用 pnpm：** 即使 pnpm 不提升 webpack，Next.js 也会直接从你的应用中解析它。不过，自定义 webpack 插件或其他工作区工具可能会从各自的包位置解析 webpack。如果你限制了 pnpm 的 [hoisting](https://pnpm.io/settings/node-modules#hoistpattern)，导致它们找不到 webpack，请把 `webpack` 加入工作区根目录 `pnpm-workspace.yaml` 中已有的 `hoistPattern`：

```yaml title="pnpm-workspace.yaml"
hoistPattern:
  - '*eslint*' # Example existing pattern; keep your own patterns.
  - webpack
```

保留项目已使用的其他模式。如果你使用的是 pnpm 默认的 `hoistPattern`（`['*']`），则无需此设置。如果你通过 `hoist: false` 完全禁用了提升，请先启用提升，再使用 `hoistPattern`。详情请参阅 [pnpm 的 node-modules 设置](https://pnpm.io/settings/node-modules)。
