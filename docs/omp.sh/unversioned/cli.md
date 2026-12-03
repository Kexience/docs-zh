---
source_url: https://omp.sh/docs/cli
source_hash: sha256:a12bedf1e11f33c982aacc95f8c7535b1b262a9335039444288ff672ba9b979e
translated_at: 2026-12-03T11:01:24+08:00
translation_version: 1
---

# CLI 参考

> 查找任何 omp 启动参数或子命令，并看清该怎么调用它。

`omp` 有一个默认命令（启动编程会话）和一组围绕会话的子命令：登录、列出模型、管理插件、移动会话和收集诊断。

```sh
omp [flags] [messages...]      # start a session (the default command)
omp <command> [args] [flags]   # run a subcommand
```

如果第一个词不是子命令，omp 把它当作提示词。`omp "fix the build"` 用该消息启动会话；`omp models` 列出模型。`omp --help` 列出命令和常用参数，`omp <command> --help` 打印某一个命令的参数。

## 启动会话

```sh
# Interactive session
omp

# Interactive session with a first prompt
omp "List all .ts files in src/"

# Attach files or images to the first message
omp @prompt.md @image.png "What does this screenshot show?"

# Answer once and exit (print mode)
omp -p "Summarize the last commit"

# Continue the most recent session
omp --continue "What did we decide?"
```

默认命令的规则：

- `@path` 把文件或图片附加到第一条消息。
- 管道输入变成提示词文本并选择打印模式：`git diff | omp "review this"`。
- `--` 结束参数解析。其后的所有内容都是消息文本，即使看起来像参数。
- 写在子命令之前的参数只作用于 `launch` 和 `acp`。`--profile` 是例外：它作用于每个命令。
- 有几个插件词（`list`、`remove`、`uninstall`、`marketplace`、`discover`、`upgrade`、`enable`、`disable`、`extensions`）在看起来像管理命令时会提示改用 `omp plugin`。要把它们作为提示词发送，写 `omp launch list`。

## 启动参数

### 会话与工作区

| 参数 | 作用 |
|---|---|
| `--cwd <dir>` | 在另一个目录启动。 |
| `--add-dir <dir>` | 添加第二个工作区目录。可重复。 |
| `--allow-home` | 允许在 `~` 启动，而不是切换到临时目录。 |
| `--profile <name>` | 使用独立 profile，有自己的登录、会话、设置和缓存。 |
| `--alias <command>` | 为选中的 profile 创建 shell 快捷方式并退出。配 `--profile` 使用。 |
| `--config <file>` | 为本次运行在你的设置之上加载额外设置文件。可重复。 |
| `--session-dir <dir>` | 在此目录存储和查找会话。 |
| `--no-session` | 不保存会话。 |

### 续接与历史

| 参数 | 作用 |
|---|---|
| `-c`、`--continue` | 继续上一个会话。 |
| `-r`、`--resume [id]` | 按 ID 前缀或文件路径续接会话。不带值时打开选择器。`--session` 是别名。 |
| `--restore [id]` | 像 `--resume` 一样续接，然后接着上一个进程留下的未完成工作：被打断的轮次及其正在运行的子代理。 |
| `--fork <session>` | 把已保存会话复制成新会话并在那里继续。 |
| `--from-claude` | 导入 Claude Code 会话。 |
| `--from-codex` | 导入 Codex 会话。 |
| `--export <file>` | 把会话文件导出为 HTML 并退出。 |
| `--no-title` | 不生成会话标题。 |

这些对历史各有什么影响见[会话](sessions.md)。

### 模型与思考

| 参数 | 作用 |
|---|---|
| `--model <name>` | 本会话的模型。裸名称宽松匹配（`opus`）；带 provider 时 ID 必须精确（`openai/gpt-5.2`）。 |
| `--smol <name>` | `smol` 角色（快速、廉价工作）的模型。 |
| `--slow <name>` | `slow` 角色（更彻底的推理）的模型。 |
| `--plan <name>` | `plan` 角色的模型。 |
| `--preset <name>` | 从已保存的模型预设启动：其角色模型和默认思考级别。 |
| `--models <a,b,c>` | 把 `Ctrl+P` 模型循环限制在这些模式上。 |
| `--thinking <level>` | 思考级别：`off`、`minimal`、`low`、`medium`、`high`、`xhigh`、`max` 或 `auto`。 |
| `--service-tier <tier>` | OpenAI 服务层级：`none`、`auto`、`default`、`flex`、`scale`、`priority` 或 `ultrafast`。 |
| `--hide-thinking` | 在对话记录里隐藏思考块。模型仍会思考。 |
| `--api-key <key>` | 本次运行的 API key。默认 omp 使用已存登录和环境变量。 |
| `--provider <name>` | 旧的 provider 选择器。优先用 `--model provider/id`。 |
| `--no-judge` | 判定调用只在当前模型的 provider 上运行。 |
| `--no-spotlight` | Spotlight 调用只在当前模型的 provider 上运行。 |
| `--offline` | 所有辅助模型调用都留在当前模型的 provider 上。这不是网络防火墙。 |
| `--external-thinking` | 在受支持的模型上用一个私有草稿区替换内置推理。provider 已把这种请求形状标记为滥用；风险自负。 |

