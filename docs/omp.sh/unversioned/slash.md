---
source_url: https://omp.sh/docs/slash
source_hash: sha256:2d8e4478b23810fa997285e1547548f87bbdbbbeedf7d42b04dde57c734926a9
translated_at: 2026-12-03T11:01:24+08:00
translation_version: 1
---

# 斜杠命令

> 为某件事找到会话内的命令，以及该输入的确切形式。

斜杠命令控制正在运行的会话：切换模型、压缩上下文、启动模式、共享对话记录。它们有别于 [CLI](cli.md)——后者是你在 shell 里、会话之前或之外运行的。

在提示词里输入 `/` 打开命令菜单。继续输入即可过滤，按 `Tab` 补全，按 `Enter` 运行。

```text
/rename investigate checkout timeout
/compact focus on the failing test
/mcp test github
```

下表中，`[value]` 是可选的，`<value>` 是必需的，`a|b` 表示二选一。输入命令和一个空格，即可在菜单里看到它的子命令。`/hotkeys` 列出键盘快捷键；没有 `/help` 命令。

## 会话

| 命令 | 作用 |
|---|---|
| `/new` | 开始新会话。当前会话保持已保存。 |
| `/resume [session-id\|@claude\|@codex]` | 切换到另一个会话。不带参数时打开选择器。`@claude` 和 `@codex` 从那些工具导入会话。 |
| `/rename [title]` | 重命名会话。不给标题则生成一个。 |
| `/pin [session-id]` | 把会话固定到续接列表顶部，或取消固定。 |
| `/unpin [session-id]` | 取消固定会话。 |
| `/delete` | 删除当前会话并开始新会话。 |
| `/session info` | 显示会话详情与统计。 |
| `/session delete` | 删除当前会话并回到选择器。 |
| `/session pin [account]` | 为本会话的当前 provider 使用某个已存账号。 |
| `/move [path]` | 把会话移到另一个目录。 |
| `/wt [branch]` | 把会话移进新的 git 工作区，含未提交改动。别名：`/worktree`。 |
| `/add-dir <path>` | 给会话添加第二个工作区目录。 |
| `/remove-dir <path>` | 移除已添加的工作区目录。 |
| `/dirs` | 列出会话的工作区目录。 |
| `/restart` | 用相同启动参数重启 omp，并续接本会话及其运行中的子代理。 |
| `/exit`、`/quit` | 退出 omp。`/q` 是 `/quit` 的别名。 |

见[会话](sessions.md)。

## 历史与分支

| 命令 | 作用 |
|---|---|
| `/tree` | 打开会话树并切换到另一个分支。 |
| `/branch` | 在新会话里回退到更早的消息，当前会话保持不变。别名：`/rewind`。 |
| `/fork` | 把本会话复制成新会话。 |
| `/fork pane\|window\|tab` | 在新终端窗格或窗口里打开分叉。 |
| `/retry` | 重试上一个失败的轮次。 |

见[会话树](session-tree.md)。

## 上下文与记忆

| 命令 | 作用 |
| --- | --- |
| `/context` | 显示什么在占用上下文窗口。 |
| `/compact [focus]` | 摘要较早历史以释放上下文。可选文本告诉摘要保留什么。 |
| `/compact soft\|remote\|snapcompact\|handoff [focus]` | 用指定方法压缩。`snapcompact` 不接受 focus 文本。 |
| `/handoff [focus]` | 在后台写一份交接摘要并压缩。与 `/compact handoff` 相同。 |
| `/shake [elide\|images\|thinking]` | 不摘要直接丢掉重型内容：工具结果和大块（默认）、图片或思考块。 |
| `/clear` | 清空对话上下文但保留会话。 |
| `/fresh` | 重置与 provider 的连接状态。对话记录不变。 |
| `/extended-context [on\|off\|status]` | 开关更大的上下文窗口。 |
| `/memory view` | 显示当前加入会话的记忆文本。裸 `/memory` 相同。 |
| `/memory stats`、`/memory diagnose` | 显示记忆统计或运行诊断。 |
| `/memory queue`、`/memory sync` | 显示等待合并的记忆更新，或立刻合并。 |
| `/memory clear` | 删除已存记忆。别名：`/memory reset`。 |
| `/memory enqueue` | 安排记忆维护。别名：`/memory rebuild`。 |
| `/memory mm list\|show\|refresh\|history\|seed\|delete\|reload` | 管理 Hindsight 记忆后端上的心智模型。 |
| `/local [name]` | 在编辑器里打开会话的某个 `local://` 暂存文件。不给名字则从列表挑。 |

见[上下文与压缩](context.md)和[记忆](memory.md)。

## 模型、速度与账号

