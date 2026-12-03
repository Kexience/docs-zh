---
source_url: https://docs.pi.dev/latest/configuration
source_hash: sha256:fc48d1ce7d885c5253222415fb7a4b46d75f80e6431eb924174657ff775099eb
translated_at: 2026-12-03T10:53:52+08:00
translation_version: 1
---

# 配置 [#configuration]

Pi 支持用户级配置和项目配置。用户级配置位于智能体目录，默认为 `~/.pi/agent`。项目配置位于工作目录下的 `.pi`，在授予[项目信任](security.md#understand-project-trust)后加载。唯一的例外是 `sessionDir`：Pi 在确定信任之前读取它，以便定位会话。

在交互模式中，用 `/settings` 修改常用偏好。其他选项可以请 Pi 更新配置，或直接编辑相关文件。手动修改设置、快捷键、指令或资源后，运行 `/reload`。

## 智能体目录 [#agent-directory]

下文用 `<agent-dir>` 表示智能体目录。可通过 `PI_CODING_AGENT_DIR` 环境变量或 SDK 的 [`agentDir`](sdk.md) 选项设置其位置。

| 路径 | 职责 |
|---|---|
| `<agent-dir>/settings.json` | 用户级[设置](settings.md)，包括偏好、默认值、资源路径和 Pi 包声明。 |
| `<agent-dir>/keybindings.json` | 自定义终端 UI 和应用[快捷键](keybindings.md)。 |
| `<agent-dir>/mcp.json` | 在所有项目中可用的 [MCP 服务器](mcp.md)。 |
| `<agent-dir>/models.json` | [兼容端点、模型和模型覆盖](models.md#configure-a-compatible-endpoint)。 |
| `<agent-dir>/auth.json` | 已保存的 API 密钥和 OAuth 凭据。 |
| `<agent-dir>/AGENTS.override.md`、`AGENTS.md`、`AGENTS.MD`、`CLAUDE.md` 或 `CLAUDE.MD` | 跨工作目录生效的用户指令。 |
| `<agent-dir>/SYSTEM.md` | 替换 Pi 默认的系统提示词。 |
| `<agent-dir>/APPEND_SYSTEM.md` | 向 Pi 的系统提示词追加指令。 |
| `<agent-dir>/extensions/` | 用户[扩展](extensions.md)。 |
| `<agent-dir>/skills/` | 用户[技能](skills.md)及配套文件。 |
| `<agent-dir>/prompts/` | 以斜杠命令形式提供的用户[提示词模板](prompt-templates.md)。 |
| `<agent-dir>/themes/` | 用户[主题](themes.md)文件。 |

## 项目 `.pi` 目录 [#project-pi-directory]

| 路径 | 职责 |
|---|---|
| `.pi/settings.json` | 项目级[设置](settings.md)、资源路径和 Pi 包声明。 |
| `.pi/mcp.json` | 项目 [MCP 服务器](mcp.md)。 |
| `.pi/SYSTEM.md` | 替换该项目的系统提示词。 |
| `.pi/APPEND_SYSTEM.md` | 向系统提示词追加项目专用指令。 |
| `.pi/extensions/` | 项目扩展。 |
| `.pi/skills/` | 项目技能及配套文件。 |
| `.pi/prompts/` | 以斜杠命令形式提供的项目提示词模板。 |
| `.pi/themes/` | 项目主题文件。 |

对于 `SYSTEM.md` 和 `APPEND_SYSTEM.md`，受信任的项目文件优先于智能体目录中的对应文件。同名文件不会合并。

## 上下文文件 [#context-files]

上下文文件与项目 `.pi` 配置相互独立。Pi 从智能体目录、工作目录及其父目录加载它们。只要 Pi 在其目录或任意子目录中运行，该上下文文件就生效。

`AGENTS.override.md` 仅在同一目录中替换 `AGENTS.md` 或 `CLAUDE.md`，不会压制智能体目录或其他目录的上下文文件。

上下文文件的发现不要求项目信任。