角色、预设和思考级别见[模型与角色](roles.md)。

### 计划、目标与 prewalk

| 参数 | 作用 |
|---|---|
| `--goal <objective>` | 以目标模式启动新的交互式会话并开始推进该目标。不能与提示词或续接参数组合。 |
| `--plan-yolo` | 以只读计划模式启动，自动批准计划，然后切换模型来实现它。 |
| `--plan-yolo-into <name>` | 实现 `--plan-yolo` 计划的模型。默认 `smol` 角色。 |
| `--prewalk` | 在当前模型上规划，然后在第一次编辑时切换到更快的模型。 |
| `--prewalk-into <name>` | prewalk 切换到的模型。默认 `smol` 角色。 |
| `--no-prewalk` | 本次运行关闭 prewalk，即使设置里启用了。 |
| `--advisor` | 打开 advisor，即审查每一轮的第二个模型。 |

见[计划模式](plan.md)、[目标与循环](goal.md)、[Prewalk](prewalk.md)和 [Advisor](advisor.md)。

### 工具与审批

| 参数 | 作用 |
|---|---|
| `--tools <a,b,c>` | 只启用这些工具。设置里关闭的工具保持关闭。 |
| `--no-tools` | 只允许 `--tools` 里点名的内置工具。不加载任何 MCP 服务器、语言服务器、扩展、自定义工具或记忆。 |
| `--no-lsp` | 关闭语言服务器工具、格式化和诊断。 |
| `--no-pty` | 不用伪终端运行 shell 命令。 |
| `--approval-mode <mode>` | 本会话的审批模式：`always-ask`、`always-ask-cached`、`write` 或 `yolo`。 |
| `--auto-approve`、`--yolo` | 不询问直接批准每次工具调用。 |

工具名见[内置工具](tools.md)，模式见[工具审批](approvals.md)。

### 扩展、技能与上下文

| 参数 | 作用 |
|---|---|
| `-e`、`--extension <path>` | 加载扩展文件。可重复。 |
| `--hook <path>` | 加载钩子或扩展文件。可重复。 |
| `--trusted-extension <path>` | 只加载这些扩展文件（给绝对路径），并跳过扩展发现。可重复。 |
| `--plugin-dir <dir>` | 从目录加载插件。可重复。 |
| `--no-extensions` | 跳过扩展发现。显式 `-e` 路径仍会加载。 |
| `--skills <globs>` | 只加载匹配这些模式的技能，例如 `git-*,docker`。 |
| `--no-skills` | 不加载技能。 |
| `--no-rules` | 不加载规则。 |
| `--no-context-files` | 不加载 `AGENTS.md` 和 `CLAUDE.md` 这类上下文文件。 |
| `--system-prompt <text>` | 替换系统提示词。 |
| `--system-prompt-template <file>` | 用文件作为系统提示词模板。不能与 `--system-prompt` 组合。 |
| `--append-system-prompt <text>` | 把文本或文件内容追加到系统提示词。 |

### 打印模式与自动化

| 参数 | 作用 |
|---|---|
| `-p`、`--print` | 不使用交互式 UI 处理提示词，打印答案并退出。 |
| `--mode <mode>` | 输出模式：`text`（默认）、`json`、`rpc`、`rpc-ui` 或 `acp`。 |
| `--print-thoughts` | 在打印模式文本输出里包含思考块。 |
| `--wait-async` | 打印模式下等后台任务，并把每个结果反馈给会话后再退出。 |
| `--max-time <duration>` | 运行这么久后停止会话，例如 `600`、`10m` 或 `1h`。 |
| `--warn-cost <usd>` | 会话支出（含子代理）达到该金额时警告一次。 |
| `--max-cost <usd>` | 支出达到该金额后停止发送模型请求。打印模式以状态 `3` 退出。 |
| `--no-ui` | 配 `--mode rpc` 或 `--mode rpc-ui` 时，扩展在无 UI 下运行。 |