| 命令 | 作用 |
|---|---|
| `/model` | 打开模型选择器并把模型分配到角色。别名：`/models`。 |
| `/switch [model]` | 仅为本会话切换模型。接受宽松名称、`provider/id`、`@role` 和 `:level` 后缀。 |
| `/effort [level]` | 为本会话设置思考级别：`off`、`minimal`、`low`、`medium`、`high`、`xhigh`、`max` 或 `auto`。 |
| `/modelpreset` | 挑一个已保存的模型预设切换过去。`/modelpreset list` 打印它们。 |
| `/modelpreset save\|switch\|delete <name>` | 把当前角色模型和思考级别保存为预设、应用一个或删除一个。 |
| `/fast [on\|off]` | 切换快速服务（priority 层级）。 |
| `/ultrafast [on\|off]` | 在受支持的 OpenAI 系列模型上切换 Ultrafast 服务。 |
| `/slow [on\|off\|status]` | 切换慢速模式：OpenAI 和 Google 模型上走 flex 层级；Anthropic 上在会话限额后以低优先级继续工作。 |
| `/usage` | 显示 provider 用量与限额。 |
| `/usage reset [target]` | 消耗一次已存的限流重置。不给目标则挑一个账号。 |
| `/login [provider]` | 登录 provider。手动登录期间，把重定向 URL 作为参数粘贴。 |
| `/logout [provider]` | 登出 provider。 |
| `/setup` | 打开登录与网页搜索的 provider 设置。别名：`/providers`。 |

见[模型与角色](roles.md)、[速度、用量与成本](usage.md)和 [Provider](providers.md)。

## 模式与自主性

| 命令 | 作用 |
|---|---|
| `/plan [prompt]` | 切换计划模式：omp 先规划，改动任何东西之前等你批准。 |
| `/plan-review` | 为最新计划重新打开审查。仅计划模式。 |
| `/goal [objective]` | 切换目标模式：omp 持续朝一个目标推进。 |
| `/goal set <objective>` | 设置或替换目标。 |
| `/goal show\|pause\|resume\|drop` | 查看、暂停、恢复或移除目标。 |
| `/goal budget <N\|off>` | 改变或移除目标的 token 预算。 |
| `/guided-goal [rough objective]` | 让 omp 采访你，然后建立目标模式。 |
| `/loop [count\|duration] [--while\|--until '<cmd>'] [prompt]` | 切换循环模式：你的下一条提示词会在每一轮后再次发送。用次数或时长限制它，或用 shell 命令把关。再运行 `/loop` 关闭它。 |
| `/autoresearch [goal\|off\|clear]` | 切换 autoresearch：omp 跑基准、改代码、再测量，循环进行。 |
| `/ratchet [flow and goal]` | 为模型驱动的流程建立或复用评测，然后无人值守地针对它改进该流程。 |
| `/prewalk [into]` | 布置 prewalk：在当前模型上规划，然后在第一次编辑时切到更快的模型。`into` 指定切换到的模型。 |
| `/prewalk restart [from] [into]` | 回到规划模型并重新布置切换。 |
| `/prewalk off` | 取消待执行的切换。 |
| `/vibe [prompt]` | 切换 vibe 模式：会话指挥常驻工作进程会话。 |
| `/advisor [on\|off\|status]` | 切换 advisor，即审查每一轮的第二个模型。 |
| `/advisor configure` | 打开 advisor 配置编辑器。 |
| `/advisor dump [raw]` | 把 advisor 的对话记录复制到剪贴板。 |

见[计划模式](plan.md)、[目标与循环](goal.md)、[Prewalk](prewalk.md)、[Vibe 模式](vibe.md)和 [Advisor](advisor.md)。

## 引导一个轮次

| 命令 | 作用 |
|---|---|
| `/queue <message>` | 在当前轮次结束后发送一条消息。 |
| `/schedule <when> <prompt>` | 稍后发送提示词。`when` 是时长（`2h30m`）、时钟时间（`14:05`），或 `reset` 表示你的用量限额重置时。 |
| `/schedule list` | 列出已安排的提示词。裸 `/schedule` 相同。 |
| `/schedule cancel <id>\|all` | 取消已安排的提示词。 |
| `/btw [question]` | 提一个侧问而不打断主工作。不带问题则浏览早先的侧问。 |
| `/tan <work>` | 为旁支工作启动一个完整的后台智能体。 |
| `/force <tool-name> [prompt]` | 让下一轮使用特定工具。`/force:<tool-name>` 也有效。 |
| `/pause` | 冻结主智能体、子代理和 advisor，直到你恢复。 |

见[使用 omp](using.md)。

## 子代理、任务与待办

