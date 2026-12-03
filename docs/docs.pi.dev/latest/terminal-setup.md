---
source_url: https://docs.pi.dev/latest/terminal-setup
source_hash: sha256:0fd10e0260b49e0c04b508d4b0eb4e9e0b8982311a0e5129927402d510614e3a
translated_at: 2026-12-03T10:53:52+08:00
translation_version: 1
---

# 配置你的终端 [#configure-your-terminal]

大多数现代终端无需额外设置即可配合 Pi 工作。当带修饰键的按键、滚动、链接、图片、颜色或输入法（IME）候选窗口定位不如预期时，请查阅本页。

Pi 使用扩展按键协议，让终端能区分 `Shift+Enter`、`Alt+Enter` 与普通的 `Enter`。终端代理、多路复用器和 IDE 内置终端可能会改动或丢弃这些信息。

## 故障排查 [#troubleshooting]

| 症状 | 从这里开始 |
|---|---|
| `Shift+Enter` 变成提交而不是换行 | 下面你所用终端的对应小节；tmux 请见[在 tmux 中运行 Pi](tmux.md) |
| `Alt+Enter` 不能排队后续消息 | [WezTerm](#wezterm)、[Alacritty](#alacritty) 或 [Windows Terminal](#windows-terminal) |
| 全屏滚动异常缓慢 | [iTerm2](#iterm2) |
| 链接可用但没有悬停预览 | [Ghostty](#ghostty) |
| 未检测到行内图片或颜色 | [覆盖检测到的能力](#override-detected-capabilities) |
| IME 候选窗口位置不对 | [WezTerm](#wezterm) 或 [IntelliJ IDEA](#intellij-idea-integrated-terminal) |
| 带修饰键的按键只在 tmux 内失效 | [在 tmux 中运行 Pi](tmux.md) |
| Pi 退出后，移动鼠标或打字会在 shell 提示符中插入 `[<35;12;5M` 或 `[;;;129:3u` 之类的文本 | [在 Pi 被杀掉后恢复终端](#recover-the-terminal-after-pi-was-killed) |

用 `/hotkeys` 查看 Pi 当前生效的快捷键。修改快捷键见[快捷键](keybindings.md)。

## Kitty [#kitty]

Kitty 无需额外配置即支持所需的键盘协议。

## iTerm2 [#iterm2]

常规终端模式无需额外配置即可使用。

### 修复全屏滚动缓慢 [#fix-slow-fullscreen-scrolling]

在全屏模式下，Pi 接管视口，因此 iTerm2 发送鼠标滚轮报告，而不是滚动终端原生历史。快速触控板手势可能因此每次只挪动约一行。

要改变这一行为：

1. 打开 **iTerm2 > Settings > Advanced**。
2. 搜索 **Trackpad scrolls fast?**。
3. 将其设为 **No**。

这是 iTerm2 的全局设置，也可能改变原生触控板滚动。相关行为跟踪见 [iTerm2 issue 9619](https://gitlab.com/gnachman/iterm2/-/work_items/9619)。

## Apple Terminal [#apple-terminal]

可用时，Pi 会启用增强按键报告。如果 Terminal.app 仍为 `Shift+Enter` 发送普通 Return 或 `ESC` + Return，Pi 会使用本地 macOS 修饰键回退，将其视为 `Shift+Enter`。未按住 Shift 的 `ESC` + Return 仍是 `Alt+Enter`。

该回退仅在 Pi 与 Terminal.app 运行在同一台 Mac 上时有效。当 Pi 通过 SSH 运行在另一台机器上时，它无法检查本地修饰键状态。

## Ghostty [#ghostty]

如果 `Alt+Backspace` 无效，请把下面的映射加入 Ghostty 配置：

```text
keybind = alt+backspace=text:\x1b\x7f
```

配置文件在 macOS 上位于 `~/Library/Application Support/com.mitchellh.ghostty/config`，在 Linux 上位于 `~/.config/ghostty/config`。

较早的 Claude Code 配置可能包含：

```text
keybind = shift+enter=text:\n
```

这会发送裸换行符，Pi 无法把它与 `Ctrl+J` 区分。如果添加它的唯一原因是为旧的 Claude Code 安装，请移除该映射。Pi 已把 `Ctrl+J` 绑定为换行替代，因此该映射看似有效，却仍会阻止 Pi 和 tmux 收到真正的 `Shift+Enter` 事件。

### 在全屏模式下打开链接 [#open-links-in-fullscreen-mode]

全屏模式下链接仍可点击，但 Pi 捕获鼠标输入时 Ghostty 不会显示通常的悬停下划线或 URL 预览。macOS 上按住 `Shift+Command`，Linux 上按住 `Shift+Ctrl`，即可使用 Ghostty 的原生链接处理。

## WezTerm [#wezterm]

WezTerm 通常通过 xterm 扩展按键报告 `Shift+Enter`。要显式启用 Kitty 键盘协议，请创建 `~/.wezterm.lua`：

```lua
local wezterm = require 'wezterm'
local config = wezterm.config_builder()
config.enable_kitty_keyboard = true
return config
```

### 在 macOS 上转发 Alt+Enter [#forward-altenter-on-macos]

在 macOS 上，WezTerm 默认把 `Option+Enter` 绑定为全屏。若想用它排队 Pi 的后续消息，请把下面条目加入你的 `config.keys` 表：

```lua
{
  key = 'Enter',
  mods = 'ALT',
  action = wezterm.action.SendString('\x1b[13;3u'),
}
```

完整的最小配置是：

```lua
local wezterm = require 'wezterm'
local config = wezterm.config_builder()
config.keys = {
  {
    key = 'Enter',
    mods = 'ALT',
    action = wezterm.action.SendString('\x1b[13;3u'),
  },
}
return config
```

### 在 WSL 中定位 IME 候选窗口 [#position-an-ime-candidate-window-in-wsl]

如果 WSL 中中日韩输入法候选窗口不跟随 Pi 的文本光标，请显示硬件光标：

```bash
export PI_HARDWARE_CURSOR=1
pi
```

也可以在 Pi 设置中把 `showHardwareCursor` 设为 `true`。

## Alacritty [#alacritty]

Alacritty 通常能报告 `Shift+Enter`。在 macOS 上，`Option+Enter` 可能以普通 `Enter` 到达。把下面内容加入 `~/.config/alacritty/alacritty.toml` 即可转发给 Pi：

```toml
[[keyboard.bindings]]
key = "Enter"
mods = "Alt"
chars = "\u001b[13;3u"
```

修改文件后重启 Alacritty。

## VS Code 内置终端 [#vs-code-integrated-terminal]

VS Code 1.109.5 及更新版本默认在内置终端中启用 Kitty 键盘协议。

对于较旧版本，请在 `keybindings.json` 中为终端添加 `Shift+Enter` 绑定：

```json
{
  "key": "shift+enter",
  "command": "workbench.action.terminal.sendSequence",
  "args": { "text": "\u001b[13;2u" },
  "when": "terminalFocus"
}
```

用户的 `keybindings.json` 通常位于：

- macOS：`~/Library/Application Support/Code/User/keybindings.json`
- Linux：`~/.config/Code/User/keybindings.json`
- Windows：`%APPDATA%\\Code\\User\\keybindings.json`

## Zed 内置终端 [#zed-integrated-terminal]

把这些绑定加入 Zed 的 `keymap.json`：

```json
{
  "context": "Terminal",
  "bindings": {
    "shift-enter": ["terminal::SendText", "\u001b[13;2u"],
    "ctrl--": ["terminal::SendText", "\u001b[45;5u"],
    "ctrl-alt-]": ["terminal::SendText", "\u001b[93;7u"]
  }
}
```

## Windows Terminal [#windows-terminal]

Windows Terminal 使用 Pi 的 Windows 与 WSL 快捷键默认值。完整列表见[快捷键](keybindings.md)。

### 转发 Shift+Enter [#forward-shiftenter]

当 Pi 原生运行在 Windows 上时，它会检查本地 Shift 键状态，并在按住 Shift 时把普通 Return 或 `ESC` + Return 视为 `Shift+Enter`。该回退在 WSL 或 SSH 下无效。如果 `Shift+Enter` 仍然提交，请显式转发它。

用 `Ctrl+Shift+,` 或 **Settings > Open JSON file** 打开 Windows Terminal 的 `settings.json`。把下面这个对象加入其 `actions` 数组：

```json
{
  "command": { "action": "sendInput", "input": "\u001b[13;2u" },
  "keys": "shift+enter"
}
```

完全关闭并重新打开 Windows Terminal，然后确认 `Shift+Enter` 在 Pi 中插入新行。

### 使用 Alt+Enter 发送后续消息 [#use-altenter-for-follow-ups]

Windows Terminal 默认把 `Alt+Enter` 绑定为全屏。因此 Pi 在 Windows 和 WSL 上使用 `Ctrl+Q` 发送后续消息。

若想改用 `Alt+Enter`，请配置 Windows Terminal 转发该键，并在 Pi 的 `keybindings.json` 中把 `app.message.followUp` 绑定为 `alt+enter`。见[快捷键](keybindings.md#assign-keybindings)。

## xfce4-terminal 与 Terminator [#xfce4-terminal-and-terminator]

这些终端无法可靠地区分带修饰键的 Enter 与普通 `Enter`，因此 `Ctrl+Enter` 或 `Shift+Enter` 之类的自定义绑定可能无效。

需要这些快捷键时，请使用支持现代扩展按键的终端，如 Kitty、Ghostty、WezTerm、iTerm2、Windows Terminal 或兼容的 Alacritty 构建。

## IntelliJ IDEA 内置终端 [#intellij-idea-integrated-terminal]

IntelliJ IDEA 的内置终端无法可靠区分 `Shift+Enter` 与普通 `Enter`。请用 `Ctrl+J` 换行，或在支持现代扩展按键的终端中运行 Pi。

如果 IME 候选窗口不跟随文本光标，请显示硬件光标：

```bash
export PI_HARDWARE_CURSOR=1
pi
```

## 覆盖检测到的能力 [#override-detected-capabilities]

Pi 会自动检测 OSC 8 超链接、行内图片协议和真彩色支持。终端代理或多路复用器可能让检测不准确。

| 能力 | 环境变量 | 设置 |
|---|---|---|
| 超链接 | `PI_HYPERLINKS=1\|0\|auto` | `terminal.hyperlinks: true\|false\|"auto"` |
| 行内图片 | `PI_IMAGE_PROTOCOL=kitty\|iterm2\|none\|auto` | `terminal.images: "kitty"\|"iterm2"\|false\|"auto"` |
| 真彩色 | `PI_TRUE_COLOR=1\|0\|auto` | `terminal.trueColor: true\|false\|"auto"` |

设置优先于环境变量。未设置值或 `auto` 都保留自动检测。

GNU screen 只有在 `~/.screenrc` 中设置 `truecolor on`（screen 4.7 或更新版本）时才转发真彩色，因此当 `TERM` 以 `screen` 开头时 Pi 使用 256 色。若你已启用该选项，请设置 `PI_TRUE_COLOR=1`。

只强制使用完整终端路径所支持的能力。不支持的转义序列可能破坏渲染。规范的值定义见[环境变量](environment-variables.md#pi-process-configuration)和[设置](settings.md)。

## 在 Pi 被杀掉后恢复终端 [#recover-the-terminal-after-pi-was-killed]

Pi 运行时会开启按键、鼠标和粘贴报告，全屏模式下还会开启备用屏幕，并在退出时关闭它们。如果 Pi 被杀死（`kill -9`、任务管理器、内存不足），这些状态会保持开启，shell 会把报告内容打进提示符。

真正的解决办法是找出杀死 Pi 的原因并阻止它。查看终端中的 `JavaScript heap out of memory`，或结束进程的脚本/IDE，并把发现的问题[提交 issue](https://github.com/earendil-works/pi/issues)。

要重置终端，请在受影响的窗格中运行下面的命令。仅仅再次启动并退出 Pi 是不够的。

bash 或 zsh：

```bash
printf '\e[<16u\e[=0;1u\e[>4;0m\e[?2004;1000;1002;1003;1004;1006l\e[?7;25h'
```

PowerShell：

```powershell
$e = [char]27; [Console]::Write("$e[<16u$e[=0;1u$e[>4;0m$e[?2004;1000;1002;1003;1004;1006l$e[?7;25h")
```

如果提示符仍显示 Pi 的最后一屏，再运行 `printf '\e[?1049l'` 或 `[Console]::Write("$([char]27)[?1049l")`。仅在这种情况下才运行，否则会干扰 shell 的行编辑器。

如果无法在窗格中输入，请在另一个标签页启动 Pi 并让它执行：“Reset my other terminal tab with the reset sequence from Pi's terminal-setup docs.”然后按修复后标签页中的 `Ctrl+C` 清除该行。

## 程序状态 [#program-status]

Pi 通过[程序状态协议（OSC 7501）](https://www.superlogical.com/rex/docs/build/program-status)报告其状态，使终端和智能体面板可以显示它正在工作、等待你输入、已完成或失败：

| 状态 | 时机 |
|---|---|
| `working` | 智能体运行或压缩正在进行。消息为会话名。 |
| `blocked` | 扩展对话框或登录正在等待你。消息为对话框标题。 |
| `done` | 一次运行完成。消息为会话名。 |
| `error` | 运行因不重试的错误结束。消息为错误的第一行。 |
| `idle` | Pi 已启动，或你取消了本次运行。 |

这些报告从不包含提示词或模型输出。Pi 只有在终端回应协议的支持查询后才会发送；tmux 和 screen 不转发它们。设置 `PI_PROGRAM_STATUS=1` 可不经询问直接发送，设为 `0` 则关闭。

## 程序恢复 [#program-resume]

Pi 通过[程序恢复协议（OSC 7577）](https://www.superlogical.com/rex/docs/build/program-resume)告诉终端如何在终端重启后恢复会话。支持该协议的终端会在环境中设置 `OSC7577_TOKEN`；Pi 仅在它被设置时才报告。

该命令包含恢复会话所需的一切，因为终端执行它时没有 Pi 的环境：会话 ID（若会话是从会话目录之外打开的，则为文件路径）、当这些文件夹不是默认值时的 `--agent-dir` 和 `--session-dir`，以及 Pi 启动时的限制与资源标志（按输入原样）：工具、扩展、技能、提示词模板、主题、上下文文件、系统提示词、项目信任、`--models`。例如 `pi --session <id> -t read,grep`。终端会在会话目录中执行它。其他标志被省略，因为会话保留自己的模型、思考级别和名称。你退出时 Pi 打印的命令与其相同，只是不带重复的标志。

Pi 在启动、恢复或分叉会话时更新该命令，并在新会话拥有第一条消息后更新一次。当新会话还没有消息时、当你退出时（`Ctrl+D`、连按两次 `Ctrl+C`、`/quit`），以及当 Pi 带标志启动而你从另一目录打开会话时（因为标志中的相对路径会指向别处），Pi 会移除该命令。当终端关闭或重启并结束 Pi 时，Pi 会保留该命令，以便终端恢复它。

终端只有在对某条命令有信任规则时才会恢复它。带 `flags` 表的 Rex 规则目前对 Pi 无效（Node 会覆盖 Rex 用来比对的命令行），因此请为你使用的每种标志组合各加一条规则，并按输入顺序排列标志。在 Rex 的 `init.lua` 中：

```lua
-- One rule per command: the words after `pi`, as Pi reports them.
local function trust_pi(name, ...)
	rex.set("resume.trust.pi_" .. name, { command = { "pi", ... } })
end

local id = rex.match.uuid
trust_pi("plain", "--session", id)
trust_pi("readonly", "--session", id, "-t", "read,grep,find,ls")
trust_pi("readonly_noext", "--session", id, "-t", "read,grep,find,ls", "--no-extensions")
-- A separate profile set with PI_CODING_AGENT_DIR and PI_CODING_AGENT_SESSION_DIR: absolute paths, before --session
trust_pi("work", "--agent-dir", "/home/you/.pi/work/agent", "--session-dir", "/home/you/.pi/work/agent/sessions", "--session", id)
```

如果 Pi 启动时用的组合没有任何规则列出，它会以普通 shell 回来，而不是不带标志地恢复。

Pi 启动时会从自身环境中移除 `OSC7577_TOKEN`，因此它启动的 shell、编辑器和扩展进程都无法替换它的命令或注册自己的命令。终端是否以及何时恢复某条命令由终端决定。
