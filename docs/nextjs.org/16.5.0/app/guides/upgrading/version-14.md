---
source_url: https://nextjs.org/docs/app/guides/upgrading/version-14
source_hash: sha256:747f9cfd988937e3274f08940bfecc288b4781662a466ae7105db631a8e804c5
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何升级到 14 版本

## 从 13 升级到 14

要更新到 Next.js 14 版本，请使用你偏好的包管理器运行以下命令：

```bash title="Terminal"
npm i next@next-14 react@18 react-dom@18 && npm i eslint-config-next@next-14 -D
```

```bash title="Terminal"
yarn add next@next-14 react@18 react-dom@18 && yarn add eslint-config-next@next-14 -D
```

```bash title="Terminal"
pnpm i next@next-14 react@18 react-dom@18 && pnpm i eslint-config-next@next-14 -D
```

```bash title="Terminal"
bun add next@next-14 react@18 react-dom@18 && bun add eslint-config-next@next-14 -D
```

> **Good to know:**
>
> 如果你使用 TypeScript，请确保同时将 `@types/react` 和 `@types/react-dom` 升级到最新版本。

### v14 摘要

- 最低 Node.js 版本要求从 16.14 提升到 18.17，因为 16.x 已达到生命周期终止。
- `next export` 命令已被移除，改用 `output: 'export'` 配置。更多信息请参阅[文档](../static-exports.md)。
- `ImageResponse` 的 `next/server` 导入已重命名为 `next/og`。[提供了 codemod](./codemods.md#next-og-import)，可安全自动地重命名你的导入。
- `@next/font` 包已被完全移除，改用内置的 `next/font`。[提供了 codemod](./codemods.md#built-in-next-font)，可安全自动地重命名你的导入。
- `next-swc` 的 WASM 目标已被移除。

## 检查迁移清单

- [ ] 应用使用 Node.js 18.17 或更高版本，以及兼容的 React 18 依赖和类型。
- [ ] 静态导出使用 `output: 'export'` 和 `next build`，而不是 `next export`。
- [ ] `ImageResponse` 导入使用 `next/og`，而不是 `next/server`。
- [ ] 字体导入使用 `next/font`，而不是 `@next/font`。
- [ ] 应用不依赖已移除的 `next-swc` WASM 目标。
- [ ] 应用所支持的检查以及受影响的运行时行为均通过。
