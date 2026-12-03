---
source_url: https://omp.sh/docs/troubleshooting
source_hash: sha256:675595b69a6a89413ebd9aa484c43a43727088747811636677a6192c2d345aa5
translated_at: 2026-12-03T11:01:24+08:00
translation_version: 1
---

# 故障排查

> 把症状对应到修复办法，并在需要报缺陷时收集正确的细节。

在下面的表里找到你的症状。每行给出能用的最短修复。如果什么都不匹配，[收集诊断信息](#收集诊断信息)并[报缺陷](#报缺陷)。

三条命令能回答多数问题：

```sh
omp --version     # which omp is running
omp models        # which models omp can use
omp usage         # which accounts are signed in, and their limits
```

## 安装与 PATH

| 症状 | 解决方式 |
|---|---|
| 安装后 `omp: command not found` | 安装器把 `omp` 放在 `~/.local/bin`。把该文件夹加入 `PATH`，然后打开新终端。安装器在 **is not in your PATH. To add it, run:** 下打印了确切的行。 |
| 安装器说 **'omp' still resolves to** 另一个路径 | `PATH` 上更早的位置有旧安装。删除它，或把 `~/.local/bin` 移到它前面。 |
| 安装器说 **omp was downloaded to ... but cannot start** | 该二进制不能在这个系统上运行。后面的行显示错误；报缺陷时把它们一起附上。 |
| 更新后 `omp --version` 仍显示旧版本 | 运行 `omp update --check` 看有什么可用的，然后 `omp update`。加 `--force` 重装。检查 `which omp` 指向你更新的那份安装。 |
| 想把 omp 装在另一个文件夹 | 运行安装器前设置 `PI_INSTALL_DIR`。 |
| omp 启动时切到临时目录 | 你在家目录里启动它。请在项目文件夹里启动，或传 `--allow-home`。 |

见[安装与更新](install.md)。

## 登录

| 症状 | 解决方式 |
|---|---|
| **No model selected.** | 没有连接任何 provider。运行 `/login`，或设置 `ANTHROPIC_API_KEY` 这类 API key 变量，然后用 `/model` 挑一个模型。 |
| 浏览器登录到达不了 omp（远程机器、SSH、容器） | 在你自己的机器上的浏览器里完成登录，复制它最终停留的地址，粘贴进 omp：`/login <redirect URL>`。 |
| 想不启动会话就登录 | 运行 `omp login`，或 `omp login <provider>`。 |
| `omp usage` 说 **No credentials found.** | 还没有存任何东西。用 `/login` 或 `omp login` 登录。 |
| 某个登录失效了 | 用 `/login <provider>` 重新登录。若持续失败，先运行 `/logout <provider>`。 |
| 环境里的 API key 被忽略 | 检查该变量在启动 omp 的 shell 里已设置，且名字与[环境变量](env.md)一致。对 Anthropic，`ANTHROPIC_OAUTH_TOKEN` 优先于 `ANTHROPIC_API_KEY`。 |
| 另一台机器需要相同的登录 | 在第一台机器运行 `omp auth export`，在第二台运行 `omp auth import <file>`。把该文件当作密钥。 |

见 [Provider](providers.md)和[凭据与密钥](secrets.md)。

## 模型缺失

| 症状 | 解决方式 |
|---|---|
| `/model` 里没有你预期的模型 | 运行 `omp models <provider>` 看该 provider 为你的账号提供什么。如果 provider 缺失，登录它。 |
| 新模型没有出现 | 运行 `omp models refresh` 拉取新的模型列表。 |
| **Unknown model:** 后接你的文本 | 名字什么都没匹配到。运行 `omp models find <text>` 得到确切 ID。带 provider 前缀时 ID 必须精确：`openai/gpt-5.2`。 |
| `omp models` 打印 **No models available. Set API keys in environment variables.** | 没有连接任何 provider。用 `omp login` 登录或设置 key。 |
| 本地模型服务器没被检测到 | 检查服务器在运行，且 omp 看的是正确地址。见[环境变量](env.md)里的 `OLLAMA_BASE_URL`、`LM_STUDIO_BASE_URL` 和 `LLAMA_CPP_BASE_URL`。 |

见[模型与角色](roles.md)和[自定义与本地模型](custom-models.md)。

## 限流与用量限额

| 症状 | 解决方式 |
|---|---|
| 轮次因限流或用量限额错误失败 | 运行 `/usage` 查看每个账号的用量和限额。 |
| 你现在还想继续工作 | 用 `/switch <model>` 为本会话换一个模型。 |
| 想让工作在限额重置后继续 | 运行 `/schedule reset <prompt>`。omp 在限额重置时发送该提示词。 |
| 你有已存的重置 | 用 `/usage reset` 消耗它。 |
| 你经常撞到限额 | 在 `retry.fallbackChains` 里设置兜底模型，让 omp 自行移到下一个模型。见[模型与角色](roles.md)。 |
| 用量数字看起来过期 | 运行 `omp usage invalidate`，然后 `omp usage`。 |

omp 会自行重试失败的请求（`retry.enabled`，默认开，最多 `retry.maxRetries` 次尝试，默认 `10`）。见[速度、用量与成本](usage.md)。

## 缓慢或卡住的轮次

| 症状 | 解决方式 |
|---|---|
| omp 还在工作，你想让它停 | 按 `Esc`。你的会话及其历史保持完好。 |
| 某个轮次中途失败 | 按 `F5` 或运行 `/retry`。 |
| 发往 provider 的请求一直以同样方式失败 | 运行 `/fresh` 重置与 provider 的连接状态，然后重试。对话记录不变。 |
| 长会话后期一切都变慢了 | 上下文满了。运行 `/context` 看什么在占用它，然后 `/compact`。见[上下文与压缩](context.md)。 |
| omp 在等待，你不知道等什么 | 运行 `/jobs` 看后台任务，`/hub` 看子代理。待处理的审批或提问也会阻塞轮次。 |
| shell 命令永不返回 | 它可能在等输入。按 `Esc`，然后让 omp 不带提示地运行它，或在后台运行。 |
| 是模型慢，不是 omp 慢 | 在支持的模型上试 `/fast`，或用 `/switch` 换模型。 |
| 界面本身迟钝或冻住 | 运行 `/debug` 并选择 **Report: performance issue**。如果无法输入，从另一个终端运行 `omp debug profile <pid>`。 |
| omp 在提示词出现前挂住 | 用 `PI_DEBUG_STARTUP=1 omp` 启动以打印每个启动阶段，并记下最后显示的那个。 |

## 终端显示

| 症状 | 解决方式 |
|---|---|
| 屏幕错乱或错位 | 按 `Alt+L` 重绘。 |
| `Shift+Enter` 发送消息 | 你的终端不上报该键。换行用 `Ctrl+J` 或 `Alt+Enter`。 |
| `Ctrl+Enter` 没反应 | Windows Terminal 不发送它。用 `Ctrl+Q`。 |
| 图片显示为破碎字符，或根本不显示 | 把 `PI_FORCE_IMAGE_PROTOCOL` 设为与你终端匹配的 `kitty`、`iterm2`、`sixel` 或 `none`。 |
| 动画闪烁或分心 | 用 `--motion reduced` 或 `--motion none` 启动，或设置 `tui.motion`。 |
| Windows 上粘贴图片没反应 | 用 `Alt+V`。 |
| 颜色、链接或通知不工作 | 运行 `/debug` 并选择 **Test: terminal protocols**，查看你的终端支持什么。 |
| 你需要在缺陷报告里描述终端 | 运行 `/debug` 并选择 **View: terminal state**。 |

按键问题见[快捷键](keybindings.md)，颜色和符号见[主题与状态栏](themes.md)。

## MCP 服务器

| 症状 | 解决方式 |
|---|---|
| 某个服务器的工具缺失 | 运行 `/mcp list` 看每个服务器的状态，然后 `/mcp test <name>` 试连接并读错误。 |
| 服务器连接较晚或掉线 | 运行 `/mcp reconnect <name>`。要重新加载每个服务器及其工具，运行 `/mcp reload`。 |
| 服务器需要你重新登录 | 运行 `/mcp reauth <name>`。 |
| 服务器已列出但被关闭 | 运行 `/mcp enable <name>`。 |
| 慢服务器超时 | 用 `OMP_MCP_TIMEOUT_MS`（毫秒）调高请求限制。默认 `30000`。 |
| 慢服务器在会话启动时还没就绪 | 交互式启动默认等 `250` 毫秒，之后服务器在你工作时继续连接。调高 `mcp.startupTimeoutMs` 等更久。 |
| 完全没有 MCP 服务器加载 | 检查你是否用 `--no-tools` 启动。 |
| 服务器宕掉时 CI 运行应失败 | 设置 `OMP_MCP_REQUIRE_READY=1`。 |

见 [MCP 服务器](mcp.md)。

## 插件、扩展与技能

| 症状 | 解决方式 |
|---|---|
| 插件没有加载 | 运行 `omp plugin doctor`。加 `--fix` 让它修复能修的部分。 |
| 你不知道加载了什么 | 在会话里运行 `/extensions`，或从 shell 运行 `omp plugin list`。 |
| 插件的新技能或命令没出现 | 运行 `/reload-plugins`。扩展钩子和工具需要重启。 |
| 插件已安装但未激活 | 运行 `omp plugin enable <name>`。 |
| 你怀疑某个扩展引起问题 | 用 `omp --no-extensions` 启动。如果问题消失，在 `/extensions` 里逐个重新打开扩展。 |
| 某个技能没出现 | 运行 `omp skill list` 看这个文件夹里的会话加载哪些技能，以及警告。 |
| 某个设置没有效果 | 运行 `omp config get <key>` 看 omp 用的值。项目设置文件、环境变量或启动参数可能覆盖你的。 |

见[插件与市场](plugins.md)、[技能](skills.md)和[设置](settings.md)。

## 收集诊断信息

### 在会话内部

运行 `/debug` 打开调试菜单。

| 菜单项 | 你得到什么 |
|---|---|
| **Report: dump session** | 一个报告包，立即写出。 |
| **Report: performance issue** | 你复现问题期间的一份 CPU 剖析，然后是一个报告包。 |
| **Report: memory issue** | 内存统计和一个报告包。 |
| **View: recent logs** | 最后 50 条日志。 |
| **View: system info** | 关于你环境的细节。 |
| **View: terminal state** | omp 检测到的关于你终端的信息。 |
| **Test: terminal protocols** | 样式、链接、图形和通知的视觉测试。 |
| **Export: TUI transcript** | 把可见对话导出为文本文件。 |

### 从另一个终端

会话对输入无响应时用 `omp debug`。它需要正在运行的 omp 的进程 ID，可用 `ps` 找到。

```sh
omp debug profile 12345              # 10-second CPU profile
omp debug profile 12345 --seconds 30
omp debug report 12345               # the same bundle as "Report: dump session"
omp debug memory 12345               # memory statistics and a bundle
```

结果保存在 `~/.omp/reports`，命令会打印路径。`omp debug` 只对运行中的 omp 会话有效。完全冻住的会话无法响应；这种情况请改发日志文件。

### 日志与会话副本

| 你需要 | 从哪里拿 |
|---|---|
| 日志文件 | `~/.omp/logs`，每天和每个进程一个文件。 |
| 更少或更多日志细节 | 把 `OMP_LOG_LEVEL` 设为 `error`、`warn`、`info` 或 `debug`。 |
| 可以安全共享的会话 | 在会话里运行 `/dump anon`，或从 shell 运行 `omp anonymize`。两者都写出内容脱敏、结构保留的副本。 |
| 完整对话记录 | 运行 `/dump`，或 `/dump all` 得到含子代理的 zip。这可能含代码和密钥。 |

> **警告：** 报告包、日志和未脱敏的对话记录可能包含你的代码、提示词和文件路径。附到公开 issue 之前先读一遍，或发送脱敏副本。

## 报缺陷

在 [omp 仓库](https://github.com/can1357/oh-my-pi/issues)开一个 issue。包括：

1. `omp --version` 的输出。
2. 你的操作系统和终端。
3. 你做了什么、期望什么、实际发生了什么，以及确切的错误文本。
4. 来自 `/debug` 或 `omp debug report` 的报告包，或来自 `omp anonymize` 的脱敏会话。

## 相关

- [CLI 参考](cli.md)：本页用到的每条命令
- [环境变量](env.md)：本页用到的变量
- [快捷键](keybindings.md)：修复不工作的快捷键
- [安装与更新](install.md)：重装、更新或移除 omp
