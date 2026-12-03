---
source_url: https://orca.dev/docs/cli/reference
source_hash: sha256:fcac70ec04a0a9bcb2a46f2040683f04dc3fc6d82a35e006ee34e9e30558a826
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# Orca CLI 参考

从 shell 驱动 Orca 的命令、选择器和智能体友好模式。

`orca` CLI 与正在运行的 Orca 运行时通信。当 shell 脚本或智能体需要查看工作区、启动终端、打开文件、自动化内置浏览器，或把进度回报进 Orca 时，就用它。

## 验证运行时

在 [Settings -> Experimental -> CLI](../settings.md) 下注册 CLI，然后检查它能否连到 Orca：

```
command -v orca
orca status --json
```

如果 Orca 还没在运行：

```
orca open --json
orca status --json
```

当另一个工具要解析结果时使用 `--json`。人类可读的输出用于在终端里快速检查。

## 选择器

大多数命令接受选择器，而不必传冗长的 ID：

```
orca repo show --repo id:<repoId> --json
orca worktree show --worktree active --json
orca worktree show --worktree path:/abs/path/to/worktree --json
orca worktree show --worktree branch:feature-name --json
orca worktree show --worktree issue:123 --json
```

`active` 和 `current` 会从 shell 的当前目录或终端上下文解析出所在的 Orca 托管工作区。在可能于目标工作区之外运行的脚本中，请使用显式选择器。对于远程运行时，优先使用完整的服务器端选择器，例如 `id:<repoId>::<absolute-worktree-path>` 或 `path:<absolute-server-path>`，因为本地 shell 的当前目录在运行时宿主上可能并不存在。

## 选择主机

列出当前 Orca 宿主能定位的每台机器，以及每一台的对应选择器：

```
orca host list --json
```

结果包括本机、它注册的 [SSH 目标](../ssh.md) 和已配对的[远程 Orca 服务器](../remote-servers.md)。本机用 `--host local`，SSH 目标用 `--host ssh:<target-id>`，已配对服务器用 `--environment <server-name>`。SSH 标签和已配对服务器名在唯一时也能解析；名称冲突时请使用 `host list` 给出的 ID。如果你把机器名放到了错误的选择器上，Orca 会报告匹配的机器以及应当改用的参数，而不是返回空结果。

## 运行时命令

```
orca open --json
orca status --json
orca serve --port 6768 --pairing-address 100.64.1.20 --json
orca serve --supervise --json
orca serve service install --port 6768 --dry-run
orca serve service status --json
orca serve service uninstall --json
orca serve restore resume --json
```

`orca serve` 在前台启动运行时服务器，不打开桌面窗口。用于[远程 Orca 服务器](../remote-servers.md)或无头环境，用 `Ctrl-C` 停止它。

