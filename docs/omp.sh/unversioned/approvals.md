---
source_url: https://omp.sh/docs/approvals
source_hash: sha256:ef2602f29d576a1bb1d8c231b792b25d134f60a196b936ae2d89f35324641c36
translated_at: 2026-12-03T10:47:16+08:00
translation_version: 1
---

# 工具审批

> 决定哪些工具调用自动运行、哪些需要确认、哪些被阻止。

工具审批位于“模型提议工具调用”与“omp 用你用户账号的权限执行它”之间。它们管着文件读写、shell 命令、代码求值、浏览器与桌面控制、MCP 工具和子代理。

审批是确认边界，**不是**操作系统沙箱。一旦你批准了某条 shell 命令或脚本，它就以你账号正常的文件系统与网络访问权限运行。

内置默认模式是 **`yolo`**（所有能力层级都自动批准）。要在 shell 命令和广泛执行之前要求确认，切换到 **`write`**（或者用 **`always-ask-cached`** 连文件读写也一并把关）：

```yaml
# ~/.omp/agent/config.yml
tools:
  approvalMode: write
```

你也可以在 `/settings` 里改 **Tool Approval**，或为单次启动覆盖它而不改配置：

```sh
omp --approval-mode write
omp --approval-mode always-ask-cached
omp --approval-mode always-ask
omp --yolo "apply the reviewed migration"   # alias for --auto-approve
```

## 选择审批模式

每个工具调用都落在某个能力层级：`read`（查看文件或元数据）、`write`（编辑工作区或会话状态）或 `exec`（运行 shell 命令、代码、浏览器/桌面操作或子代理）。未声明层级的自定义工具默认 `exec`，MCP 服务器工具默认 `write`。

| 模式 | 设置里的名称 | 自动运行 | 询问 |
|---|---|---|---|
| `always-ask` | **Always ask** | `read` 调用 | `write` 和 `exec` 调用 |
| `always-ask-cached` | **Ask and remember** | 没有文件目标的 `read` 调用，以及已记住的文件和文件夹 | 未记住的文件读取、`write` 和 `exec` 调用 |
| `write` | **Write** | `read` 和 `write` 调用 | `exec` 调用（`bash`、`eval`、`browser`、`task` 等） |
| `yolo`（默认） | **Yolo** | `read`、`write` 和 `exec` 调用 | 仅凭层级不询问（显式 `prompt` 规则、受限文件夹和安全检查仍会询问） |

## 询问并记住（`always-ask-cached`）

`always-ask-cached` 在读取或写入你尚未授权的文件之前询问，并允许你记住授权，这样不必每轮都被问。

每个针对文件的提示上方有一个 **Remember across sessions** 开关，下面有三个选项：

- **Approve Directory: `<folder>`** —— 授权该文件夹直接包含的文件（绝不含子文件夹）。
- **Approve File**（对文件夹或 URL 目标是 **Approve**）—— 授权确切目标。
- **Approve Once** —— 只批准这一次调用。

**Remember across sessions** 关闭时，授权只留在当前对话的内存里。打开时，授权保存在 `~/.omp/agent/approval-cache.db`，作用于之后的会话。

需要知道的关键行为：

- 一个 `write` 授权也覆盖对同一目标的 `read` 调用；`read` 授权绝不覆盖写入或执行。
- 公开的网页 URL 不设门槛；`localhost`、私有/环回/链路本地 IP、`.local`/`.internal` 名称和内部 URL（如 `local://…`）像文件一样设门槛。
- 递归搜索（`grep`、`glob`、`ast_grep`、`find`）会伸进子文件夹，因此会为自己的目录树申请授权。
- 由 `tools.approval.<tool>: prompt` 规则、受限文件夹、关键 bash 检查或 provider 安全检查强制产生的提示，绝不提供授权选项。

随时清除所有已记住的文件和文件夹授权（内存里的和 `approval-cache.db` 里的）：

```text
/forget-approvals
```

## 设置逐工具规则与 bash 规则

`tools.approval` 为单个工具覆盖当前模式。每个条目是 `allow`、`prompt` 或 `deny`，并作用于**所有**模式——所以你可以在 `yolo` 里挡住危险工具，或在 `write` 里自动放行可信工具：

```yaml
tools:
  approvalMode: write
  approval:
    bash: prompt
    read: allow
    eval: deny
    computer: deny
    mcp__filesystem_delete: deny
```

使用审批提示里或[内置工具](tools.md)里显示的确切工具名。对 MCP 工具，用注册名（`mcp__<server>_<tool>`，当工具名本身已以 `<server>_` 开头时省略重复的前缀）。

作为 bash 命令运行的工具（`tools.commands`）在派发时仍会按其自身工具层级和 `tools.approval.<tool>` 策略检查——不会被 `bash` 规则绕过。

### Bash 命令模式

用有序的 `bash.patterns` 规则做细粒度的 shell 控制（第一条匹配的规则获胜；只支持 `*` 通配符）：

```yaml
tools:
  approvalMode: yolo
  approval:
    eval: deny          # bash.patterns does not govern shells spawned from eval

bash:
  patterns:
    - match: "git status*"
      approval: allow
    - match: "rm -rf *"
      approval: deny
    - match: "*deploy*"
      approval: prompt
```

