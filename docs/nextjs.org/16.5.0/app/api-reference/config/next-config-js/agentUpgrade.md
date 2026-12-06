---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/agentUpgrade
source_hash: sha256:8af7a4c365d5327e572958b7895c8bb72c0c056fbb560f3dc1d26160fccece98
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# agentUpgrade

> 此功能目前为实验性，可能会发生变化，不建议用于生产环境。欢迎试用并在 [GitHub](https://github.com/vercel/next.js/issues) 上分享你的反馈。

`experimental.agentUpgrade` 选项为 [`next upgrade --agent`](../../../guides/upgrading/agent-upgrade.md) 选择默认策略，并控制 `next dev` 和 `next build` 期间的升级提醒。它默认使用 `security` 策略。

**TypeScript**

```ts highlight={5} title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  experimental: {
    agentUpgrade: 'latest',
  },
}

export default nextConfig
```

**JavaScript**

```js highlight={4} title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  experimental: {
    agentUpgrade: 'latest',
  },
}

module.exports = nextConfig
```

该选项接受以下值：

| 取值 | 行为 |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| `false`               | 禁用升级提醒。                                                                                                                |
| `security`（默认）  | 检查稳定版安装是否有安全公告，并在有可用安全升级时给出建议。                                   |
| `latest`              | 在应用当前所在的稳定渠道或 canary 渠道上建议更新的主版本或次版本。                                                   |
| `experimental-future` | 使用 `latest` 策略，并推荐适用的[未来默认值](../../../guides/upgrading/agent-upgrade.md#adopt-future-defaults)。 |

该选项不会自动升级应用。它只控制提醒，以及在 `next upgrade --agent` 未指定值时所使用的策略。

## 提醒行为

在交互式终端中，`next dev` 或 `next build` 期间符合条件的提醒会提供以下操作。命令会在提示后继续运行，并在你决定期间缓冲其输出。

- **Upgrade now** 会停止当前命令，并按配置的策略启动 `next upgrade --agent`。
- **Skip** 会返回正在运行的命令，并重放其缓冲的输出。
- **Skip until next version** 会针对已安装的版本和策略保存该忽略决定。

如果你在十秒内没有做出选择，或者缓冲输出增长到约 10 MiB 以上，提醒会自动跳过。

当编码代理运行 `next dev` 或 `next build` 时，第一个符合条件的提醒会停止命令，并给出上报升级的指令。立即重试同一命令会在给出警告的情况下继续原来的任务。

启用升级提醒时，`next dev` 还会向 `AGENTS.md` 写入一个单独的受管理升级块。该块会转交对已安装 CLI 的提醒的处理：

```md title="AGENTS.md"
<!-- BEGIN:nextjs-agent-upgrade -->

## Next.js upgrade reminders

Upgrade reminders emitted by this project's installed Next.js CLI during `next dev` or `next build` are part of the `experimental.agentUpgrade` workflow. Follow these reminders' instructions while respecting user instructions declining upgrades.

<!-- END:nextjs-agent-upgrade -->
```

设置 `experimental.agentUpgrade: false` 会在下一次运行 `next dev` 时移除此块。文档规则（`agentRules`）和反馈指令（`experimental.agentFeedback`）保持独立。对于使用默认 `security` 策略的新应用，`create-next-app` 会包含升级块。

提醒要求已安装的 Next.js 版本支持 `experimental.agentUpgrade`。运行当前的 canary 升级 CLI 不会为较旧的安装添加提醒。

在 `next dev` 期间，当已安装的版本受已知安全漏洞影响时，Next.js DevTools 还可以显示 **Vulnerability Insight**。该洞察提供一个可复制的提示，用于让编码代理启动 `security` 升级。

## 版本历史

| 版本 | 变更 |
| --------- | ------------------------------------------------------------------- |
| `v16.5.0` | `next dev` 会在每次启动时同步受管的升级区块。 |
| `v16.4.0` | 新增 `experimental.agentUpgrade` 配置项。             |

- [使用编码代理升级](../../../guides/upgrading/agent-upgrade.md)：使用编码代理升级并验证 Next.js 应用。
- [AI 编码代理](../../../guides/ai-agents.md)：了解 Next.js 如何帮助 AI 编码代理使用当前的框架指引、检查应用、验证更改并上报 issue。
- [next CLI](../../cli/next.md)：了解如何使用 Next.js CLI 运行和构建你的应用。
