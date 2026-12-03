---
source_url: https://omp.sh/docs/computer
source_hash: sha256:c406a0ff6f3026f70497d5961a7f0f8ff3d7ed5360ff92d86cb048f86ead833e
translated_at: 2026-12-03T10:47:16+08:00
translation_version: 1
---

# 桌面控制

> 让 omp 看见并操作你桌面上的应用，同时明确限制它何时可以接管你的键盘和指针。

桌面控制让 omp 在原生应用里工作：IDE、电子表格、邮件客户端、文件选择器或系统设置。它可以列出窗口、截图、读取应用暴露的控件、点击、输入、滚动、按快捷键、选择菜单命令，以及读写剪贴板。

它默认关闭。它能看见私密的屏幕内容并在真实应用里操作，所以一次误点可能发出消息或改掉设置。只在任务需要时打开它，只要任务生活在网页里，就改用[浏览器](web.md)。

## 试一试

为当前会话打开它：

```text
/computer on
```

omp 回答 **Computer use enabled for this session.** 然后先用一个只看不动的请求：

```text
List the windows of the Calendar app and describe what next Tuesday shows.
Do not click or type anything.
```

`/computer off` 再次关闭。不带参数的 `/computer` 切换开关。这些命令绝不会改动你已保存的设置。`/session info` 显示桌面控制是否生效。

## 选择浏览器还是桌面控制

用能完成任务的最窄的那个。

| 你想做的事 | 使用 |
| --- | --- |
| 读取或操作网页 | [浏览器](web.md) |
| 在你已登录的站点里工作 | [浏览器](web.md)，配你自己的 Chrome |
| 操作原生应用、系统对话框或文件选择器 | 桌面控制 |
| 使用浏览器自己的工具栏、菜单或设置 | 桌面控制 |
| 使用浏览器无法触达其控件的网页应用 | 先试浏览器，再试桌面控制 |

浏览器理解页面元素并停留在一个标签页里。桌面控制看到的是窗口和像素，对它来说浏览器只是另一个窗口。

## omp 如何操作桌面

omp 不是每次点击都调一个工具。它写一小段脚本，在代码单元里用内置的 `computer` 对象运行。一个脚本可以找到窗口、读取它并操作它：

```javascript
const win = await computer.window({ app: "Calendar" });
await win.screenshot();
const [today] = await win.find({ role: "button", title: "Today" });
await today.press();
```

你永远不用写这些脚本。描述应用、结果、omp 可以改什么，以及它必须在哪里停下。

omp 优先使用应用的无障碍控件：操作系统为辅助工具暴露的具名按钮、字段和菜单。操作具名控件比点击像素更可靠。对于画布和自绘界面，omp 退回截图和像素点击。

## 保持控制

### 后台优先

在应用允许时，omp 会把输入发到后台窗口。你的指针不动，你正在用的应用保留键盘。

有些应用和操作不接受后台输入。此时一次接管会把目标窗口带到前面执行一个操作，使用真实指针和键盘，然后把你应用的焦点还回去。`computer.takeover` 设置决定这何时可以发生：

| 取值 | 行为 |
| --- | --- |
| `fallback`（默认） | 后台优先。当某操作无法在后台运行时，omp 为那一个操作接管，然后把你应用的焦点还回去。omp 也可以针对某个具体操作请求接管。 |
| `foreground` | 由 omp 决定，不是模型。对已经在你前面的窗口，以及无法在后台运行的操作，它会接管。 |
| `always` | 由 omp 决定，不是模型。每个窗口操作都作为接管执行，之后归还焦点。 |
| `refuse` | 从不接管。无法在后台运行的操作会失败，模型也不能把窗口带到前面或打开会接管你键盘的菜单。 |

当你在同一台机器上继续工作、不想被打断时，选 `refuse`。

### 停止它

在机器任意处按 `Esc` 可停止一次接管。当前操作停止，且 omp 在该轮剩余时间里不再使用桌面。下一条消息之后桌面控制恢复。

后台操作不监听你的键盘，所以在别的应用里按 `Esc` 不会取消它们。如常按 omp 里的 `Esc` 来打断轮次。

在 macOS 和带 X11 的 Linux 上，接管会等你 5 秒没有输入或点击。在 macOS 上，如果你在 omp 正在操作的应用里输入或点击，omp 会停下、重新看窗口，并从它显示的内容继续。

> **注意：** 在 macOS 上密码字段持有键盘时，系统会对其他所有程序隐藏你的按键。此时 `Esc` 无法停止接管。请改为在 omp 里打断该轮次。

### 审批

桌面控制遵循你的[工具审批](approvals.md)设置，并把“看”和“动”分开：

- 看（列出窗口、截图、读取控件、读剪贴板）算作读取。
- 动（点击、输入、菜单命令、写剪贴板）算作代码执行。

