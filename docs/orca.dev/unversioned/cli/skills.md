---
source_url: https://orca.dev/docs/cli/skills
source_hash: sha256:510575f172a3b544042f5a85d39d3c7bbdb56fe6b57fdb914fe998f269358471
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# Orca 技能注册表与 MCP

用 npx skills add 安装 Orca 智能体技能。混合桩保持轻薄；`orca skills get` 提供与版本匹配的指南。Orca 可以在后台更新技能。

Orca 提供**技能**，由智能体安装到它们的技能目录中。公开的安装包是**混合发现桩**：简短的 `SKILL.md` 文件，告诉智能体*何时*应该接入 Orca，以及如何从正在运行的 CLI 加载完整指南。命令参数保存在二进制里，因此不会与应用版本产生偏差。

## 可安装的 Orca 技能

用公开的 Orca 仓库和技能名执行 `npx skills add`。默认的智能体配置通常安装 `orca-cli`、`computer-use` 和 `orchestration`。

| 技能 | 安装 | 用途 |
| --- | --- | --- |
| [`orca-cli`](#orca-cli) | `npx skills add https://github.com/stablyai/orca --skill orca-cli --global` | 工作区、终端、文件、自动化、内嵌浏览器。 |
| [`orchestration`](#orchestration) | `npx skills add https://github.com/stablyai/orca --skill orchestration --global` | 多智能体 Run、任务、受监督工作进程、消息、决策门。 |
| [`computer-use`](#computer-use) | `npx skills add https://github.com/stablyai/orca --skill computer-use --global` | 通过无障碍树和安全 UI 动作操作桌面应用。 |
| [`orca-linear`](#orca-linear) | `npx skills add https://github.com/stablyai/orca --skill orca-linear --global` | 通过 `orca linear` 读写 Linear 工单。 |
| [`orca-emulator`](#orca-emulator) | `npx skills add https://github.com/stablyai/orca --skill orca-emulator --global` | 控制 iOS Simulator。 |
| [`orca-emulator-android`](#orca-emulator-android) | `npx skills add https://github.com/stablyai/orca --skill orca-emulator-android --global` | 通过 adb 操作 Android 模拟器 / 设备。 |
| [`orca-per-workspace-env`](#orca-per-workspace-env) | `npx skills add https://github.com/stablyai/orca --skill orca-per-workspace-env --global` | 按工作区环境配方（`orca.yaml`）。 |

## 混合桩与实时指南

执行 `npx skills add` 之后，智能体会看到一个简短桩，内容要求：

1. 解析本会话的 CLI 可执行文件（`ORCA_CLI_COMMAND`、`orca-dev`、Linux 上的 `orca-ide`，否则 `orca`）。
2. 加载完整指南：`orca skills get <topic>`（长指南用 `--full`）。
3. 优先使用 `--json`，不要凭记忆臆造参数。

```
orca skills list
orca skills get orca-cli
orca skills get orchestration --full
orca skills get orca-linear --json
```

当智能体需要确定性的输出用于自动化时，加上 `--json`。`skills show` 是 `skills get` 的别名。

## 保持技能最新

当 Orca 发布的技能包比全局安装的更新时，应用可以：

- 显示**有更新可用**的提示（当某个副本在更新器无法安全改写的位置过期时，显示 **Needs attention**）。
- 打开 **Update skills**——列出各处安装位置与跳过原因，然后以无界面方式运行 **`npx --yes skills update <names> --global -y`**（不打开内嵌终端）。
- 让运行留在**后台**：关闭对话框不会取消它。状态栏区段显示进度（运行中转圈、短暂的成功对勾、失败时持续显示直到你处理）。点击该区段可以重新打开对话框。
- 在 **Settings → Agents** 上呈现已安装技能的新鲜度（全局安装栏），需要复核的行还带 **Details**。

手动等价命令（桌面端 Settings 仍显示同样的 `npx` 形式）：

```
npx skills update orca-cli orchestration computer-use --global
```

在没有 Settings UI 的无头宿主上（SSH、容器、CI、`orca serve`），使用本地 CLI 包装命令——它们解析同样的 `npx` 命令、附加非交互参数，并且**不**需要正在运行的 Orca 运行时：

```
orca skills install                                      # list installable names
orca skills install --skill orca-cli --skill orchestration
orca skills install --skill orca-cli --agent claude-code,codex
orca skills install --all --dry-run
orca skills update --all
orca skills update --skill orca-cli --dry-run
```

- 默认作用域是**全局**（`--global`）；只装到当前项目时传 `--local`。
- `install` 面向 Orca 在宿主上检测到的智能体（外加共享的 `.agents/skills` 目录）。用 `--agent <name>[,<name>…]` 或 `--agent universal` 覆盖；如果没有检测到任何智能体，则必须提供 `--agent`。
- `update` 只刷新已经安装的技能。
- `--dry-run` 打印解析后的命令；`--json` 只在与列表或 `--dry-run` 一起时有效。

当 Orca 提供应用内更新器时优先使用它，这样应用扫描过的那些全局安装位置会被改写。标记为 **Skipped** 的行会说明该技能为何无法自动更新（例如缺少源注册）——修复该安装位置后重新检查。

## 从 Skills 页面安装与删除

当应用内安装要求选择工作区目标时，可以按工作区名称或类型（**worktree** / **folder**）在选择器中搜索。智能体选择器把 Orca 始终包含的目录与你可选的其他智能体目录分开，让你在继续之前核验确切的安装目标。

要移除扫描到的技能，打开它的动作菜单并选择 **Delete…**。要删除多个，打开页面的 **More actions** 菜单，选择 **Delete skills…**，再选中符合条件的结果。在你确认之前，Orca 会解释某个副本为何无法删除——例如它是随附的、由插件管理的、只读的，或位于可移除技能目录之外。这与 **Manage installs** 不同，后者管理从分享链接安装的副本。

## 在主机之间分享私有技能

打开 **Skills → Share skills**，把一个技能或一组技能发布在一个不可列出、可撤销的链接后面。发布需要你的 Orca 账号。发布前请检查包含的文件、脚本、可执行文件、摘要和可选的发布说明；每个已发布版本都是不可变的，所以之后的本地编辑不会悄悄改变接收者安装的内容。

任何持有有效链接的人无需登录就能查看并安装共享技能，请把链接当作凭据对待。接收者核对确切的版本，选择全部或其中一部分技能，然后在本机、已配对 Orca 运行时、WSL 或 SSH 主机上选择全局或工作区作用域。已被修改的现有技能默认 **Keep local**。用 **Skills → Manage installs** 更新、回滚或移除 Orca 安装的副本，用 **Settings → Share Skills** 复制或撤销你的活动链接。撤销链接会阻止未来的访问，但不会移除已经安装的副本。

在你启用单独的、默认关闭的 **Settings → Share Skills → Allow agents and the Orca CLI to publish skill links** 权限后，智能体可以从 CLI 发布一个显式命名的集合：

```
orca skills installed --json
orca skills share --skill frontend --skill testing --bundle-name "Team Toolkit" --json
```

`skills installed` 返回安全的选择器而不暴露本地路径。`skills share` 接受确切的发现 ID 或无歧义的名称；不接受任意路径或 `--all`。

## orca-cli

```
npx skills add https://github.com/stablyai/orca --skill orca-cli --global
```

安装后，用 `orca skills get orca-cli` 加载与版本匹配的命令指南。参见 [Orca CLI](overview.md)。

## orchestration

```
npx skills add https://github.com/stablyai/orca --skill orchestration --global
```

当智能体需要通过 Run、任务、受监督工作进程和决策门来协调其他智能体时使用。参见 [编排](orchestration.md)。在改动编排状态之前，务必先加载 `orca skills get orchestration --full`——旧的 `orchestration run` 命令已退役。

## computer-use

```
npx skills add https://github.com/stablyai/orca --skill computer-use --global
```

当智能体需要检查和操作本地桌面应用窗口时使用。参见 [计算机操作](computer-use.md)。

## orca-linear

```
npx skills add https://github.com/stablyai/orca --skill orca-linear --global
```

智能体在修改工单之前应加载 `orca skills get orca-linear`。涵盖 `issue --full`、`save-issue`、`list-issues`、关联项、完成时的附加 + 评论流程，以及不可信工单规则。已有的 `linear-tickets` 安装仍然可用。参见 [CLI 参考 → Linear](reference.md#linear)。

## orca-emulator

```
npx skills add https://github.com/stablyai/orca --skill orca-emulator --global
```

当智能体应在 Orca 内部通过 `orca emulator` 命令控制 iOS Simulator 时使用。

## orca-emulator-android

```
npx skills add https://github.com/stablyai/orca --skill orca-emulator-android --global
```

用于通过 adb 连接的 Android AVD / 设备：列出 / 启动、点击 / 滑动 / 输入、硬件按键、安装 / 启动、权限、无障碍树、logcat。用 `orca skills get orca-emulator-android` 加载细节。

## orca-per-workspace-env

```
npx skills add https://github.com/stablyai/orca --skill orca-per-workspace-env --global
```

在配置或调试 `orca.yaml` 中按工作区环境配方时使用。参见 [运行 Orca 的几种方式](../ways-to-run.md#4-云-vm按工作区环境)。

## 发现来源

Orca 的技能 UI 会扫描 Claude、Codex、Agent Skills 和 **OMP**（`~/.omp/agent/skills`）的已安装技能主目录，所以放在那里的技能无需手动符号链接就会显示。

## 添加你自己的技能

任何带有 `skills/<name>/SKILL.md` 文件的仓库都可以通过 `npx skills add` 安装。让你的智能体指向内部仓库，给它公司特有的能力。

## MCP 服务器

Model Context Protocol（MCP）服务器向兼容的智能体暴露外部工具。在 [Settings → MCP servers](../agents/mcp-servers.md) 下添加和管理服务器；这些工具会出现在兼容的智能体中。
