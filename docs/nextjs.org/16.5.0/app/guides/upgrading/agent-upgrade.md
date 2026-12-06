---
source_url: https://nextjs.org/docs/app/guides/upgrading/agent-upgrade
source_hash: sha256:70338bc39570086987d9f2ad8aca7d4270118bd8e0a7b96730161ee5386cc2d6
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 使用编码代理升级

> 该功能目前为实验性，可能发生变化，不建议用于生产环境。欢迎试用并在 [GitHub](https://github.com/vercel/next.js/issues) 上分享反馈。

使用 `next upgrade --agent` 可以让编码代理升级并验证你的应用。该命令会根据配置的策略确定目标版本，准备相应的迁移指南和 Skills，并将任务交给代理。

该命令支持 App Router 和 Pages Router 项目。单独运行 [`next upgrade`](../../api-reference/cli/next.md#next-upgrade-options) 会启动交互式 codemod 流程。

## 启动升级

在应用目录下运行最新的升级 CLI：

```bash title="Terminal"
npx next@canary upgrade --agent=latest
```

在 workspace 根目录下运行时，传入应用目录：

```bash title="Terminal"
npx next@canary upgrade apps/web --agent=latest
```

使用 `next@canary` 会运行最新的升级工具链，即使应用使用的是较旧的 Next.js 版本。CLI 会读取应用中安装的版本，只有当应用本身已使用 canary 版本时才会选择 canary 目标。如果项目的包管理器设置了最低发布年龄，CLI 会使用该策略允许的最新 canary。

## 选择策略

| 策略                  | 行为                                                                                             |
| --------------------- | ------------------------------------------------------------------------------------------------ |
| `security`            | 对于受影响稳定版本，选择最早符合条件的 major 中最新的安全发布版。                                |
| `latest`              | 将 stable、RC、beta 和 preview 应用升级到 npm 的 `latest` 稳定发布版，或将 canary 应用升级到 `canary` 发布版。 |
| `experimental-future` | 应用 `latest` 策略，然后采用适用的[未来默认值](#adopt-future-defaults)。                        |

省略策略则使用 [`experimental.agentUpgrade`](../../api-reference/config/next-config-js/agentUpgrade.md) 中的字符串值。否则，命令使用 `security`：

```bash title="Terminal"
npx next@canary upgrade --agent
```

`--agent` 不能与 `--revision` 组合使用。

`security` 支持稳定版安装。Canary 安装可以使用 `latest` 或 `experimental-future`。RC、beta 和 preview 安装可以使用 `latest` 迁移到更新的稳定发布版。其他预发布通道不受支持。

### 采用未来默认值

未来默认值（Future Defaults）是 Next.js 计划默认启用的功能，例如 Cache Components 和 Partial Prefetching。`experimental-future` 策略是升级流程帮助应用采用这些功能的早期版本，即使应用已经使用最新的 Next.js 版本。这样，切换到新的默认值就成为升级的一部分，而不是一次单独的迁移。

对于使用 Next.js 16.3 或更高版本的 App Router 项目，该策略目前会准备 Cache Components 指南和采用 Skill：

```bash title="Terminal"
npx next@canary upgrade --agent=experimental-future
```

Pages Router 项目可以用它进行版本升级，但在项目使用 App Router 之前不会提供 Cache Components。

若要在今天就采用新功能，请直接使用其采用 Skill。参见[迁移到 Cache Components](../migrating-to-cache-components.md#use-the-adoption-skill-recommended)和[采用 Partial Prefetching](../adopting-partial-prefetching.md#use-the-adoption-skill-recommended)。

## 命令做了什么

在启动代理会话之前，CLI 会检查已安装版本、发布元数据以及所选策略所需的任何安全数据。如果无需升级，或无法确定目标，它会给出说明并停止。

若升级可行，CLI 会把相关迁移指南复制到临时目录，准备适用的 Skills，并为所选目标创建任务。对于 major 升级，任务会包含所跨越的每个 major 版本的指南。它还会要求代理检查是否存在重复工作、在可用时使用独立的 Git worktree、运行相关检查并验证结果。

任务还会要求代理将所选策略保存为 `next.config` 中的 `experimental.agentUpgrade`，以便后续提供升级提醒。要禁用提醒，请将该选项设为 `false`。

当你在编码代理内部运行该命令时，CLI 会打印任务，供当前代理遵循。在交互式终端中，它可以启动已安装的 Codex 或 Claude Code 会话，或复制任务供其他代理使用。在非交互式终端中，它会打印任务。

## 选择如何运行代理

当你在交互式终端中启动该命令时，它会询问要使用哪个已安装的代理。对于新的代理会话，你还可以选择其模型、推理强度、是否使用自动权限，以及是否使用独立的 Git worktree。可选项取决于所选代理和 CLI 版本。

终端会显示类似以下的提示：

```txt title="Terminal"
Multiple coding agents detected. Which one would you like to use?
Use ↑/↓ to choose, then press Enter.

❯ Continue with Codex
  Continue with Claude Code
  Copy prompt for another coding agent
  Cancel

Which Codex model should run the upgrade?
❯ Terra
  Sol
  Cancel

Which reasoning effort should the upgrade use?
  low
  medium
❯ high
  xhigh
  max
  ultra
  Cancel

Use Auto permission mode for Codex?
❯ Yes
  No, ask for approval
  Cancel

Open the upgrade in a separate Git worktree?
❯ Yes
  No
```

当你在已有编码代理中运行该命令时，它会改为将准备好的任务提供给该代理。代理会保留其会话中已配置的模型、推理强度和权限。

## 在 GitHub 上运行定时升级

代理升级也可以通过 GitHub Actions 在 CI 中自动运行。要设置该工作流，请在应用目录下使用 `--ci` 运行升级 CLI：

```bash title="Terminal"
npx next@canary upgrade --ci
```

该命令使用 [GitHub CLI](https://cli.github.com) 打开一个 pull request，将工作流添加到你的仓库。如果设置用的 pull request 已打开，或工作流已安装，CLI 会给你一个链接。

设置要求：

- 一个 GitHub.com 的 `origin`，以及一个已登录、可向仓库推送并添加工作流文件的 GitHub CLI 账号。
- 单个应用使用 npm、pnpm 或 Yarn 1，并在默认分支上有一个锁文件与其 `package.json` 一同提交。不支持 workspaces、Yarn 2 及更高版本和 Bun。

CLI 会询问要检查哪些升级、使用哪个托管代理和模型，以及是否打开设置用 pull request。传入 `--ci security` 或 `--ci latest` 可跳过策略询问。下面是终端中设置过程的示例：

```txt title="Terminal"
Choose the upgrade policy:
❯ Security updates (only for security advisories)
  Latest stable release (every new stable release)

Choose the hosted agent for the scheduled GitHub workflow:
❯ Codex with an OpenAI API key
  Claude Code with an Anthropic API key
  Codex with a Vercel AI Gateway API key
  Claude Code with a Vercel AI Gateway API key
  Claude Code with a Claude subscription

Which Codex model should run the upgrade?
❯ Terra
  Sol

Which reasoning effort should the upgrade use?
❯ Model default
  high

Open a setup pull request against acme/web (main)?
❯ Open pull request
  Cancel
```

打开设置用 pull request 后，CLI 会引导你配置两个 GitHub Actions 仓库密钥。对于每一个密钥，它可以打开创建该值的页面，然后在不显示内容的情况下读取你粘贴的值，并通过 GitHub CLI 存储。你也可以跳过某个密钥，稍后用 `gh secret set` 或在 **Settings > Secrets and variables > Actions** 中添加。

| 密钥                            | 值                                                                                                                                                                                                       |
| ------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `NEXT_UPGRADE_AGENT_CREDENTIAL` | Codex 使用 OpenAI API 密钥，Claude Code 使用 Anthropic API 密钥，两者都可使用 [Vercel AI Gateway](https://vercel.com/docs/ai-gateway) API 密钥，或使用来自 `claude setup-token` 的 Claude 订阅令牌 |
| `NEXT_UPGRADE_PUBLISH_TOKEN`    | 该仓库的细粒度个人访问令牌，需对 Contents 和 Pull requests 具有读写权限                                                                                                                                   |

设置用 pull request 会添加 `.github/workflows/next-upgrade.yml`。该文件将可复用工作流固定到特定提交，并记录设置时使用的 Next.js CLI 版本。下面是一个使用 Codex 和 `security` 策略的应用的片段：

```yaml title=".github/workflows/next-upgrade.yml"
on:
  schedule:
    - cron: '0 0 * * *' # daily
  workflow_dispatch:

jobs:
  upgrade:
    uses: vercel/next-upgrade-action/.github/workflows/next-upgrade.yml@<commit>
    with:
      policy: security
      agent: codex
      # ...
    secrets:
      agent-credential: ${{ secrets.NEXT_UPGRADE_AGENT_CREDENTIAL }}
      publish-token: ${{ secrets.NEXT_UPGRADE_PUBLISH_TOKEN }}
```

合并设置用 pull request 后，工作流默认每天运行。你可以通过编辑 cron 表达式更改计划。要手动启动一次运行，请前往 **Actions > Next.js upgrade > Run workflow**。

每次 CI 运行都会在启动托管代理之前检查是否需要升级：

1. 如果先前运行产生的升级 pull request 仍处于打开状态，工作流会停止。
2. 否则，工作流会按所选策略检查应用。如果应用对该策略而言已是最新，工作流到此结束。
3. 如果存在可用升级，托管代理会升级并验证应用。随后工作流会打开一个包含这些变更的 pull request 以供审查。

## 配置升级提醒

升级提醒默认启用，策略为 `security`。设置 [`experimental.agentUpgrade`](../../api-reference/config/next-config-js/agentUpgrade.md) 可选择其他策略或禁用提醒：

```ts title="next.config.ts"
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  experimental: {
    agentUpgrade: 'latest',
  },
}

export default nextConfig
```

将该选项设为 `false` 可禁用提醒。

该选项不会自动升级应用。在交互式终端中，提醒打开期间 `next dev` 或 `next build` 会继续运行并缓冲其输出。**Upgrade now** 会在启动升级前停止命令。**Skip** 会返回正在运行的命令并重放该输出。**Skip until next version** 会针对已安装版本关闭提醒。详情请参阅[提醒行为](../../api-reference/config/next-config-js/agentUpgrade.md#reminder-behavior)。

当编码代理遇到提醒时，它会报告可用的升级，并可在重试命令后继续原任务。

在 `next dev` 期间，如果已安装版本受已知安全漏洞影响，Next.js DevTools 还可以显示 **Vulnerability Insight**。该提示会提供一段可复制的提示词，用于通过编码代理启动 `security` 升级。

CLI 需要访问发布元数据，对于稳定目标还需要安全公告数据。如果无法确定目标，它会报告原因而不启动代理会话。

- [升级](../../getting-started/upgrading.md)：了解如何将 Next.js 应用升级到最新版本或 canary。
- [next CLI](../../api-reference/cli/next.md)：了解如何使用 Next.js CLI 运行和构建应用。
- [agentUpgrade](../../api-reference/config/next-config-js/agentUpgrade.md)：配置编码代理升级和提醒。
- [AI 编码代理](../ai-agents.md)：了解 Next.js 如何帮助 AI 编码代理使用最新的框架指引、检查应用、验证变更并报告问题。
