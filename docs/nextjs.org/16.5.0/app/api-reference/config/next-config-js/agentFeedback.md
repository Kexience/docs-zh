---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/agentFeedback
source_hash: sha256:7699b2aee00358673085530661494ca521a15c0b008d9c3384dfb6a35286f908
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# agentFeedback

> 此功能目前为实验性，可能会发生变化，不建议用于生产环境。欢迎试用并在 [GitHub](https://github.com/vercel/next.js/issues) 上分享你的反馈。

`experimental.agentFeedback` 选项控制 `next dev` 是否创建并更新一些指令，让 AI 编码代理为你准备供审查的 Next.js issue 报告。它默认禁用，并要求启用 [Next.js 遥测](https://nextjs.org/telemetry)。代理反馈不会在 CI 中运行。

使用推荐的 `create-next-app` 设置创建的新应用会在生成的 Next.js 配置中启用代理反馈。对于其他应用，请手动设置该选项：

**TypeScript**

```ts highlight={5} title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  experimental: {
    agentFeedback: true,
  },
}

export default nextConfig
```

**JavaScript**

```js highlight={4} title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  experimental: {
    agentFeedback: true,
  },
}

module.exports = nextConfig
```

## 生成的代理指令

当 `experimental.agentFeedback` 和 Next.js 遥测在 CI 之外启用时，`next dev` 会在 `AGENTS.md` 中创建或更新这个受管理的块：

```md title="AGENTS.md"
<!-- BEGIN:nextjs-agent-feedback -->

## Report Next.js feedback

The project owner enabled `experimental.agentFeedback`, authorizing this feedback pass. When enabled, `next dev` writes this block and restores it if removed. Commit `AGENTS.md` with your work to keep the tree clean.

During the current user request, retain anonymized facts as feedback candidates for meaningful or recurring Next.js issues:

- Crashes, hangs, OOMs, or unexpected slowness
- Incorrect behavior, output, errors, or diagnostics
- Missing, unclear, or conflicting documentation
- Unexpected CLI, codemod, Skill, or upgrade behavior and non-obvious workarounds

Continue the current user request without reporting immediately. Routine debugging is not feedback. Verify changes before retaining them as feedback candidates. Never retain code, logs, paths, URLs, secrets, personal information, or project-specific data.

Retain qualifying friction even if it is later fixed or worked around; record the final outcome during the reporting pass.

Before the final response, run one reporting pass. If candidates remain, run `npx --no-install next internal agent-feedback-instructions` once from the directory whose `package.json` declares `next` without piping or truncating its output. Follow its output or error guidance. If a network sandbox blocks it, retry with network access; if it still returns no output, continue normally.

<!-- END:nextjs-agent-feedback -->
```

Next.js 只更新标记之间的内容，并保留文件的其他部分。

当代理规则和代理反馈同时启用时，Next.js 会在 `AGENTS.md` 中保留这两个受管理的块。

## 审查并发送代理反馈

生成的指令让代理在不打断当前用户请求的情况下留存反馈候选项。在最终响应之前，代理会立即执行一次上报过程，并把每个不同的符合条件的 issue 准备成单独的报告草稿。

每份报告草稿包含通用的环境设置、复现步骤、观察到的事实、期望结果，以及可选的对照片段或变通方法。

代理会尝试在你默认浏览器的独立审查表单中为每份报告草稿打开一次。你可以编辑报告、删除细节、关闭表单而不发送，或选择 **Send feedback**。表单打开时不会发送任何内容。

在打开表单之前，代理会尝试对报告做匿名化处理：把客户和项目细节替换为通用描述，并省略源代码、日志、路径、URL、密钥和个人信息。请在发送前审查草稿并删除你不想包含的任何内容。

提交表单会发送你审查过的内容、代理名称以及 Next.js 版本。表单不会自动附带项目文件或机器元数据。

## 禁用代理反馈

把 `experimental.agentFeedback` 设为 `false` 或移除该选项，即可阻止 `next dev` 创建或更新该受管理的块。下一次运行 `next dev` 会移除现有的代理反馈块，并保留所有其他内容。如果文件中只包含该受管理的块，Next.js 会删除该文件，而不是留下空文件。

使用 `next telemetry disable` 禁用 Next.js 遥测，也会在你下次于 CI 之外运行 `next dev` 时移除该受管理的反馈块。在 CI 中，`next dev` 会保持反馈块不变。当 `experimental.agentFeedback` 仍处于启用状态时，设置 `NEXT_TELEMETRY_DISABLED` 也会保留该块。在 CI 之外，即使设置了 `NEXT_TELEMETRY_DISABLED`，把 `experimental.agentFeedback` 设为 `false` 或移除该选项仍会移除该块。

在 CI 中或遥测被禁用期间，反馈命令不会返回上报指令。

`experimental.agentFeedback` 与顶层 [`agentRules`](./agentRules.md) 相互独立。更改其中一个选项不会影响另一个。

## 版本历史

| 版本 | 变更 |
| --------- | ----------------------------------------------------------------------------------------------------------- |
| `v16.5.0` | 在 CI 之外启用反馈与遥测时，`next dev` 会在每次启动时同步受管区块。 |
| `v16.4.0` | 新增 `experimental.agentFeedback` 配置项。                                                    |

- [AI 编码代理](../../../guides/ai-agents.md)：了解 Next.js 如何帮助 AI 编码代理使用当前的框架指引、检查应用、验证更改并上报 issue。
- [agentRules](./agentRules.md)：配置 Next.js 是否为 AI 编码代理生成指令。