见[无头模式与 CI](headless.md)、[RPC](rpc.md)和[编辑器（ACP）](acp.md)。

### 显示

| 参数 | 默认 | 作用 |
|---|---|---|
| `--motion <preset>` | `full` | 动画预设：`full`、`reduced` 或 `none`。 |
| `--spinner-interval <ms>` | `80` | 转圈帧之间的毫秒数。`0` 让转圈静止。 |
| `--max-fps <n>` | `30` | 重绘上限（帧每秒），从 `1` 到 `120`。 |
| `--prepaint <mode>` | `on` | 启动完成前先绘制提示框：`on`、`off` 或 `force`。 |

### 帮助与版本

| 参数 | 作用 |
|---|---|
| `-h`、`--help` | 显示 `omp` 或某个子命令的帮助。 |
| `-v`、`--version` | 打印已安装版本。 |

## 子命令

别名只出现一次，紧挨它所属的命令。

### 会话与存储

| 命令 | 作用 |
|---|---|
| `omp share [session] [--gist]` | 通过加密链接共享已保存会话。`--gist` 改为上传到私密 GitHub gist。 |
| `omp anonymize [session] [-o <dir>]` | 写出会话及其子代理的可分享副本，内容已脱敏。默认使用当前目录最近的会话。 |
| `omp session pack <session> <out.tar>` | 把会话连同附件打包，以便移到另一台机器。 |
| `omp session unpack <archive.tar> --cwd <dir>` | 把打包的会话解到本机的项目目录。 |
| `omp session moved <session> --to <label>` | 把本地副本标记为已移走，之后续接它会创建分叉。 |
| `omp session lease [--json] -- <id>...` | 报告运行中的 omp 当前占有哪几个会话。 |
| `omp mv <source> <destination>` | 连同会话、提示词历史和回顾一起移动项目文件夹。先关闭它的会话。 |
| `omp gc [flags]` | 清理存储。不加 `--apply` 时只显示会做什么。用 `--blobs`、`--archive`、`--wal`、`--stale`、`--compress` 或 `--strip` 限定范围。 |
| `omp play [file] [-s <speed>] [-i <seconds>]` | 在终端里回放 `/record` 录制。空格暂停，`q` 退出。 |
| `omp clip [file] [-t <title>] [-d <description>]` | 把 `/record` 录制上传到 live.omp.sh 作为公开短片并打印其 URL。 |

见[会话](sessions.md)。

### 登录与凭据

| 命令 | 作用 |
|---|---|
| `omp login [provider]` | 从终端登录 provider。不带 provider 时从列表挑一个。与 `/login` 相同。 |
| `omp auth export` | 把每份已存凭据以 JSON 打印。把输出当作密钥。 |
| `omp auth import <file>` | 把导出的凭据合并到本机。用 `-` 从标准输入读取。 |
| `omp auth key` | 打印加密已存凭据的密钥，或用 `omp auth key -` 设置它。 |
| `omp token <provider>` | 打印某 provider 的 API key 或访问 token。`-l` 列出账号，`-a <n>` 选一个，`--force-refresh` 先刷新。 |
| `omp auth-broker <action>` | 为多台机器运行或管理共享凭据保险库。 |
| `omp auth-gateway <action>` | 运行用你已存凭据提供请求的本地代理。 |

见 [Provider](providers.md)和[凭据与密钥](secrets.md)。

### 模型、用量与成本

| 命令 | 作用 |
|---|---|
| `omp models` | 按 provider 列出可用聊天模型。`--kind all` 列出每种；`--json` 打印 JSON。 |
| `omp models <provider>` | 列出某个 provider 的模型。 |
| `omp models find <text>` | 按名称搜索模型。 |
| `omp models refresh` | 拉取新的模型目录。 |
| `omp usage` | 显示每个已登录账号的用量限额。`-p <provider>` 过滤，`-r` 遮蔽账号名，`--history --days <n>` 显示趋势。 |
| `omp usage clients [--days <n>]` | 按客户端拆分 token 使用。 |
| `omp usage accounts` | 列出每个已登录账号的 provider 和身份键。 |
| `omp usage reset [target]` | 列出已存的限流重置，或消耗一次：`omp usage reset codex/3`。 |
| `omp usage invalidate` | 丢弃缓存的用量报告。 |
| `omp stats` | 打开本地用量仪表板。`-s` 打印摘要，`-j` 打印 JSON，`-p <port>` 选端口（默认 `3847`）。 |
| `omp tiny-models list` | 列出用于标题、记忆和词语补全的小型本地模型。 |
| `omp tiny-models download <model>` | 下载其中一个模型，或 `all`。 |

