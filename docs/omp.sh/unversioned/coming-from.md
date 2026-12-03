---
source_url: https://omp.sh/docs/coming-from
source_hash: sha256:d02bc2edc5312bd565f807d21d48fa719139cab1678a6a3c9128fe5a4ab24d79
translated_at: 2026-12-03T10:41:24+08:00
translation_version: 1
---

# 从其他智能体迁移

> 复用你在 Claude Code、Codex、OpenCode 或 pi 里写好的项目文件，导入过去的会话，并把日常命令对应到 omp。

如果你的仓库里已经有为其他编程智能体写的指令、技能、命令或 MCP 配置，omp 会自动加载项目级文件，所以你不必先重写它们再试用。

## omp 原生读取什么

omp 从 Claude Code、Codex 和 OpenCode 读取**项目级**配置，也读取共享的 `.agent/` 和 `.agents/` 目录。它**不会**读取其他智能体的家目录文件夹（`~/.claude`、`~/.codex`、`~/.config/opencode` 或 `~/.pi`）。omp 里的用户级配置放在 `~/.omp/agent`（使用 profile 时是 `~/.omp/profiles/<name>/agent`）以及 `~/.agent` / `~/.agents`。

| 来源 | omp 读取的项目文件 | 范围与说明 |
|---|---|---|
| **Claude Code** | `CLAUDE.md`（根目录及向上直到仓库根的各级）、`<cwd>/.claude/CLAUDE.md`、`.claude/skills/*/SKILL.md`（逐级向上到仓库根）、`.claude/commands/*.md`、`.claude/.mcp.json` / `.claude/mcp.json`、根目录的 `.mcp.json` | `CLAUDE.md` 里的 `@path` 导入会被递归展开（最多 5 跳）。`.claude/commands/dir/name.md` 这类嵌套命令同时注册为 `dir:name`。Claude 格式的 `.claude-plugin/` 包在通过 omp 的市场安装或用 `--plugin-dir` 传入时会加载。 |
| **OpenAI Codex** | `AGENTS.md`（根目录及向上直到仓库根的各级）、`<cwd>/.codex/config.toml`（`[mcp_servers.*]` 段）、`<cwd>/.codex/skills/` | 从 `.codex/config.toml` 里只读 `[mcp_servers.*]`；其他 Codex 设置忽略。 |
| **OpenCode** | 项目根目录和 `.opencode/` 下的 `opencode.json` 与 `opencode.jsonc`（`mcp` 服务器）、`.opencode/skills/`、`.opencode/commands/` | 支持 OpenCode 在 MCP 配置里的 `{env:VAR}` 和 `{file:path}` 替换，也支持扁平的 `mcp` 与嵌套的 `mcp.servers` 两种布局。 |
| **共享 `.agent/` 与 `.agents/`** | `AGENTS.md`、`SYSTEM.md`、`skills/`、`rules/`、`prompts/`、`commands/` | 用户级（`~/.agent`、`~/.agents`）和项目级（从 `cwd` 向上到仓库根）都会读取。 |
| **pi（pi-mono）** | omp 的原生路径是 `.omp/` 和 `~/.omp/agent`，不是 `.pi/` 或 `~/.pi` | `package.json` 里带 `"pi"` 字段的扩展包，放进 `.omp/extensions` 或 `~/.omp/agent/extensions` 后仍然会加载。`PI_CONFIG_DIR` 和 `PI_CODING_AGENT_DIR` 仍然可以重定位 omp 的用户配置根目录。 |

如果还想加载 `AGENTS.local.md` 或 `CLAUDE.local.md` 这类被 gitignore 的本地文件，把这些文件名加到 `~/.omp/agent/config.yml` 或 `/settings` → **Context** → **Extra Context Files** 里的 `contextFiles.extra`。

## 首次启动的迁移提示

如果你以前在启用其他工具（Claude Code、Codex、OpenCode、Cursor、Windsurf 或 GitHub Copilot）家目录发现能力的情况下运行过 omp，下一次交互式启动会检测你当时从各工具家目录继承了什么——上下文文件、技能、命令、提示词、规则和 MCP 服务器——并逐个工具询问如何处理：

- **Keep, symlinked：** 把每个文件软链到 `~/.omp/agent`，并把 MCP 服务器条目复制进 `~/.omp/agent/mcp.json`。
- **Keep, copied：** 把每个文件和 MCP 服务器条目复制到 `~/.omp/agent`。
- **Don't keep：** 保持文件不动，且不再询问。

从未启用过其他工具家目录 provider 的全新 omp 用户看不到这个提示。若要手动从其他智能体搬来你的个人文件：

