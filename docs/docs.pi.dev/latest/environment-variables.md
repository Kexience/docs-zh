---
source_url: https://docs.pi.dev/latest/environment-variables
source_hash: sha256:f31a9c291a16894350eafb8e9fc963d3361d18adf91ae15593031f060ed94de0
translated_at: 2026-12-03T10:53:52+08:00
translation_version: 1
---

# 环境变量 [#environment-variables]

Pi 以三种方式使用环境变量：

- `PI_OFFLINE` 等变量配置 Pi 进程。
- Pi 设置进程标记，使子进程能识别出 Pi 是启动它们的智能体。
- LLM 可调用的 shell 工具执行的命令会收到描述当前会话的 `PI_*` 变量。

提供商 API 密钥变量另见[提供商](providers.md#use-an-api-key-from-the-environment)。

## 进程标记 [#process-marker]

CLI 和 RPC 入口设置两个进程标记：

- `AI_AGENT=pi` 是通用标记，让工具链识别出 Pi 是启动该进程的智能体。
- `PI_CODING_AGENT=true` 是 Pi 专用标记，让子进程检测到自己运行在 Pi 内。

子进程会继承这两个标记。它们与具体会话无关，并且通过 SDK 嵌入 Pi 时不会自动设置。

## Shell 工具的会话环境 [#shell-tool-session-environment]

`bash` 和 `powershell` 工具执行的命令会收到当前 Pi 会话状态：

| 变量 | 说明 |
|----------|-------------|
| `PI_SESSION_ID` | 当前会话 ID |
| `PI_SESSION_FILE` | 当前会话 JSONL 文件的绝对路径；临时会话不设置 |
| `PI_PROVIDER` | 当前选定的模型提供商 |
| `PI_MODEL` | 当前选定的模型 ID |
| `PI_REASONING_LEVEL` | 当前实际生效的推理级别：`off`、`minimal`、`low`、`medium`、`high`、`xhigh` 或 `max` |

这些值在每条命令启动时解析。因此切换模型或更改推理级别会影响下一条 shell 命令，而无需重启 Pi。`PI_PROVIDER` 和 `PI_MODEL` 标识所选中的 Pi 模型，而不是路由器可能在内部选择的其他上游模型。

当被问及正在运行哪个模型或提供商时，请检查这些变量，而不要从系统提示词中推断：

```bash
printf '%s/%s\n' "$PI_PROVIDER" "$PI_MODEL"
printf 'reasoning=%s session=%s\n' "$PI_REASONING_LEVEL" "$PI_SESSION_ID"
```

会话持久化时可以直接检查会话文件：

```bash
if [ -n "$PI_SESSION_FILE" ]; then
  tail -n 1 "$PI_SESSION_FILE"
fi
```

这些变量会注入 LLM 可调用的 `bash` 和 `powershell` 工具。它们不会注入用户输入的 `!` 或 `!!` 命令。

### 自定义 Shell 工具 [#custom-shell-tools]

用 `createBashTool()` 或 `createPowerShellTool()` 创建的工具在注册到 Pi 时默认暴露会话环境。注入发生在 `spawnHook` 之前，因此钩子可在 `ctx.env` 中收到这些变量：

```typescript
const bashTool = createBashTool(cwd, {
  spawnHook: (ctx) => ({
    ...ctx,
    env: { ...ctx.env, CI: "1" },
  }),
});
```

可以独立于 spawn 钩子禁用会话元数据：

```typescript
const powershellTool = createPowerShellTool(cwd, {
  exposeSessionEnvironment: false,
  spawnHook: (ctx) => ctx,
});
```

禁用时，Pi 会移除这些变量的继承值，以免嵌套的 Pi 进程暴露过期的父会话元数据。

## Pi 进程配置 [#pi-process-configuration]

以下变量由 Pi 自身读取：

| 变量 | 说明 |
|----------|-------------|
| `PI_CODING_AGENT_DIR` | 覆盖配置目录；默认 `~/.pi/agent`；可被 `--agent-dir` 覆盖 |
| `PI_CODING_AGENT_SESSION_DIR` | 覆盖会话存储位置；可被 `--session-dir` 覆盖 |
| `PI_PACKAGE_DIR` | 覆盖包目录，对 Nix/Guix store 路径有用 |
| `PI_OFFLINE` | 禁用启动时对 `pi.dev` 的自动网络请求，包括最新版本检查和模型目录刷新 |
| `PI_SKIP_VERSION_CHECK` | 在交互式启动时禁用 `pi.dev` 最新版本检查（不停止模型目录刷新） |
| `PI_SELF_UPDATE_COMMAND` | `pi update` 用于更新 Pi 自身的命令，按空白拆分，支持 `{packageName}`、`{version}` 和 `{installSpec}` 占位符。优先于 `selfUpdateCommand` 设置。见[自定义更新命令](cli.md#custom-update-command) |
| `PI_CODEMODE_MAX_WORKERS` | 进程中所有会话同时存活的 codemode 工作线程上限；默认 `2`。每个工作线程的脚本最多可用 256 MB。当一个进程运行多个会话（例如进程内子智能体）时请调高。更多脚本会等待空闲工作线程。见 [Codemode](codemode.md) |
| `PI_CACHE_RETENTION` | 设为 `long` 以在支持时使用扩展的提供商提示词缓存 |
| `PI_SHARE_VIEWER_URL` | 覆盖 `/share` 使用的基础 URL |
| `PI_RADIUS_GATEWAY` | 覆盖 `/bug` 上传使用的 Radius 网关源 |
| `PI_CLEAR_ON_SHRINK` | 设为 `1`，在渲染内容变少时清除空行；`terminal.clearOnShrink` 设置优先。见[设置](settings.md) |
| `PI_HARDWARE_CURSOR` | 设为 `1` 显示硬件光标；见[终端配置](terminal-setup.md) |
| `PI_CLIPBOARD_OSC52` | 设为 `1`，在写入本地剪贴板之后再用 OSC 52 把复制的文本发送给终端，就像 Pi 在 SSH 下的行为。当远程客户端在无 SSH 变量的情况下访问 Pi 时使用，例如从另一台机器接入的多路复用器或远程 IDE 守护进程 |
| `PI_HYPERLINKS` | 用 `1`、`0` 或 `auto` 覆盖 OSC 8 超链接检测 |
| `PI_PROGRAM_STATUS` | 覆盖 OSC 7501 程序状态检测：`1` 总是报告，`0` 从不报告；否则 Pi 只在终端确认支持后报告。见[终端配置](terminal-setup.md#program-status) |
| `OSC7577_TOKEN` | 由支持 OSC 7577 程序恢复的终端设置，不由你设置。Pi 报告如何恢复会话，并从它启动的每个进程环境中移除该变量。见[终端配置](terminal-setup.md#program-resume) |
| `PI_IMAGE_PROTOCOL` | 用 `kitty`、`iterm2`、`none` 或 `auto` 覆盖行内图片检测 |
| `PI_TRUE_COLOR` | 用 `1`、`0` 或 `auto` 覆盖真彩色检测 |
| `PI_TUI_ESC_TIMEOUT` | 单独 ESC 之后等待多久才视为 Escape，单位毫秒；SSH 下默认 `100`，其他情况 `10`。如果 Alt 键输入被误读为 Escape，请增大该值 |
| `VISUAL`、`EDITOR` | `externalEditor` 未设置时的外部编辑器回退 |
| `HTTP_PROXY`、`HTTPS_PROXY` | 出站 HTTP 请求的代理 |

`ANTHROPIC_API_KEY`、`OPENAI_API_KEY` 等提供商凭据以及提供商专用配置见[提供商](providers.md#use-an-api-key-from-the-environment)。
