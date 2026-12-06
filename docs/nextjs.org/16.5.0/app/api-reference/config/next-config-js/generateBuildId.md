---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/generateBuildId
source_hash: sha256:95359a415fe598a82a8199877b96707be497208eff70b6c92d266116198b6e6b
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# generateBuildId

Next.js 在 `next build` 期间生成一个 ID，用于标识正在提供的是应用的哪个版本。同一次构建应被用于启动多个容器。

如果你为环境的每个阶段都重新构建，就需要生成一个一致的构建 ID，以便在容器之间共用。请在 `next.config.js` 中使用 `generateBuildId` 命令：

```jsx title="next.config.js"
module.exports = {
  generateBuildId: async () => {
    // This could be anything, using the latest git hash
    return process.env.GIT_HASH
  },
}
```

> **Good to know:**
>
> 设置了 [`deploymentId`](./deploymentId.md) 后，除非你显式配置 `generateBuildId`，Next.js 会使用固定的构建 ID。[版本偏移](../../../guides/self-hosting.md#version-skew)则改为通过部署 ID 检测。