见[模型与角色](roles.md)和[速度、用量与成本](usage.md)。

### 插件、技能与设置

`omp plugins` 是 `omp plugin` 的别名，`omp skills` 是 `omp skill` 的别名。

| 命令 | 作用 |
|---|---|
| `omp plugin list` | 列出已安装插件。 |
| `omp plugin install <target>...` | 安装 npm 包、市场插件（`name@marketplace`）或本地路径。`--scope user`（默认）或 `--scope project`。 |
| `omp plugin uninstall <name>...` | 移除插件。 |
| `omp plugin link <path>` | 链接本地插件目录以便开发。 |
| `omp plugin enable <name>`、`omp plugin disable <name>` | 打开或关闭已安装插件。 |
| `omp plugin upgrade [name]` | 升级一个插件，或所有过期插件。 |
| `omp plugin discover [marketplace]` | 浏览可用插件。 |
| `omp plugin marketplace <add\|remove\|update\|list>` | 管理市场来源。 |
| `omp plugin features <name>` | 用 `--enable`、`--disable` 或 `--set` 查看或改变插件的可选功能。 |
| `omp plugin config <list\|get\|set\|delete>` | 读取或改变插件设置。 |
| `omp plugin doctor [--fix]` | 检查插件健康并可选地修复。 |
| `omp install <target>...` | `omp plugin install` 和 `omp plugin link` 的快捷方式。 |
| `omp skill install [spec]...` | 从 skills.omp.sh 的注册表安装技能。`-g` 为用户安装。 |
| `omp skill update`、`omp skill uninstall <name>...` | 更新或移除已安装技能。 |
| `omp skill search <query>`、`omp skill info <spec>` | 在注册表里查找技能。 |
| `omp skill list [dir]` | 列出该目录下的会话会加载的技能。 |
| `omp skill publish [dir]` | 发布技能。运行 `omp skill` 查看完整的发布命令列表。 |
| `omp config list` | 列出每个设置及其值。`--scope global` 或 `--scope project` 只显示该文件设置的内容。 |
| `omp config get <key>` | 打印一个设置。 |
| `omp config set <key> <value>` | 修改一个设置。 |
| `omp config reset <key>` | 恢复设置的默认值。 |
| `omp config path` | 打印设置目录。 |
| `omp config init-xdg` | 设置 XDG 目录布局。 |
| `omp agents unpack` | 把内置子代理定义复制到 `~/.omp/agent/agents`，供你编辑。`--project` 写到 `./.omp/agents`。 |
| `omp ttsr <list\|test\|scan>` | 列出流规则、对片段测试一条，或扫描文件。 |

见[插件与市场](plugins.md)、[技能](skills.md)、[设置](settings.md)和[流规则](ttsr.md)。

### Git 与项目工作

`omp wt` 是 `omp worktree` 的别名。

| 命令 | 作用 |
|---|---|
| `omp git [revision] [-C <dir>]` | 打开全屏 git 视图：diff、暂存和提交框。 |
| `omp commit` | 生成提交信息、更新 changelog 并提交。`--dry-run` 预览，`--push` 推送，`--no-changelog` 跳过 changelog，`-c <text>` 添加上下文。 |
| `omp worktree [list]` | 列出受管理工作区。 |
| `omp worktree add <path> [commit]` | 添加链接的 git 工作区。`-b <branch>` 创建分支，`-d` 分离。 |
| `omp worktree clear` | 移除受管理工作区。`-n` 预览，`--all` 含仍在使用的。 |
| `omp cleanse [request]` | 找出项目诊断（例如类型错误），并用并行子代理修复。`-a` 运行每个检查器，`-t` 也运行测试，`-n <count>` 限制子代理数。 |
| `omp find <query> [path]` | 通过描述代码做什么来搜索。打印匹配文件和行范围。 |

见[提交与 git](commit.md)。

### 协作与推流

