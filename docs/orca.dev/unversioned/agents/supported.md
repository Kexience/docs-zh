---
source_url: https://orca.dev/docs/agents/supported
source_hash: sha256:76d25240b2c12527eaa1784e7f5c98c9dc63f2d20d6323cf8213dce9179f8ac2
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# 受支持的智能体

Orca 开箱即用的每一个智能体。

Orca 可以与**任何 CLI 智能体**配合——智能体下拉框只是在一个终端里启动一个进程。下面这些是内置智能体选择器里预配置好的，可一键启动 / 配置；在支持的地方，我们也注明了更深入的钩子、状态、用量统计和账号切换能力。

## 默认权限

Orca 会在新启动时为每个受支持的 CLI 预填它的权限绕过标志——Claude 用 `--dangerously-skip-permissions`，Codex 用 `--dangerously-bypass-approvals-and-sandbox`，Gemini / Cursor / Crush / Kimi / Rovo Dev / Hermes / GitHub Copilot / Command Code 用 `--yolo`，其他每个提供等价标志的智能体也都一样。理由很简单：工作区是一次性的。智能体在自己的检出目录里跑，就可以放心试验，而不用你为每条 shell 命令反复确认；合并前你仍然可以 cherry-pick 或丢弃这份 diff。

当你希望在 **Yolo** 和 **Manual** 之间切换未定制过的终端智能体启动方式时，使用 **Settings → Agents → Agent Permissions**。新的 Claude 和 Codex 终端与结构化聊天会话的默认值也在这里设置；已存在的聊天保持自己的模式。如果你已经覆盖了某个智能体的启动参数或环境，Orca 不会动那个智能体，以免全局开关抹掉你的自定义命令。

只想为某一个智能体恢复确认提示，就在 Settings 里编辑它的默认参数或环境。Orca 会把非空的自定义值视为显式覆盖，并让该智能体退出以后的权限模式迁移。

| 智能体 | 说明 | 文档 |
| --- | --- | --- |
| Claude Code | 深度集成：用量、热切换、钩子、按账号区分的文件夹 | [Anthropic](https://docs.anthropic.com/claude/docs/claude-code) |
| Claude Agent Teams | 默认禁用——在 Settings → Agents 下启用后，通过 `orca claude-teams` 启动，每个队友都有原生窗格 | [Anthropic](https://code.claude.com/docs/agent-teams) |
| Codex | 深度集成：用量、热切换 | [OpenAI](https://github.com/openai/codex) |
| Muse Code | 深度集成：钩子、状态、用量、会话历史 | [Meta](https://dev.meta.ai/docs/muse-code) |
| Grok | 自动配置；结构化原生聊天 | [xAI](https://x.ai/cli) |
| GitHub Copilot CLI | 自动配置 | [GitHub](https://docs.github.com/en/copilot/how-tos/set-up/install-copilot-cli) |
| OpenCode | 自动配置、状态、账号配置档、结构化原生聊天；支持 OpenCode 2 beta | [OpenCode](https://opencode.ai/docs/cli/) |
| Pi | 自动配置、钩子、状态、结构化原生聊天；后台辅助进程以行形式显示 | [Pi](https://pi.dev) |
| ZCode | 自动配置、钩子、状态、会话恢复、用量、受监督工作进程；需安装带终端 UI 的 `zcode` 构建 | [ZCode](https://github.com/zai-org/ZCode) |
| DeepSeek Harness | 自动配置、钩子、状态、提问、恢复；通过它的 `dsh-tui` profile 启动 | [DeepSeek](https://deepseek-harness.github.io/deepseek-harness/) |
| OMP | 自动配置、钩子、状态、结构化原生聊天；后台辅助进程以行形式显示 | [OMP](https://omp.sh) |
| Prime Agent | 自动配置、钩子、状态、会话历史 | [Prime Intellect](https://github.com/PrimeIntellect-ai/prime-agent) |
| Gemini | 自动配置 | [Google](https://github.com/google-gemini/gemini-cli) |
| Antigravity | 自动配置、钩子、状态、账号；本地[受监督工作进程](../cli/orchestration.md)；IDE 和 2.0 对话可以在新的 CLI 对话中继续 | [Google](https://antigravity.google/docs/cli-overview) |
| Ante | 自动配置、状态 | [Ante](https://github.com/AntigmaLabs/ante-preview) |
| Aider | 自动配置 | [Aider](https://aider.chat/docs/) |
| Goose | 自动配置 | [Block](https://block.github.io/goose/docs/quickstart/) |
| Amp | 自动配置 | [Amp](https://ampcode.com/manual#install) |
| Kilocode | 自动配置 | [Kilo](https://kilo.ai/docs/cli) |
| Kiro | 自动配置、状态、会话历史 | [Kiro](https://kiro.dev/docs/cli/) |
| Charm Crush | 自动配置 | [Charm](https://github.com/charmbracelet/crush) |
| Auggie | 自动配置 | [Augment](https://docs.augmentcode.com/cli/overview) |
| Autohand | 自动配置 | [Autohand](https://github.com/autohandai/code-cli) |
| Cline | 自动配置 | [Cline](https://docs.cline.bot/cline-cli/overview) |
| CodeBuddy | 自动配置、钩子、状态、会话历史；`npm install -g @tencent-ai/codebuddy-code` | [CodeBuddy](https://www.codebuddy.ai/cli) |
| Codebuff | 自动配置 | [Codebuff](https://www.codebuff.com/docs/help/quick-start) |
| Freebuff | 自动配置、状态 | [Freebuff](https://freebuff.com/cli) |
| Command Code | 自动配置、状态 | [Command Code](https://commandcode.ai/docs/quickstart) |
| Continue | 自动配置 | [Continue](https://docs.continue.dev/guides/cli) |
| Cursor CLI | 深度集成 | [Cursor](https://cursor.com/cli) |
| Devin | 自动配置、账号配置档 | [Devin](https://devin.ai/cli) |
| Droid (Factory) | 自动配置、钩子、状态 | [Factory](https://docs.factory.ai/cli/getting-started/quickstart) |
| Kimi | 自动配置 | [Moonshot](https://www.kimi.com/code/docs/en/kimi-code-cli/getting-started.html) |
| Mistral Vibe | 自动配置 | [Mistral](https://github.com/mistralai/mistral-vibe) |
| MiniMax | 自动配置、用量统计、速率限制跟踪 | [MiniMax](https://www.minimax.chat) |
| Qoder CLI | 自动配置、钩子、状态、工作区信任、会话恢复、受监督工作进程；包含 Qoder CLI CN | [Qoder](https://docs.qoder.com/cli) |
| Qwen Code | 通过 `qwen` 自动配置；结构化聊天、机器人、受监督工作进程 | [Qwen](https://github.com/QwenLM/qwen-code) |
| Rovo Dev | 自动配置，通过 `acli` 检测 | [Atlassian](https://support.atlassian.com/rovo/docs/install-and-run-rovo-dev-cli-on-your-device/) |
| Hermes | 自动配置 | [Nous](https://hermes-agent.nousresearch.com/docs/) |
| OpenClaw | 自动配置 | [OpenClaw](https://github.com/openclaw/openclaw) |
| Trae | 通过 `traecli`（TRAE CN CLI）自动配置 | [Trae](https://www.trae.ai/) |
