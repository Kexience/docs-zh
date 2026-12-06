---
source_url: https://nextjs.org/docs/app/getting-started/upgrading
source_hash: sha256:82d4248dc1ba952b99600cd0041f03d4ad3310eeb8ee71a4b188460880539813
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 升级

## 最新版本

要更新到 Next.js 的最新版本，你可以使用 `upgrade` 命令：

**pnpm**

```bash
pnpm next upgrade
```

**npm**

```bash
npx next upgrade
```

**yarn**

```bash
yarn next upgrade
```

**bun**

```bash
bunx next upgrade
```

Next.js 16.1.0 之前的版本不支持 `upgrade` 命令，需要使用单独的包：

```bash title="Terminal"
npx @next/codemod@canary upgrade latest
```

要让编码代理执行并验证升级，请运行：

```bash title="Terminal"
npx next@canary upgrade --agent=latest
```

其他策略和升级提醒请参阅[使用编码代理升级](../guides/upgrading/agent-upgrade.md)。

如果你更愿意手动升级，请安装最新版本的 Next.js 和 React：

**pnpm**

```bash
pnpm i next@latest react@latest react-dom@latest eslint-config-next@latest
```

**npm**

```bash
npm i next@latest react@latest react-dom@latest eslint-config-next@latest
```

**yarn**

```bash
yarn add next@latest react@latest react-dom@latest eslint-config-next@latest
```

**bun**

```bash
bun add next@latest react@latest react-dom@latest eslint-config-next@latest
```

## Canary 版本

要更新到最新的 canary 版本，请确认你已使用最新版本的 Next.js 且一切运行正常。然后运行以下命令：

**pnpm**

```bash
pnpm add next@canary
```

**npm**

```bash
npm i next@canary
```

**yarn**

```bash
yarn add next@canary
```

**bun**

```bash
bun add next@canary
```

### canary 中可用的特性

以下特性目前在 canary 中可用：

**身份验证**：

- [`forbidden`](../api-reference/functions/forbidden.md)
- [`unauthorized`](../api-reference/functions/unauthorized.md)
- [`forbidden.js`](../api-reference/file-conventions/forbidden.md)
- [`unauthorized.js`](../api-reference/file-conventions/unauthorized.md)
- [`authInterrupts`](../api-reference/config/next-config-js/authInterrupts.md)

## 版本指南

深入升级说明请参阅各版本指南。

- [版本 16](../guides/upgrading/version-16.md)：把 Next.js 应用从版本 15 升级到 16。
- [版本 15](../guides/upgrading/version-15.md)：把 Next.js 应用从版本 14 升级到 15。
- [版本 14](../guides/upgrading/version-14.md)：把 Next.js 应用从版本 13 升级到 14。
