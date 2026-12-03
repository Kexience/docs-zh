---
source_url: https://omp.sh/docs
source_hash: sha256:26e2ec2ef63b37477362db5c6f820d4292667806a0eb3a1dc2515c7becf1fcaf
translated_at: 2026-12-03T10:41:24+08:00
translation_version: 1
---

# 概览

> 把你的真实编程任务带进终端，交给一个接通了编辑器工具、shell 和模型的智能体。

omp 是一个直接运行在你仓库里的终端编程智能体。你用日常语言描述想要的结果，omp 会搜索代码库、编辑文件、运行 shell 命令、查询语言服务器、驱动调试器，并在一个本地可续接的会话里验证自己的改动。

## 一条命令安装

macOS 或 Linux：

```sh
curl -fsSL https://omp.sh/install | sh
```

Windows（PowerShell）：

```powershell
irm https://omp.sh/install.ps1 | iex
```

在项目目录里运行 `omp` 即可登录、挑一个默认模型，然后开始第一个会话。Homebrew、Bun、Nix、mise 安装以及升级方式见[安装与更新](install.md)；想跟着引导走完第一个任务，见[快速上手](quickstart.md)。

## 找到你需要的内容

| 你想做的事 | 从这里开始 |
|---|---|
| 安装、更新，或者弄清 omp 各部分怎么拼在一起 | [安装与更新](install.md)、[快速上手](quickstart.md)、[omp 如何工作](how-it-works.md)、[从其他智能体迁移](coming-from.md)、[最佳实践](best-practices.md) |
| 引导轮次、规划改动、跑自主循环、使用 Tern，或者用语音交流 | [使用 omp](using.md)、[计划模式](plan.md)、[目标与循环](goal.md)、[Tern](tern.md)、[语音](voice.md) |
| 续接、分叉、压缩，或跨会话保留记忆 | [会话](sessions.md)、[会话树](session-tree.md)、[上下文与压缩](context.md)、[记忆](memory.md) |
| 连接账号、分配模型角色、调整速度，或运行本地模型 | [Provider](providers.md)、[模型与角色](roles.md)、[速度、用量与成本](usage.md)、[自定义与本地模型](custom-models.md)、[Prewalk](prewalk.md) |
| 读代码、改代码、调试、浏览网页、审查代码、提交，或对接 GitHub 与 GitLab | [文件与 shell](files.md)、[编辑代码](editing.md)、[代码智能与调试](code-intelligence.md)、[Web 与浏览器](web.md)、[桌面控制](computer.md)、[代码审查](review.md)、[提交与 git](commit.md)、[GitHub 与 GitLab](github.md) |
| 委派给并行子代理、加一个审查模型，或共享实时会话 | [子代理](subagents.md)、[Advisor](advisor.md)、[Vibe 模式](vibe.md)、[协作与推流](collab.md) |
| 控制审批、密钥脱敏、数据流向与安全扫描 | [工具审批](approvals.md)、[哪些数据会离开你的机器](privacy.md)、[凭据与密钥](secrets.md)、[安全扫描](security.md) |
| 配置设置、项目指令、技能、模板、流规则、MCP、插件或主题 | [设置](settings.md)、[扩展 omp 的方式](extend.md)、[上下文文件](context-files.md)、[技能](skills.md)、[提示词模板与关键词](prompt-templates.md)、[流规则](ttsr.md)、[MCP 服务器](mcp.md)、[插件与市场](plugins.md)、[主题与状态栏](themes.md) |
| 写扩展、自定义子代理、MCP 服务器、CI 脚本、SDK 应用，或编辑器集成 | [编写扩展](extension-authoring.md)、[编写子代理](subagent-authoring.md)、[编写 MCP 服务器](mcp-authoring.md)、[无头模式与 CI](headless.md)、[SDK](sdk.md)、[RPC](rpc.md)、[编辑器（ACP）](acp.md) |
| 查参数、斜杠命令、快捷键、环境变量、工具、会话文件，或排错方法 | [CLI 参考](cli.md)、[斜杠命令](slash.md)、[快捷键](keybindings.md)、[环境变量](env.md)、[内置工具](tools.md)、[会话格式](session-format.md)、[故障排查](troubleshooting.md) |

## omp 的不同之处

- **内置 IDE 能力：** 除了读取文件、搜索、编辑和执行 shell，omp 还能通过 LSP 查询语言服务器，通过 DAP 挂接调试器（`lldb-dap`、`dlv`、`debugpy` 等），运行可长期存活的 Python 与 JavaScript `eval` 单元（可直接调用智能体工具），并控制浏览器或桌面应用。
- **Provider 自由与模型角色：** 连接订阅登录、API key、网关或本地模型，然后把不同的模型分配到各个角色，例如默认、快速（`smol`）、深度推理（`slow`）、规划（`plan`）、子代理（`task`）、提交（`commit`）和实时审查（`advisor`）。
- **树形结构、可续接的会话：** 每个轮次都保存在本地。可以跨项目续接，用 `/tree` 回退或开分支，把会话分叉到新终端窗格或独立工作区（`/wt`），压缩过长历史，或干净地交接给一个新会话。
- **并行子代理与实时监督：** 把独立工作拆给进程内子代理，在智能体中心（`Alt+A`）里监督并引导它们，用 [Advisor](advisor.md) 挂接第二个审查模型，或者用 `/collab` 和队友共享实时会话。
- **感知 git 的审查与选择性提交：** 在 `/git` 里查看 diff 并按块暂存，用 `/review` 审查本地改动或 GitHub PR、GitLab MR，用 `/commit` 只提交 omp 及其子代理做过的编辑。
- **按需触发的规则与深度可扩展性：** 休眠中的[流规则](ttsr.md)只在模型跑偏时于流式输出中途打断并纠正它。你还可以用项目上下文文件、技能、Jinja 提示词模板、MCP 服务器、插件、TypeScript 扩展以及 [Tern](tern.md) 里的原生界面集成来扩展 omp。

## 相关

- [安装与更新](install.md)：全部安装方式、自动更新设置与终端要求。
- [快速上手](quickstart.md)：安装 omp、登录，并完成第一个编程任务。
- [omp 如何工作](how-it-works.md)：一页讲清完整心智模型。
- [从其他智能体迁移](coming-from.md)：omp 会从 Claude Code、Codex、OpenCode 和 pi 读取什么。