- 默认（`bash.allowCompoundCommands: false`）下，`allow` 规则只匹配独立的、非复合的命令，而 `deny` 和 `prompt` 规则会抓住复合行里匹配的片段。
- 把 `bash.allowCompoundCommands: true` 设为按片段评估扁平的 POSIX `&&` 链（任一片段匹配 `deny` 则整链被拒；所有片段都匹配 `allow` 则整链放行）。
- `bash.allowedEnvVars` 列出允许作为 `bash.patterns` `allow` 规则前置 `KEY=VALUE` 的精确 `KEY` 名（不支持通配符）。绝不要列出 `PATH`、`LD_PRELOAD`、`BASH_ENV` 这类会改变执行的变量。
- 把 `bash.gitGuard: true` 设为拒绝在仓库主检出里执行破坏性的 git 命令（如 `reset --hard`、`stash`、`rebase` 或 `clean`），但在链接的工作区里允许它们。

> **警告：** `bash.patterns` 只管 `bash` 工具。因为 `eval` 能起子进程 shell，限制命令时请在 `tools.approval` 里单独管住 `eval`。

## 用受限文件夹保护敏感目录

`tools.restrictedFolders` 指定一些文件夹，其中**每一次**读取、写入、编辑、搜索，或在该目录里运行的命令都需要显式的交互式批准——不论审批模式（包括 `yolo` 和 `--auto-approve`），也不论已记住的授权：

```yaml
tools:
  restrictedFolders:
    - ~/secrets
    - ~/work/production-keys
```

- 受限文件夹保护它自身及下面所有文件和子文件夹。
- 以受限文件夹之上为根的递归搜索同样会询问，因为它们会进入其中。
- 不指名文件路径的工具（`bash`、`eval`、`browser`、MCP 工具）按其工作目录匹配。
- 受限文件夹的提示显示 `Reason: Restricted folder: <folder>`，且只提供 **Approve** 或 **Deny**——绝不提供会话授权或“Always allow”。在无头运行里，进入受限文件夹的调用会被拒绝。

## 用工具拦截器自动阻止调用

**工具拦截器**（`toolInterceptor.enabled: true`，默认关闭）在审批提示出现*之前*检查工具调用。规则匹配时，omp 自动阻止该调用，并把你的 `message` 作为指导返回给模型——于是模型会自行纠正而不打扰你。

`toolInterceptor.rules` 里的每条规则可以用正则 `pattern`、由你的 `judge` 模型角色评估的自然语言是/否 `question`（默认概率 `threshold: 0.7`），或两者（`pattern` 在调用判定模型之前充当快速预过滤）：

```yaml
toolInterceptor:
  enabled: true
  rules:
    - tools: bash
      pattern: "\\bcurl\\b.*\\|\\s*(sh|bash)\\b"
      message: "Do not pipe remote scripts directly into a shell. Download and inspect the file first."
    - tools: ["bash", "eval"]
      pattern: "prod|production"
      question: "Does this command mutate production data or infrastructure?"
      threshold: 0.7
      message: "Refusing production mutation; prepare a dry-run or migration file instead."
```

规则还接受 `tools` 为单个名称、数组或 `*` 通配符（省略则匹配所有工具）、`flags` 作为正则标志、`suggestedTool`（只在该替代工具激活时才触发）和 `whenPolicy`（`allow` 或 `prompt`）。

## 在审批提示里回答或引导

在交互式会话里，待处理的审批提示停靠在输入框上方，并显示将要执行的确切参数（在任何扩展钩子运行之后）：

| 控件 | 操作 |
|---|---|
| `Up` / `Down`、`Enter` | 选择 **Approve**、**Approve `<tool>` for this session** 或 **Deny** |
| `Ctrl+Enter` 或 `Ctrl+Q` | 立刻批准这次调用 |
| `Esc` | 拒绝这次调用 |
| `Ctrl+O` | 展开完整工具调用详情（`PgUp` / `PgDn` 滚动） |
| 输入消息并按 `Enter` | 把 **Deny** 变成 **Deny and send message**，拒绝待处理的审批并用你的指令引导智能体 |

**Approve `<tool>` for this session** 只出现在由审批模式产生的提示里——绝不出现在显式 `prompt` 策略、关键 bash 覆盖、受限文件夹或 provider 安全检查中。

## omp 如何解析一个决定

对每个工具调用，omp 按这个顺序在最终参数上评估策略：

1. 工具自己声明的 `deny` 总是阻止。
2. 你的 `tools.approval.<tool>: deny` 其次阻止。
3. `tools.restrictedFolders` 匹配会强制一个普通的交互式提示（`yolo` 或已记住授权都无法绕过）。
4. 在非 `yolo` 模式里，工具安全覆盖（例如 `rm -rf /` 这类关键破坏性 `bash` 形状，或先远程下载再执行）会强制提示，除非该工具显式允许。在 `yolo` 里，单纯的安全覆盖会被跳过，但显式的工具/用户 `prompt` 和 `deny` 策略仍然生效。
5. 然后是显式的工具 `allow`/`prompt`，再是你的 `tools.approval.<tool>` `allow`/`prompt`。
6. 否则当前审批模式比较工具层级（以及 `always-ask-cached` 里已记住的授权）。
7. 如果 `toolInterceptor.enabled` 为 `true`，拦截器规则会在任何交互式提示显示之前运行。