| 命令 | 作用 |
|---|---|
| `omp join <link>` | 加入共享会话。与 `/join` 相同。 |
| `omp collab list` | 列出本机上正在共享的会话。 |
| `omp collab link <id>` | 打印其中一个的链接。`--view` 打印只读链接。 |
| `omp stream [--title <text>]` | 把你的本地会话播到你的公开直播频道。 |

见[协作与推流](collab.md)。

### 后台进程、shell 与远程主机

| 命令 | 作用 |
|---|---|
| `omp ps` | 列出 omp 正在监管的后台进程。`-a` 包含其他项目和会话。 |
| `omp ps logs <name> [-f]` | 显示进程输出。`-f` 持续跟随。 |
| `omp ps stop <name>`、`omp ps kill <name>`、`omp ps restart <name>` | 控制进程。 |
| `omp ps send <name> <text>` | 给进程发送输入，或用 `--signal SIGINT` 发信号。 |
| `omp shell` | 打开交互式 shell 控制台。`-C <dir>` 设置工作目录。 |
| `omp zsh`、`omp bash`、`omp sh` | 在 omp 的内置 shell 引擎上运行 shell。所有参数都交给该 shell。 |
| `omp ssh add <name> --host <host>` | 保存 SSH 主机。也接受 `--user`、`--port`、`--key` 和 `--scope project\|user`。 |
| `omp ssh list`、`omp ssh remove <name>` | 列出或移除已保存的主机。 |

### 编辑器与集成

| 命令 | 作用 |
|---|---|
| `omp acp` | 把 omp 作为 ACP 服务器运行，供 Zed 这类编辑器使用。接受启动参数。 |
| `omp browser-relay install` | 安装 omp 的 Chrome 扩展，让 omp 能驱动你自己的浏览器标签页。`omp browser-relay sync` 更新它。 |

见[编辑器（ACP）](acp.md)和 [Web 与浏览器](web.md)。

### 安装、更新与诊断

| 命令 | 作用 |
|---|---|
| `omp setup` | 运行入职向导。 |
| `omp setup python`、`omp setup speech` | 安装某个可选功能需要的东西。`--check` 只报告。 |
| `omp update` | 安装最新版本。`-c` 只检查，`-f` 强制，`-l` 更新插件，`--canary` 和 `--stable` 切换通道。 |
| `omp completions <bash\|zsh\|fish>` | 打印 shell 补全脚本。 |
| `omp debug <profile\|report\|memory> <pid>` | 从运行中的 omp 收集性能剖析、报告包或内存统计。结果落在 `~/.omp/reports`。 |
| `omp read <path-or-url>` | 打印 omp 的 `read` 工具对文件、URL 或压缩包成员返回什么。 |
| `omp search <query>` | 用你配置的搜索 provider 做网页搜索。别名：`omp q`、`omp web-search`。 |
| `omp say <text>` | 用本地语音引擎朗读文本。`--out <file>` 改为写 WAV 文件。 |
| `omp images [status\|doctor\|probe\|purge]` | 检查把图片发布为 URL 的后端。别名：`omp img`。 |
| `omp compress <file>...` | 把文本文件改写为更紧凑的形式供提示词使用，并报告丢弃了什么。 |

见[安装与更新](install.md)和[故障排查](troubleshooting.md)。

## 打开 shell 补全

补全脚本覆盖每个命令、动作和参数。

```sh
# zsh: add to ~/.zshrc
eval "$(omp completions zsh)"

# bash: add to ~/.bashrc
eval "$(omp completions bash)"

# fish: install once
omp completions fish > ~/.config/fish/completions/omp.fish
```

重启 shell，输入 `omp ` 并按 Tab。

## 示例

```sh
# Start in another directory with a second workspace root
omp --cwd apps/web --add-dir packages/ui "Fix the broken component test"

# Start on a saved model preset
omp --preset deep "Refactor the importer"

# Work toward a goal from the first second
omp --goal "Get the test suite green"

# Pick a crashed session back up, subagents included
omp --restore <session-id>

# One bounded run for CI, with machine-readable output
omp -p --mode json --no-session --max-time 10m --max-cost 2 \
  "Check whether generated files are current" > events.jsonl

# Read-only audit with approval prompts for anything that writes
omp --tools read,grep,glob --approval-mode write "Audit the migration"
```

## 相关

- [斜杠命令](slash.md)：你在会话内部运行的命令
- [环境变量](env.md)：与某些参数设置同样东西的变量
- [无头模式与 CI](headless.md)：打印模式、JSON 输出和退出码的深入说明
- [设置](settings.md)：把某个参数的行为变成永久设置
