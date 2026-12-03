---
source_url: https://zed.dev/docs/ai/instructions
source_hash: sha256:7c63efe035bf063809fb9815d4ed4ce6bdde6adb718e56ecd245e025f8244ab9
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 指令

指令是给 Zed 智能体的常驻上下文。请用指令提供应适用于每一次相关智能体交互的持续性指导。

如果你想要的是可按名称调用的可复用任务指令，请改用[技能](./skills.md)。

Zed 支持用 [`AGENTS.md`](https://agents.md/) 作为个人级和项目级智能体指导的主要指令文件。

## 个人指令 {#personal-instructions}

个人指令适用于你用 Zed 智能体打开的每一个项目。

创建或编辑：

```text
~/.config/zed/AGENTS.md
```

在 Windows 上，对应的文件位于 `%APPDATA%\Zed\AGENTS.md`。

## 项目指令 {#project-instructions}

项目指令文件适用于当前项目。Zed 使用此列表中第一个匹配到的文件：

- `.rules`
- `.cursorrules`
- `.windsurfrules`
- `.clinerules`
- `.github/copilot-instructions.md`
- `AGENT.md`
- [`AGENTS.md`](https://agents.md/)
- `CLAUDE.md`
- `GEMINI.md`

当项目指令与个人 `AGENTS.md` 冲突时，项目指令优先。

## 指令文件支持情况 {#support}

| 文件                              | [Zed 智能体](./zed-agent.md)                          | [外部智能体](./external-agents.md)      | 终端会话                         |
| --------------------------------- | ------------------------------------------------------ | --------------------------------------- | -------------------------------- |
| `~/.config/zed/AGENTS.md`         | 作为个人指令加载                                       | 通常不使用                              | 除非 CLI 读取它，否则不使用      |
| 项目 `AGENTS.md`                  | 作为项目指令加载                                       | 取决于智能体                            | 取决于 CLI                       |
| `CLAUDE.md`                       | 由 Zed 智能体作为兼容的项目指令加载                    | Claude 原生读取                         | Claude Code CLI 原生读取         |
| `.github/copilot-instructions.md` | 由 Zed 智能体作为兼容的项目指令加载                    | 取决于智能体                            | 取决于 CLI                       |

外部智能体和[终端会话](./terminal-threads.md)可能直接读取它们自己原生的指令文件。不要假设 Zed 的指令加载器控制这些智能体。

## 指令与技能 {#instructions-vs-skills}

| 用途     | 最适合                | 示例                                                     |
| ------------ | ----------------------- | ----------------------------------------------------------- |
| 指令         | 常驻指导                | 仓库约定、偏好语气、项目约束                                |
| 技能         | 可复用的任务工作流      | 代码审查清单、发布工作流、迁移辅助                          |

## 从 Rules 迁移 {#migrating-from-rules}

Rules 已被技能和指令取代：

- 可复用、按需加载的 Rules 变成[技能](./skills.md)
- 默认、常驻的 Rules 变成个人 `AGENTS.md`
- 项目的 `.rules` 文件仍作为兼容的项目指令文件受到支持
