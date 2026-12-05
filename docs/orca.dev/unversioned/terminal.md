---
source_url: https://orca.dev/docs/terminal
source_hash: sha256:9ef8ed157d9df7977d10b5a2fdced114b2b4487dff216b779dbf8b9ee6996afa
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# 终端

Orca 的终端就是 VS Code 所用的那个基于 xterm.js 的终端，另外加了几项面向 AI 智能体工作流的增强。

![Ghostty 风格的终端——首次启动时导入你的 Ghostty 主题、字体和光标](https://orca.dev/whats-new/posters/ghostty-style-terminal.jpg)

Ghostty 风格的终端——首次启动时导入你的 Ghostty 主题、字体和光标

## 窗格与标签页

终端只是一种标签页——参见 [标签页、窗格与分屏布局](model/tabs-panes-splits.md)。拆分终端窗格会得到两个并排的 shell。即使终端窗格是其标签页里唯一的一个，它也带有关闭按钮。

智能体终端标签页会显示智能体身份以及实时状态：工作中、等待输入、已完成，或已完成但未读。对 Claude 和 Codex 来说，当 Orca 能把该窗格映射到对应会话时，标签页标题还可以显示 **AI Vault 会话名**（自定义标题 / 线程名）——手动重命名仍然优先。你移到后台的终端在回来时会挂接回自己的标签页，而不是打开一份重复的。临退出前刚关闭的窗格不会在重新启动时回来，把窗格拖出成独立标签页也不再会让它同时出现在两个标签页里。

## 智能体启动命令

在 macOS 和 Linux 上，很长或跨行的智能体启动命令会完整送达智能体，而不会被截断或逐行执行，启动命令也会以真正的 Enter 提交。这些适用于更新之后打开的终端；已经打开的终端保持原有行为，直到你重新打开它。

## TUI 剪贴板（OSC 52）

很多终端 UI（Zellij、tmux、Neovim、fzf、Grok）通过 **OSC 52** 而不是操作系统剪贴板 API 来复制。Orca **默认允许**这些写入，因此通过 SSH 从远程 / TUI 复制与本地体验一致。

开关：[Settings → Terminal → Allow TUI Clipboard Writes (OSC 52)](settings.md)。

## 搜索

`Cmd-F` 打开回滚内容内查找。查找栏会报告当前匹配和总数，并支持区分大小写、正则、匹配导航。再按一次 `Cmd-F` / `Ctrl-F` 可以聚焦并选中查询内容；`Escape` 关闭查找栏。它的聚焦与关闭行为与编辑器搜索栏一致。

## 链接操作

直接单击终端里的链接（HTTP / OSC 8 URL、文件路径、工作区、终端或任务句柄）会打开一个紧凑的动作弹层，而不是立即跳转。本地网页链接，以及属于某个合格 SSH 工作区或通过能力验证的已配对运行时的链接，都会提供 **Orca Browser** 和 **System Browser**；较旧的运行时只提供系统浏览器。网页链接还会得到 **Copy link**，它复制解析后的 URL（包括隐藏的 OSC 8 目标地址）而不关闭弹层——文件和工作的目标保持不变。`Cmd`-点击（macOS）/ `Ctrl`-点击（Windows / Linux）仍然直接打开，`Shift+Cmd` / `Shift+Ctrl`-点击仍然使用[链接路由](browser/overview.md#链接路由)的备选方式。

在 [Settings → Browser → Terminal URL clicks](settings.md) 下，选择普通 URL 点击是打开动作菜单、直接打开，还是等待修饰键。中键点击的 URL 行为单独设置。修饰键点击随时可用于一次性的另类路由。

可预览的 HTML 文件链接可以从本地、SSH 和已配对运行时的工作区在 Orca 中打开；远程文件行还会提供 **Download & open with default app**。如果链接的文件已经在同级工作区标签页中打开，Orca 会激活那个标签页而不是打开重复的一份。参见 [HTML 查看器](editing/viewers.md#html)。

在 [Settings → Browser → Show terminal link actions](settings.md) 下可以关闭这个弹层。关闭后，打开链接需要修饰键点击。

## 复制终端上下文

右键终端并选择 **Copy Context**，可以复制该窗格中有界的一段记录。当你想把最近的智能体输出粘贴到另一个工具、而又不想在 Orca 里开个分叉时，用它。

用终端标签页上下文菜单的 **Copy Session ID** 复制会话标识符，用于脚本、支持请求或其他工具。

## 重置终端

如果某个崩溃的程序让键盘或鼠标模式卡住，右键终端并选择 **Reset Terminal**。它会在宿主和窗格中清除残留的输入模式，而不会重启 shell——当 `Shift+Enter` 或修饰键不再能送达应用时很有用。

Orca 不再仅仅因为合理猜测某个程序已经死掉就关掉这些模式，所以活着的程序在 Ctrl+C 之后仍会保留它的键盘模式。SSH 终端也会像本地终端一样，在程序崩溃后做清理。

## 拖放文件与截图

把文件拖到终端上，就会把它的路径粘贴到提示符处。macOS 的截图缩略图可以拖进本地 Claude Code 终端或新工作区编辑器；Orca 会给智能体一份可读的临时图片副本，让它真的能打开它。如果某个被拖入的文件被跳过，提示会说明原因。

## 主题

终端配色主题可在 [Settings → Terminal](settings.md) 下配置。Orca 内置了一批流行主题，并允许你自定义其中任何一个。

如果你导入过 Ghostty 配色，在 Orca 里选择某个终端主题会应用该主题的配色。切换主题时不需要移除你的 Ghostty 配置。

## 颜色对比度

在 **Settings → Terminal → Rendering → Color Contrast** 下，选择 **Automatic** 让 Orca 保持终端文字可读，**Off** 保留你主题里的暗色和 Powerline 配色，或 **Custom** 把对比度目标设为 1 到 21。

## Ghostty 导入

如果你使用 Ghostty，Orca 可以在首次启动时导入它的主题、字体和光标配置。之后你可以从 [Settings → Terminal → Import from Ghostty](settings.md) 重新运行导入。

## Warp 主题导入

如果你在 Warp 里攒了不少主题，在 [Settings → Terminal](settings.md) 下的终端主题选择器里点击 **Import themes from Warp**，把它们导入为 Orca 终端主题。Orca 会扫描 Warp 在当前操作系统上的主题目录（macOS 上是 `~/.warp/themes`，Linux 上是 `$XDG_DATA_HOME/warp-terminal/themes`，Windows 上是 `%APPDATA%\warp\Warp\data\themes`），并让你挑选要导入的 YAML 主题。旁边的 **Import from YAML** 按钮用同一个选择器指向任意存放 Warp 格式 `.yaml` / `.yml` 文件的文件夹——当你把主题存在默认位置之外时很有用。

导入的主题会与 Orca 的内置主题一起出现在主题下拉列表中。

## 默认 shell

在 [Settings → Terminal](settings.md) 下为新的本地终端标签页选择默认 shell。留空则使用系统默认。在 Windows 上，选项包括 PowerShell、Command Prompt 和 WSL；当 `wsl.exe --status` 执行成功时会自动提供 WSL。该设置影响新的本地窗格；已有窗格和 SSH shell 保持当前行为。标签栏上的 **+** 下拉菜单也会显示一个子菜单，让你在不改变默认值的情况下用一个别的 shell 开一次性标签页。

要自定义 Unix 默认 shell，打开 **Advanced → Shell arguments**。保留 **-l (default)** 使用登录 shell，或选择 **Custom args** 并每行输入一个参数（例如把 `--rcfile` 及其路径分两行写）。把自定义列表留空则以不带参数的方式启动该 shell。参见 [终端设置](settings.md#terminal)。

### macOS 与 Linux 的 shell 启动

默认情况下，macOS 和 Linux 上的本地终端窗格会把系统 shell（`$SHELL`）作为**登录 shell**（`-l`）打开。使用默认参数时：

- **zsh** 会按顺序从 `$ZDOTDIR`（未设置则为你的主目录）读取 `.zshenv`、`.zprofile`、`.zshrc` 和 `.zlogin`。
- **bash** 会读取 `/etc/profile`，然后读取 `~/.bash_profile`、`~/.bash_login`、`~/.profile` 中第一个存在的文件。它**不会**自行读取 `~/.bashrc`。如果你的 `PATH` 或版本管理器设置（nvm、asdf、mise）写在 `~/.bashrc` 里，请在 bash 会读取的登录文件中 source 它——大多数发行版默认的 `~/.profile` 已经这么做了。

当 Orca 使用它的 bash 集成包装器时，它用 `--rcfile` 而不是 `-l` 启动 bash；该包装器会 source 同样的登录文件，但不会另外再 source `~/.bashrc`。

使用自定义 shell 时，你输入的参数会替换普通本地窗格默认的 `-l`。空列表表示不带参数：此时未经包装的交互式 bash 会读取 `~/.bashrc` 而不是登录文件。当终端守护进程不可用时，Orca 的 bash 或 zsh 集成可以覆盖自定义参数并保留登录启动。智能体启动、启动命令和一次性 shell 选择都不使用这个参数设置。

对于位于 WSL 文件系统（`\\wsl.localhost\...`）上的仓库，Orca 通过 `wsl.exe -d <distro>` 启动。对于在 WSL 中打开的 Windows 路径仓库，Orca 会把 cwd 转换成 `/mnt/<drive>/...`，并把放进一个登录 bash。

Orca 会在托管的 WSL 终端中自动提供 [Orca CLI](cli/overview.md)。

## 快捷键

- `Cmd-T` —— 在当前工作区新建终端标签页。
- `Cmd-Alt-T`（macOS）—— 用你的默认智能体新建智能体标签页。在 Linux 和 Windows 上这个组合键默认未绑定；请在 [Settings → Shortcuts](settings.md) 下分配一个（搜索 "New agent tab"）。每个受支持的智能体也各有自己的 "New agent tab" 动作——绑定一个组合键即可直接启动特定 CLI，而不经过默认智能体。
- `Cmd-W` —— 关闭当前标签页。
- `Cmd-\` —— 向右分屏。
- `Cmd-Shift-\` —— 向下分屏。

## 原生按键绑定

Orca 声明支持 kitty 键盘协议，因此终端应用能看到真正的 `Shift+Enter`、`Ctrl+Enter` 以及其他能识别修饰键的按键——这些绑定在 Orca 中与在 Ghostty、WezTerm 或你的原生终端里表现一致。在 macOS 上，`Option`/`Alt` 快捷键在默认的 **Auto** 模式下能在 ABC 键盘上送达终端应用。

![通过 kitty 键盘协议实现的原生按键绑定——Shift+Enter 之类会像在你的独立终端里一样精确送达智能体 CLI。](https://orca.dev/whats-new/posters/keyboard-native.jpg)

通过 kitty 键盘协议实现的原生按键绑定——Shift+Enter 之类会像在你的独立终端里一样精确送达智能体 CLI。

对于 macOS 上的日文 JIS 键盘，如果你希望物理日元键在终端会话中发送反斜杠，请启用 **Settings → Terminal → JIS Yen (¥) to Backslash (\)**。

## 浮动终端

浮动终端是一个全局 shell 界面，无论你在哪个工作区或标签页，都只差一个组合键。新安装默认开启。

- 用 `Cmd+Option+A`（macOS）/ `Ctrl+Alt+A`（Linux / Windows）切换。同一个组合键在面板已打开时聚焦它，在已聚焦时关闭它。
- 点击窗口边缘的浮动按钮，或在 [Settings → Terminal → Floating terminal](settings.md) 下把触发器移到状态栏。
- 在同一个设置里设定起始工作目录（默认 `~`），让新的浮动标签页落在你预期的位置。
- 浮动面板有自己的标签页，并支持编排设置——不必占用工作区窗格就能启动后台运行。

## 快速命令

快速命令保存你经常运行的终端命令，例如 `npm run dev`、`pnpm test`，或项目专用的配置脚本。它们也可以为 Claude、Codex 这类启动时提示型智能体保存可复用的提示词。在 **Settings → Quick Commands** 或标签栏的 **Add command** 按钮中创建，然后从工作区标签栏的快速命令分体按钮或终端上下文菜单运行它们。

每条命令都有一个标签、命令文本和作用域。全局适用的命令用 **Global**，只在某个仓库的工作区里显示的命令用 **Project**。标签栏按钮会打开一个新的终端标签页并运行该命令；终端上下文菜单可以把命令插入当前终端。用命令行上的复制控件（Settings 列表、标签栏菜单或[移动端快速命令](mobile.md#快速命令)）可以把命令正文放进剪贴板。

当你使用已配对的[远程 Orca 服务器](remote-servers.md)（或其他执行主机）时，选择器可以把**本地和远程**两组命令并排显示，并按主机标注（例如 *Local Mac* 和 *Orca Server*）。**Saved on** 表示命令存放在哪里；运行命令仍然在你在其中调用它的终端或工作区里执行——所以一条客户端拥有的命令可以在远程工作区里运行。不支持多主机快速命令的旧服务器会回退到仅本地列表。