`orca serve --supervise` 面向服务管理器：服务器在停止时会以逐渐延长的延迟自我重启而不是退出，在更新替换应用期间等待，并在反复失败后放弃。`orca serve service install` 会为该 profile 写入按用户的 LaunchAgent（macOS）或 systemd user unit（Linux），运行 `orca serve --supervise --no-pairing`；`orca serve service status` 报告它是否在运行，`orca serve service uninstall` 停止并移除它。`orca serve restore resume` 清除对自动终端恢复的暂停，并列出旧客户端请求过的恢复。这些在 Windows 上都还不可用，且 service 和 supervisor 命令需要机器上安装了 Orca 应用。参见 [远程 Orca 服务器 → 把 `orca serve` 作为服务](../remote-servers.md#把-orca-serve-作为服务)。

## 仓库

```
orca repo list --json
orca repo add --path /abs/path/to/repo --json
orca repo show --repo id:<repoId> --json
orca repo set-base-ref --repo id:<repoId> --ref origin/main --json
orca repo search-refs --repo id:<repoId> --query main --limit 10 --json
```

在大量创建工作区之前先设置仓库的基础 ref，让新任务默认从正确的位置分支出来。

## 会话搜索

从 shell 搜索已索引的智能体记录：

```
orca search --query "rate limit" --scope conversation --limit 20 --json
orca search --query "migration" --agent codex --since 30d --sort recent --json
orca search --index-status --json
```

用 `--scope conversation|all` 选择对话匹配或全部已索引文本。`--fresh` 在搜索前刷新索引；`--limit`、`--cursor`、`--agent`、`--path`、`--since` 和 `--sort` 用于收窄或分页结果。`--index-status` 只报告索引状态而不执行查询。当已连接的电脑和已配对的服务器授予了访问权限时，结果可以包含那些宿主上的会话。

## 工作区

```
orca worktree list --repo id:<repoId> --json
orca worktree ps --json
orca worktree current --json
orca worktree show --worktree active --json
orca worktree create --repo id:<repoId> --name fix-login --json
orca worktree create --name child-task --agent codex --prompt "Investigate the flaky login test" --json
orca worktree set --worktree active --comment "reproduced failure; testing token refresh fix" --json
orca worktree set --worktree active --workspace-status in-review --unread --json
orca worktree rm --worktree id:<worktreeId> --force --json
```

用 `orca worktree create` 的 `--branch <branch>` 指定新工作区的 Git 分支，不使用配置的前缀。名称冲突时 Orca 可能添加数字后缀；`--name` 仍然命名该工作区。

当 `worktree create` 在某个 Orca 托管的工作区内运行时，Orca 能在推断出关系时把新工作区记录为子工作区。传 `--parent-worktree active` 显式指定，或在新的工作独立时传 `--no-parent`。

`worktree set --unread` 会在侧边栏的工作区上放置未读圆点，与智能体完成时 Orca 显示的那个相同；`--read` 清除它。

智能体启动标志：

```
orca worktree create --name review-api --agent claude --setup run --json
orca worktree create --name quick-check --agent codex --prompt "Summarize the diff" --setup skip --json
orca worktree create --name hidden-setup --setup inherit --json
```

`--agent` 在第一个终端里启动选中的智能体。`--prompt` 把初始工作直接发给那个智能体，包括运行在终端里的智能体。`--setup run|skip|inherit` 控制仓库配置钩子；`inherit` 遵循仓库策略。

用工作区上已保存的元数据关联 issue 和审查：

```
orca worktree create --repo id:<repoId> --name review-task --pr 123 --json
orca worktree create --repo id:<repoId> --name gitlab-task --gitlab-issue 42 --gitlab-mr 77 --json
orca worktree set --worktree active --gitlab-issue '#42' --gitlab-mr '!77' --json
orca worktree set --worktree active --pr null --gitlab-mr null --json
```

`--pr` 是 GitHub 拉取请求编号。`--gitlab-issue` 接受 issue 编号或 `#42`；`--gitlab-mr` 接受合并请求编号或 `!77`。GitLab 标志还接受 HTTP(S) issue 或合并请求 URL——包括自托管实例和嵌套分组——只要该 URL 的主机和项目与工作区保存的 GitLab 来源上下文或仓库的 remote 一致。省略某个标志会让它的链接保持不变；在 `set` 上，字面量 `null` 只清除所指名的那个链接（`create` 拒绝 `null`）。每个 provider 保留各自独立的字段，所以设置 GitLab 链接会保留 GitHub 和 Linear 链接。

## 在已有工作区中启动智能体

```
orca agent launch --agent codex --json
orca agent launch --agent codex --model gpt-6-astra --effort high --prompt "Write the design doc" --json
orca agent launch --agent claude --worktree path:/projects/myapp --focus --json
```

`agent launch` 启动智能体的方式与新建智能体标签页相同：当你的 [Chat UI](../agents/native-chat.md) 设置开启且智能体与宿主支持时作为结构化聊天，否则作为终端。结果会说明打开了哪种界面（`outcome.kind`）以及原因。`--worktree` 默认是包含当前目录的工作区或文件夹工作区；对于全新的检出，请用 `orca worktree create --agent`。`--model` 和 `--effort`（后者需要 `--model`）对两种界面都适用，标签页打开时不会抢焦点，除非你传 `--focus`。如果启动回复丢失，请在同一宿主的同一目录重发同一条命令并加 `--retry-launch <operationId>`，而不是再启动一个智能体。

## 引用

一个工作区可以关联多个审查和 issue，包括其仓库之外的来源：

```
orca reference list --worktree name:api --json
orca reference add https://github.com/acme/api/pull/5123 https://linear.app/acme/issue/STA-1234 --worktree name:api --json
orca reference remove https://github.com/acme/api/pull/5123 --worktree name:api --json
orca reference remove --key '<key-from-list>' --worktree name:api --json
orca worktree create --name fix --reference https://github.com/acme/api/pull/5123 --reference https://linear.app/acme/issue/STA-1234 --json
orca reference find STA-1234 --json
```

- **写入**接受完整 URL；`remove --key` 也能处理 `list` 给出的、没有 URL 的旧链接。重复添加和不存在的移除都是空操作，无关链接会被保留。关联 issue 的标志（`--pr`、`--gitlab-issue`、`--linear-issue`）与 `--reference` 不能在同一条命令中组合。
- **查找**接受完整 URL 或形如 `STA-1234` 的原生 issue key——裸数字会被拒绝。它只读取已保存的元数据（不请求 provider，也不搜索记录），返回匹配的工作区以及与之关联的智能体，附带每个智能体的 `linked` 状态和任何终端或邮箱地址。要搜索对话文本，请用 `orca search`。

然后按找到的智能体的显式地址给它发消息：

```
orca terminal send --terminal '<terminal-from-find>' --text 'Status?' --enter
orca orchestration send --to '<mailbox-from-find>' --subject 'Status?' --type question
```

## 终端

```
orca terminal list --worktree active --json
orca terminal show --terminal <handle> --json
orca terminal read --terminal <handle> --json
orca terminal read --terminal <handle> --screen --json
orca terminal read --terminal <handle> --cursor <cursor> --limit 1000 --json
orca terminal send --terminal <handle> --text "continue" --enter --json
orca terminal wait --terminal <handle> --for tui-idle --timeout-ms 300000 --json
orca terminal create --worktree active --title "tests" --command "npm test" --json
orca terminal split --terminal <handle> --direction horizontal --command "npm run dev" --json
orca terminal rename --terminal <handle> --title "runner" --json
orca terminal switch --terminal <handle> --json
orca terminal close --terminal <handle> --json
```

省略 `--terminal` 会以当前工作区中的活动终端为目标。当你不确定终端在等什么时，先读再发。

> **终端句柄**
>
> 终端句柄是运行时作用域的。如果 Orca 重启，或某条命令报告终端句柄过期，请运行 `orca terminal list --json` 重新获取句柄。

当 Orca 能验证时，`terminal list` 会报告每个终端的 `executionHostId`，并附带一个结果级的 `hostScope`，包含已覆盖和已省略的主机 ID。缺少主机身份或范围时应视为**不可验证**，而不是本地。只有当某终端缺失、且其执行主机列在 `hostScope.hostIds` 中时，才能作为它已退出的证据。

默认情况下，`terminal read` 返回剥离了终端转义序列的累计输出流。因此会重绘行的程序可能显示成堆叠的碎片。当你需要当前渲染的画面时用 `--screen`；响应的 `source` 会标明 `stream`、`screen` 或 `screen-unavailable`。画面读取没有可分页的历史，所以 `--screen` 与 `--cursor` 互斥。

对于很长的输出，使用游标读取。从一次流读取中保存 `nextCursor`，然后用 `--cursor` 传回去，只取新的输出。

## 文件

```
orca file open src/App.tsx --worktree active --json
orca file diff src/App.tsx --staged --worktree active --json
orca file open-changed --mode both --worktree active --json
```

路径相对于所选工作区。`open-changed` 读取 git 状态，并以编辑、diff 或两者模式打开改动文件。

这些命令会把文件作为标签页打开，而不改变你的视图，即使在屏幕上正显示的某个工作区里也是如此。传 `--focus` 可以把打开的标签页带到视野中——智能体只应在用户要求看该文件时才传它。

## 内置浏览器

浏览器命令控制所选工作区内 Orca 的内嵌浏览器标签页。它们不控制 Chrome、Safari 或 Orca 桌面 UI。当 Orca 能解析出聊天工作区时，聊天智能体未指定目标的命令会使用它，即使智能体在该文件夹之外运行。如果无法解析工作区，请传 `--worktree`，或从预期的工作区文件夹运行；针对已有页面操作的命令可以改用 `--page`，ID 来自 `orca tab list --json`。

使用"快照 → 操作 → 快照"循环：

```
orca goto --url http://localhost:3000 --worktree active --json
orca snapshot --worktree active --json
orca click --element @e3 --worktree active --json
orca fill --element @e1 --value "[email protected]" --worktree active --json
orca wait --text "Welcome" --worktree active --json
orca screenshot --worktree active --json
```

`@e3` 之类的引用来自 `snapshot`。在导航、切换标签页、会改变页面的点击，以及任何过期引用错误之后，都要重新快照。对于支持的页面动作，加上 `--expect-url <absolute-url>`，如果页面已经移到另一个 URL 就拒绝该动作。比较包括路径、查询、fragment 和尾斜杠。这是 URL 前置条件，不是锁，也不构成页面身份证明；它不检查 iframe 内容。无法强制执行它的旧宿主会拒绝该标志。

标签页与捕获命令：

```
orca tab list --worktree active --json
orca tab create --url http://localhost:3000 --worktree active --json
orca tab switch --index 1 --worktree active --json
orca capture start --worktree active --json
orca console --limit 50 --worktree active --json
orca network --limit 50 --worktree active --json
orca full-screenshot --worktree active --json
orca pdf --worktree active --json
```

只有在某个浏览器动作还没有对应的类型化 Orca 命令时，才使用 `orca exec --command "<agent-browser command>" --json`。

浏览器设备模拟：

```
orca set device --name "iPhone 12" --worktree active --json
orca screenshot --worktree active --json
```

## 桌面计算机操作

对于内置浏览器之外的原生桌面应用，使用 `orca computer`：

```
orca computer permissions --json
orca computer list-apps --json
orca computer get-app-state --app com.apple.Safari --json
orca computer click --app com.apple.Safari --element-index 12 --json
orca computer paste-text --app com.apple.Safari --text "hello" --json
```

完整工作流和权限设置见 [计算机操作](computer-use.md)。

## 移动端模拟器

移动端模拟器命令通过 Orca 的按工作区桥接控制 iOS Simulator 设备。当智能体在 Orca 内部操作时，请用它们而不是裸的 `serve-sim` 或 `simctl`，这样生命周期和活动设备状态会留在当前工作区上。

```
orca emulator list --worktree active --json
orca emulator attach "<device-name-or-udid>" --worktree active --json
orca emulator tap 0.5 0.7 --worktree active --json
orca emulator type "hello" --worktree active --json
orca emulator gesture '[{"type":"begin","x":0.5,"y":0.8},{"type":"move","x":0.5,"y":0.4},{"type":"end","x":0.5,"y":0.2}]' --worktree active --json
orca emulator button home --worktree active --json
orca emulator rotate landscape_left --worktree active --json
orca emulator exec --command "tap 0.5 0.7" --worktree active --json
orca emulator kill --worktree active --json
orca emulator shutdown --worktree active --json
```

坐标归一化为 `0` 到 `1`。单击优先用 `tap`，拖动或多步触摸输入用 `gesture`。当脚本必须针对某个特定模拟器而不是工作区的活动模拟器时，请传 `--device <udid-or-name>` 或 `--emulator <id>`。

## Linear

`orca linear` 接口是智能体通过 `orca-linear` 技能使用的东西（旧的安装名 `linear-tickets` 仍然有效）。优先使用 `--json`。已关联的工作区用 `--current` 解析。

### 读取

```
orca linear issue --current --full --json
orca linear issue ENG-123 --comments --children --relations --activity --json
orca linear search "auth bug" --workspace all --json
orca linear list --filter assigned --limit 10 --json
orca linear list-issues --team ENG --state started --assignee me --json
orca linear list-issues --query auth --updated-at -P7D --cursor <cursor> --workspace <id> --json
orca linear team list --json
orca linear team states --team ENG --json
orca linear team labels --team ENG --json
orca linear project list --query launch --json
```

`--full` 会展开评论、子项、附件、关联和活动。分段标志（`--comments`、`--children`、`--attachments`、`--relations`、`--activity`）可以单独使用。

### MCP 风格写入

```
# Create or update (omit id/--current to create; requires --team and --title on create)
orca linear save-issue --team ENG --title "Fix auth" --priority high --json
orca linear save-issue ENG-123 --state "In Progress" --assignee me --json
orca linear save-issue --current --project null --due-date null --json

orca linear relation add ENG-1 --related ENG-2 --type blocks --json
orca linear relation remove ENG-1 --related ENG-2 --type related --json
```

`save-issue` 的标签会**替换**整个标签集合（Linear MCP `save_issue` 的语义）。字面量 `null` 会清除指派人、估算、截止日期、项目或父项。

### 字段辅助命令（仍然有效）

```
orca linear status set --current --to "In Progress" --json
orca linear assignee set --current --me --json
orca linear priority set ENG-123 --to high --json
orca linear estimate set --current --to 3 --json
orca linear due-date set --current --to 2026-08-01 --json
orca linear label add --current --label backend --json
orca linear comment add --current --body "Investigating regression" --json
orca linear comment edit <commentId> --body "Investigating the regression" --json
orca linear comment delete <commentId> --json
orca linear attach --current --url https://example.com/repro --title "Repro" --json
orca linear create --title "Flaky login test" --team ENG --priority high --json
```

`comment edit` 和 `comment delete` 针对确切的 Linear 评论 ID；`comment rm` 是 delete 的别名。当替换文本来自文件或标准输入时，配合 edit 使用 `--body-file <path|->`。

运行 `orca linear --help` 或 `orca skills get orca-linear` 获取与版本匹配的列表。当脚本可能在 Orca 关联的工作区之外运行时，请显式传入 issue id（例如 `ENG-123`）。

## 技能（本地，不需要运行时）

列出随附指南、打印与版本匹配的指南，或无需桌面 Settings UI 安装 / 更新混合技能包：

```
orca skills list
orca skills get orca-cli
orca skills get orchestration --full
orca skills install --skill orca-cli --skill orchestration
orca skills install --all --dry-run
orca skills update --all
```

`install` / `update` 会调用 Settings 所用的同一批 `npx skills` 命令。它们不接触 Orca 运行时。参见 [Orca 技能](skills.md#保持技能最新)。

## 账号（宿主本地运行时）

在运行 Orca 的无头宿主上（`orca serve` 或桌面应用），当远程客户端无法使用 **Add account** 时（远程运行时作用域会禁用那个按钮），添加托管的 Claude / Codex 账号：

```
orca account list
orca account add                 # Claude by default
orca account add --agent codex
```

`account add` 会在宿主上**这个**终端里运行 `claude login` / `codex login`，然后把捕获的凭据注册到本地运行时。Codex 使用设备授权，所以浏览器可以在另一台机器上完成。请拥有这些账号的那台机器上运行它们——不要通过仅客户端的远程会话运行。

## Artifact

通过已登录的 Orca 账号发布 HTML 或 Markdown。查看公开链接不需要登录；创建 / 列出 / 更新 / 删除需要。**发布默认关闭**——必须由人在设备上启用 **Settings → Artifacts → Allow publishing public artifact links**。没有任何 CLI 参数能绕过这道闸门。`list`、`unshare` 和 `delete` 保持可用，方便你在关闭发布后审计或撤销链接。

```
orca artifacts share ./report.html --json
orca artifacts share ./notes.md --json
orca artifacts update ./notes.md --json
orca artifacts unshare ./notes.md --json
orca artifacts list --json
orca artifacts list --cursor <cursor> --json
orca artifacts delete <id> --json
```

- 接受的文件：`.html`、`.htm`、`.md`、`.markdown`。
- 共享 artifact 内容每个文件限制为 **10 MiB**。
- `share` 会把编辑 token 保存在活动的 Orca profile 中，且不会打印它。`update` / `unshare` 通过最初分享该文件的同一本地路径和 profile 解析。
- `list` 是分页的（`nextCursor` → `--cursor`）。`delete` 接受 `list` 给出的 artifact id，不需要原始文件。
- 相对路径的 HTML 资源不会上传——请分享自包含 HTML 或使用绝对资源 URL。
- 发布 / 更新被拒会以 `artifact_sharing_disabled` 失败；请去修 Settings 而不是重试。
- 桌面端：打开本地 HTML 或 Markdown 文件并使用 **Share as artifact**，或从侧边栏 **Artifacts** 页面管理链接。

## 自动化、环境与钩子

定时提示词：

```
orca automations list --json
orca automations create --name "Daily review" --trigger daily --time 09:00 --prompt "Review open changes" --provider claude --repo id:<repoId> --extra-agent-args="--model opus" --disabled --json
orca automations run <automationId> --json
```

`--extra-agent-args` 为某条自动化的全新运行设置模型或 effort，而不改变宿主的默认值；参见 [定时自动化](automations.md#按运行的模型与-effort)。

托管的 SSH 服务器：

```
orca environment list --json
orca environment status --environment <selector> --json
orca environment update --environment <selector> --json
orca environment rollback --environment <selector> --json
orca environment recover --environment <selector> --json
orca environment stop --environment <selector> --yes --json
orca environment forget --environment <selector> --yes --json
```

`--environment` 指定一台本机通过 SSH 部署的托管 Orca 服务器（与 **Settings → Managed servers** 相同的动作）；`stop` 会退役一台服务器，`forget` 会解除对一台宿主已消失的服务器的关联。参见 [SSH 工作区 → 托管 Orca 服务器](../ssh.md#托管-orca-服务器)。

远程运行时环境：

```
orca environment add --name work-laptop --pairing-code "orca://pair?code=..." --json
orca environment list --json
orca environment rm --environment <selector> --json
```

智能体状态钩子：

```
orca agent hooks status --json
orca agent hooks on --json
orca agent hooks off --json
```

## 智能体习惯

- 自动化与智能体调用优先使用 `--json`。
- 优先使用选择器，而不是解析 UI 标签。
- 在发送输入之前先读终端状态，除非下一步输入显而易见。
- 用工作区评论做进度检查点。参见 [工作区检查点](worktree-checkpoints.md)。
- 需要跟踪的多智能体派发请使用[编排](orchestration.md)，而不是临时性的终端提示。

## 工作区清理

用 `orca workspace cleanup preview` 查看当前规则及原因，用 `orca workspace cleanup run` 应用它们，用 `orca workspace cleanup report` 查看历史活动和下次运行。加上 `--json` 获得结构化输出。清理规则是选择性加入的；启用前请参见 [自动工作区清理](../model/worktrees.md#自动工作区清理)。