在 `tools.approvalMode: write` 下，omp 看不询问，动之前询问。想每次桌面调用前都询问，或完全禁止桌面控制，加一条策略：

```yaml
tools:
  approval:
    computer: prompt   # or allow, or deny
```

一次审批允许 omp 操作桌面，但不等于批准每一个后果。omp 在发送、发布、购买、删除或修改安全设置之前仍会确认，除非你的请求已经点名了那个确切操作。屏幕上的文字不可信，不能给 omp 授权。

当脚本要求持久的前台控制时，omp 在任何审批模式下都会先问你。没人可问时，请求被拒绝。在没有人在场的专用机器上，你可以事先回答它：

```yaml
tools:
  approval:
    computer.control: allow
```

键要完全按上面写，它不嵌套在 `computer` 下。

## 为每个会话打开

在 `/settings` 里打开 **Computer**，或在配置文件里设置 `computer.enabled`：

```yaml
computer:
  enabled: true
  takeover: refuse
```

| 设置项 | 默认值 | 作用 |
| --- | --- | --- |
| `computer.enabled` | `false` | 让桌面控制在每个会话里可用。 |
| `computer.takeover` | `fallback` | omp 何时可以使用真实指针和键盘。见[后台优先](#后台优先)。 |
| `computer.display` | `active` | 截图覆盖哪个显示器：`active`（聚焦窗口所在显示器）、`all` 或某个显示器 ID。 |
| `computer.maxWidth` | `3840` | 截图最大宽度（像素）。 |
| `computer.maxHeight` | `2400` | 截图最大高度（像素）。 |

有些模型只接受更小的图片，所以 omp 可能把截图缩到这些限制之下。

## 授予操作系统权限

在 omp 里打开桌面控制只是一道门，操作系统还有自己的。

| 平台 | 要做什么 |
| --- | --- |
| macOS | 在 **System Settings** 的 **Privacy & Security** 下，为启动 omp 的应用（你的终端或 IDE）授予 **Screen Recording** 和 **Accessibility**。退出并重新打开该应用。 |
| Linux，X11 | 在图形会话里运行 omp。后台输入需要对 `/dev/uinput` 的写权限。 |
| Linux，Wayland | omp 第一次发输入时桌面会询问权限。授权持续到会话结束，不保存。截图需要安装 PipeWire。 |
| Windows | 在放着这些应用的桌面会话里运行 omp。 |

macOS 上没有 **Screen Recording** 时，截图会失败，其他应用的窗口标题读出来是空的。没有 **Accessibility** 时，omp 只能看，不能点击、输入或读取控件。

## 限制

- **Wayland：** omp 无法向后台窗口发输入，也无法把窗口带到前面。请自己先聚焦目标窗口。在像 sway 这样不提供远程桌面权限的合成器上，omp 完全无法发送输入。
- **锁屏：** 在 macOS 上 omp 工作时保持显示器唤醒，但它无法解锁已锁定的屏幕。屏幕锁定时多数操作会失败。
- **同时只有一个会话：** 同一时刻只有一个 omp 会话发送桌面输入。另一个会等几秒后以 `InputBusy` 失败。
- **不是沙箱：** 经批准的脚本对你的机器拥有与 omp 运行的任何其他代码相同的访问权限。
- **没有页面结构：** 桌面控制读不到网页的元素。网页请用浏览器。

## 故障排查

| 症状 | 解决方式 |
| --- | --- |
| **Computer use is unavailable in this session.** | 检查 `/session info`。桌面控制需要代码单元，所以确认 `eval.js` 或 `eval.py` 已启用。 |
| 截图失败，或窗口标题为空（macOS） | 为你的终端授予 **Screen Recording** 并重启终端。 |
| omp 能看见窗口但不能点击或输入（macOS） | 为你的终端授予 **Accessibility** 并重启终端。 |
| 操作以 `BackgroundUnavailable` 失败 | 应用不接受后台输入，且 `computer.takeover` 是 `refuse`。允许接管，或自己完成那一步。 |
| 操作以 `UserIntervened` 失败 | omp 操作时你输入或点击了。omp 会重新读窗口并继续。 |
| 操作以 `InputBusy` 失败 | 另一个 omp 会话正在使用桌面。等它或停掉它。 |
| omp 点错了控件 | 停掉它，让它重读窗口后再试。窗口移动或改变大小时位置会变。 |
| Wayland 又要求输入权限 | 预期行为。授权随会话结束。 |

## 相关

- [Web 与浏览器](web.md)：网页里的任何事都该优先用它
- [工具审批](approvals.md)：审批模式与逐工具策略
- [哪些数据会离开你的机器](privacy.md)：截图和其他上下文一样会发到你的模型 provider
- [设置](settings.md)：`computer.*` 设置放在哪里
