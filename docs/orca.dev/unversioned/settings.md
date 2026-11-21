---
source_url: https://orca.dev/docs/settings
source_hash: sha256:c4e2fe7f80febd9e978690f1b0a24e9158fb95f1c93c5c0c231a177fd5252525
translated_at: 2026-11-18T17:27:00+08:00
translation_version: 1
---

# 设置参考

设置按面板（pane）分组。所有内容都可以用 `Cmd-,` 打开设置后输入关键词搜索。本文档中的功能页会直接链接到相关面板。

## General（通用）

- **Orca CLI** —— 为 shell 和智能体注册随附的命令行工具。

- **Updates** —— 检查并安装更新。**Update Delay** 可选 None（默认）、1、3、7、14 或 30 天，即在版本发布后等待相应天数才提示更新。被延后提供的更新会显示它何时可用；选择 **Skip Delay Once** 可以不等延迟直接检查。若延迟设为 14 天或 30 天，某些版本可能在可用之前就已从更新源中撤下。**Check for Updates** 上的修饰键点击：

| 修饰键 | 效果 |
| --- | --- |
| **Shift+click** | 包含最新的 **RC** 预发布版 |
| **Cmd+click**（macOS）/ **Ctrl+click**（Windows/Linux） | 最新的 **perf** 标签预发布版 |
| **Option+click**（仅 macOS） | 选择一个**经过验证的本地 macOS 构建**（已做兼容性检查）。失败时会出现 "Could Not Use Local Build"，并提供 **Choose Another Build**。 |

- **Open in menu** —— 选择工作区 **Open in** 菜单里的应用。VS Code / Insiders 会为 SSH 工作区启用 **Remote SSH** 打开方式；其他编辑器仍只支持本地路径。

- **UI zoom** —— 按安装实例生效的 UI 缩放。

- **Default new-worktree name** —— 自定义前缀，或使用海洋生物名。

