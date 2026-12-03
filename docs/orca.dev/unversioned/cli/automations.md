---
source_url: https://orca.dev/docs/cli/automations
source_hash: sha256:70ad99d7580b7d112243c04fff0c49a8246de828814e398800f6dedffd7382b0
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# 定时自动化

Orca 自动化按计划从 CLI 运行一段提示词，让周期性的分诊、审查和维护任务无需你手动打开工作区就能开始。读完本页，你会创建一个禁用的自动化、查看它，并在准备好时运行它。

## 创建第一个安全的自动化

调提示词和目标时，先用 `--disabled`：

```
orca automations create \
  --name "Weekday triage" \
  --trigger weekdays \
  --time 09:00 \
  --prompt "Triage new issues and summarize blockers" \
  --provider codex \
  --repo my-repo \
  --disabled \
  --json
```

`--trigger` 接受 `hourly`、`daily`、`weekdays` 和 `weekly` 这类预设，也接受 cron 表达式或 RRULE 字符串。当计划应跟随某个具体的 IANA 时区而不是运行时默认时，使用 `--timezone <tz>`。没有预设标签的多日规则（例如周二 / 周四 / 周六）会显示其存储的计划，而不是 **Invalid schedule**。

## 选择运行发生的地方

当每次运行都应在一个仓库里创建或选择工作时，使用 `--repo <selector>`。当自动化应在已有的 Orca 工作区或文件夹工作区内运行时，改用 `--workspace <selector>`：

```
orca automations create \
  --name "Nightly status" \
  --trigger "0 18 * * 1-5" \
  --prompt "Summarize today's changes" \
  --provider claude \
  --workspace active \
  --disabled
```

当你省略两个目标标志时，Orca 会尽可能从当前 shell 目录解析出所在的工区。

当计划运行发生在 Orca 服务器上的某个既有工作区时，对于那些启动后才读取输入的智能体（Aider、Goose、Amp 等），Orca 会在它们就绪后把自动化提示词键入进去，而不是让它们空等。而像 Claude 和 Codex 这种从命令行接收提示词的智能体从来不受影响。

## 运行前预检

当一次廉价的 shell 探测失败时跳过计划运行（非零退出会记录一次跳过的运行）：

```
orca automations create \
  --name "PR review" \
  --trigger hourly \
  --precheck "gh pr list --json number -q .[0].number" \
  --prompt "Review requested PRs" \
  --provider codex \
  --repo my-repo \
  --disabled \
  --json
```

## 项目宿主 / 配置目标

当自动化应在某个特定的项目宿主配置上运行、而不只是靠 `--repo` / `--workspace` 时：

```
orca automations create \
  --name "Remote triage" \
  --trigger daily \
  --time 09:00 \
  --prompt "Triage open issues" \
  --provider claude \
  --project <projectId> \
  --host <hostId> \
  --disabled \
  --json
```

当你已经有 setup id 时，使用 `--project-host-setup <id>`。可选的 `--source-context '<json>'` 会把任务 / provider 数据固定到某个宿主 / 账号上（编辑时传 `null` 可清除）。

## 跨主机管理自动化

桌面端的 **Automations** 页面会把本机和受支持的已连接 Orca 主机上的计划加载到一张表里。**Host** 列显示每条自动化存放在哪、在哪排程；用 **Filters → Host** 显示一台或多台主机，或回到 **All hosts**。

在桌面 UI 中创建自动化时，**Create on** 让你在选择项目之前先选择它的宿主。项目选择器随后会显示该目标上可用的项目。需要更新 Orca 服务器的已连接主机会保持可见但处于禁用状态，并给出 **Update server** 提示，而不是从选择器中消失。

## 漏跑宽限

```
orca automations edit <automationId> --missed-run-grace-minutes 30 --json
```

## 复用已有的自动化会话