| 命令 | 作用 |
|---|---|
| `/hub` | 打开智能体中心：运行中和已结束的子代理。别名：`/subagents`。 |
| `/agents` | 打开智能体设置：按智能体的模型、prewalk 和 advisor。 |
| `/jobs` | 显示后台任务。`/jobs full` 显示完整命令行。 |
| `/jobs kill <id>\|all` | 取消一个后台任务。 |
| `/todo` | 显示 omp 的待办列表。 |
| `/todo edit` | 在编辑器里以 Markdown 编辑列表。 |
| `/todo append [phase] <task>` | 添加任务。 |
| `/todo start <task>` | 把任务标为进行中。 |
| `/todo done\|drop\|rm [task\|phase]` | 完成、放弃或移除一个任务、一个阶段或全部。 |
| `/todo copy` | 以 Markdown 复制列表。 |
| `/todo export\|import [path]` | 把列表写入 Markdown 文件，或用它替换列表。默认：`TODO.md`。 |
| `/todo expand\|collapse` | 在屏幕列表里显示每个任务，或显示简短预览。 |

见[子代理](subagents.md)。

## 代码、git 与审查

| 命令 | 作用 |
|---|---|
| `/commit [instructions]` | 只提交本会话及其子代理做过的改动。 |
| `/git [revision]` | 打开 git 视图：diff、暂存和提交框。 |
| `/review` | 对本地改动、某个提交或 pull request 启动代码审查。 |
| `/annotate [last\|session\|code-review]` | 给最新回复、本会话的某条消息或某个 diff 加笔记并发回给 omp。文件路径或引号文本也可作为目标。 |
| `/green` | 发送一条提示词，让 omp 反复处理 CI 失败直到分支全绿。 |
| `/cleanse [request] [--all]` | 找出项目诊断（例如类型错误），并用并行子代理修复。 |
| `/init` | 让 omp 探索仓库并为它写一份 `AGENTS.md`。 |
| `/security <subcommand>` | 规划、运行和查看安全扫描。 |
| `/omfg <complaint>` | 把关于反复行为的抱怨变成一条阻止它的流规则。 |

见[提交与 git](commit.md)、[代码审查](review.md)、[GitHub 与 GitLab](github.md)、[安全扫描](security.md)和[流规则](ttsr.md)。

`/security` 子命令：`plan`、`scan`、`status`、`cancel`、`scans`、`show`、`import`、`export`、`validate`、`compare` 和 `disposition`。

## 工具与能力

| 命令 | 作用 |
|---|---|
| `/tools` | 显示 omp 现在能用的工具。 |
| `/browser [headless\|visible]` | 在无头与可见之间切换浏览器。 |
| `/computer [on\|off]` | 为本会话打开或关闭桌面控制。 |
| `/live` | 启动实时语音模式。再运行一次停止。 |
| `/skills search <query>` | 搜索技能注册表。 |
| `/skills install <spec>... [--global]` | 从注册表安装技能。 |
| `/skills installed`、`/skills update [spec]...` | 列出或更新已安装的注册表技能。 |
| `/skills learned`、`/skills forget <name>` | 查看 omp 自己学到的技能，或删除一个。 |
| `/skillful [on\|off\|status]` | 为本会话开关系统提示词里的技能清单。 |
| `/forget-approvals` | 忘掉 **Ask and remember** 审批模式记录的每个文件和文件夹批准。 |
| `/ssh add <name> --host <host>` | 保存 SSH 主机。也接受 `--user`、`--port`、`--key` 和 `--scope project\|user`。 |
| `/ssh list`、`/ssh remove <name>` | 列出或移除已保存的主机。 |

见[内置工具](tools.md)、[Web 与浏览器](web.md)、[桌面控制](computer.md)、[语音](voice.md)、[技能](skills.md)和[工具审批](approvals.md)。

## MCP 服务器

| 命令 | 作用 |
|---|---|
| `/mcp list` | 列出已配置的服务器。 |
| `/mcp add <name> [--scope project\|user] [--url <url>] [-- <command...>]` | 添加服务器。不带参数则打开设置向导。 |
| `/mcp remove <name> [--scope project\|user]` | 移除服务器。 |
| `/mcp test <name>` | 测试与服务器的连接。 |
| `/mcp enable <name>`、`/mcp disable <name>` | 打开或关闭服务器。 |
| `/mcp reconnect <name>` | 重连一个服务器。 |
| `/mcp reload` | 重新加载所有服务器及其工具。 |
| `/mcp reauth <name>`、`/mcp unauth <name>` | 重新登录服务器，或移除其登录。 |
| `/mcp resources`、`/mcp prompts` | 列出已连接服务器的资源或提示词。 |
| `/mcp notifications` | 显示通知支持与订阅。 |

见 [MCP 服务器](mcp.md)。

## 复制、导出与分享

