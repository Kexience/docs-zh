---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/agentRules
source_hash: sha256:7703cca68872841ecdeac14e309271bfa9485e4a6b97986ceabeba2b1b5a105c
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# agentRules

`agentRules` 选项控制 `next dev` 是否为 AI 编码代理创建并更新与版本匹配的文档指令。它默认启用。

把 `agentRules` 设为 `false` 即可禁用此行为：

**TypeScript**

```ts highlight={4} title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  agentRules: false,
}

export default nextConfig
```

**JavaScript**

```js highlight={3} title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  agentRules: false,
}

module.exports = nextConfig
```

## 生成的代理指令

启用 `agentRules` 时，`next dev` 会在 `AGENTS.md` 中创建或更新这个受管理的块：

```md title="AGENTS.md"
<!-- BEGIN:nextjs-agent-rules -->

## This is NOT the Next.js you know

This version has breaking changes — APIs, conventions, and file structure may all differ from your training data. Read the relevant guide in `node_modules/next/dist/docs/` (resolved from this file's directory; in monorepos the `next` package may not be visible from the repo root) before writing any code. Heed deprecation notices.

This block is written and re-added by `next dev` — verify at `node_modules/next/dist/server/lib/generate-agent-files.js`. Removing it from a diff only re-creates the uncommitted change; committing it with your work keeps the tree clean.

<!-- END:nextjs-agent-rules -->
```

该受管理的块会指示代理使用随已安装 Next.js 版本一起打包的文档。Next.js 只更新标记之间的内容，并保留文件的其他部分。

## 禁用代理规则

把 `agentRules` 设为 `false` 即可阻止 `next dev` 创建或更新该受管理的块。下一次运行 `next dev` 会移除现有的代理规则块，并保留所有其他内容。如果文件中只包含该受管理的块，Next.js 会删除该文件，而不是留下空文件。

要阻止 [`create-next-app`](../../cli/create-next-app.md) 在新项目中创建代理文件，请传入 `--no-agents-md` 选项。同时在该项目生成的 Next.js 配置中设置 `agentRules: false`，以防之后 `next dev` 又添加受管理的规则块。

`agentRules` 与 [`experimental.agentFeedback`](./agentFeedback.md) 相互独立。更改其中一个选项不会影响另一个。

升级指令同样独立且默认启用。要阻止 `next dev` 创建任何受管理的块，还需设置 [`experimental.agentUpgrade: false`](./agentUpgrade.md)，并让 `experimental.agentFeedback` 保持禁用。

## 版本历史

| 版本 | 变更 |
| --------- | -------------------------------------------------------------------------------- |
| `v16.5.0` | `next dev` 会在每次启动时同步受管区块。                      |
| `v16.4.0` | 将 `agentRules` 设为 `false` 会移除 `next dev` 中已有的受管区块。 |
| `v16.3.0` | 新增 `agentRules` 配置项。                                         |

- [AI 编码代理](../../../guides/ai-agents.md)：了解 Next.js 如何帮助 AI 编码代理使用当前的框架指引、检查应用、验证更改并上报 issue。
- [agentFeedback](./agentFeedback.md)：为 AI 编码代理准备的 Next.js issue 报告启用审查流程。
