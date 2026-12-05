---
source_url: https://orca.dev/docs/settings
source_hash: sha256:1c4b00483151a0bad5eb33d9f1b0958871aea79b33473827a153f297014aaadc
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# 设置参考

设置按面板分组。这里的一切都可以用 `Cmd-,` 后输入关键词搜索到。本文档中的功能页会直接链接到相关面板。

## General

- **Orca CLI** —— 为 shell 和智能体注册随附的命令行工具。
- **更新行为** —— 在 **General → Orca Updates** 下选择 **Off**、**Check** 或 **Install**。对已有安装来说 Check 是默认值；Install 会自动下载、安装并重启。Off 会停止后台检查，但在团队策略允许的前提下仍可以手动检查。参见 [安装 → 更新](install.md#更新)。
- **Updates** —— 检查并安装更新。**Update Delay** 会在版本发布后等待 None（默认）、1、3、7、14 或 30 天再提供更新。被延后提供的更新会显示它何时可用；选择 **Skip Delay Once** 可以不等延迟直接检查。若延迟设为 14 天或 30 天，某些版本可能在可用之前就已从更新源中撤下。**Check for Updates** 上的修饰键点击：

| 修饰键 | 效果 |
| --- | --- |
| **Shift+click** | 包含最新的 **RC** 预发布版 |
| **Cmd+click**（macOS）/ **Ctrl+click**（Windows/Linux） | 最新的 **perf** 标签预发布版 |
| **Option+click**（仅 macOS） | 选择一个**经过验证的本地 macOS 构建**（已做兼容性检查）。失败时会出现 "Could Not Use Local Build"，并提供 **Choose Another Build**。 |

- **Open in menu** —— 选择工作区 **Open in** 菜单里的应用。VS Code / Insiders 会为 SSH 工作区启用 **Remote SSH** 打开方式；其他编辑器仍只支持本地路径。
- **UI zoom** —— 按安装实例生效的 UI 缩放。
- **Default new-worktree name** —— 自定义前缀，或使用海洋生物名。
- **Format on Save** —— 默认关闭。启用后可为每个项目配置格式化工具和包含模式。参见 [Monaco 编辑器 → 保存时格式化](editing/monaco.md#保存时格式化)。
- **Default Markdown view** —— 选择 Markdown 文件的打开方式。参见 [富文本 Markdown 编辑器](editing/markdown.md)。
- **Insert Final Newline** —— 可选择在保存文件时补一个结尾换行。
- **Editor Word Wrap** —— 文件编辑器的默认自动换行（默认开启）。可在文件标签页的 **⋯** 菜单或按 `Alt+Z` 切换。与 **Diff Word Wrap** 相互独立。
- **Reuse a preview tab when browsing files** —— 默认开启。关闭后，每次单击打开的文件都会占用一个独立标签页，而不是替换当前的预览标签页。
- **Collapse Unchanged Regions** —— 在单文件 diff 中折叠较长的未变更区块，同时保留少量上下文可见。需要看完整文件时可展开某个区块；**View all changes** 保留它自己的折叠布局。

## Appearance

- 主题、强调色、密度。主题选择器支持按名称搜索。已安装的插件可以为主题选择器增加应用主题和终端主题；某个应用主题也可能一并提供它的终端配色。
- UI 字体族；编辑器字体需单独开启（留空 = 跟随终端字体；填值则只覆盖文件编辑器和 diff）。
- 编辑器小地图开关。
- 状态栏开关，包括 **Resource Manager**（CPU/内存/会话、daemon 控制、工作区磁盘扫描；当你的项目位于已配对的 Orca 服务器上时，它会以服务器名分组列出该服务器的进程）。
- **Usage percentages** —— 在状态栏名册上以 **% used** 或 **% remaining** 显示 provider 限制。除非你已经选过，名册现在默认使用更短的 **Compact** 视图；**Detailed** 仍可从同一个选择器获得。
- App Icon —— 在 Classic、Watercolor 和 Blue 之间循环 Dock 和窗口切换器中显示的图标。
- **Language** —— 主要的界面控件。可在 System（跟随操作系统）、English、中文（简体）、繁體中文、한국어、日本語、Español、Deutsch、Русский 或 Türkçe 之间切换。设置搜索也会匹配"语言"的原生写法（语言 / 語言 / 언어 / 言語 / Idioma），所以界面还是英文时也能找到 Language。

## Chat

在这里或在 **Agents** 下选择默认的 Chat 或 CLI 启动界面，以及按智能体的覆盖项。首次运行的引导中 Chat 是预选项；已有的启动偏好会被保留。参见 [Chat UI](agents/native-chat.md)。

- **Behavior** —— 选择后续消息是否排队、发送时是否移动滚动位置、空闲聊天智能体何时停止、工作中的聊天是否在重启后恢复，以及达到用量限制的聊天是否在限制重置后自动继续。新会话的权限默认值在 **Agents** 下设置；已存在的聊天保持自己的模式。
- **Agents** —— 为每个受支持的智能体选择 Chat 或 CLI。选择适用于从本桌面端发起的启动，包括 CLI、编排，以及从手机中继过来的启动。如果 Antigravity 的聊天运行时尚未安装，它的行会提供 **Install**；**Remove** 会停止其运行中的聊天并移除运行时，同时保留聊天历史。
- **Appearance** —— 选择聊天的 **Font family**（带预览和建议，建议来自已安装字体）、以像素为单位的 **Text size** 和 **Code text size**、**Width** 和 **Contrast**。打开 **Match terminal interface** 可以让整个聊天使用终端的字体和颜色，并且之后修改终端主题时也保持同步；打开时字体和字号控件被禁用。**Reset chat appearance** 恢复默认值。
- **Inline visuals** —— 允许智能体在回复中显示图表、示意图和原型图。应用于新启动的聊天。
- **Chat naming** —— 新聊天默认用它们自己的智能体和账号生成名称。在 **Advanced** 下可以选择不同的命名智能体；此前保存的命名命令和参数继续有效。

## Git

- 默认基础 ref 解析器。
- 提交签名选项。
- 外部 git 工具所用的编辑器。
- Auto-Rename Branch From Work —— 在智能体开始工作后重命名 Orca 生成的生物名分支。
- **GitHub API Budget** —— 来自本地 `gh` CLI 的 REST（core）、Search 和 GraphQL 剩余配额。当 PR 检查或 Tasks 停止刷新时很有用；如果数字看起来正常而 GitHub 仍对实时调用限流，参见 [GitHub 错误排查](github-errors.md)。

## Terminal

- 字体、主题、光标样式、内边距。
- **Bold text in bright colors** —— 在 **Rendering** 下，关闭它会让粗体文本以普通 ANSI 颜色绘制。它默认开启。
- Ghostty 导入。
- Warp 主题导入 —— 用 **Import themes from Warp**（按操作系统自动发现 Warp 的主题文件夹）或 **Import from YAML**（指向任意存放 Warp 格式主题文件的文件夹）导入你的 Warp YAML 主题。
- 针对 macOS 日文键盘的 JIS Yen (¥) to Backslash (\)。
- 新本地终端标签页的**默认 shell**。留空则使用系统默认；Windows 在可用时还会提供 PowerShell、Command Prompt 和 WSL。
- 自定义 Unix 默认 shell 的 **Shell arguments**，位于 **Default shell → Advanced**。选择 **-l (default)** 使用登录 shell，或选择 **Custom args** 并每行输入一个参数。自定义列表为空则不传任何参数。
- **Running terminal limit** —— 在 **Advanced** 下按电脑设置上限。默认是系统终端限制的一半、最多 4096；当 Orca 无法读取系统限制时为 256。修改它不会关闭正在运行的终端。更新后，新开一个终端以使用新的终端宿主；较旧的远程服务器需要先更新才能修改其限制。
- **Allow TUI Clipboard Writes (OSC 52)** —— **默认开启**。让 Zellij、tmux、Neovim、fzf、Grok（以及类似工具）通过 PTY 写系统剪贴板，SSH 上也一样。如果你更想要旧的锁定行为，可以关闭。

## Quick Commands

- 已保存的终端命令和智能体提示词预设，作用域为全局或某个项目。每行都有一个命令正文的复制控件。
- 用于查看和编辑命令列表的作用域筛选。同一份列表会同步到[移动端伴侣](mobile.md)。
- 在远程或多主机配置下，命令按拥有它们的 Orca 宿主分组（**Saved on**）。宿主归属与 Global / Project 作用域以及命令运行的位置是分开的——参见 [终端 → 快速命令](terminal.md#快速命令)。

## Agents

- 已安装的智能体——检测到的、你可以启用或禁用的 CLI。
- **Default agent** —— 在 **New agents** 下，为所选宿主上的新会话选择 Auto、Blank Terminal 或某个已安装的智能体。
- **Check for agent CLI updates** —— 把智能体 CLI 更新的定期检查与 Orca 更新分开控制。它默认开启。
- 按智能体的启动默认值——覆盖某个智能体的二进制路径或名称，并编辑它默认的 **Command** 和 **Arguments**（以及环境）。结构化原生聊天使用同样的已保存命令和参数。这些启动设置在工区自己所在的宿主上编辑，所以远程或 SSH 工作区使用运行它的那台机器上的设置。
- 启用或禁用检测到的智能体，让启动菜单只显示你想用的 CLI。
- **Agent permissions** —— 为新的终端和结构化聊天会话选择 **Manual**、**Auto** 或 **Yolo**。**Auto** 让受支持的智能体（Claude、Claude Agent Teams 和 Codex）自行批准常规操作；选择它之后，用 **Other agents** 为不支持 Auto 的智能体设置 Manual 或 Yolo。已有聊天保持当前模式，带自定义启动参数的智能体保持不变，直到你用预设替换那些参数。
- **Folder trust** —— 第一次在新仓库里启动智能体时，选择 Orca 是否为该仓库信任智能体，还是让每个智能体自行询问。你已经在用的仓库保持原有行为。可以在仓库设置中修改该选择。参见 [在 Orca 中使用 Codex](agents/codex.md) 和 [受支持的智能体](agents/supported.md)。
- **Share Codex history across accounts** —— 默认开启。Orca 托管账号的历史在你切回系统默认时也会出现在 `~/.codex` 中。账号会在下次启动前迁移到共享对话存储，这可能延迟首次启动；忙碌的账号稍后迁移。关闭共享会让共享历史留在原处，而在共享开启期间开始的长对话需要开启它才能恢复。较旧的 SSH 或 WSL 主机需要更新后才有这个设置。
- **Run each Codex terminal on its own server** —— **默认开启**。为 Codex 标签页保持 Orca 的状态和关闭标签页行为正确；关闭它改用 Codex 的共享服务器及其智能体总览。应用于新终端。当你自己启动的 Codex 加入共享服务器时，会出现一条配套的 **Warn when a Codex tab shares a server** 提示。参见 [在 Orca 中使用 Codex](agents/codex.md)。
- Claude、Codex、OpenCode、Devin、Antigravity 和 GLM Coding Plan 的账号列表。搜索 provider 账号列表并寻找活动徽章即可找到当前账号。在 Linux 上，无法加密的已保存凭据会在此处以警告标记。每个 Claude 账号保留自己的配置文件夹；当你的默认浏览器已经登录另一个 Claude 邮箱时，添加账号会提供 **Copy sign-in link instead**。Antigravity 账号行还会显示其聊天运行时的安装状态，并允许你为该宿主安装或移除它。
- OpenCode Go 会话 cookie —— 粘贴完整的 `opencode.ai` Cookie 请求头，包括 `__Host-console_session`，以显示 Go 的速率限制。仅有 `auth` cookie 是不够的。
- **MCP servers** —— 添加服务器，并在每台宿主上选择可以使用它们的智能体和工作区。参见 [MCP 服务器](agents/mcp-servers.md)。
- 按智能体的启动钩子。
- **Agent status hooks** —— 在 Orca 中显示 working / waiting / done 状态。切换无需重启应用即生效（包括 Windows 的 WSL 钩子中继）。CLI：`orca agent hooks on|off|status`。
- **Keep computer awake** —— **On**（持续保持唤醒）、**Agent**（智能体工作时保持唤醒）或 **Off**。同一个控件也在桌面状态栏上，名为 **Caffeinate**（咖啡图标）。在已配对的 Web 客户端上隐藏。
- **Skill freshness** —— Agents 面板和技能卡片仍显示完整状态。侧边栏导航只对需要操作的技能显示徽章（**Update available**、**Needs attention** / 需复核）；健康、加载中和可选的未安装行保持安静。用对话框里的 **Update** 在后台刷新全局技能（不使用终端）。进度会显示在状态栏；关闭对话框不会取消运行。参见 [Orca 技能](cli/skills.md#保持技能最新)。

## Browser

- 配置档（参见 [浏览器使用配置档](browser/profiles.md)）。
- **Password manager** —— 启用已保存的登录、管理或导入它们；参见 [密码管理器](browser/overview.md#密码管理器)。
- Default Zoom —— 应用于新打开浏览器标签页的缩放级别（用 Cmd 滚轮做的按标签页调整会单独记住）。
- 设计模式默认值。
- Devtools 选择加入。
- **Remote server workspaces** —— 选择 **This device** 在本桌面端渲染新的已配对运行时浏览器页面，或选择 **Server (streamed)** 在服务器上渲染。流量始终经过远程服务器，且该选择只应用于新页面。参见 [按工作区的浏览器 → 远程工作区](browser/overview.md#远程工作区)。
- **Browse through SSH workspace hosts** —— 让浏览器流量和 DNS 经过每个工作区的 SSH 主机。关闭它则改为从本设备浏览。
- **Link Routing** —— 把来自终端、Markdown 和编辑器的 http(s) 链接在 Orca 浏览器或系统浏览器中打开。嵌套的 **Hold Shift…** 会为一次点击反转该默认（`⇧⌘-click` / `Shift+Ctrl+click`）。参见 [按工作区的浏览器](browser/overview.md#链接路由)。
- **Terminal URL clicks** —— 选择普通 URL 点击是打开动作菜单、直接打开，还是需要修饰键；中键点击的 URL 行为单独配置。
- **Show terminal link actions** —— **默认开启**。直接点击终端链接会打开一个紧凑的动作弹层。关闭后需要 `⌘`-点击 / `Ctrl`-点击。参见 [终端 → 链接操作](terminal.md#链接操作)。
- **Default Search Engine** —— 当你在浏览器地址栏或[新标签页全能框](model/quick-open.md#新标签页全能框)中输入非 URL 文本时使用。

## Artifacts

- **Orca account** —— 登录（与 Orca Relay 同一账号体系）以发布和管理共享文件。
- **Allow publishing public artifact links** —— **默认关闭**。设备级闸门：开启后，你、智能体和本机上的 `orca` CLI 都可以上传最多 **10 MiB** 的 HTML / Markdown 并生成公开查看链接。关闭它不会删除已有链接。
- **Show Artifacts** / 侧边栏快捷入口 —— 打开 Artifacts 列表以搜索、预览、复制或删除账号拥有的链接。
- 用筛选和可排序的列查找 artifact，或选中多个进行批量删除。
- **Ask Before Deleting Artifacts** —— 在断开公开链接前的可选确认。
- 从打开的本地 HTML 页面或 Markdown 编辑器用 **Share as artifact** 分享，或通过 `orca artifacts …`。参见 [CLI 参考 → Artifacts](cli/reference.md#artifact)。

## Integrations

- GitHub OAuth。
- Linear API token。
- Jira —— Cloud（邮箱 + API token）或自托管 Server / Data Center（PAT 或用户名 / 密码）。参见 [Jira 条目抽屉](review/jira.md)。
- Bitbucket Cloud —— 用 **Email & API token**（默认）或 **Access token** 点 **Connect**。Orca 会先验证凭据再保存。`ORCA_BITBUCKET_*` 环境变量优先，并会隐藏 Connect / Disconnect。已保存的凭据留在这台机器上——在[远程 Orca 服务器](remote-servers.md)上，请改为在服务器上设置环境变量。参见 [托管审查](review/github.md)。
- MiniMax —— 粘贴 MiniMax 会话 cookie（来自 `platform.minimax.io/console/usage`）以为 MiniMax CLI 启用本地用量和速率限制跟踪。可选的 group ID 和 usage models 字段会覆盖从 cookie 中挑出的默认值。

## Notifications

- 在 Settings 的主机选择器中选择一台已配对服务器，即可查看和修改它为智能体和终端发送的通知，包括手机推送。较旧的服务器需要更新后才能编辑这些开关。本地声音和按机器的控件适用于这台电脑。参见 [通知与收件箱](notifications.md#按机器)。
- 智能体完成：系统、声音、芯片。
- 按类别的自定义桌面通知声音。
- **Machines** —— 选择哪些机器可以在这台电脑上显示通知（本机、SSH 目标、已配对的 Orca 服务器）。某台已配对服务器的开关也会覆盖通过它接触到的工作；新添加的机器仍会发通知。参见 [通知与收件箱](notifications.md#按机器)。
- PR 检查失败。
- 有可用更新。

## Voice

- **Set up** —— 当没有选中可用模型时，Voice 会为你的语言建议一个设备端模型。Set up 会选中并下载它、请求麦克风权限并启用听写。你可以从列表中选择另一个模型。已有的本地模型下载可能需要更新；在依赖离线听写之前，从 Voice 设置或听写胶囊启动更新。
- **Microphone** —— 选择听写使用的输入设备。默认使用系统麦克风；当你不想要操作系统默认值时，可以选一个具体设备（例如耳机）。如果所选麦克风被拔出或不存在，Orca 会回退到系统默认并显示一条不阻塞的提示。
- **Test** —— 录制并回放一段麦克风样本。语音模型就绪时，Orca 还会显示其转写文本。
- **Stop After Silence** —— 在 Voice → Input 下，选择 30 秒、1 分钟、2 分钟或 Off。听写停止时 Orca 会保留已捕获的文本。
- **Dictation mode** —— **Toggle**（按快捷键开始 / 停止）、**Hold**（按住快捷键说话）或 **Auto**（按住说话或轻按切换）。
- **Dictation language** —— 选择 Whisper、SenseVoice 和 OpenAI 听写模型使用的语言。
- **Speech Model** —— 下载 / 选择一个设备端模型，或在粘贴 API key 后使用云端 OpenAI 模型：
  - **Parakeet TDT v3**（推荐）—— 多语种欧洲语言，离线。
  - **Parakeet TDT v2** —— 英语，更快。
  - **Parakeet Unified EN** —— 仅英语流式；需在 Voice 设置中下载。
  - **Nemotron 3.5** —— 带实时文本的流式转写。
  - **Zipformer** 系列 —— 中英双语流式；中文流式；**Zipformer Streaming KO**（韩语）。**Zipformer Streaming EN** 不再提供；已有选择会迁移到 Parakeet v2，可能需要你下载。
  - **Paraformer Bilingual** —— 中文方言 + 英语。
  - **Parakeet TDT-CTC JA** —— 日语。
  - **SenseVoice** —— 中 / 英 / 日 / 韩 / 粤语，自动语言检测。
  - **Whisper Tiny** —— 90 多种语言，准确率较低。
  - **GPT Transcribe** —— 云端；需要在同一面板下提供 OpenAI key。已保存的 GPT-4o Transcribe 选择会迁移到 GPT Transcribe。
- 你还可以配置 OpenAI 兼容的转写服务、选择设备端模型是否使用 GPU、添加个人或仓库词汇，以及移除填充词。
- 启用语音后，Orca 会在你第一次听写之前预先加载设备端语音模型。用 **Unload Speech Model** 选择何时释放那部分内存。
- **AI cleanup** 是可选的，默认关闭。它可以在插入前修正标点和口语更正，并在把听写文本、词汇和指令发送给所选智能体之前询问你。如果清理失败或超时，Orca 会插入原始文字。
- 听写胶囊显示已确定和待定的词，并让你完成或取消。设备端听写会在你停顿时逐短语插入。如果转写失败，你可以重试该录音。听写时按 Enter 或 Send 会等词完成后再发送。你也可以在[浏览器](browser/overview.md)的聚焦字段中用 Toggle 或 Auto 模式听写；Hold 模式无法检测页面内的按键释放。

## SSH

- SSH 工作区、目标、口令、默认私钥文件，以及批量主机管理。选中多台主机可以一起 **Test** 或 **Remove**；从 OpenSSH 配置列表中移除的主机会保持移除，直到你选择 **Restore removed hosts**。
- 高级：代理 / 跳板机；**Reuse SSH connection for faster setup**（系统 OpenSSH 多路复用；默认开启）；按主机的 **Allow this host's orca CLI to control Orca**。
- **Managed servers** —— Orca 会在空的 SSH 主机上安装并运行自己的服务器并保持更新；查看其版本和终端，对每个执行 **Update**、**Roll back**、**Recover** 或 **Stop…** / **Forget…**。每台 SSH 主机都运行在这个托管服务器上——旧的 Runtime 选择器已移除，无法运行它的主机会显示原因且不连接。参见 [SSH 工作区 → 托管 Orca 服务器](ssh.md#托管-orca-服务器)。
- Kerberos 主机：OpenSSH 配置里的 `GSSAPIAuthentication` 驱动系统 OpenSSH 认证（参见 [SSH 工作区](ssh.md)）。

## Remote Orca Servers

- 在一个服务器列表中配对并连接远程 Orca 运行时。用 **Add server** 粘贴访问链接、在 SSH 主机上安装，或配置 Cloud VM；每一行显示其状态，并把不常用的动作放在 **⋯** 菜单里。
- 把这个桌面应用公布为服务器并创建可撤销的访问链接。
- 为已配对的移动端主机设置本桌面的 **Machine name**；留空则使用检测到的电脑名。参见 [移动端伴侣](mobile.md#配对)。
- 为服务器路由的项目、终端和 provider 检查选择高级默认运行时。

## Shortcuts

- 完整键位表——每个绑定都可重新映射。
- Toggle Sleeping Workspaces 默认未绑定；如果你想要一个直达侧边栏睡眠工作区筛选的快捷键，就在这里分配。
- **Toggle Child Workspaces** 默认未绑定；在这里分配即可显示或隐藏父工作区的嵌套子工作区，与点击它的 **N children** 芯片效果相同。它作用于指针下的工作区，没有悬停时则作用于活动工作区。
- **Toggle Workspace Board** 默认未绑定；在这里分配即可用一个快捷键打开或关闭 Workspace Board。`workspace.openBoard` 的已有绑定继续有效。
- 关闭所有编辑器标签页默认在 macOS 上为 `Cmd+Option+W`，在 Windows / Linux 上为 `Ctrl+Alt+W`。
- **标签页导航默认值（新安装）：** 跨所有类型的下一个 / 上一个标签页是 `Cmd+Shift+]` / `Cmd+Shift+[`（Linux / Windows 上用 Ctrl）。同类型的下一个 / 上一个标签页是 `Cmd+Option+]` / `Cmd+Option+[`。上一个最近使用的标签页是 `Ctrl+Tab`。已有安装的自定义覆盖项保存在 `~/.orca/keybindings.json`。
- **Add Review Note** 默认为 `Cmd+Shift+A`（macOS）/ `Ctrl+Shift+A`（Windows / Linux）；可改键。
- **Send Review Notes to Agent** 默认未绑定；在这里分配即可不用鼠标打开活动工作区 diff 笔记的发送菜单。
- **Delete workspace** 默认在 macOS 上为 `Cmd+Shift+Backspace`，在 Windows / Linux 上为 `Ctrl+Shift+Backspace`。悬停你想删除的侧边栏工作区；Orca 仍会要求确认。

## Repository

- 按仓库的基础 ref 和钩子。
- 在工作区创建时自动运行的命令。
- 侧边栏用的仓库图标：选择一个图标、完整的可搜索 emoji 选择器、上传的图片、网站 favicon 或 GitHub 头像，然后选择预设或自定义十六进制徽章颜色。
- 针对提交信息、拉取请求详情和分支名的 Source Control AI 覆盖项。参见 [AI 动作配方](review/commit-push.md#按仓库的-ai-动作配方)。
- **Worktree Shared Paths** —— 从主检出实体化到每个新工作区的、被 git 忽略的路径（macOS 上尽可能用 APFS 克隆副本，否则用符号链接）。它与仓库内提交的 `orca.yaml` 中 `worktree.sharedDirectories` 以及 `.worktreeinclude` 互补（参见 [工作区](model/worktrees.md)）。

## Floating Workspace

- **Enable Floating Workspace** —— 为**不**绑定到仓库工作区的终端、浏览器和 markdown 标签页提供全局界面。
- **Terminal Directory** —— 新浮动终端标签页的起始目录（`~` = 主目录）。
- **Toggle Button Location** —— 浮动工作区开关按钮出现的位置；无论按钮放在哪里，键盘快捷键都有效。

## Plugins

- 打开 **Settings → Plugins**、使用状态栏右键菜单，或在文本字段之外按 `Cmd-Shift-X` / `Ctrl-Shift-X`。浏览目录、按类别或安装状态筛选，并启用或禁用已安装的插件。
- 插件可以增加主题、图标主题、语法高亮、自定义编辑器和其他能力。你也可以添加 git 市场源并管理已安装的版本。
- 插件系统默认开启。安装插件（包括通过 `orca://plugins` 链接）会打开一个复核界面。运行代码的插件在安装前需要你同意，一旦批准，它们对你的电脑有完全访问权限。只安装你信任的插件。插件工作进程在这台电脑上运行；SSH 工作区动作仍通过 Orca 路由。

## Experimental

- [活动页](activity.md) —— Slack 风格的工作区智能体事件流。
- 紧凑工作区卡片 —— 在布局仍处实验阶段时隐藏侧边栏里多余的副行。
- [智能体休眠](agents/hibernation.md) —— 暂停空闲的后台智能体，并在重新打开时自动恢复。
- **Agent Dashboard** —— Needs You / Working / Done（可选 Idle）智能体的看板，带搜索和项目 / 工作区 / PR 筛选；可在窗内或弹出式打开。**Show idle agents** 在看板的板级设置控件里，不在这里。参见 [智能体与会话](model/agents-sessions.md#智能体看板)。
- **Browser extensions** —— 重启后在本地浏览器配置档中启用 Chrome Web Store 扩展。参见 [按工作区的浏览器 → Chrome 扩展](browser/overview.md#chrome-扩展)。
- **Cloud VM** —— 为仓库拥有的按需环境（云沙箱、VM 或本地 Docker）显示配置控件和工作区 **Run on** 目标。设置指南和配方安装都在这个实验开关下。参见 [运行 Orca 的几种方式](ways-to-run.md#4-云-vm按工作区环境)。
- 尚未稳定的功能——行为可能变化。