- 把个人指令复制或软链到 `~/.omp/agent/AGENTS.md`（或 `~/.agents/AGENTS.md`，以便跨智能体共享）。
- 把个人技能复制或软链到 `~/.omp/agent/skills/`（或 `~/.agents/skills/`）。
- 把个人 MCP 服务器加到 `~/.omp/agent/mcp.json`。

### 导入过去的会话

你可以直接从 Claude Code 或 Codex 导入对话：

```sh
# Open the Claude Code or Codex session picker on launch
omp --from-claude
omp --from-codex
```

或者在已有的 omp 会话里：

```text
/resume @claude
/resume @codex
```

## 命令与概念对照

| 任务 | Claude Code | Codex | OpenCode | omp |
|---|---|---|---|---|
| 项目指令 | `CLAUDE.md` | `AGENTS.md` | `AGENTS.md` | `.omp/AGENTS.md`（也会读 `AGENTS.md`、`CLAUDE.md`） |
| 强制规则 | `CLAUDE.md` | `AGENTS.md` | `AGENTS.md` | `.omp/RULES.md` 与[流规则](ttsr.md) |
| 登录 | `/login` | `codex login` | `/connect` | `/login` 或 `omp login` |
| 切换模型 | `/model` | `/model` | `/models` | `/model`（默认）或 `/switch`（仅本会话） |
| 推理力度 | Effort 切换 | Reasoning effort | Variants | `/effort` 或 `Shift+Tab` |
| 编辑前先规划 | 计划模式（`Shift+Tab`） | Plan mode | Plan agent（`Tab`） | `/plan` 或 `Alt+Shift+P` |
| 压缩上下文 | `/compact` | `/compact` | `/compact` | `/compact` 或 `/handoff` |
| 全新开始 | `/clear` | `/new` | `/new` | `/new`（新会话）或 `/clear`（就地重置上下文） |
| 续接会话 | `claude --resume` / `-c` | `codex resume` | `opencode -c` | `omp --resume`（`-r`）/ `omp --continue`（`-c`）/ `/resume` |
| 回退或开分支 | `/rewind`（`Esc Esc`） | Fork / undo | `/undo` | `/tree` 和 `/fork` |
| 快速侧问 | — | — | — | `/btw`（或 `?` 前缀）和 `/tan` |
| 无头 / 脚本 | `claude -p` | `codex exec` | `opencode run` | `omp -p` |
| 审批设置 | Permission modes | Approval policy | Permissions | `tools.approvalMode`（`/settings` → **Approvals**） |
| MCP 配置 | `.mcp.json` | `.codex/config.toml` | `opencode.json` | `.omp/mcp.json` / `~/.omp/agent/mcp.json`（以及上面的项目文件） |

## 哪些东西不会带过来

- **其他工具的家目录配置：** `~/.claude`、`~/.codex`、`~/.config/opencode` 和 `~/.pi` 不会被自动读取，Cursor、Windsurf、Copilot、Gemini CLI、Cline 的目录同样不会。
- **工具专属的设置文件：** `~/.claude/settings.json`、`.claude/settings.local.json`、`config.toml` 里 Codex 的模型与沙箱键，以及 `opencode.json` 里的 OpenCode 主题、键位或智能体定义都不会导入。请在 `/settings` 或 `~/.omp/agent/config.yml` 里配置等价项。
- **登录令牌与凭据：** provider 登录信息保存在 omp 自己的凭据数据库里。用 `/login` 登录，或导出你的 provider API key。
- **`settings.json` 里的 Claude Code 权限规则与 shell 钩子：** 用[工具审批](approvals.md)（包括 `toolInterceptor` 和 `tools.restrictedFolders`）重建工具限制，用[编写扩展](extension-authoring.md)重建生命周期钩子。
- **pi 的 `.pi/` 路径与旧版渲染扩展：** 把 `.pi/extensions` 移到 `.omp/extensions`（或 `~/.omp/agent/extensions`）。直接定制编辑器或渲染的旧 pi 扩展需要更新到 omp 当前的[扩展 API](extension-authoring.md)。

## 相关

- [上下文文件](context-files.md)：发现顺序、`RULES.md`、`@` 导入和 `contextFiles.extra`。
- [会话](sessions.md)：跨项目续接、固定、重命名、移动和导入会话。
- [工具审批](approvals.md)：设置审批模式、受限目录和拦截器规则。
- [扩展 omp 的方式](extend.md)：把钩子、技能、命令和 MCP 服务器对应到 omp 的等价物。
