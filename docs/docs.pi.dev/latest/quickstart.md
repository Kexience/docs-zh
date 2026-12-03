---
source_url: https://docs.pi.dev/latest/quickstart
source_hash: sha256:d3d2ca438dc2fff747bae69deccf2bb512027825fe1c9b3a7b7f478f3c889850
translated_at: 2026-12-03T10:53:52+08:00
translation_version: 1
---

# 快速入门 [#quickstart]

Pi 在终端中运行，操作你机器上的文件。要使用它，你需要通过受支持的提供商访问某个模型。这可以是订阅、API 密钥或本地模型。

原生 Windows 环境请阅读 [Windows 安装](windows.md)；Android 请阅读 [Termux 安装](termux.md)。

## 1. 安装 Pi [#1-install-pi]

在 macOS、Linux 或 Windows 上使用安装脚本安装 Pi：

```bash tab="macOS / Linux"
curl -fsSL https://pi.dev/install.sh | sh
```

```powershell tab="Windows"
powershell -c "irm https://pi.dev/install.ps1 | iex"
```

两个安装脚本都会锁定所有依赖，并通过 `pi update` 更新 Pi。也可以从 npm 安装 Pi，这种方式不会锁定传递依赖，需要 Node.js 22.19 或更高版本：

```bash
npm install -g --ignore-scripts @earendil-works/pi-coding-agent
```

正常使用 npm 安装时，Pi 不需要依赖的生命周期脚本。

在 macOS 或 Linux 上使用 Nix，可从 Pi 的 flake 安装最新版本。Nix 会从源码构建 Pi：

```bash
nix profile add github:earendil-works/pi/stable
```

较旧的 Nix 版本请改用 `nix profile install`。用 `nix profile upgrade pi` 更新；`pi update` 无法更新 Nix 安装。若要锁定某个发布版本，可使用类似 `github:earendil-works/pi/v1.0.0` 的标签。

验证安装：

```bash
pi --version
```

## 2. 启动 Pi [#2-start-pi]

切换到希望 Pi 工作的目录，然后启动它：

```bash
cd /path/to/folder
pi
```

工作目录帮助 Pi 发现相关文件、指令和配置。Pi 也用它来归类保存的会话。

<p align="center"><img src="images/interactive-mode.png" alt="Pi 在终端中运行的界面，包含对话、输入编辑器和状态页脚" width="750"></p>

界面显示你的对话、用于输入提示词和命令的编辑器，以及显示当前目录、模型和会话状态的页脚。添加文件、执行命令、指挥进行中的工作和管理结果的方法，见[在终端中使用 Pi](usage.md)。

## 3. 选择模型 [#3-choose-a-model]

**模型（model）** 负责生成 Pi 的回复。**提供商（provider）** 是 Pi 访问该模型所使用的服务或账号。

在 Pi 中运行：

```text
/login
```

选择提供商，然后按提示使用订阅或保存 API 密钥。之后如果想换用其他可用模型，运行 `/model`。

受支持的提供商、环境变量认证、本地模型和自定义端点，见[选择模型与提供商](models.md)。

## 4. 交给 Pi 一个任务 [#4-give-pi-a-task]

Pi 会显示它执行的每次文件读取、搜索、命令和编辑。它不会在每次工具调用前询问。

输入一个与你的工作相符的任务，例如：

```text
Summarize @meeting-notes.md and save the action items to action-items.md.
```

```text
Explain how this repository is structured and how to run its checks.
```

```text
Compare @previous.csv with @current.csv and summarize the important changes.
```

在编辑器中输入 `@` 可以搜索文件，而不用输入完整路径。Pi 完成后，请检查它的回复以及任何被修改的文件。重要工作请使用版本控制或备份。对于不受信任或无人值守的工作，请使用容器或其他沙箱。见[安全](security.md)。

## 稍后继续 [#continue-later]

Pi 会自动保存会话。退出 Pi 后，在同一工作目录用下面的命令恢复最近的会话：

```bash
pi --continue
```

用 `/resume` 选择另一个已保存的会话。会话命名、分叉、压缩、导出和分享，见[继续或分叉会话](sessions.md)。

## 后续步骤 [#next-steps]

- [交互式使用 Pi](usage.md)：了解输入、命令、快捷键和排队消息。
- [添加指令](configuration.md#context-files)，让 Pi 在某个目录工作时始终遵循。
- [选择模型与提供商](models.md)。

### 选择定制 Pi 的方式 [#choose-how-to-customize-pi]

从满足需求的最轻量机制开始：

| 需求 | 从什么开始 |
|---|---|
| 为某个目录给 Pi 持久指令 | [`AGENTS.md`](configuration.md#context-files) |
| 在 `/` 菜单中复用一段提示词 | [提示词模板](prompt-templates.md) |
| 添加任务专用指令与配套文件 | [技能](skills.md) |
| 添加可执行工具、命令或事件处理器 | [扩展](extensions.md) |
| 构建自定义终端组件 | [终端 UI](tui.md) |
| 接入不受支持的模型服务 | [自定义提供商](custom-provider.md) |
| 安装或分发多个资源 | [Pi 包](packages.md) |

## 卸载 Pi [#uninstall-pi]

如果用 npm 安装的 Pi，运行：

```bash
npm uninstall -g @earendil-works/pi-coding-agent
```

如果使用安装脚本，请再次运行它并选择 **Uninstall Pi**：

```bash
curl -fsSL https://pi.dev/install.sh | sh
```

如果用 Nix 安装的 Pi，运行：

```bash
nix profile remove pi
```

以上方式都不会删除 `~/.pi/agent/` 中的配置、凭据、会话或已安装的 Pi 包。