对于以已有工作区为目标的自动化，当后续运行应在之前的自动化终端里继续、而不是每次都从空终端开始时，加上 `--reuse-session`：

```
orca automations create \
  --name "Inbox digest" \
  --trigger hourly \
  --prompt "Summarize unread mail" \
  --provider codex \
  --workspace active \
  --reuse-session \
  --disabled
```

用 `orca automations edit <automationId> --fresh-session --json` 把自动化切回每次运行都使用全新终端。

## 按运行的模型与 effort

每条自动化都可以在每次运行时传入额外的智能体参数，因此一条自动化可以使用不同的模型或 effort，而不改变宿主对其他自动化的默认值：

```
orca automations create \
  --name "Docs tidy" \
  --trigger daily \
  --prompt "Tidy the docs" \
  --provider claude \
  --extra-agent-args="--model opus --add-dir docs" \
  --disabled
```

在桌面自动化编辑器中，同一个字段是 **Advanced → Extra agent arguments**。每次全新运行时，Orca 都会从宿主为该智能体设置的默认 **Arguments** 出发，再追加额外参数；额外参数里的模型或 effort 选项会替换默认值。由于值以 `--` 开头，请用 `=` 传参。

对 Claude、Codex、CodeBuddy、Cursor、Grok 和 OMP，额外参数只接受模型和 effort 选项，以及 Claude 的 `--add-dir`。权限、配置、提示词和会话选项会被拒绝。它们要求每次运行都使用全新会话，因此不能与 `--reuse-session` 组合；用 `orca automations edit <automationId> --extra-agent-args=` 清除它们。

## 审阅并启用

在启用之前先列出并查看自动化：

```
orca automations list --json
orca automations show <automationId> --json
orca automations edit <automationId> --enabled --json
```

在桌面自动化列表中，当计划很多时，用搜索框按 **name**、**project** 或 **prompt** 文本筛选。位于 SSH 主机上的外部自动化即使该主机断开，也仍会显示为可管理的任务（包括删除）——仅为了移除一条计划并不需要活动的 SSH 会话。

用 **Filters** 按 **Host**、**Enabled** 或 **Paused** 状态、上次运行结果（**Failed**、**Succeeded** 或 **Never ran**），或一个 / 多个 **Agents** 收窄列表。列表很长时可以在智能体子菜单里搜索；活动筛选会以可移除的胶囊显示在表格上方。表格会显示每条自动化的宿主、上次运行结果和相对时间。点击 **Name** 或 **Last run** 列可以排序；名称按字母排序，而上次运行默认最新优先。

自动化列表打开时，在搜索框中输入并按 **ArrowUp** 或 **ArrowDown**，可以在可见的匹配行中移动选中项。列表会让选中的行保持可见；修改或正在组合的输入保持正常的光标行为。

键盘导航也适用于自动化详情：按 **Enter** 打开选中的自动化或运行，**ArrowUp** / **ArrowDown** 在运行历史中移动，**ArrowLeft** / **ArrowRight** 在 Overview 和 Runs 之间切换，**Escape** 从详情视图返回列表。在单次运行页面上，用更旧 / 更新的运行箭头或 **J** / **K** 在运行之间移动。

用 `edit` 修改名称、提示词、provider、目标、计划或启用状态。`remove` 删除自动化和它的运行历史。

## 按需运行

创建自动化之后，手动触发一次，以便在等待下一个计划时间之前检查提示词和目标：

```
orca automations run <automationId> --json
orca automations runs --id <automationId> --json
```

如果某次运行在打开工作区或重连到目标之前就失败了，在 Orca 中打开那次运行并点击 **Rerun**，为同一自动化排队一次新的手动运行。

## 下一步

- [Orca CLI 概览](overview.md) —— 了解 CLI 其余的界面：工作区、终端和浏览器控制。
- [技能注册表与 MCP](skills.md) —— 安装 Orca CLI 技能，让智能体可以调用同样的命令。