| 命令 | 作用 |
|---|---|
| `/copy` | 从对话里挑文本或代码复制。 |
| `/copy code\|cmd\|link\|local` | 复制最后一个代码块、最后一条命令、最后一个链接，或会话暂存文件夹的路径。 |
| `/open` | 在浏览器里打开对话里最后一个链接。 |
| `/export [--themes] [path]` | 把会话导出为 HTML 文件。 |
| `/dump` | 把对话记录复制到剪贴板。 |
| `/dump all` | 写出一个 zip，含对话记录、模型请求以及每个子代理一个文件。 |
| `/dump anon` | 写出会话的脱敏 zip，供缺陷报告使用。 |
| `/share` | 通过加密链接共享会话。 |
| `/collab [start] [relay-url]` | 实时共享本会话，让他人加入并提示。 |
| `/collab view` | 共享只读链接。 |
| `/collab status\|list\|stop` | 显示链接与参与者、列出本机正在共享的会话，或停止共享。 |
| `/join <link>` | 加入共享会话。 |
| `/leave` | 离开共享会话。 |
| `/record` | 开始或停止把屏幕录到文件，之后可用 `omp play` 回放。 |

见[会话](sessions.md)和[协作与推流](collab.md)。

## 设置、插件与诊断

| 命令 | 作用 |
|---|---|
| `/settings` | 打开设置菜单。 |
| `/hotkeys` | 显示键盘快捷键，含你的重新映射。 |
| `/extensions` | 打开扩展控制中心：加载了什么、来自哪里，以及开关。别名：`/status`。 |
| `/plugins [list]` | 列出已安装插件。别名：`/plugin`。 |
| `/plugins enable\|disable <plugin>` | 打开或关闭已安装插件。 |
| `/marketplace` | 浏览并安装市场插件。 |
| `/marketplace add <source>`、`/marketplace remove <name>` | 添加或移除市场。 |
| `/marketplace list`、`/marketplace update [name]` | 列出市场或刷新其目录。 |
| `/marketplace discover [marketplace]` | 列出可用插件。 |
| `/marketplace install [--force] [name@marketplace]` | 安装插件。 |
| `/marketplace installed` | 列出已安装的市场插件。 |
| `/marketplace uninstall\|upgrade [name@marketplace]` | 移除或升级插件。 |
| `/reload-plugins` | 重新加载插件的技能、命令、智能体和 MCP 服务器。扩展钩子和工具需要重启。 |
| `/stats [--port <port>] [--host <host>]` | 打开本地用量仪表板。 |
| `/trace` | 在用量仪表板里打开本会话的追踪。 |
| `/changelog` | 显示最近的变化。`/changelog full` 显示全部；`/changelog last [N]` 显示最近 N 个版本。 |
| `/debug` | 打开调试菜单：日志、系统信息、终端测试和报告包。 |

见[设置](settings.md)、[插件与市场](plugins.md)和[故障排查](troubleshooting.md)。

## 你添加的命令

命令菜单还会列出不随 omp 分发的命令：

| 种类 | 形式 | 来自哪里 |
|---|---|---|
| 技能 | `/skill:<name> [arguments]` | 每个已加载技能（技能命令开启时）。见[技能](skills.md)。 |
| 提示词模板 | `/<filename>` | `commands/` 文件夹里的 Markdown 文件。见[提示词模板与关键词](prompt-templates.md)。 |
| MCP 提示词 | `/<server>:<prompt>` | 已连接 MCP 服务器发布的提示词。见 [MCP 服务器](mcp.md)。 |
| 扩展命令 | `/<name>` | 扩展和插件。见[扩展 omp 的方式](extend.md)。 |

内置名字是保留的。`/review`、`/green`、`/annotate` 和 `/init` 随 omp 分发但属于普通命令，所以你自己同名的命令会替换它们。

## 输入命令的快捷方式

| 设置项 | 默认值 | 作用 |
|---|---|---|
| `input.bareExitOnEmptySession` | `true` | 在第一条消息之前恰好输入 `exit`、`quit` 或 `q` 即退出 omp。 |
| `input.bareSlashCommands` | `false` | 输入不带 `/` 的命令名，例如 `model` 或 `compact`，即运行该命令。 |

## 会话被共享时

共享会话里的访客只能运行 `/dump`、`/export`、`/copy`、`/open`、`/hotkeys`、`/settings`、`/leave`、`/collab`、`/exit` 和 `/quit`。其他每条命令都属于主机。

## 相关

- [CLI 参考](cli.md)：你从 shell 运行的命令与参数
- [快捷键](keybindings.md)：同样动作的快捷键
- [提示词模板与关键词](prompt-templates.md)：写你自己的斜杠命令
- [使用 omp](using.md)：提示词和对话记录如何工作