- **Format on Save** —— 默认关闭。启用后可为每个项目配置格式化工具和包含模式。参见 [Monaco 编辑器 → 保存时格式化](https://orca.dev/docs/editing/monaco#format-on-save)。

- **Default Markdown view** —— 选择 Markdown 文件的打开方式。参见 [富文本 Markdown 编辑器](https://orca.dev/docs/editing/markdown)。

- **Insert Final Newline** —— 可选择在保存文件时补一个结尾换行。

- **Editor Word Wrap** —— 文件编辑器的默认自动换行（默认开启）。可在文件标签页的 **⋯** 菜单或按 `Alt+Z` 切换。与 **Diff Word Wrap** 相互独立。

- **Reuse a preview tab when browsing files** —— 默认开启。关闭后，每次单击打开的文件都会占用一个独立标签页，而不是替换当前的预览标签页。

- **Collapse Unchanged Regions** —— 在单文件 diff 中折叠较长的未变更区块，同时保留少量上下文可见。需要看完整文件时可展开某个区块；**View all changes** 保留它自己的折叠布局。

## Appearance（外观）

- 主题、强调色、密度。主题选择器支持按名称搜索。已安装的插件可以为主题选择器增加应用主题和终端主题；某个应用主题也可能一并提供它的终端配色。

- UI 字体族；编辑器字体需单独开启（留空 = 跟随终端字体；填值则只覆盖文件编辑器和 diff）。

- 编辑器小地图开关。

- 状态栏开关，包括 **Resource Manager**（CPU/内存/会话、daemon 控制、工作区磁盘扫描；当你的项目位于已配对的 Orca 服务器上时，它会以服务器名分组列出该服务器的进程）。

- **Usage percentages** —— 在状态栏花名册上以 **% used**（已用百分比）或 **% remaining**（剩余百分比）显示各 provider 的限额。花名册现在默认显示更精简的 **Compact** 视图（除非你此前已选过其他视图）；**Detailed** 仍可在同一个选择器中切换。

- App Icon —— 在 Classic、Watercolor、Blue 之间循环切换 Dock 和窗口切换器中显示的应用图标。

- **Language** —— 界面语言的主控件。可在 System（跟随系统）、English、中文（简体）、繁體中文、한국어、日本語、Español、Deutsch、Русский 或 Türkçe 之间切换。设置搜索也支持用各语言的原生写法匹配 "language"（语言 / 語言 / 언어 / 言語 / Idioma），因此即使界面仍是英文也能搜到 Language。

## Chat（聊天）

在这里或在 **Agents** 下选择默认的 Chat / CLI 启动界面以及各智能体的覆盖设置。新安装默认使用 Terminal；已有的启动偏好会被保留。参见 [Chat UI](https://orca.dev/docs/agents/native-chat)。

- **Behavior** —— 设置后续消息是否排队、发送时是否移动滚动位置、空闲聊天智能体何时停止、重启后工作中的聊天是否恢复，以及受用量限制的聊天在限额重置后是否自动继续。新会话的权限默认值在 **Agents** 下设置；已存在的聊天保留它自己的模式。

- **Agents** —— 为每个受支持的智能体选择 Chat 或 CLI。该选择对从本桌面发起的启动都生效，包括 CLI、编排器以及手机中继启动。若未安装 Antigravity 的聊天运行时，其所在行会提供 **Install**；**Remove** 会停止它正在运行的聊天并移除运行时，但保留聊天历史。

- **Appearance** —— 选择聊天 **Font family**（带预览和已装字体建议）、**Text size** 和 **Code text size**（单位像素）、**Width**、**Contrast**。开启 **Match terminal interface** 后，整个聊天会使用你终端的字体和配色，并且之后更改终端主题时也保持同步；开启期间字体与字号控件被禁用。**Reset chat appearance** 可恢复默认值。

- **Inline visuals** —— 允许智能体在回复中展示图表、示意图和原型图。仅对新开始的聊天生效。

- **Chat naming** —— 默认情况下，新聊天会用它自己的智能体和账号来生成名称。可在 **Advanced** 下换用其他命名智能体；此前保存的命名命令和参数仍然有效。

## Git

- 默认基准引用（base ref）解析器。

- 提交签名选项。

- 外部 git 工具所用的编辑器。

- Auto-Rename Branch From Work —— 智能体开始工作后，重命名由 Orca 生成的海洋生物分支名。

- **GitHub API Budget** —— 来自本地 `gh` CLI 的剩余 REST（core）、Search 和 GraphQL 配额。当 PR 检查或 Tasks 停止刷新时很有用；如果数字看着正常但 GitHub 仍对实时调用限流，参见 [GitHub 错误排查](https://orca.dev/docs/github-errors)。

## Terminal（终端）

- 字体、主题、光标样式、内边距。

- Ghostty 导入。

- Warp 主题导入 —— 用 **Import themes from Warp** 导入你的 Warp YAML 主题（会按操作系统自动发现 Warp 的主题文件夹），或用 **Import from YAML** 导入任意存放 Warp 格式主题文件的文件夹。

- JIS 日元符号（¥）转为反斜杠（`\`），适用于 macOS 日语键盘。

- 新建本地终端标签页的 **Default shell**。留空则使用系统默认值；Windows 在可用时还会提供 PowerShell、Command Prompt 和 WSL。

- 自定义 Unix 默认 shell 的 **Shell arguments**，位于 **Default shell → Advanced** 下。选择 **-l (default)** 表示登录 shell，或选择 **Custom args** 并每行输入一个参数。自定义列表为空则不传任何参数。

- **Running terminal limit** —— 在 **Advanced** 下为每台电脑设置上限。默认是系统终端上限的一半，最多 4096；当 Orca 无法读取系统上限时为 256。更改该值不会关闭正在运行的终端。更新后请新开一个终端以使用新的终端宿主；较旧的远程服务器需要先升级才能修改其上限。

- **Allow TUI Clipboard Writes (OSC 52)** —— **默认开启**。允许 Zellij、tmux、Neovim、fzf、Grok（及类似工具）通过 PTY 写入系统剪贴板，包括在 SSH 连接上。若你更偏好过去的锁定行为，可将其关闭。

## Quick Commands（快捷命令）

- 保存的终端命令和智能体提示词预设，作用域可为全局或某个项目。每一行都有一个用于复制命令正文的控件。

- 用于查看和编辑命令列表的作用域筛选器。同一份列表会同步到[移动端伴侣应用](https://orca.dev/docs/mobile)。

- 在远程或多主机环境中，命令按其归属的 Orca 主机分组（**Saved on**）。主机归属与 Global/Project 作用域、以及命令实际运行的位置是两回事 —— 参见 [终端 → Quick Commands](https://orca.dev/docs/terminal#quick-commands)。

## Agents（智能体）

- 已安装的智能体 —— 检测到的 CLI，可启用或禁用。

- 每个智能体的启动默认值 —— 覆盖某个智能体的二进制路径或名称，并编辑其默认 **Command** 和 **Arguments**（以及环境变量）。结构化原生聊天使用同一份保存的命令和参数。这些启动设置是在工作区自身所在的主机上编辑的，因此远程或 SSH 工作区使用的是运行它的那台机器上的设置。

- 启用或禁用检测到的智能体，让启动菜单只显示你想用的 CLI。

- **Agent permissions** —— 为新的终端会话和结构化聊天会话选择 **Manual**、**Auto** 或 **Yolo**。**Auto** 让受支持的智能体（Claude、Claude Agent Teams 和 Codex）自行批准常规操作；选择它之后，可用 **Other agents** 为不支持 Auto 的智能体设置 Manual 或 Yolo。已存在的聊天保留当前模式，而带有自定义启动参数的智能体在你用预设替换这些参数之前保持不变。

- **Folder trust** —— 首次在新仓库中启动智能体时，选择是由 Orca 为该智能体信任此仓库，还是让每个智能体自行询问。你已在使用的仓库保持原有行为。该选择可在此仓库的设置中修改。参见 [Codex in Orca](https://orca.dev/docs/agents/codex) 和 [受支持的智能体](https://orca.dev/docs/agents/supported)。

- **Share Codex history across accounts** —— 默认开启。当你切回系统默认账号时，来自 Orca 托管账号的历史也会出现在 `~/.codex` 中。关闭此项只会停止新的共享，不会删除已有历史。较旧的 SSH 或 WSL 主机需要先升级，才能在该主机上使用此设置。

- **Run each Codex terminal on its own server** —— **默认开启**。可让 Codex 标签页在 Orca 中的状态和关闭行为保持正确；关闭它会改用 Codex 的共享服务器及其 agents 总览。仅对新终端生效。当由你自行启动的 Codex 共用某个服务器时，会出现配套提示 **Warn when a Codex tab shares a server**。参见 [Codex in Orca](https://orca.dev/docs/agents/codex)。

- Claude、Codex、OpenCode、Devin、Antigravity 和 GLM Coding Plan 的账号列表。在 Linux 上，无法加密的已保存凭据会在此处以警告标出。每个 Claude 账号都保有自己的配置文件夹；当你的默认浏览器已登录另一个 Claude 邮箱时，添加账号会提供 **Copy sign-in link instead**。Antigravity 账号行还会显示其聊天运行时的安装状态，并允许你为该主机安装或移除。

- OpenCode Go 会话 cookie —— 粘贴完整的 `opencode.ai` Cookie 请求头（包含 `__Host-console_session`）以显示 Go 的速率限制。仅提供 `auth` cookie 是不够的。

- 每个智能体的启动钩子。

- **Agent status hooks** —— 在 Orca 中显示 working / waiting / done 状态。切换后无需重启应用即可生效（包括 Windows WSL 钩子中继）。CLI：`orca agent hooks on|off|status`。

- **Keep computer awake** —— **On**（持续保持唤醒）、**Agent**（仅在智能体工作时保持唤醒）或 **Off**。桌面状态栏上也有同一控件，名为 **Caffeinate**（咖啡图标）。在已配对的网页客户端中隐藏。

- **Skill freshness** —— Agents 面板和 skill 卡片仍会显示完整状态。侧边栏导航只对需要处理的 skill 打徽标（**Update available**、**Needs attention** / 需要查看）；健康、加载中和可选但未安装的行则保持静默。用对话框中的 **Update** 可在后台刷新全局 skill（无需终端）。进度显示在状态栏上；关闭对话框不会取消该次运行。参见 [Orca skills](https://orca.dev/docs/cli/skills#keep-skills-up-to-date)。

## Browser（浏览器）

- Profiles（参见 [浏览器使用配置（profiles）](https://orca.dev/docs/browser/profiles)）。

- **Password manager** —— 启用已保存的登录信息，管理或导入它们；参见 [密码管理器](https://orca.dev/docs/browser/overview#password-manager)。

- Default Zoom —— 应用于新打开浏览器标签页的缩放级别（通过 Cmd+滚轮做的单标签页调整会单独记住）。

- Design Mode 默认值。

- Devtools 需手动开启。

- **Remote server workspaces** —— 选择 **This device** 让新的配对运行时浏览器页面在本桌面渲染，或选择 **Server (streamed)** 让它们在服务器上渲染。流量始终经过远程服务器，且该选择只对新页面生效。参见 [每工作区浏览器 → 远程工作区](https://orca.dev/docs/browser/overview#remote-workspaces)。

- **Browse through SSH workspace hosts** —— 让浏览器流量和 DNS 经由各工作区的 SSH 主机。关闭后则改为从本设备发起浏览。

- **Link Routing** —— 决定来自终端、Markdown 和编辑器的 http(s) 链接是在 Orca 的浏览器中打开还是用系统浏览器打开。嵌套项 **Hold Shift…** 会在单击一次时反转该默认行为（`⇧⌘-click` / `Shift+Ctrl+click`）。参见 [每工作区浏览器](https://orca.dev/docs/browser/overview#link-routing)。

- **Terminal URL clicks** —— 选择直接点击 URL 时是弹出操作菜单、直接打开，还是需要按修饰键；中键点击 URL 的行为另行配置。

- **Show terminal link actions** —— **默认开启**。直接单击终端链接会弹出一个紧凑的操作浮层。关闭后需要 `⌘`-click / `Ctrl`-click。参见 [终端 → 链接操作](https://orca.dev/docs/terminal#link-actions)。

- **Default Search Engine** —— 当你在浏览器地址栏或[新标签页万能框](https://orca.dev/docs/model/quick-open#new-tab-omnibox)中输入非 URL 文本时使用。

## Artifacts（产物）

- **Orca account** —— 登录（与 Orca Relay 属同一账号体系）以发布和管理共享文件。

- **Allow publishing public artifact links** —— **默认关闭**。这是设备级开关：开启后，你、智能体以及本机上的 `orca` CLI 可以上传最大 **10 MiB** 的 HTML/Markdown 并生成公开查看链接。关闭它不会删除已有链接。

- **Show Artifacts** / 侧边栏快捷入口 —— 打开 Artifacts 列表，以搜索、预览、复制或删除账号下的链接。

- **Ask Before Deleting Artifacts** —— 在让公开链接失效前要求确认（可选）。

- 在打开的本地 HTML 页面或 Markdown 编辑器中用 **Share as artifact** 分享，或通过 `orca artifacts …` 分享。参见 [CLI 参考 → Artifacts](https://orca.dev/docs/cli/reference#artifacts)。

## Integrations（集成）

- GitHub OAuth。

- Linear API token。

- Jira —— Cloud（邮箱 + API token）或自托管 Server/Data Center（PAT 或用户名/密码）。参见 [Jira 条目抽屉](https://orca.dev/docs/review/jira)。

- Bitbucket Cloud —— 用 **Email & API token**（默认）或 **Access token** 进行 **Connect**。Orca 会在保存前校验凭据。`ORCA_BITBUCKET_*` 环境变量优先级更高，并会隐藏 Connect / Disconnect。已保存的凭据留在本机 —— 在[远程 Orca 服务器](https://orca.dev/docs/remote-servers)上，应改为在服务器上设置环境变量。参见 [托管评审](https://orca.dev/docs/review/github)。

- MiniMax —— 粘贴 MiniMax 会话 cookie（来自 `platform.minimax.io/console/usage`），以启用 MiniMax CLI 的本地用量与速率限制跟踪。可选的 group ID 和 usage models 字段会覆盖从 cookie 中推断出的默认值。

- MCP 服务器。仓库级的 MCP 设置会保留在你选择它们的那台主机上。

## Notifications（通知）

- 智能体完成：系统通知、声音、chip。

- 按类别自定义桌面通知声音。

- **Machines** —— 选择哪些机器可以在这台电脑上显示通知（本机、SSH 目标、已配对的 Orca 服务器）。某台已配对服务器的开关也会覆盖通过它访问的工作；新添加的机器仍会发出通知。参见 [通知与收件箱](https://orca.dev/docs/notifications#per-machine)。

- PR 检查失败。

- 有可用更新。

## Voice（语音）

- **Set up** —— 当尚未选中可用模型时，Voice 会为你的语言推荐一个端侧模型。Set up 会选中并下载它、请求麦克风权限并启用听写。你也可以从列表中另选模型。已有的本地模型下载可能需要更新；在依赖离线听写之前，请从 Voice 设置或听写胶囊中启动更新。

- **Microphone** —— 选择听写使用的输入设备。默认使用系统麦克风；当你不想用操作系统默认设备时（例如耳机），可指定具体设备。若所选麦克风被拔出或不存在，Orca 会回退到系统默认设备并显示一条非阻塞提示。

- **Test** —— 录制并回放一段麦克风样本。语音模型就绪时，Orca 还会显示其转写结果。

- **Stop After Silence** —— 在 Voice → Input 下可选择 30 秒、一分钟、两分钟或 Off。听写停止时，Orca 会保留已捕获的文本。

- **Dictation mode** —— **Toggle**（按快捷键开始/停止）、**Hold**（按住快捷键说话）或 **Auto**（按住说话或轻按切换）。

- **Dictation language** —— 选择 Whisper、SenseVoice 和 OpenAI 听写模型所使用的语言。

- **Speech Model** —— 下载/选择一个端侧模型，或在粘贴 API key 后使用云端 OpenAI 模型：

  - **Parakeet TDT v3**（推荐）—— 多语种欧洲语言，离线。

  - **Parakeet TDT v2** —— 英语，速度更快。

  - **Parakeet Unified EN** —— 仅英语的流式识别；需在 Voice 设置中下载。

  - **Nemotron 3.5** —— 带实时文本的流式转写。

  - **Zipformer** 系列 —— 中英双语流式；中文流式；**Zipformer Streaming KO**（韩语）。**Zipformer Streaming EN** 已不再提供；已有的选择会切换到 Parakeet v2，可能需要你手动下载。

  - **Paraformer Bilingual** —— 中文方言 + 英语。

  - **Parakeet TDT-CTC JA** —— 日语。

  - **SenseVoice** —— 中 / 英 / 日 / 韩 / 粤语，自动语言检测。

  - **Whisper Tiny** —— 90+ 种语言，准确率较低。

  - **GPT Transcribe** —— 云端；需要在同一面板中提供 OpenAI key。此前保存的 GPT-4o Transcribe 选择会迁移到 GPT Transcribe。

- 你还可以配置一个兼容 OpenAI 的转写服务、选择端侧模型是否使用 GPU、添加个人或仓库词表，以及去除语气词。

- 启用语音后，Orca 会在你首次听写之前预先加载端侧语音模型。可用 **Unload Speech Model** 选择何时释放这部分内存。

- **AI cleanup** 是可选项，默认关闭。它能在插入前修正标点和口语更正，并会在把听写文本、词表和指令发送给你选定的智能体之前征求确认。若清理失败或超时，Orca 会插入原始文字。

- 听写胶囊会显示已确认和待定的词，并允许你完成或取消。端侧听写会在你停顿时逐句插入。若转写失败，你可以重试该次录音。听写过程中按 Enter 或 Send 会先等待文字就绪再发送。你也可以用 Toggle 或 Auto 模式在[浏览器](https://orca.dev/docs/browser/overview)的聚焦输入框中听写；Hold 模式无法检测页面内按键松开。

## SSH

- SSH 工作区、目标、口令、默认身份文件，以及主机批量管理。可多选主机一起 **Test** 或 **Remove**；从 OpenSSH 配置列表中移除的主机会保持移除状态，直到你选择 **Restore removed hosts**。

- 高级：代理 / 跳板主机；**Reuse SSH connection for faster setup**（系统 OpenSSH 多路复用；默认开启）；按主机的 **Allow this host's orca CLI to control Orca**。

- **Managed servers** —— Orca 会在空的 SSH 主机上安装并运行自己的服务器，并保持其更新；可查看其版本和终端，并对每台服务器执行 **Update**、**Roll back**、**Recover** 或 **Stop…** / **Forget…**。所有 SSH 主机都运行在这个托管服务器上 —— 旧的 Runtime 选择器已移除，无法运行它的主机会显示原因且不会连接。参见 [SSH 工作区 → 托管 Orca 服务器](https://orca.dev/docs/ssh#managed-orca-server)。

- Kerberos 主机：OpenSSH 配置中的 `GSSAPIAuthentication` 决定系统 OpenSSH 的认证方式（参见 [SSH 工作区](https://orca.dev/docs/ssh)）。

## Remote Orca Servers（远程 Orca 服务器）

- 在同一个服务器列表中配对并连接远程 Orca 运行时。用 **Add server** 粘贴访问链接、在 SSH 主机上安装，或配置一台云 VM；每行都会显示其状态，并把不常用操作放在 **⋯** 菜单里。

- 把这台桌面应用对外宣告为服务器，并创建可撤销的访问链接。

- 设置本桌面用于配对移动端主机的 **Machine name**；留空则使用检测到的计算机名。参见 [移动端伴侣应用](https://orca.dev/docs/mobile#pairing)。

- 为服务器路由的项目、终端和 provider 检查配置高级默认运行时选择。

## Shortcuts（快捷键）

- 完整键位表 —— 每个绑定都可重新映射。

- Toggle Sleeping Workspaces 默认未绑定；若你希望为侧边栏的休眠工作区筛选提供直达快捷键，可在此分配。

- **Toggle Child Workspaces** 默认未绑定；在此分配后，可显示或隐藏某个父工作区下嵌套的子工作区，效果等同于点击它的 **N children** 标签。它作用于指针下的工作区，若未悬停任何对象则作用于当前活动工作区。

- **Toggle Workspace Board** 默认未绑定；在此分配后可用一个快捷键打开或关闭 Workspace Board。已有的 `workspace.openBoard` 绑定继续有效。

- 关闭全部编辑器标签页默认在 macOS 上是 `Cmd+Option+W`，在 Windows / Linux 上是 `Ctrl+Alt+W`。

- **标签页导航默认值（新安装）：** **跨所有类型**的上一个/下一个标签页为 `Cmd+Shift+]` / `Cmd+Shift+[`（Linux/Windows 上为 Ctrl）。同类型内的上一个/下一个为 `Cmd+Option+]` / `Cmd+Option+[`。上一个最近标签页为 `Ctrl+Tab`。已有安装会保留 `~/.orca/keybindings.json` 中的自定义覆盖。

- **Add Review Note** 默认是 `Cmd+Shift+A`（macOS）/ `Ctrl+Shift+A`（Windows / Linux）；可重新映射。

- **Send Review Notes to Agent** 默认未绑定；在此分配后，无需鼠标即可为当前活动工作区的 diff 备注打开发送备注菜单。

- **Delete workspace** 默认在 macOS 上是 `Cmd+Shift+Backspace`，在 Windows / Linux 上是 `Ctrl+Shift+Backspace`。请先悬停到你要删除的侧边栏工作区；Orca 仍会要求确认。

## Repository（仓库）

- 按仓库设置的基准引用与钩子。

- 创建工作区时自动运行的命令。

- 侧边栏的仓库图标：可选择图标、完整的可搜索 emoji 选择器、上传的图片、网站 favicon 或 GitHub 头像，然后挑选预设或自定义十六进制徽标颜色。

- Source Control AI 对提交信息、拉取请求详情和分支名的覆盖设置。参见 [AI 操作配方](https://orca.dev/docs/review/commit-push#per-repo-ai-action-recipes)。

- **Worktree Shared Paths** —— 需要从主检出实体化到每个新工作区的、已被 gitignore 的路径（在 macOS 上尽可能用 APFS 克隆复制，否则用符号链接）。它是对仓库中已签入的 `orca.yaml` 里 `worktree.sharedDirectories` 以及 `.worktreeinclude` 的补充（参见 [工作区](https://orca.dev/docs/model/worktrees)）。

## Floating Workspace（浮动工作区）

- **Enable Floating Workspace** —— 一个全局界面，用于放置**不**绑定到仓库工作区的终端、浏览器和 Markdown 标签页。

- **Terminal Directory** —— 新浮动终端标签页的起始目录（`~` = 主目录）。

- **Toggle Button Location** —— 浮动工作区开关出现的位置；无论按钮放在哪里，键盘快捷键都有效。

## Plugins（插件）

- 打开 **设置 → Plugins**、使用状态栏按钮，或在文本输入框之外按 `Cmd-Shift-X` / `Ctrl-Shift-X`。可浏览目录、按类别或安装状态筛选，并启用或禁用已安装的插件。

- 插件可以添加主题、图标主题、语法高亮、自定义编辑器以及其他能力。你还可以添加 git 市场源并管理已安装版本。

- 插件系统默认开启。安装插件（包括通过 `orca://plugins` 链接）会打开一个审阅界面。会执行代码的插件在安装前需要你同意，且一旦批准，它们将拥有对你电脑的完全访问权限。只安装你信任的插件。插件 worker 在本机运行；SSH 工作区的操作仍经由 Orca 路由。

## Experimental（实验性功能）

- [Activity 页面](https://orca.dev/docs/activity) —— 类似 Slack 的工作区动态流，展示智能体事件。

- 紧凑工作区卡片 —— 在该布局仍处于实验阶段时，隐藏侧边栏中冗余的第二行。

- [智能体休眠](https://orca.dev/docs/agents/hibernation) —— 暂停空闲的后台智能体，并在重新打开时自动恢复。

- **Agent Dashboard** —— Needs You / Working / Done（可选 Idle）智能体的看板，支持搜索以及项目/工作区/PR 筛选；可在窗口内打开或弹出为独立窗口。**Show idle agents** 位于看板自身的设置控件里，不在本页。参见 [智能体会话](https://orca.dev/docs/model/agents-sessions#agent-dashboard)。

- **Browser extensions** —— 重启后可在本地浏览器 profile 中启用 Chrome 应用商店扩展。参见 [每工作区浏览器 → Chrome 扩展](https://orca.dev/docs/browser/overview#chrome-extensions)。

- **Cloud VM** —— 为仓库自有的按需环境（云沙箱、VM 或本地 Docker）显示配置控件和工作区的 **Run on** 目标。配置指南与 recipe 安装都位于此实验性开关下。参见 [运行 Orca 的几种方式](https://orca.dev/docs/ways-to-run)。

- 尚未稳定的功能 —— 行为可能变化。