另外，桌面控制（`computer`）有两道严格的闸：`computer.control.acquire` 在所有模式下都要求确认，除非 `tools.approval["computer.control"]` 被显式设为 `allow` 或 `deny`；来自 provider 的计算机安全检查**总是**要求交互式确认（即使在 `yolo` 下或设了 `computer: allow`），在无头运行里则失败关闭。

## 无头运行、子代理与 ACP

- **无头 / CI（`--print`）：** 没人能回答提示，所以任何解析为 `prompt` 的调用都以 `requires approval but no interactive UI available` 失败关闭。请把 `tools.approvalMode: yolo` 与针对不该触碰工具的显式 `deny` 条目配合，并在隔离账号或容器里运行。
- **子代理：** 以 `yolo` 下的普通层级决定无头运行，因为批准父级的 `task` 调用就是它们的授权边界。子代理仍继承 `tools.approval`（`deny` 阻止；`prompt` 失败关闭）和 `tools.restrictedFolders`。
- **ACP 编辑器（`omp acp`）：** 共享同一份全局、项目和 `--config` 设置。但即使 schema 默认是 `yolo`，一个没有*显式*选择 `yolo` 的 ACP 会话仍会把未匹配的 `bash` 调用和破坏性文件操作（`delete`、`move`，以及 `edit` 里的文件删除/重命名）交给编辑器的权限提示。无人值守的 ACP 会话请传 `omp acp --yolo`（或在配置里显式设置 `tools.approvalMode: yolo`）。见[编辑器（ACP）](acp.md)。

## 设置

配置层从高到低解析：运行时参数（`--approval-mode`、`--auto-approve`、`--yolo`）→ `--config` 覆盖层 → 项目 `.omp/config.yml` → 全局 `~/.omp/agent/config.yml` → 默认值。`tools.approval` 深度合并；`bash.patterns` 和 `toolInterceptor.rules` 把更高的层前置到更低的层之前；`tools.restrictedFolders` 被更高的层整体替换。

| 设置项 | 默认值 | 作用 |
|---|---|---|
| `tools.approvalMode` | `yolo` | 默认模式：`always-ask`、`always-ask-cached`、`write` 或 `yolo`。 |
| `tools.approval` | `{}` | 逐工具策略映射（`allow`、`prompt` 或 `deny`），在所有模式下生效。 |
| `tools.restrictedFolders` | `[]` | 其中每个操作都始终需要显式批准的文件夹（及其子树）。 |
| `toolInterceptor.enabled` | `false` | 在提示审批之前评估 `toolInterceptor.rules`。 |
| `toolInterceptor.rules` | 内置默认 | 有序的正则和/或判定拦截规则（支持按路径限定的条目）。 |
| `bash.patterns` | `[]` | `bash` 的有序 `match` / `approval` 通配规则。 |
| `bash.allowCompoundCommands` | `false` | 按片段评估扁平 POSIX `&&` 链是否匹配 `bash.patterns`。 |
| `bash.allowedEnvVars` | `[]` | `bash.patterns` `allow` 规则允许的前置 `KEY=VALUE` 环境变量。 |
| `bash.gitGuard` | `false` | 拒绝仓库主检出里的破坏性 git 命令。 |

## 故障排查

| 症状 | 解决方式 |
|---|---|
| 调用以 `requires approval but no interactive UI available` 失败 | 你在无头运行（`--print` 或子代理），某个调用解析为 `prompt`。用 `omp config get tools.approvalMode` 和 `omp config get tools.approval` 审计，然后设 `yolo` 配窄范围的 `allow`/`deny` 规则，或改为交互式运行。 |
| 即使在 `yolo` 下也有调用询问 | 检查 `tools.restrictedFolders`、显式的 `tools.approval.<tool>: prompt`、`bash.patterns` 的 `prompt` 规则、`computer.control`，或 ACP 对 `bash`/破坏性编辑的默认闸门。 |
| `bash.patterns` 没有挡住某条命令 | 检查规则顺序（第一条匹配获胜），并检查模型是否通过 `eval` 而不是 `bash` 运行了该命令。在 `tools.approval` 里管住 `eval`。 |
| Ask and remember 对你批准过的文件夹仍反复询问 | 文件夹授权只覆盖直接子项，不含子文件夹；递归搜索需要目录树授权。想从干净状态开始就运行 `/forget-approvals`。 |

## 相关

- [哪些数据会离开你的机器](privacy.md)：出站网络流量、密钥脱敏和 `--offline` 模式。
- [凭据与密钥](secrets.md)：provider key 和 OAuth token 如何存储与限定作用域。
- [内置工具](tools.md)：`tools.approval` 策略要用的确切工具名。
- [编辑器（ACP）](acp.md)：编辑器权限提示与审批模式如何交互。
