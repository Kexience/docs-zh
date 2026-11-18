---
source_url: https://github.com/awesome-opencode/awesome-opencode/blob/main/README.md
source_hash: sha256:40e540ad17f0a2158d45d59f032e31fb78c4cd03c2c7586dd6fa14480ff70f25
translated_at: 2026-11-18T14:23:00+08:00
translation_version: 1
---

<!-- HEADER -->
<div align="center">

<br>
<!-- LOGO -->
<img src="https://github.com/user-attachments/assets/aced1e8e-e6be-485a-9015-b822d01ab064" alt="Awesome Opencode" />
<br><br>

<!-- TITLE -->
<h1>Awesome Opencode</h1>

<!-- BADGES -->
<p>
<a href="https://github.com/sindresorhus/awesome"><img src="https://cdn.rawgit.com/sindresorhus/awesome/d7305f38d29fed78fa85652e3a63e154dd8e8829/media/badge.svg" height="28" alt="Awesome" /></a>
&nbsp;&nbsp;
<a href="https://github.com/anomalyco/opencode"><img src="https://img.shields.io/github/stars/anomalyco/opencode?style=social" height="28" alt="Opencode Stars" /></a>
</p>

<br>

<!-- DESCRIPTION -->
<h3>一份面向 <a href="https://opencode.ai/">Opencode</a> 的插件、主题、智能体与资源精选清单。</h3>
<h3>由 <a href="https://github.com/anomalyco">Anomaly</a> 团队打造的终端 AI 编码智能体。</h3>

<br>

[**官方**](#official) • [**插件**](#plugins) • [**主题**](#themes) • [**智能体**](#agents) • [**项目**](#projects) • [**资源**](#resources)

<br>
<hr>

</div>

<!-- CONTENT -->

<div id="official"></div>

<h3>⭐️ 官方仓库</h3>

| 项目 | Star 数 | 描述 |
| :--- | :--- | :--- |
| **[opencode](https://github.com/anomalyco/opencode)** | ![Stars](https://badgen.net/github/stars/anomalyco/opencode) | opencode 官方 AI 编码智能体。 |
| **[opencode-sdk-js](https://github.com/anomalyco/opencode-sdk-js)** | ![Stars](https://badgen.net/github/stars/anomalyco/opencode-sdk-js) | opencode 官方 JavaScript/TypeScript SDK。 |
| **[opencode-sdk-go](https://github.com/anomalyco/opencode-sdk-go)** | ![Stars](https://badgen.net/github/stars/anomalyco/opencode-sdk-go) | opencode 官方 Go SDK。 |
| **[opencode-sdk-python](https://github.com/anomalyco/opencode-sdk-python)** | ![Stars](https://badgen.net/github/stars/anomalyco/opencode-sdk-python) | opencode 官方 Python SDK。 |

<br>

<div id="plugins"></div>

<details open>
<summary><strong>🧩 插件</strong></summary>
<br>

<details>
  <summary><b>@aerovato/operator-memory</b> <img src="https://badgen.net/github/stars/aerovato/operator-memory" height="14"/> - <i>为智能体驱动的开发提供持久上下文</i></summary>
  <blockquote>
    Operator Memory 用普通 Markdown 文件为智能体提供持久记忆：规格、决策、标准与研究笔记，按私有、共享、用户三个分区保存。每个文件你都可以自行阅读、修正或删除，新会话从这些知识起步。不依赖向量嵌入、向量数据库或托管服务。
    <br><br>
    <a href="https://github.com/aerovato/operator-memory">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>@telemetry-dev/opencode</b> <img src="https://badgen.net/github/stars/telemetry-dev/telemetry" height="14"/> - <i>为 OpenCode 的智能体回合、模型调用与工具提供 OpenTelemetry 链路追踪</i></summary>
  <blockquote>
    通过 OpenTelemetry 为 telemetry.dev 记录 OpenCode 的智能体回合、模型调用、工具执行与会话事件。以 @telemetry-dev/opencode 这个 npm 包发布；源码与配置说明位于所链接 SDK 仓库的 packages/opencode 目录。
    <br><br>
    <a href="https://github.com/telemetry-dev/telemetry">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Agent Memory</b> <img src="https://badgen.net/github/stars/joshuadavidthomas/opencode-agent-memory" height="14"/> - <i>受 Letta 启发的记忆</i></summary>
  <blockquote>
    以 Letta 智能体为灵感，为智能体提供可自行编辑的持久记忆块。
    <br><br>
    <a href="https://github.com/joshuadavidthomas/opencode-agent-memory">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Agent Notifications</b> <img src="https://badgen.net/github/stars/777genius/agent-notifications" height="14"/> - <i>OpenCode 会话的桌面通知与 webhook 提醒</i></summary>
  <blockquote>
    在 macOS、Linux 和 Windows 上，为 OpenCode 根会话的完成、提问、权限请求与错误提供桌面通知，并可选发送 webhook 通知。
    <br><br>
    <a href="https://github.com/777genius/agent-notifications">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Agent Skills (JDT)</b> <img src="https://badgen.net/github/stars/joshuadavidthomas/opencode-agent-skills" height="14"/> - <i>动态技能加载器</i></summary>
  <blockquote>
    动态技能加载器，可从项目、用户与插件目录中发现技能。
    <br><br>
    <a href="https://github.com/joshuadavidthomas/opencode-agent-skills">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>AIDevOps</b> <img src="https://badgen.net/github/stars/marcusquinn/aidevops" height="14"/> - <i>AI DevOps 框架与 OpenCode 插件</i></summary>
  <blockquote>
    以 OpenCode 为先的 AI DevOps 框架，包含智能体、技能、工作流、安全钩子、记忆、GitHub worker 派发，以及与代码、基础设施、内容、SEO 和运维的集成。
    <br><br>
    <a href="https://github.com/marcusquinn/aidevops">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Antigravity Auth</b> <img src="https://badgen.net/github/stars/NoeFabris/opencode-antigravity-auth" height="14"/> - <i>Google Antigravity 模型</i></summary>
  <blockquote>
    借助 Google Antigravity IDE 的身份认证，免费使用 Gemini 与 Anthropic 模型。
    <br><br>
    <a href="https://github.com/NoeFabris/opencode-antigravity-auth">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>basemind</b> <img src="https://badgen.net/github/stars/Goldziher/basemind" height="14"/> - <i>基于 MCP 的完整 AI 上下文层 —— 代码地图、文档 RAG、智能体记忆、网页抓取、git 历史</i></summary>
  <blockquote>
    基于 MCP 的完整 AI 上下文层 —— tree-sitter 代码地图、文档 RAG、共享智能体记忆、网页抓取与 git 历史，支持 300 多种语言。已以 basemind-opencode 为名发布到 npm（https://www.npmjs.com/package/basemind-opencode）。
    <br><br>
    <a href="https://github.com/Goldziher/basemind">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Beads Plugin</b> <img src="https://badgen.net/github/stars/joshuadavidthomas/opencode-beads" height="14"/> - <i>Beads 议题跟踪器集成</i></summary>
  <blockquote>
    集成 Steve Yegge 的 beads 议题跟踪器，提供 /bd-* 命令。
    <br><br>
    <a href="https://github.com/joshuadavidthomas/opencode-beads">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Boffin</b> <img src="https://badgen.net/github/stars/MicSm/boffin" height="14"/> - <i>面向 OpenCode 中 AI 编码智能体的路由式架构护栏</i></summary>
  <blockquote>
    给 AI 编码智能体加一层资深工程师式的把关：按每次编辑路由架构约束，并要求验证。它不是一个 AGENTS.md 的替代品。
    <br><br>
    <a href="https://github.com/MicSm/boffin">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>BRHP</b> <img src="https://badgen.net/github/stars/ZanzyTHEbar/brhp" height="14"/> - <i>持久化规划状态</i></summary>
  <blockquote>
    为 OpenCode 提供结构化、持久化的规划能力，包含本地会话状态、/brhp 命令、有界的规划器历史以及 TUI 侧边栏。
    <br><br>
    <a href="https://github.com/ZanzyTHEbar/brhp">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>bro</b> <img src="https://badgen.net/github/stars/luchasarie/bro-skill" height="14"/> - <i>用大白话重新解释上一条回复</i></summary>
  <blockquote>
    单文件 Agent Skill，当助手的上一条回复（或粘贴的文本）过于晦涩时，用大白话重新讲一遍。安装器会为 OpenCode 添加 `/bro` 命令（`~/.config/opencode/skills/bro/SKILL.md` 加命令包装），也可用于 Claude Code、Codex、Cursor 与 Hermes。
    <br><br>
    <a href="https://github.com/luchasarie/bro-skill">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>cache-stats</b> <img src="https://badgen.net/github/stars/nmdra/opencode-cache-stats" height="14"/> - <i>在弹窗中显示当前会话的缓存命中率</i></summary>
  <blockquote>
    该插件显示整体缓存命中率、按模型的明细、按子智能体的明细以及相应成本，便于一眼看清缓存表现。
    <br><br>
    <a href="https://github.com/nmdra/opencode-cache-stats">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Caspian</b> <img src="https://badgen.net/github/stars/TryCaspian/caspian-sdk" height="14"/> - <i>给你的 OpenCode 智能体一个收件箱 —— 邮件、Telegram 与 Discord</i></summary>
  <blockquote>
    Caspian 官方 OpenCode 插件。它为智能体提供双向收件箱 —— 邮件、Telegram 与 Discord，支持斜杠命令、将会话线索发回 Gmail，以及桌面通知。无需 Caspian 账号；首次启动时插件会自动创建沙箱项目并开通一个智能体邮箱。以 caspian-opencode-plugin 为名通过 npm 分发。
    <br><br>
    <a href="https://github.com/TryCaspian/caspian-sdk/tree/main/packages/opencode">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>CC Safety Net</b> <img src="https://badgen.net/github/stars/kenryu42/claude-code-safety-net" height="14"/> - <i>拦截破坏性命令的安全网</i></summary>
  <blockquote>
    一个 Claude Code 插件，充当安全网，在执行前拦截破坏性的 git 与文件系统命令。
    <br><br>
    <a href="https://github.com/kenryu42/claude-code-safety-net">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Chisle</b> <img src="https://badgen.net/github/stars/JayPokale/Chisle" height="14"/> - <i>以精炼回答、最小可用代码规则与工具输出压缩来减少 token 消耗</i></summary>
  <blockquote>
    安装一套规则：回答精炼但保留每个决定性事实，配合"能跑就行、代码最小"的阶梯原则；还包括 Chisle 技能，以及一个在过大的工具输出重新进入上下文前进行裁剪的压缩插件。同一套规则也提供给 Claude Code、Cursor、Codex 与 Gemini CLI。用 `npx chisle --only opencode` 安装。MIT 许可、零依赖，仓库内附带了原始记录的基准测试。
    <br><br>
    <a href="https://github.com/JayPokale/Chisle">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>codemem</b> <img src="https://badgen.net/github/stars/kunickiaj/codemem" height="14"/> - <i>跨会话、跨机器、跨队友的持久编码记忆</i></summary>
  <blockquote>
    记录编码过程中的决策、发现与修复，并在 OpenCode、Claude Code、Codex 中自动注入上下文。包含用于检索与管理记忆的 MCP 工具、查看器、可选的跨机器同步，以及与队友分享选定项目的能力。
    <br><br>
    <a href="https://github.com/kunickiaj/codemem">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Command Inject</b> <img src="https://badgen.net/github/stars/shihyuho/opencode-command-inject" height="14"/> - <i>自动把项目命令注入 OpenCode</i></summary>
  <blockquote>
    启动时自动发现并注入 Makefile 目标、npm/pnpm/yarn/bun 脚本以及本地技能。输入 / 即可查看并运行全部项目命令。
    <br><br>
    <a href="https://github.com/shihyuho/opencode-command-inject">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>ContextStream</b> <img src="https://badgen.net/github/stars/contextstream/mcp-server" height="14"/> - <i>通过 MCP 为 OpenCode、Cursor、Claude Code、Codex 与 Grok 提供共享项目上下文</i></summary>
  <blockquote>
    托管式 MCP 服务器，让编码智能体在跨会话、跨队友时保持共享的项目上下文。兼容 OpenCode 及其他 MCP 客户端。端点 https://mcp.contextstream.io/mcp —— 智力不是瓶颈，上下文才是。

    <br><br>
    <a href="https://github.com/contextstream/mcp-server">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Cursor Auth</b> <img src="https://badgen.net/github/stars/ephraimduncan/opencode-cursor" height="14"/> - <i>通过 OAuth 在 OpenCode 中使用 Cursor 订阅内的模型</i></summary>
  <blockquote>
    通过 OAuth 登录把 Cursor 的 API 接入 OpenCode，支持模型自动发现与本地 OpenAI 兼容代理 —— 直接在 OpenCode 中使用你 Cursor 订阅所含的模型。
    <br><br>
    <a href="https://github.com/ephraimduncan/opencode-cursor">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>deja</b> <img src="https://badgen.net/github/stars/vshulcz/deja-vu" height="14"/> - <i>调取你在其他编码智能体里做过的操作</i></summary>
  <blockquote>
    opencode 只记得自己的会话，deja 回答的是另一个问题：你在这台机器上的 Claude Code、Codex、Cursor、Gemini CLI、Zed 等十余个智能体里做过什么 —— 包括你安装任何东西之前的几个月。

一个本地 Go 程序索引这些智能体早已写到磁盘的记录文件，插件基于该索引为模型提供六个工具：按报错或符号回忆过往会话、读取某次会话的摘要、在编辑文件前查看哪些会话讨论过它、查询这台机器在某个报错之后实际做了什么、以及保存值得留存的决策。回忆也会主动送达：每次会话在系统提示中给一次，每条提示再做一次相关性筛选，历史中没有答案时保持沉默。

基于本地文件的 BM25。不用大模型、不用向量嵌入、不联网。索引时会对凭据做脱敏处理。

    <br><br>
    <a href="https://github.com/vshulcz/deja-vu">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Ditto</b> <img src="https://badgen.net/github/stars/ohad6k/ditto" height="14"/> - <i>挖掘本地 AI 编码会话日志，生成智能体在每次任务前加载的个人画像</i></summary>
  <blockquote>
    挖掘本地 AI 编码会话日志（OpenCode、Claude Code、Codex、Copilot CLI），生成个人工作画像。其 OpenCode 适配器读取 OpenCode 的 SQLite 会话库，并把画像安装到 OpenCode 的全局规则中，使智能体在每次任务前自动加载。单个仅依赖标准库的 Python 文件，本地运行，MIT 许可。

    <br><br>
    <a href="https://github.com/ohad6k/ditto">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Dodo Payments</b> <img src="https://badgen.net/github/stars/dodopayments/dodo-agent-plugin" height="14"/> - <i>为 OpenCode 智能体提供支付、订阅、webhook 与计费能力</i></summary>
  <blockquote>
    Dodo Payments 官方 OpenCode 插件（同时也支持 Claude Code、Codex、Cursor）。内置八项集成技能（结账、订阅、webhook、按量计费、额度、许可证密钥、BillingSDK、最佳实践），另有两个 MCP 服务器 —— 一个带浏览器 OAuth 的实时 API 服务器，一个文档检索服务器。以 @dodopayments/opencode-plugin 为名通过 npm 分发。
    <br><br>
    <a href="https://github.com/dodopayments/dodo-agent-plugin">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Dynamic Context Pruning</b> <img src="https://badgen.net/github/stars/Tarquinen/opencode-dynamic-context-pruning" height="14"/> - <i>优化 token 使用</i></summary>
  <blockquote>
    通过从对话上下文中剔除过期的工具输出，优化 token 使用。
    <br><br>
    <a href="https://github.com/Tarquinen/opencode-dynamic-context-pruning">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Envsitter Guard</b> <img src="https://badgen.net/github/stars/boxpositron/envsitter-guard" height="14"/> - <i>防止 .env 泄露</i></summary>
  <blockquote>
    OpenCode 插件，阻止智能体与工具读取或编辑敏感的 .env* 文件，同时仍可通过 EnvSitter 安全查看（只给键名与确定性指纹，绝不给值）。
    <br><br>
    <a href="https://github.com/boxpositron/envsitter-guard">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>FlowDeck</b> <img src="https://badgen.net/github/stars/DVNghiem/FlowDeck" height="14"/> - <i>AI 驱动的多智能体工作流编排，内置安全智能</i></summary>
  <blockquote>
    FlowDeck 为 OpenCode 增加结构化、多智能体的开发工作流。它通过"讨论 — 规划 — 执行 — 评审"四阶段循环协调 25 个专用智能体，状态可持久化，重启会话也能接着干。

主要特性：
- 25 个专用智能体（架构师、规划师、编码员、评审员、测试员、调试员、风险分析师、策略执行者等）
- 24 项可复用工作流技能（TDD、安全扫描、部署检查、代码评审等）
- 17 个工作流命令，覆盖各类项目操作
- 15 套预置编排流程，含规格驱动开发（SDD）
- 通过 `.planning/STATE.md` 持久化状态 —— 精确从中断处继续
- 对独立任务采用波次并行执行
- AI 安全层：补丁可信度评分、编辑闸门、阶段闸门、架构约束强制执行、失败回放与回归预测
- 深度系统钩子：上下文监控、会话空闲摘要、shell 环境注入
- 内置 MCP：Context7（文档）、Exa（网页搜索）、Grep.app（代码搜索）
- 通过 `/fd-council` 进行集成推理，从多个智能体汇总共识
- 基于 SQLite 的持久记忆，记录工具执行与会话摘要

    <br><br>
    <a href="https://github.com/DVNghiem/FlowDeck">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>ForLoop Planner</b> <img src="https://badgen.net/github/stars/forloop-cc/forloop-opencode-plugin-planner" height="14"/> - <i>自动驾驶式开发：用 ForLoop 智能体规划，然后一次完成构建、测试与云端部署。</i></summary>
  <blockquote>
    ForLoop 提供一体化平台，覆盖从初始规划、编码到自动化测试与云端部署的整个开发生命周期。
    <br><br>
    <a href="https://github.com/forloop-cc/forloop-opencode-plugin-planner">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Froggy</b> <img src="https://badgen.net/github/stars/smartfrog/opencode-froggy" height="14"/> - <i>钩子与专用智能体</i></summary>
  <blockquote>
    提供 Claude Code 风格的钩子、专用智能体，以及 gitingest 之类的工具。
    <br><br>
    <a href="https://github.com/smartfrog/opencode-froggy">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Gemini Auth</b> <img src="https://badgen.net/github/stars/jenslys/opencode-gemini-auth" height="14"/> - <i>Google 账号认证</i></summary>
  <blockquote>
    用你的 Google 账号认证 Opencode CLI，从而使用已有的 Gemini 套餐。
    <br><br>
    <a href="https://github.com/jenslys/opencode-gemini-auth">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>GitHub Release</b> <img src="https://badgen.net/github/stars/amestsantim/opencode-github-release" height="14"/> - <i>自动化的 GitHub 发布</i></summary>
  <blockquote>
    支持语义化版本、标签管理与自动生成发布说明的 GitHub 发布创建与推送。
    <br><br>
    <a href="https://github.com/amestsantim/opencode-github-release">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Godmode</b> <img src="https://badgen.net/github/stars/arbazkhan971/godmode" height="14"/> - <i>纪律层：度量 → 修改 → 验证 → 保留/回滚</i></summary>
  <blockquote>
    技能插件，含 135 项技能与 7 个子智能体，为 AI 编码智能体引入"度量 → 修改 → 验证 → 保留/回滚"的纪律循环。除 OpenCode 外也可用于 Claude Code、Codex、Cursor 与 Gemini CLI。
    <br><br>
    <a href="https://github.com/arbazkhan971/godmode">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>GoopSpec</b> <img src="https://badgen.net/github/stars/hffmnnj/opencode-goopspec" height="14"/> - <i>规格驱动的开发工作流</i></summary>
  <blockquote>
    用规格驱动的工作流重塑 AI 辅助编码。具备五阶段流程（规划、调研、规格、执行、验收）、需用户确认的契约闸门、12 个专用子智能体、持久记忆系统、带原子提交的波次执行，以及处理意外情况的偏差规则。
    <br><br>
    <a href="https://github.com/hffmnnj/opencode-goopspec">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>GPT Imagegen</b> <img src="https://badgen.net/github/stars/yuji-hatakeyama/opencode-gpt-imagegen" height="14"/> - <i>OpenCode 中的 gpt-image-2 —— 使用 ChatGPT 订阅时不产生 API 费用</i></summary>
  <blockquote>
    把 gpt-image-2（ChatGPT Images 2）的图像生成能力带入 OpenCode。使用 ChatGPT 账号登录 OpenCode 后，生成计入你现有的 Plus / Pro / Business 套餐 —— 不按张计费。也计划支持 OpenAI API key 方式。支持用参考图做风格引导与编辑。
    <br><br>
    <a href="https://github.com/yuji-hatakeyama/opencode-gpt-imagegen">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Handoff</b> <img src="https://badgen.net/github/stars/joshuadavidthomas/opencode-handoff" height="14"/> - <i>会话交接提示词</i></summary>
  <blockquote>
    生成聚焦的交接提示词，便于在新会话中继续工作。
    <br><br>
    <a href="https://github.com/joshuadavidthomas/opencode-handoff">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Honcho</b> <img src="https://badgen.net/github/stars/plastic-labs/opencode-honcho" height="14"/> - <i>为 OpenCode 提供 AI 原生的长期记忆</i></summary>
  <blockquote>
    为 OpenCode 提供持久记忆，扛得住上下文清空、会话重启与全新对话。Honcho 记得你正在做什么、稳定的偏好，以及跨项目的既有上下文。支持云端与自托管部署，会话语义可配置。
    <br><br>
    <a href="https://github.com/plastic-labs/opencode-honcho">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Internet Court</b> <img src="https://badgen.net/github/stars/internet-court/internet-court-skill" height="14"/> - <i>智能体间商业的信任层：授权委托、支付、托管、纠纷解决。</i></summary>
  <blockquote>
    智能体间商业的信任层 —— 自然语言授权指令、委托权限、x402 支付、资金托管与纠纷解决，全部集成在一个开放、兼容各种场景的技能中。由 Internet Court Consortium（internetcourt.org）出品，MIT 许可。
    <br><br>
    <a href="https://github.com/internet-court/internet-court-skill">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>kibi-opencode</b> <img src="https://badgen.net/github/stars/Looted/kibi" height="14"/> - <i>为 OpenCode 提供仓库本地、分支隔离的知识沉淀与可追溯性</i></summary>
  <blockquote>
    面向 OpenCode 用户进入 Kibi 技术栈的插件式入口。它提供上下文感知的指导，把需要长期保留的代码注释引导到 Kibi 制品中，运行非阻塞的后台同步与针对性校验，并帮助把仓库知识保持在分支本地、随时可查。

    <br><br>
    <a href="https://github.com/Looted/kibi">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Kilo Gateway Auth</b> <img src="https://badgen.net/github/stars/JungHoonGhae/opencode-kilo-auth" height="14"/> - <i>Kilo Gateway 提供商</i></summary>
  <blockquote>
    为 OpenCode 增加 Kilo Gateway 提供商支持。
    <br><br>
    <a href="https://github.com/JungHoonGhae/opencode-kilo-auth">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Lemma</b> <img src="https://badgen.net/github/stars/xenitV1/lemma" height="14"/> - <i>通过 MCP 为 LLM 提供持久记忆层 —— 本地、零依赖、兼容所有客户端</i></summary>
  <blockquote>
    面向 AI 编码智能体的仿生记忆模型。具备置信度衰减/提升、Fuse.js 模糊去重、带使用统计的引导系统、交叉引用、累积备份、虚拟会话跟踪，以及通过工具描述实现的通用记忆注入（可用于 Claude Desktop、Cursor、VS Code、Gemini CLI、opencode 及任意 MCP 客户端）。无需 API key、不依赖云端，完全本地 JSONL 存储。20 个 MCP 工具，110 项测试，MIT 许可。

    <br><br>
    <a href="https://github.com/xenitV1/lemma">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Magic Context</b> <img src="https://badgen.net/github/stars/cortexkit/opencode-magic-context" height="14"/> - <i>带后台压缩的无损上下文管理</i></summary>
  <blockquote>
    兼顾缓存感知的上下文管理，让长会话保持高效。后台历史进程会把你继续工作时产生的旧对话压缩成结构化的分区间块。还包括跨会话的项目记忆、对历史/记忆/事实的统一检索、用于记忆维护的"夜间整理"，以及提示缓存安全的延迟操作。
    <br><br>
    <a href="https://github.com/cortexkit/opencode-magic-context">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Mem0 OpenCode Plugin</b> <img src="https://badgen.net/github/stars/mem0ai/mem0" height="14"/> - <i>持久记忆插件，让智能体跨会话记得你</i></summary>
  <blockquote>
    由 Mem0 驱动的 OpenCode 持久记忆插件。包含 9 个 MCP 记忆工具、16 个斜杠命令，以及若干生命周期钩子：自动捕获决策、会话开始时检索既有上下文、失败时预取错误记忆。用 `opencode plugin @mem0/opencode-plugin` 安装。
    <br><br>
    <a href="https://github.com/mem0ai/mem0">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Micode</b> <img src="https://badgen.net/github/stars/vtemian/micode" height="14"/> - <i>头脑风暴 — 规划 — 实施工作流</i></summary>
  <blockquote>
    结构化工作流，具备会话连续性、子智能体编排、git worktree 隔离与 AST 感知工具。
    <br><br>
    <a href="https://github.com/vtemian/micode">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Morph Fast Apply</b> <img src="https://badgen.net/github/stars/JRedeker/opencode-morph-fast-apply" height="14"/> - <i>每秒 10,500+ token 的代码编辑</i></summary>
  <blockquote>
    集成 Morph 的 Fast Apply API，借助惰性编辑标记与统一 diff 输出实现更快的代码编辑。
    <br><br>
    <a href="https://github.com/JRedeker/opencode-morph-fast-apply">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Neuralyzer</b> <img src="https://badgen.net/github/stars/gintasz/neuralyzer" height="14"/> - <i>在 harness 内更轻松地跑 Ralph 循环</i></summary>
  <blockquote>
    允许智能体清空自身会话上下文并重跑首条消息，从而更容易、更顺手地实践 Ralph 循环工程。

    <br><br>
    <a href="https://github.com/gintasz/neuralyzer">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Oh My Cassette</b> <img src="https://badgen.net/github/stars/Cassette-Editor/oh-my-cassette" height="14"/> - <i>把原始素材聊成一支成片</i></summary>
  <blockquote>
    新增本地 stdio MCP 服务器，把聊天消息变成剪辑好的视频：卡点剪辑、自动匹配背景音乐、字幕、转场与画中画。导入本地素材后，可驱动一个持久的多轮剪辑线程 —— 每轮都会返回时间线差异与联系表预览，因此渲染前就能审阅修改。剪辑与渲染在托管的 Cassette 服务上运行，需要账号；插件、技能与 MCP 服务器均为 MIT 许可。
    <br><br>
    <a href="https://github.com/Cassette-Editor/oh-my-cassette">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Oh My Opencode</b> <img src="https://badgen.net/github/stars/code-yeongyu/oh-my-opencode" height="14"/> - <i>智能体与预制工具</i></summary>
  <blockquote>
    后台智能体、预制工具（LSP/AST/MCP）、精选智能体，以及兼容 Claude Code 的适配层。
    <br><br>
    <a href="https://github.com/code-yeongyu/oh-my-opencode">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Oh My Opencode Slim</b> <img src="https://badgen.net/github/stars/alvinunreal/oh-my-opencode-slim" height="14"/> - <i>更省 token 的轻量智能体编排</i></summary>
  <blockquote>
    oh-my-opencode 的精简分支，聚焦核心智能体编排。具备专用子智能体（Explorer、Oracle、Librarian、Designer 等）、后台任务管理、LSP/AST 工具、用于实时观察智能体的 tmux 集成，以及 MCP 服务器。经优化后 token 消耗显著更低。
    <br><br>
    <a href="https://github.com/alvinunreal/oh-my-opencode-slim">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>open-plan-annotator</b> <img src="https://badgen.net/github/stars/ndom91/open-plan-annotator" height="14"/> - <i>像用 Google 文档那样批注 LLM 的计划！</i></summary>
  <blockquote>
    完全本地的智能体编码插件：拦截计划模式，并在浏览器中打开批注界面。可选中文字做删除线、替换、插入或评论 —— 然后批准计划或要求修改。
    <br><br>
    <a href="https://github.com/ndom91/open-plan-annotator">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>OpenAI Native Compaction</b> <img src="https://badgen.net/github/stars/partment/opencode-openai-compact" height="14"/> - <i>在 OpenCode 中使用 OpenAI 官方的 Responses API 压缩能力</i></summary>
  <blockquote>
    把 OpenAI 提供商的 OpenCode 会话压缩改走 `/responses/compact`，将返回的压缩结果保存在本地并注入下一次 Responses 请求，使长会话使用 OpenAI 原生压缩，而不是靠提示词写摘要。
    <br><br>
    <a href="https://github.com/partment/opencode-openai-compact">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Opencode Agents Sidebar</b> <img src="https://badgen.net/github/stars/Mark1708/opencode-agents-sidebar" height="14"/> - <i>在 TUI 中浏览已配置的 OhMyOpenAgent 智能体</i></summary>
  <blockquote>
    OpenCode 侧边栏插件，按生命周期分类展示已配置的 OhMyOpenAgent 智能体，支持折叠分区、描述与模型信息。
    <br><br>
    <a href="https://github.com/Mark1708/opencode-agents-sidebar">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>OpenCode Antigravity CLI Auth</b> <img src="https://badgen.net/github/stars/anthonyhaussman/opencode-agy-auth" height="14"/> - <i>Google Antigravity 账号认证</i></summary>
  <blockquote>
    用 Google 账号认证 Opencode CLI，从而使用已有的 Antigravity 套餐。
    <br><br>
    <a href="https://github.com/anthonyhaussman/opencode-agy-auth">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>OpenCode Claude Code Plugin</b> <img src="https://badgen.net/github/stars/khalilgharbaoui/opencode-claude-code-plugin" height="14"/> - <i>通过官方 Claude Code CLI 使用 Claude 模型，复用你已有的登录状态</i></summary>
  <blockquote>
    以子进程方式通过官方 claude CLI 在 opencode 中运行 Anthropic 的 Claude 模型，因此 opencode 使用 CLI 当前的登录状态，token 从不被读取或重放。Bash、Edit 与 Write 会代理回 opencode 自身的权限体系，支持多账号、按子智能体指定模型，一个包同时适配 opencode 1.x 与 2.x。
    <br><br>
    <a href="https://github.com/khalilgharbaoui/opencode-claude-code-plugin">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>OpenCode Claude Memory</b> <img src="https://badgen.net/github/stars/kuitos/opencode-claude-memory" height="14"/> - <i>兼容 Claude Code 的记忆</i></summary>
  <blockquote>
    在 OpenCode 与 Claude Code 之间共享持久的 Markdown 记忆，沿用与 Claude Code 兼容的路径与文件格式。
    <br><br>
    <a href="https://github.com/kuitos/opencode-claude-memory">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Opencode CMD Provider</b> <img src="https://badgen.net/github/stars/rashidrazak/opencode-cmd-provider" height="14"/> - <i>把 CommandCode 套餐（Go、GOAT、Pro、Max）当作 OpenCode 提供商使用。</i></summary>
  <blockquote>
    面向 CommandCode Provider API 的 OpenCode 提供商插件。可通过 /connect 浏览器流程或 COMMANDCODE_API_KEY 认证，自动注册全部 CommandCode 模型（带 [CMD] 前缀），支持离线快照、价格展示，并在侧边栏与 cmd_plan_summary 工具中提供各套餐的优惠/额度情报。

    <br><br>
    <a href="https://github.com/rashidrazak/opencode-cmd-provider">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>OpenCode Ensemble</b> <img src="https://badgen.net/github/stars/hueyexe/opencode-ensemble" height="14"/> - <i>OpenCode 的并行智能体团队</i></summary>
  <blockquote>
    为 OpenCode 协调并行智能体，具备对等消息、共享任务板、git worktree 隔离与实时仪表盘。
    <br><br>
    <a href="https://github.com/hueyexe/opencode-ensemble">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Opencode LiteLLM</b> <img src="https://badgen.net/github/stars/yuseferi/opencode-litellm" height="14"/> - <i>自动发现 LiteLLM 代理上的模型</i></summary>
  <blockquote>
    开箱即用、零配置的 LiteLLM 提供商插件。自动探测常见端口（4000、8000、8080）上运行的 LiteLLM 代理，从 /v1/models 拉取全部模型并自动注册到 OpenCode —— 不用手工维护模型列表。具备智能命名、模态归类（对话/嵌入/图像/音频）、提供商提取、可选 API key 认证，以及 5 秒超时，避免慢代理拖住启动。

    <br><br>
    <a href="https://github.com/yuseferi/opencode-litellm">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Opencode Mem</b> <img src="https://badgen.net/github/stars/tickernelz/opencode-mem" height="14"/> - <i>基于向量数据库的持久记忆</i></summary>
  <blockquote>
    面向 AI 编码智能体的持久记忆系统，使用本地向量数据库技术实现跨会话的长期上下文保留。具备双记忆域、Web 界面、自动捕获系统与多提供商 AI 支持。
    <br><br>
    <a href="https://github.com/tickernelz/opencode-mem">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>OpenCode Mission Control</b> <img src="https://badgen.net/github/stars/nigel-dev/opencode-mission-control" height="14"/> - <i>并行智能体的指挥中心 —— worktree 隔离、DAG 计划、合并列车、PR</i></summary>
  <blockquote>
    在 tmux 隔离的 git worktree 中编排并行 OpenCode 智能体，支持实时查看（capture/attach/diff）、仪表盘总览、智能体状态上报与聊天内通知。支持基于 DAG 的计划及自动驾驶/副驾驶/监督者三种模式，并带测试闸门与自动回滚的合并列车。
    <br><br>
    <a href="https://github.com/nigel-dev/opencode-mission-control">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Opencode Models Discovery</b> <img src="https://badgen.net/github/stars/yuhp/opencode-models-discovery" height="14"/> - <i>可配置的模型发现与过滤，无需冗长的手工配置</i></summary>
  <blockquote>
    用 OpenCode 插件从 OpenAI 兼容提供商与 API 网关发现模型，并可过滤提供商与模型，避免维护庞大的配置或一次性加载所有模型。
    <br><br>
    <a href="https://github.com/yuhp/opencode-models-discovery">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>OpenCode ntfy.sh</b> <img src="https://badgen.net/github/stars/lannuttia/opencode-ntfy.sh" height="14"/> - <i>推送通知，让你即便在外也能随时掌握进展。</i></summary>
  <blockquote>
    通过 ntfy.sh 发送推送通知的 OpenCode 插件。
    <br><br>
    <a href="https://github.com/lannuttia/opencode-ntfy.sh">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>OpenCode Pollinations Plugin</b> <img src="https://badgen.net/github/stars/fkom13/opencode-pollinations-plugin" height="14"/> - <i>完整的 Pollinations.ai 集成 —— 免费不限量的 AI 模型、17+ 多模态工具、按小时重置的免费额度与 Safety Net。</i></summary>
  <blockquote>
    OpenCode 与 Pollinations.ai 生态之间的终极桥梁。可使用 30 多个免费与企业级 AI 模型（OpenAI、Gemini、Mistral、Claude 等），Pollen 额度按小时重置。内置 17 个以上的智能体工具（图像、视频、音频、音乐生成、抠图、网页搜索、转写、二维码、图表）。具备带自动降级的稳健 Safety Net、控制智能体花费的 Cost Guard、API Explorer V4，以及完整国际化支持（英/法/西/德/意/中）。NPM 下载量约 2 万，跨平台（Windows/macOS/Linux）。
    <br><br>
    <a href="https://github.com/fkom13/opencode-pollinations-plugin">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Opencode Quota</b> <img src="https://badgen.net/github/stars/slkiser/opencode-quota" height="14"/> - <i>额度提示与 token 统计</i></summary>
  <blockquote>
    通过自动提示与斜杠命令，跟踪各提供商的额度与 token 用量。
    <br><br>
    <a href="https://github.com/slkiser/opencode-quota">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Opencode Snippets</b> <img src="https://badgen.net/github/stars/JosXa/opencode-snippets" height="14"/> - <i>即时的行内文本展开</i></summary>
  <blockquote>
    为 OpenCode 提供即时的行内文本展开。在消息任意位置输入 #snippet 就能看到它被替换。以可组合、可调用 shell 的片段，把 DRY 原则带进提示词工程。
    <br><br>
    <a href="https://github.com/JosXa/opencode-snippets">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>OpenCode Swarm</b> <img src="https://badgen.net/github/stars/zaxbysauce/opencode-swarm" height="14"/> - <i>以验证为闸门的智能体集群，含架构、评审、测试与安全智能体</i></summary>
  <blockquote>
    以验证为闸门的 OpenCode 智能体集群，包含架构规划、独立评审、测试工程、安全检查，以及可续跑的验证证据。
    <br><br>
    <a href="https://github.com/zaxbysauce/opencode-swarm">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Opencode Synced</b> <img src="https://badgen.net/github/stars/iHildy/opencode-synced" height="14"/> - <i>跨机器同步配置</i></summary>
  <blockquote>
    支持在多台机器间同步全局 opencode 配置，可选择公开或私有可见性。
    <br><br>
    <a href="https://github.com/iHildy/opencode-synced">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Opencode Telemetry</b> <img src="https://badgen.net/github/stars/agostinilabsrl/opencode-telemetry" height="14"/> - <i>被动式跨会话遥测写入本地 SQLite；跨智能体编排链路汇总成本</i></summary>
  <blockquote>
    自动把每次 opencode 会话记入本地 SQLite 数据库 —— token、工具调用、技能、逐回合成本。可跨编排链路（主控 + 子会话）汇总成本，支持逐回合的取证式检查，并附带 `octm` CLI 用于生成报告且不消耗模型 token。零云端、零网络、不存储消息正文。
    <br><br>
    <a href="https://github.com/agostinilabsrl/opencode-telemetry">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Opencode update notifier</b> <img src="https://badgen.net/github/stars/tim-hilde/opencode-update-notifier" height="14"/> - <i>提醒插件更新。</i></summary>
  <blockquote>
    检查你所固定版本的插件是否有更新，并给出提示。
    <br><br>
    <a href="https://github.com/tim-hilde/opencode-update-notifier">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Opencode Usage Monitor</b> <img src="https://badgen.net/github/stars/Mark1708/opencode-usage-monitor" height="14"/> - <i>在 TUI 中监控 OpenAI 与 Z.AI 的用量额度</i></summary>
  <blockquote>
    OpenCode 侧边栏插件，展示 OpenAI 与 Z.AI 提供商的 API 用量额度，含按模型明细、花费跟踪与可配置的刷新控制。
    <br><br>
    <a href="https://github.com/Mark1708/opencode-usage-monitor">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Opencode Visualizer</b> <img src="https://badgen.net/github/stars/psinetron/opencode-visualiser" height="14"/> - <i>为 AI 智能体打造的 2D 像素风办公室</i></summary>
  <blockquote>
    把原始的 OpenCode 终端日志变成温馨的 2D 像素办公室日常。在熙攘的虚拟办公室里看你的智能体干活、发呆、庆祝成功。
    <br><br>
    <a href="https://github.com/psinetron/opencode-visualiser">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>opencode-dir-tree-tui</b> <img src="https://badgen.net/github/stars/aihaipeng/opencode-dir-tree-tui" height="14"/> - <i>带 Git 状态与快捷文件操作的文件树侧边栏</i></summary>
  <blockquote>
    在 OpenCode V2 侧边栏中浏览项目文件，支持 Git 状态提示、自定义忽略规则、复制路径，以及快速打开文件与文件夹。
    <br><br>
    <a href="https://github.com/aihaipeng/opencode-dir-tree-tui">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>opencode-failover</b> <img src="https://badgen.net/github/stars/bulutmuf/opencode-failover" height="14"/> - <i>多提供商密钥下的自动故障转移与轮换</i></summary>
  <blockquote>
    自动在多个提供商凭据之间轮换 API key 的 OpenCode 插件。当某个 key 触发限流时，插件将其隔离并切换到下一个可用 key，全程零停机。具备加权轮询分配、指数退避隔离、retry-after 响应头支持、遇到认证错误（401/403/402）永久禁用，以及用于密钥管理的自然语言工具。可用于 NVIDIA NIM、OpenRouter、Anthropic、OpenAI 以及任意兼容 OpenCode 的提供商。

    <br><br>
    <a href="https://github.com/bulutmuf/opencode-failover">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>opencode-llm-proxy</b> <img src="https://badgen.net/github/stars/KochC/opencode-llm-proxy" height="14"/> - <i>以 OpenCode 为后端的 API 网关，支持工具调用</i></summary>
  <blockquote>
    本地 OpenCode 插件，把 OpenCode 中已配置的任意模型暴露为 OpenAI Chat Completions、OpenAI Responses、Anthropic Messages 与 Gemini 兼容端点。支持流式输出、模型列表，以及真实的工具/函数调用（含并行工具调用），因此 n8n、Open WebUI、LangChain、Continue、Zed 等工具与编码智能体可以复用同一套 OpenCode 模型配置。
    <br><br>
    <a href="https://github.com/KochC/opencode-llm-proxy">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>opencode-plugin-otel</b> <img src="https://badgen.net/github/stars/DEVtheOPS/opencode-plugin-otel" height="14"/> - <i>面向 opencode 会话的 OpenTelemetry 遥测导出器，对齐 Claude Code 的监控信号</i></summary>
  <blockquote>
    通过 OTLP/gRPC 把 opencode 会话的指标、日志与链路导出到任意兼容 OpenTelemetry 的后端（Datadog、Honeycomb、Grafana Cloud 等）。埋点覆盖会话生命周期、token 用量、成本、工具耗时与 git 提交 —— 与 Claude Code 的监控信号保持一致。
    <br><br>
    <a href="https://github.com/DEVtheOPS/opencode-plugin-otel">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>opencode-review</b> <img src="https://badgen.net/github/stars/sun-praise/opencode-review" height="14"/> - <i>自动化的结构化代码评审，维度可配置并支持自动修复</i></summary>
  <blockquote>
    面向 OpenCode CLI 的自动代码评审插件。会话空闲时评审已暂存的改动，支持可配置的冷却时间、多维度分析（代码质量、安全、性能、测试、文档）、严重级别，以及自动修复链。
    <br><br>
    <a href="https://github.com/sun-praise/opencode-review">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>opencode-short-term-memory</b> <img src="https://badgen.net/github/stars/andrejtonev/opencode-short-term-memory" height="14"/> - <i>在长会话中留存用户指令与偏好，不必反复重申。</i></summary>
  <blockquote>
    自动把对话上下文归纳为结构化的会话记忆，并每隔若干回合注入回系统提示 —— 在长对话与上下文压缩之间保留用户指令、项目上下文、决策与当前引用的内容。
    <br><br>
    <a href="https://github.com/andrejtonev/opencode-short-term-memory">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>opencode-skills-tui</b> <img src="https://badgen.net/github/stars/aihaipeng/opencode-skills-tui" height="14"/> - <i>浏览技能、跟踪加载状态、预览 SKILL.md</i></summary>
  <blockquote>
    OpenCode V2 技能侧边栏，支持加载状态跟踪、SKILL.md 预览、token 估算，以及在提示中提及技能。
    <br><br>
    <a href="https://github.com/aihaipeng/opencode-skills-tui">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>opencode-snip</b> <img src="https://badgen.net/github/stars/VincentHardouin/opencode-snip" height="14"/> - <i>OpenCode 插件：为 shell 命令加上 snip 前缀，把 LLM token 消耗降低 60%–90%</i></summary>
  <blockquote>
    自动为受支持的 shell 命令（git、go、cargo、npm、docker 等）加上 snip 前缀，在输出进入 LLM 上下文窗口之前先做过滤。
    <br><br>
    <a href="https://github.com/VincentHardouin/opencode-snip">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>OpenCodeRAG</b> <img src="https://badgen.net/github/stars/MrDoe/OpenCodeRAG" height="14"/> - <i>本地优先的 RAG 插件，用 tree-sitter 分块与 LanceDB 实现语义化代码检索</i></summary>
  <blockquote>
    面向 OpenCode 的本地优先检索增强生成（RAG）插件，可在整个工作区内做语义化代码检索。具备基于 tree-sitter 的 AST 感知分块（19 种语言）、带文件变更检测的增量索引、用于实时重建索引的监听模式，以及可通过 Ollama（默认）或 OpenAI 配置的向量嵌入。包含一个 CLI（index、query、status、clear）和一个 OpenCode 插件（分块检索工具 + chat.message 的文件自动推荐）。默认全部处理都在本地 —— 数据不出本机。

    <br><br>
    <a href="https://github.com/MrDoe/OpenCodeRAG">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>OpenWork for OpenCode</b> <img src="https://badgen.net/github/stars/different-ai/openwork" height="14"/> - <i>OpenWork 官方插件：为团队的 OpenCode 部署 AI 模型、技能与 MCP</i></summary>
  <blockquote>
    OpenWork 官方插件。可把 AI 模型、技能与 MCP 服务器集中部署给整个团队。管理员只需添加一次模型提供商、技能或 MCP 连接并指定发放对象；成员登录一次就能在 OpenCode 中拿到。无需共享 API key，无需在机器间复制 MCP 配置，权限变更在下次刷新时生效。无需 OpenWork 桌面客户端即可使用。
    <br><br>
    <a href="https://github.com/different-ai/openwork/tree/dev/packages/opencode-plugin">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>OrgX OpenCode Plugin</b> <img src="https://badgen.net/github/stars/useorgx/orgx-opencode-plugin" height="14"/> - <i>OrgX Work Graph 对等端：任务派发、回执、偏差上报与被动对账</i></summary>
  <blockquote>
    OrgX OpenCode 插件把 OpenCode 会话接入 OrgX 执行控制平面。它接收 OrgX 的任务派发，驱动用户本地的 OpenCode 会话，把执行回执与偏差回传 OrgX，并写入紧凑的 Work Graph 事件，供后续以审计为先的对账使用。
    <br><br>
    <a href="https://github.com/useorgx/orgx-opencode-plugin">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Plannotator</b> <img src="https://badgen.net/github/stars/backnotprop/plannotator" height="14"/> - <i>交互式计划评审界面</i></summary>
  <blockquote>
    计划评审界面，支持可视化批注、私有/离线分享，以及与 Obsidian/Bear 集成。
    <br><br>
    <a href="https://github.com/backnotprop/plannotator">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>PR Auto-Signature</b> <img src="https://badgen.net/github/stars/arttttt/opencode-pr-signature" height="14"/> - <i>自动在 PR、Issue 与提交中添加 AI 模型签名</i></summary>
  <blockquote>
    自动在 Pull Request、Issue 与 git 提交信息后追加 AI 模型签名的插件。支持 GitHub MCP 工具、git CLI 与 gh CLI。可识别 Claude、GPT、Gemini、DeepSeek、Llama、Mistral 等 90 多个 AI 模型。
    <br><br>
    <a href="https://github.com/arttttt/opencode-pr-signature">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Rehydra</b> <img src="https://badgen.net/github/stars/rehydra-ai/rehydra-sdk" height="14"/> - <i>防止编码智能体把密钥泄露给 LLM 提供商</i></summary>
  <blockquote>
    拦截 OpenCode 与 LLM 之间的对话，在数据离开本机前把 .env 文件中的密钥以及检测到的 API key、token、凭据替换为占位符。在本地执行任何工具之前，密钥会被透明还原。支持对 Stripe、OpenAI、AWS、GitHub、Slack 等的模式化检测。

    <br><br>
    <a href="https://github.com/rehydra-ai/rehydra-sdk">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Ring a Bell Example</b> - <i>简单的终端响铃插件</i></summary>
  <blockquote>
    一个简单的插件，在请求完成后让终端响铃一次。
    <br><br>
    <a href="https://gist.github.com/ahosker/267f375a65378bcb9a867fd9a195db1e">🔗 <b>查看 Gist</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Simple Memory</b> <img src="https://badgen.net/github/stars/cnicolov/opencode-plugin-simple-memory" height="14"/> - <i>基于 git 的记忆</i></summary>
  <blockquote>
    简单的记忆管理插件，记忆存放在 git 仓库中，可提交并由团队成员评审。
    <br><br>
    <a href="https://github.com/cnicolov/opencode-plugin-simple-memory">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>SonarQube</b> <img src="https://badgen.net/github/stars/SonarSource/sonarqube-agent-plugins" height="14"/> - <i>在智能体编码循环中自动落实 SonarQube 的代码质量与安全标准</i></summary>
  <blockquote>
    SonarQube 是被数百万开发者用于发现缺陷、漏洞与泄露凭据的 AI 代码质量与安全验证平台。该插件把这套标准落到智能体编码循环中：7,500 多种不同的问题类型、密钥扫描、智能体化分析，以及覆盖 40 多种语言的质量闸门。
    <br><br>
    <a href="https://github.com/SonarSource/sonarqube-agent-plugins">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Subagent Reporter</b> <img src="https://badgen.net/github/stars/raisbecka/opencode-subagent-output" height="14"/> - <i>在 `opencode run _____` 会话期间，准确看到子智能体在终端里做了什么。</i></summary>
  <blockquote>
    正常运行 opencode run <prompt> 时，主智能体的动作在终端中可见，但子智能体的动作不可见。这让跟踪提示词的处理进度变得困难，也使得把 `opencode run` 用于无人值守流程或脚本时非常吃力。该插件把子智能体的动作与事件直接输出到 stdout，加上子智能体名称前缀，并行运行时还会为各子智能体编号以便区分。用户可实时跟进子智能体的运行，也便于事后追溯执行过程。
    <br><br>
    <a href="https://github.com/raisbecka/opencode-subagent-output">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Superpowers</b> <img src="https://badgen.net/github/stars/obra/superpowers" height="14"/> - <i>面向编码智能体的完整软件开发方法论，技能可自由组合</i></summary>
  <blockquote>
    为你的编码智能体提供一套结构化方法论 —— 头脑风暴规格、编写计划、执行 TDD、派发子智能体、评审成果。技能会在 Claude Code、OpenCode、Codex、Gemini CLI、Cursor 与 GitHub Copilot CLI 中自动触发。
    <br><br>
    <a href="https://github.com/obra/superpowers">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>System Prompt Logger</b> <img src="https://badgen.net/github/stars/tlinhart/opencode-system-prompt-logger" height="14"/> - <i>系统提示词记录器</i></summary>
  <blockquote>
    OpenCode 插件，在系统提示词发送给 LLM 之前拦截并记录下来。
    <br><br>
    <a href="https://github.com/tlinhart/opencode-system-prompt-logger">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Systematic</b> <img src="https://badgen.net/github/stars/marcusrbrown/systematic" height="14"/> - <i>面向 OpenCode、Pi 与 Claude Code 的复利式工程工作流</i></summary>
  <blockquote>
    为 OpenCode、Pi 与 Claude Code 提供打包好的技能与智能体，覆盖头脑风暴、规划、实施与评审工作流。
    <br><br>
    <a href="https://github.com/marcusrbrown/systematic">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>toon-config</b> <img src="https://badgen.net/github/stars/mmynsted/opencode-toon-config-plugin" height="14"/> - <i>加载基于 TOON 的 AGENTS.toon，而非 Markdown 版本</i></summary>
  <blockquote>
    使用基于 TOON 的智能体指令。提供用于分析与改进智能体指令的命令。
    <br><br>
    <a href="https://github.com/mmynsted/opencode-toon-config-plugin">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>TypeUI</b> <img src="https://badgen.net/github/stars/bergside/typeui" height="14"/> - <i>设计系统、UI 提示词与布局变体指引</i></summary>
  <blockquote>
    面向 OpenCode 的开源设计层，提供精选设计技能、UI 提示词与布局变体指引，让智能体产出风格更统一的界面。附 <a href="https://www.typeui.sh/docs/guides/opencode">OpenCode 配置指南</a>。
    <br><br>
    <a href="https://github.com/bergside/typeui">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>ul-opencode-event</b> - <i>多通道通知（SMTP、钉钉、飞书）与 token 用量分析</i></summary>
  <blockquote>
    在 OpenCode 会话完成、出错或需要你处理时收到通知 —— 支持 SMTP 邮件、钉钉机器人或飞书机器人。
- 多通道：SMTP、钉钉、飞书、本地 JSONL 文件
- 多层级 token 分析：消息 / 会话 / 总计 / 项目维度
- 74 个以上模板变量，支持国际化（中文/英文）
- 全局与项目配置合并，崩溃恢复时自动预加载数据库
- 内置 CLI 测试工具

    <br><br>
    <a href="https://gitee.com/ulthon/ul-opencode-event">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>UNMOJI</b> - <i>从输出中清除 emoji</i></summary>
  <blockquote>
    一个简单的插件，清除 Opencode 中智能体输出里的全部 emoji。
    <br><br>
    <a href="https://codeberg.org/bastiangx/opencode-unmoji">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>WakaTime</b> <img src="https://badgen.net/github/stars/angristan/opencode-wakatime" height="14"/> - <i>WakaTime 集成</i></summary>
  <blockquote>
    WakaTime 集成插件，用于统计 opencode 会话中的编码活动。
    <br><br>
    <a href="https://github.com/angristan/opencode-wakatime">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Xquik</b> <img src="https://badgen.net/github/stars/Xquik-dev/x-twitter-scraper" height="14"/> - <i>X/Twitter 数据技能与 MCP 服务器</i></summary>
  <blockquote>
    X/Twitter 数据技能 —— MCP 服务器、REST API、20 种抓取工具。可用于 Claude Code、Cursor、Codex 以及 40 多个智能体。
    <br><br>
    <a href="https://github.com/Xquik-dev/x-twitter-scraper">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<br>
<a href="./contributing.md"><b>➕ 通过 PR 添加插件</b></a>
</details>

<br>

<div id="themes"></div>

<details>
<summary><strong>🎨 主题</strong></summary>
<br>

<details>
  <summary><b>OpenCode Light Themes</b> <img src="https://badgen.net/github/stars/fatihtoprakk/opencode-light-themes" height="14"/> - <i>为 OpenCode 精选的 21 款浅色主题</i></summary>
  <blockquote>
    OpenCode 规模最大的浅色主题集。包含 21 款精心打磨的浅色主题，均由流行的 VS Code 主题转换而来 —— scaefy-light（Atom One Light）、Solarized Light、Vivid Light、Coffee Cream、GitHub Light、Quiet Light、Bluloco Light、Brackets Light Pro、NetBeans Light、Ysgrifennwr、Hop Light、GitHub Plus、Classic Light、HC Flurry、全部 Milkshake 变体等。附双语（英/土）文档与一键安装脚本。
    <br><br>
    <a href="https://github.com/fatihtoprakk/opencode-light-themes">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<br>
<a href="./contributing.md"><b>➕ 通过 PR 添加主题</b></a>
</details>

<br>

<div id="agents"></div>

<details>
<summary><strong>🤖 智能体</strong></summary>
<br>

<details>
  <summary><b>Claude Subagents</b> <img src="https://badgen.net/github/stars/VoltAgent/awesome-claude-code-subagents" height="14"/> - <i>Claude Code 子智能体</i></summary>
  <blockquote>
    面向生产可用的 Claude Code 子智能体的综合参考仓库。
    <br><br>
    <a href="https://github.com/VoltAgent/awesome-claude-code-subagents">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>deliberation</b> <img src="https://badgen.net/github/stars/antonbabenko/deliberation" height="14"/> - <i>通过 MCP 以专家子智能体身份向 GPT、Gemini、Grok 或 OpenRouter 征询第二意见或修复方案</i></summary>
  <blockquote>
    从 GPT（Codex）、Gemini、Grok（xAI）或 OpenRouter 获得委派的第二意见或真正的修复。七个专家子智能体 —— 架构师、计划评审员、范围分析师、代码评审员、安全分析师、调研员与调试员 —— 外加 ask-gpt、ask-gemini、ask-grok、ask-openrouter、ask-all 与 consensus 等命令。每个子智能体都能给出建议（只读）或直接实施。ask-all 一次向所有模型提问并比较答案；consensus 运行仲裁循环，直到各模型达成一致。
    <br><br>
    <a href="https://github.com/antonbabenko/deliberation">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Gem Team</b> <img src="https://badgen.net/github/stars/mubaidr/gem-team" height="14"/> - <i>面向规格驱动开发与自动化验证的自学习多智能体编排框架。</i></summary>
  <blockquote>
    面向规格驱动开发与自动化验证的自学习多智能体编排框架。
    <br><br>
    <a href="https://github.com/mubaidr/gem-team">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>NERV</b> <img src="https://badgen.net/github/stars/juanmanueldaza/nerv" height="14"/> - <i>为 AI 智能体提供的隐形工程基础设施</i></summary>
  <blockquote>
    面向 OpenCode 的规格驱动开发流水线、A2A 任务派发中心、持久语义记忆（MAGI）与 9 个专用子智能体。通过 `nerv init` 生成 45 个以上文件，包括 SDD 技能、斜杠命令、MCP 服务器与生命周期插件。
    <br><br>
    <a href="https://github.com/juanmanueldaza/nerv">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>OpenCode Agent Orchestration Kit</b> <img src="https://badgen.net/github/stars/jcarlosrodicio/opencode-agent-orchestration-kit" height="14"/> - <i>结构化的产品开发工作流</i></summary>
  <blockquote>
    可复现的 OpenCode 配置套件，包含专用智能体、覆盖调研/设计/规格/实施/评审的结构化交接，以及本地技能、校验检查、安全安装与可选的设计集成。
    <br><br>
    <a href="https://github.com/jcarlosrodicio/opencode-agent-orchestration-kit">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Opencode Agents</b> <img src="https://badgen.net/github/stars/darrenhinde/opencode-agents" height="14"/> - <i>增强的工作流</i></summary>
  <blockquote>
    一套 opencode 配置、提示词、智能体与插件，用于增强开发工作流。
    <br><br>
    <a href="https://github.com/darrenhinde/opencode-agents">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>OpenCode Auto Resume</b> <img src="https://badgen.net/github/stars/Mte90/opencode-auto-resume" height="14"/> - <i>自动恢复被中断的 OpenCode 会话</i></summary>
  <blockquote>
    自动恢复被中断的 OpenCode 会话，避免会话崩溃或断连导致的工作丢失。
    <br><br>
    <a href="https://github.com/Mte90/opencode-auto-resume">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<br>
<a href="./contributing.md"><b>➕ 通过 PR 添加智能体</b></a>
</details>

<br>

<div id="projects"></div>

<details>
<summary><strong>🛠 项目</strong></summary>
<br>

<details>
  <summary><b>/call-me</b> <img src="https://badgen.net/github/stars/radres/call-me" height="14"/> - <i>让 OpenCode 打你 iPhone，读出问题并把你的口头回答带回来</i></summary>
  <blockquote>
    面向 OpenCode 的托管式远程 MCP 服务器。智能体可以拨打你的 iPhone，朗读问题或状态更新，并把你的口头回答以文本形式取回；也可以给你发短信并等待回复。当你离开键盘而长会话需要决策时非常有用。需要 /call-me iPhone 应用，它提供智能体要拨打的号码。
    <br><br>
    <a href="https://github.com/radres/call-me">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Agent of Empires</b> <img src="https://badgen.net/github/stars/njbrake/agent-of-empires" height="14"/> - <i>OpenCode 的多会话 TUI</i></summary>
  <blockquote>
    在 tmux 中管理多个 OpenCode 会话的终端界面，集成 git worktree 与 Docker 沙箱。
    <br><br>
    <a href="https://github.com/njbrake/agent-of-empires">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Agent Sessions</b> <img src="https://badgen.net/github/stars/jazzyalex/agent-sessions" height="14"/> - <i>本地 OpenCode 会话历史浏览器</i></summary>
  <blockquote>
    本地优先的 macOS 应用，用于浏览与全文检索 OpenCode 会话历史。它以只读方式读取本地 OpenCode SQLite 历史，把旧运行呈现为可读的时间线，并在 OpenCode CLI 支持的情况下恢复会话。
    <br><br>
    <a href="https://github.com/jazzyalex/agent-sessions">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Agent Teams AI</b> <img src="https://badgen.net/github/stars/777genius/agent-teams-ai" height="14"/> - <i>面向 OpenCode 及其他编码智能体的多团队控制平面</i></summary>
  <blockquote>
    面向自主编码智能体团队的开源编排平台，对 OpenCode 提供一等支持。智能体管理看板任务、互相通信、评审成果并跨团队协作，用户则通过高层命令掌舵。还支持 Codex、Claude Code、Cursor、Grok、GitHub Copilot、Kiro 等提供商。
    <br><br>
    <a href="https://github.com/777genius/agent-teams-ai">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>agent-harness</b> <img src="https://badgen.net/github/stars/ar27111994/agent-harness" height="14"/> - <i>OpenCode 工作区中可复用的智能体资产生命周期管理</i></summary>
  <blockquote>
    Node.js CLI，用于发现、整理、暂存、启用可复用的 AI 智能体资产，并把它们接入包括 OpenCode 在内的开发者工作区。
    <br><br>
    <a href="https://github.com/ar27111994/agent-harness">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>agent-manager</b> <img src="https://badgen.net/github/stars/YoanWai/agent-manager" height="14"/> - <i>在持久 tmux 会话中并行运行 OpenCode 及其他编码智能体 CLI 的终端界面</i></summary>
  <blockquote>
    终端界面，把 OpenCode 与 Claude Code、Codex 等编码智能体 CLI 并列运行，各自处于持久的 tmux 会话中。它原样启动已安装的 OpenCode CLI，因此登录状态、配置与 MCP 服务器都能沿用。列表展示每个会话的实时状态，提示可直接送入某个窗格而无需附着，会话可派生到自己的 git worktree，还可对整个文件做 diff 评审并把行级评论回传给智能体。可通过 WSL2 在 macOS、Linux 与 Windows 上运行。Apache-2.0 许可。
    <br><br>
    <a href="https://github.com/YoanWai/agent-manager">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>AgentBox</b> <img src="https://badgen.net/github/stars/madarco/agentbox" height="14"/> - <i>并行运行多个编码智能体，每个都在独立的沙箱虚拟机中</i></summary>
  <blockquote>
    并行运行 OpenCode、Claude Code 与 Codex —— 每个都被传送进各自独立的沙箱虚拟机（本地 Docker、自托管，或云端：Hetzner / Daytona / Vercel / E2B / DigitalOcean）。检查点启动不到 1 秒，每个盒子都有独立的浏览器/VS Code/持久 shell，git 凭据始终留在宿主机。MIT 许可。
    <br><br>
    <a href="https://github.com/madarco/agentbox">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>AgentDeals</b> <img src="https://badgen.net/github/stars/robhunter/agentdeals" height="14"/> - <i>聚合 1,500 多个开发者工具免费额度、赠金与推荐码的 MCP 服务器</i></summary>
  <blockquote>
    远程 MCP 服务器，提供开发者基础设施的免费额度、赠金、试用与推荐码 —— 涵盖 Railway、Vercel、Fly、OpenAI、Anthropic 等 1,500 多家厂商。对外暴露四个工具（search_deals、plan_stack、compare_vendors、track_changes），让智能体为给定技术栈找到最便宜的落地方案。可通过远程 URL（https://agentdeals-production.up.railway.app/mcp）与 opencode 配合使用。还会跟踪长期的价格变动。
    <br><br>
    <a href="https://github.com/robhunter/agentdeals">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>agentglass</b> <img src="https://badgen.net/github/stars/SirAllap/agentglass" height="14"/> - <i>Linux 桌面应用，实时展示 OpenCode 及其他编码智能体的成本、token 与工具调用</i></summary>
  <blockquote>
    桌面应用，把 OpenCode、Claude Code、Codex 与 Gemini CLI 的会话汇总到一屏，实时显示每个会话的成本、token 与工具调用。危险的调用会先挂起，等你批准后才执行。还提供 tmux 终端标签页、由智能体通过 CLI 与 MCP 服务器驱动的内置浏览器、Android 伴侣应用，以及沙箱化插件。MIT 许可。
    <br><br>
    <a href="https://github.com/SirAllap/agentglass">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>agenttrace</b> <img src="https://badgen.net/github/stars/luoyuctl/agenttrace" height="14"/> - <i>本地 TUI，查看 OpenCode 会话成本、健康度与链路报告</i></summary>
  <blockquote>
    本地优先的 Bubble Tea TUI 与报告 CLI，用于检查 OpenCode 及其他 AI 编码智能体的日志，包含成本、token、延迟、工具失败、异常、健康闸门、差异与报告。
    <br><br>
    <a href="https://github.com/luoyuctl/agenttrace">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>AionUi</b> <img src="https://badgen.net/github/stars/iOfficeAI/AionUi" height="14"/> - <i>免费开源的多智能体桌面客户端，为 OpenCode（及其他 CLI）提供图形界面。</i></summary>
  <blockquote>
    跨平台（macOS/Windows/Linux）桌面应用，用聊天式界面包装 OpenCode 及其他智能体 CLI。支持任意 API key 及多家 LLM 提供商（含 API key 轮询）、多会话与多智能体工作流、MCP 与 ACP 协议、文件管理与预览、代码 diff 视图、定时任务、本地数据存储与远程 WebUI 访问。
    <br><br>
    <a href="https://github.com/iOfficeAI/AionUi">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Antigravity Local Bridge</b> <img src="https://badgen.net/github/stars/marcodiniz/ag-local-bridge" height="14"/> - <i>面向 Antigravity 的本地 OpenAI 兼容 API 桥接</i></summary>
  <blockquote>
    Antigravity 扩展，在 localhost:11435 暴露一个本地 OpenAI 兼容的 HTTP 服务器。让任意 OpenAI 兼容工具（OpenCode、Aider、Cline、Continue.dev）无需额外 API key 即可使用 Antigravity 的 Gemini、Claude 与 GPT 模型。
    <br><br>
    <a href="https://github.com/marcodiniz/ag-local-bridge">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>assay</b> <img src="https://badgen.net/github/stars/awss1i/assay" height="14"/> - <i>确定性 QA：驱动网页上的每一个控件，并报告页面自相矛盾之处</i></summary>
  <blockquote>
    assay 通过 Playwright 在 Chromium 中打开网页，逐一驱动它找到的每个控件，并报告页面自相矛盾的地方。运行过程是确定性的，不使用 LLM，因此同一页面每次都给出同样的结果。在 opencode 中，把 checking-a-page 复制到 .opencode/skills/ 即可安装其技能，它会指示智能体在修改页面后运行 assay 并报告结果。MIT 许可，需要 Python 3.10+，通过 PyPI 以 assay-ui 安装。
    <br><br>
    <a href="https://github.com/awss1i/assay">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>ax</b> <img src="https://badgen.net/github/stars/Necmttn/ax" height="14"/> - <i>面向 AI 编码智能体的本地遥测图</i></summary>
  <blockquote>
    本地优先的遥测与"品味"图谱，面向 AI 编码智能体。摄入 OpenCode、Claude Code、Codex、Cursor 与 Pi 的会话数据以及 OTLP，然后通过 CLI、仪表盘与 MCP 服务器提供回忆、成本、技能/钩子使用、代码变更率 与工作流提取等视图。
    <br><br>
    <a href="https://github.com/Necmttn/ax">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Beads</b> <img src="https://badgen.net/github/stars/steveyegge/beads" height="14"/> - <i>项目任务管理</i></summary>
  <blockquote>
    Steve Yegge 面向智能体的项目/任务管理系统（含 beads_viewer 界面）。
    <br><br>
    <a href="https://github.com/steveyegge/beads">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Bifrost</b> <img src="https://badgen.net/github/stars/maximhq/bifrost" height="14"/> - <i>多提供商路由的 OpenCode 网关</i></summary>
  <blockquote>
    通过 Bifrost 的 OpenAI 兼容网关转发 OpenCode 请求，支持提供商选择、虚拟密钥控制与请求日志。
    <br><br>
    <a href="https://github.com/maximhq/bifrost">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>brood-box</b> <img src="https://badgen.net/github/stars/stacklok/brood-box" height="14"/> - <i>面向编码智能体的硬件隔离微虚拟机</i></summary>
  <blockquote>
    在硬件隔离的微虚拟机中运行 AI 编码智能体（Claude Code、Codex、OpenCode），具备快照隔离、出网控制与 MCP 授权。
    <br><br>
    <a href="https://github.com/stacklok/brood-box">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>bx</b> <img src="https://badgen.net/github/stars/holtwick/bx-mac" height="14"/> - <i>面向 AI 编码智能体的 macOS 文件系统沙箱</i></summary>
  <blockquote>
    在 macOS 沙箱（sandbox-exec）中启动 OpenCode、VSCode、Claude Code 或任意命令。动态屏蔽除项目目录之外的所有访问 —— 不用容器、不用虚拟机，一条命令搞定。
    <br><br>
    <a href="https://github.com/holtwick/bx-mac">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Calyx</b> <img src="https://badgen.net/github/stars/yuuichieguchi/Calyx" height="14"/> - <i>原生 macOS 终端，用于并行运行与监督 OpenCode 及其他编码智能体</i></summary>
  <blockquote>
    Calyx 是基于 libghostty 构建、MIT 许可的原生 macOS 终端。它在并行窗格中运行 OpenCode 以及 Claude Code、Codex、Hermes、Grok 与 pi，在侧边栏展示各智能体的状态与子智能体，可评审差异并把行级评论发回 OpenCode 窗格，还内置用于跨窗格消息的 MCP 服务器。
    <br><br>
    <a href="https://github.com/yuuichieguchi/Calyx">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Caprock</b> <img src="https://badgen.net/github/stars/dspv/caprock" height="14"/> - <i>本地仪表盘：把 OpenCode 会话与 Claude Code、Codex 并列展示，并给出按仓库统计的成本</i></summary>
  <blockquote>
    以只读方式读取 OpenCode 自身的数据库，把它的会话与 Claude Code、Codex 和 DeepSeek Harness 展示在同一组界面中，并提供 all/opencode 过滤器。成本按 OpenCode 自己报告的口径显示。历史可检索，单个 Go 二进制文件，无遥测。
    <br><br>
    <a href="https://github.com/dspv/caprock">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Claudexor</b> <img src="https://badgen.net/github/stars/razzant/claudexor" height="14"/> - <i>在同一个本地优先控制平面中并列运行 OpenCode、Claude Code、Codex 与 Cursor</i></summary>
  <blockquote>
    本地优先的控制平面，在并行运行 OpenCode、Claude Code、Codex 与 Cursor 的同时，让同一 Claudexor 线程贯穿各 harness 通道。增加了隔离工作区、Best-of-N 运行、跨模型评审与带类型的应用闸门；Claude Code 与 Codex 还可使用配额感知的多订阅轮换。
    <br><br>
    <a href="https://github.com/razzant/claudexor">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>ClawMetry</b> <img src="https://badgen.net/github/stars/vivekchand/clawmetry" height="14"/> - <i>零配置的可观测性仪表盘，覆盖 OpenCode 与 20 多个智能体运行时</i></summary>
  <blockquote>
    本地 Web 仪表盘，自动探测 OpenCode 会话历史，并把实时会话、token 用量、成本、工具调用与对话记录，与另外 20 多个智能体运行时并列展示。一条 pip install 即可，无需配置。
    <br><br>
    <a href="https://github.com/vivekchand/clawmetry">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>CLI Proxy API</b> <img src="https://badgen.net/github/stars/router-for-me/CLIProxyAPI" height="14"/> - <i>多模型代理</i></summary>
  <blockquote>
    为多个模型 CLI 提供兼容 API 接口的代理服务器。
    <br><br>
    <a href="https://github.com/router-for-me/CLIProxyAPI">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>CodeNomad</b> <img src="https://badgen.net/github/stars/NeuralNomadsAI/CodeNomad" height="14"/> - <i>面向 OpenCode V2 的开源桌面与移动客户端，带多智能体 Mission 与远程控制</i></summary>
  <blockquote>
    桌面端（Windows、macOS、Linux）与移动端客户端，基于共享的 OpenCode 服务构建，因此对话在终端与其他客户端中同样可见。Mission 把原生会话与子智能体协调到某个目标上，其中包括对两个模型做盲测打分对比。远程控制通过 OpenTunnel 配对手机或其他桌面端，无需开放入站端口，智能体的提问与权限请求在任何设备上都能应答。原生插件增加了全历史检索与时间线导航，智能体可操作浏览器预览以自查成果，另有 Files/Git 面板、面板扩展与签名自动更新，构成完整工作区。
    <br><br>
    <a href="https://github.com/NeuralNomadsAI/CodeNomad">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>CodeWalk</b> <img src="https://badgen.net/github/stars/verseles/codewalk" height="14"/> - <i>面向 OpenCode 服务器模式的原生跨平台 Flutter 客户端</i></summary>
  <blockquote>
    面向 OpenCode 服务器模式的快速原生 Flutter 客户端，支持实时流式聊天、全平台语音转文字、多服务器配置、模型选择，以及针对 Linux、macOS、Windows、Web 与 Android 的 Material 3 响应式界面。
    <br><br>
    <a href="https://github.com/verseles/codewalk">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Crit</b> <img src="https://badgen.net/github/stars/tomasz-tomczyk/crit" height="14"/> - <i>在本地浏览器界面中评审 OpenCode 的计划与差异，并把评论发回智能体。</i></summary>
  <blockquote>
    Crit 在浏览器评审界面中打开智能体的计划、代码差异、HTML 产物与运行中的开发服务器。你留下的行内评论会以结构化反馈的形式回到智能体。附带 OpenCode 插件（v1 与 v2）与技能。以单个二进制文件在本地运行。
    <br><br>
    <a href="https://github.com/tomasz-tomczyk/crit">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>dotpals</b> <img src="https://badgen.net/github/stars/Rikinshah787/dotpals" height="14"/> - <i>桌面小精灵与刘海边栏，用大白话展示你的 OpenCode 会话做了什么</i></summary>
  <blockquote>
    开源桌面伴侣，通过 OpenCode 插件跟踪 OpenCode，并借助各自钩子或本地日志接入 Claude Code、Codex、Cursor、Gemini CLI 与 Copilot CLI。每次请求都会变成几条可读的说明，屏幕顶部的刘海边栏实时展示正在编辑的文件，并对 .env 变更、强制推送以及两个智能体同时编辑同一文件等情况给出标记。本地运行，无遥测。
    <br><br>
    <a href="https://github.com/Rikinshah787/dotpals">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>eval-harness</b> <img src="https://badgen.net/github/stars/nano-step/eval-harness" height="14"/> - <i>面向 OpenCode 技能的行为回归测试</i></summary>
  <blockquote>
    检测 OpenCode 技能的行为何时偏离基线，从四类原因（技能变更 / 夹具过期 / 模型变更 / 未知漂移）中归结责任，并输出包含转录片段与环境差异证据的六字段 FAIL 结构。附带 git pre-push 钩子、复合 GitHub Action，以及用于 CI 安全的美元成本硬上限。只用 Bash + jq + python3 标准库；无需守护进程，也不依赖 SaaS。MIT 许可。
    <br><br>
    <a href="https://github.com/nano-step/eval-harness">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Foreman</b> <img src="https://badgen.net/github/stars/thruwire/foreman" height="14"/> - <i>由 Jev 驱动的 OpenCode worker 智能体监督器</i></summary>
  <blockquote>
    通过 opencode run 运行 OpenCode worker，同时由 TypeSafe AI 的 Jev 独立评估需求、实现完成度、测试、进度与是否需人工介入。Foreman 可以继续、停止、重试，或启动独立的验证 worker。OpenCode 后端支持停止/重试干预。
    <br><br>
    <a href="https://github.com/thruwire/foreman">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Forgeo</b> <img src="https://badgen.net/github/stars/lucaGazzola/forgeo" height="14"/> - <i>在待办队列上定时驱动编码智能体的软件工厂</i></summary>
  <blockquote>
    面向仓库的定时、智能体驱动的软件工厂。维护一个简单的 JSON 任务待办清单，Forgeo 就会让配置好的编码智能体（opencode、Claude Code、Codex 或任意 CLI）逐项执行，把结果提交到默认分支，并在待办为空时执行一轮重构。需要人工决策时它暂停并写入 BLOCKER.md，每个实例都有 Web 仪表盘。
    <br><br>
    <a href="https://github.com/lucaGazzola/forgeo">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>GolemBot</b> <img src="https://badgen.net/github/stars/0xranx/golembot" height="14"/> - <i>面向多个编码智能体 CLI 的统一 AI 助手框架</i></summary>
  <blockquote>
    用统一 API 封装 Claude Code、Cursor、OpenCode 与 Codex，并提供技能系统、IM 通道适配（飞书/Slack/Telegram/Discord）、舰队模式与交互式引导向导。
    <br><br>
    <a href="https://github.com/0xranx/golembot">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Handy</b> <img src="https://badgen.net/github/stars/cjpais/Handy" height="14"/> - <i>语音转文字</i></summary>
  <blockquote>
    简单易用的开源语音转文字工具。
    <br><br>
    <a href="https://github.com/cjpais/Handy">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Happier</b> <img src="https://badgen.net/github/stars/happier-dev/happier" height="14"/> - <i>开源、端到端加密的跨设备应用，可从桌面、手机与网页编排 OpenCode、Claude Code 与 Codex。</i></summary>
  <blockquote>
    开源、端到端加密的跨设备应用，可从桌面、手机与网页编排你自己机器上的 Claude Code、Codex、OpenCode、Gemini CLI 等编码智能体。
    <br><br>
    <a href="https://github.com/happier-dev/happier">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>hcom</b> <img src="https://badgen.net/github/stars/aannoo/hcom" height="14"/> - <i>让 AI 智能体跨终端互发消息、互相观察与派生</i></summary>
  <blockquote>
    分处不同终端的 Claude Code、Gemini CLI、Codex CLI 与 OpenCode 智能体可以互相发消息、检测文件编辑冲突、读取转录、查看终端画面、订阅活动，以及派生/分叉/恢复智能体。对 OpenCode 有一等支持，提供原生插件。还包含 TUI 仪表盘、跨设备中继、Python API 与多智能体工作流脚本。可通过 pip 安装，MIT 许可。
    <br><br>
    <a href="https://github.com/aannoo/hcom">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>herdr-reviewr</b> <img src="https://badgen.net/github/stars/persiyanov/herdr-reviewr" height="14"/> - <i>在终端窗格中评审编码智能体的差异，并把行级评论发回 OpenCode</i></summary>
  <blockquote>
    在 herdr 中与 OpenCode 并排运行的终端代码评审窗格。阅读智能体的差异，对行或区间留言，评论会直接送进智能体的输入框。也可用于 Claude Code、Codex 与 Pi。
    <br><br>
    <a href="https://github.com/persiyanov/herdr-reviewr">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Hexis</b> <img src="https://badgen.net/github/stars/Bevel-Software/Hexis" height="14"/> - <i>以 Git 为后端的 OpenCode 技能、工具与上下文</i></summary>
  <blockquote>
    在 Git 中管理共享的智能体技能、工具访问与上下文，再通过远程 OAuth MCP 连接把已批准的资源提供给 OpenCode。
    <br><br>
    <a href="https://github.com/Bevel-Software/Hexis">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Heym</b> <img src="https://badgen.net/github/stars/heymrun/heym" height="14"/> - <i>用 OpenCode 编码智能体搭建可视化 AI 工作流，并跟踪 Go 用量</i></summary>
  <blockquote>
    Heym 是一个可自托管的源码可用 AI 工作流平台。它的 OpenCode Go 节点针对 GitHub 仓库运行 OpenCode CLI，可返回补丁或直接开 Pull Request。它还提供原生 OpenCode Go 凭据、实时模型选择与订阅用量跟踪。
    <br><br>
    <a href="https://github.com/heymrun/heym">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Hipocampo</b> <img src="https://badgen.net/github/stars/carrasquelalex1/hipocampo" height="14"/> - <i>面向 AI 智能体的双记忆系统，搭配 BIRE 检索</i></summary>
  <blockquote>
    面向 AI 编码智能体的双记忆系统（PostgreSQL + pgvector + Gemini Embeddings）。实现 BIRE 算法（Búsqueda Integrada por Relevancia Expansiva）—— 语义与词法统一检索，具备自动打标、混合打分、GIN 三元组索引与跨系统 768 维嵌入。以 opencode 技能形式交付，含 SKILL.md、Python 脚本与完整 DDL 模式。
    <br><br>
    <a href="https://github.com/carrasquelalex1/hipocampo">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>intentic</b> <img src="https://badgen.net/github/stars/intentic/intentic" height="14"/> - <i>自托管的浏览器工作区，在并行沙箱中运行 OpenCode 智能体</i></summary>
  <blockquote>
    在自有硬件上运行编码智能体的浏览器工作区，OpenCode 通过 ACP 作为聊天提供商接入。每个智能体都有自己的 Docker 沙箱与 git worktree，终端断开后仍然存活，任何浏览器或手机都能重新打开同一批实例，所有变更在落地前都会按文件、按 hunk 做差异评审。
    <br><br>
    <a href="https://github.com/intentic/intentic">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Ivy Tendril</b> <img src="https://badgen.net/github/stars/Ivy-Interactive/Ivy-Tendril" height="14"/> - <i>基于计划生命周期的 AI 编码编排器，带验证闸门</i></summary>
  <blockquote>
    开源桌面应用，通过结构化的、基于计划的生命周期来编排 OpenCode、Claude Code、Codex、Antigravity 与 Copilot。具备验证闸门、自我改进的记忆、人工介入检查点与 git worktree 隔离。本地优先，不绑定智能体与技术栈。
    <br><br>
    <a href="https://github.com/Ivy-Interactive/Ivy-Tendril">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>jailoc</b> <img src="https://badgen.net/github/stars/seznam/jailoc" height="14"/> - <i>面向 OpenCode 智能体的沙箱化 Docker 环境</i></summary>
  <blockquote>
    把 OpenCode 智能体包裹进隔离的 Docker Compose 环境的 CLI 工具，具备文件隔离（仅绑定挂载工作区）、网络隔离（私有子网默认屏蔽，可按主机加入白名单），以及每个工作区独立的 DinD sidecar。零配置即可启动。

    <br><br>
    <a href="https://github.com/seznam/jailoc">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Kimaki</b> <img src="https://badgen.net/github/stars/remorses/kimaki" height="14"/> - <i>Discord 机器人控制器</i></summary>
  <blockquote>
    一个 Discord 机器人，可经由 Discord 控制任意电脑上的 opencode 会话。
    <br><br>
    <a href="https://github.com/remorses/kimaki/">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Kranz</b> <img src="https://badgen.net/github/stars/kranz-org/kranz" height="14"/> - <i>通过 MCP 从 OpenCode 查看与控制运行中的开发服务</i></summary>
  <blockquote>
    Kranz 用终端界面与 CLI 管理本地开发技术栈。其内置的 stdio MCP 服务器让 OpenCode 能够查看服务、就绪状态、日志、端口、可执行动作与运行历史，并对同一运行时执行已授权的生命周期操作。配套的 kranz-services Agent Skill 会教智能体复用既有运行时并预览限定范围的变更。
    <br><br>
    <a href="https://github.com/kranz-org/kranz">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>LoopTroop</b> <img src="https://badgen.net/github/stars/looptroop-ai/LoopTroop" height="14"/> - <i>本地 GUI 编排器：用多模型规划委员会与隔离 worktree 做自主 AI 编码</i></summary>
  <blockquote>
    本地优先的开源 GUI 编排器，端到端执行长时间运行的 AI 编码工单。LLM 委员会先规划工作，任务被拆解为原子单元（Beads）在隔离的 git worktree 中执行，遇到错误则由 Ralph 循环以全新上下文恢复。基于 OpenCode 构建。
    <br><br>
    <a href="https://github.com/looptroop-ai/LoopTroop">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>NextProb</b> <img src="https://badgen.net/github/stars/NextProb/nextprob" height="14"/> - <i>面向 vibe 编码网站的桌面笔记本，由你本地的 AI 编码智能体 CLI（OpenCode 等）来编辑</i></summary>
  <blockquote>
    Electron 桌面应用，把由普通 .html 文件组成的工作区文件夹变成可被 AI 编辑的笔记本。不绑定特定智能体 —— 可在内嵌终端里用 OpenCode 或任意其他智能体 CLI 编辑笔记。笔记本身就是真实的 HTML 页面。每条笔记是一个自包含文件夹，可含 SQLite 数据库、键值存储、附件与脚本 —— 因此可以从静态页面长成可排序表格、交互式仪表盘或研究工具。
    <br><br>
    <a href="https://github.com/NextProb/nextprob">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>OC Monitor Share</b> <img src="https://badgen.net/github/stars/Shlomob/ocmonitor-share" height="14"/> - <i>CLI 监控工具</i></summary>
  <blockquote>
    用于监控与分析 opencode AI 编码使用情况的 CLI 工具。
    <br><br>
    <a href="https://github.com/Shlomob/ocmonitor-share">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>ocp</b> <img src="https://badgen.net/github/stars/alvarosanchez/ocp" height="14"/> - <i>在 Git 中管理 OpenCode 配置档案</i></summary>
  <blockquote>
    用于切换存放在 Git 仓库中的 OpenCode 配置档案的 CLI。
    <br><br>
    <a href="https://github.com/alvarosanchez/ocp">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Octto</b> <img src="https://badgen.net/github/stars/vtemian/octto" height="14"/> - <i>用于 AI 头脑风暴的交互式浏览器界面</i></summary>
  <blockquote>
    面向 AI 头脑风暴的交互式浏览器界面，支持多问题表单、并行探索分支与可视化反馈。
    <br><br>
    <a href="https://github.com/vtemian/octto">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>OCX</b> <img src="https://badgen.net/github/stars/kdcokenny/ocx" height="14"/> - <i>OpenCode 包管理器</i></summary>
  <blockquote>
    OpenCode 扩展一直缺的包管理器 —— 采用 ShadCN 模式，带 Ghost Mode。
    <br><br>
    <a href="https://github.com/kdcokenny/ocx">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Open Agent</b> <img src="https://badgen.net/github/stars/Th0rgal/openagent" height="14"/> - <i>自托管控制平面</i></summary>
  <blockquote>
    面向 OpenCode 智能体的自托管控制平面，具备隔离的 Linux 工作区（systemd-nspawn）、由 git 支撑的 Library 配置，以及多端仪表盘（Next.js Web、SwiftUI iOS）。
    <br><br>
    <a href="https://github.com/Th0rgal/openagent">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Open Walnut</b> <img src="https://badgen.net/github/stars/EvanZhang008/open-walnut" height="14"/> - <i>自托管 Web 控制台：让 OpenCode 与 Claude Code、Codex 并排运行，所有会话汇于一页</i></summary>
  <blockquote>
    本地守护进程通过 ACP（`opencode acp`）启动 OpenCode 并持有会话，因此关掉浏览器也会继续运行。一个页面（手机也能用）展示全部 OpenCode、Claude Code 与 Codex 会话，以及哪些在等你处理，旁边还有任务与笔记。Claude Code 会话还可查看单会话差异，并能通过 SSH 在远程开发机上运行。MIT 许可。
    <br><br>
    <a href="https://github.com/EvanZhang008/open-walnut">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>OpenChamber</b> <img src="https://badgen.net/github/stars/btriapitsyn/openchamber" height="14"/> - <i>OpenCode 的图形界面</i></summary>
  <blockquote>
    爱好者制作的 OpenCode Web 与桌面界面，带 VS Code 扩展、多会话与 git worktree 管理。
    <br><br>
    <a href="https://github.com/btriapitsyn/openchamber">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>OpenClient</b> <img src="https://badgen.net/github/stars/ntoporcov/openclient" height="14"/> - <i>面向自托管 OpenCode 服务器的原生 iPhone 与 iPad 伴侣</i></summary>
  <blockquote>
    原生 SwiftUI 客户端，可浏览项目、恢复会话、流式聊天、处理权限与提问提示，并通过实时活动与小组件跟进正在执行的工作。
    <br><br>
    <a href="https://github.com/ntoporcov/openclient">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Opencode A2A</b> <img src="https://badgen.net/github/stars/Intelligent-Internet/opencode-a2a" height="14"/> - <i>为 OpenCode 提供完整的 A2A 协议支持。</i></summary>
  <blockquote>
    面向生产环境的 A2A 协议实现，把 OpenCode 暴露为标准化的 Agent-to-Agent 服务，从而实现顺畅的跨智能体协作与自动化工作流。
    <br><br>
    <a href="https://github.com/Intelligent-Internet/opencode-a2a">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>OpenCode Mobile</b> <img src="https://badgen.net/github/stars/dzianisv/opencode-mobile" height="14"/> - <i>OpenCode 的 Android 客户端 —— 用手机驱动你自托管的智能体</i></summary>
  <blockquote>
    免费开源（MIT）的 Android 应用，连接你自己运行的 opencode 服务器。在手机上实时流式查看编码会话、评审文件差异、批准工具调用。可通过 F-Droid 仓库或已签名 APK 安装。
    <br><br>
    <a href="https://github.com/dzianisv/opencode-mobile">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Opencode Neovim</b> <img src="https://badgen.net/github/stars/NickvanDyke/opencode.nvim" height="14"/> - <i>Neovim 插件</i></summary>
  <blockquote>
    Neovim 插件，用于生成方便且编辑器感知的提示词。
    <br><br>
    <a href="https://github.com/NickvanDyke/opencode.nvim">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Opencode Profile Router</b> <img src="https://badgen.net/github/stars/leolaurindo/opencode-profile-router" height="14"/> - <i>用于认证与选择性配置隔离的档案路由</i></summary>
  <blockquote>
    OpenCode 的 shell 包装器，可按路径选择命名档案，并能按档案分别、独立地隔离提供商登录状态、配置目录与数据根目录。
    <br><br>
    <a href="https://github.com/leolaurindo/opencode-profile-router">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>OpenCode Sidebar</b> <img src="https://badgen.net/github/stars/arnavpisces/opencode-sidebar" height="14"/> - <i>管理 OpenCode 会话的 tmux 侧边栏</i></summary>
  <blockquote>
    由 tmux 支撑的 OpenCode 侧边栏启动器，把会话列表、预览窗格与 OpenCode TUI 放在同一工作区。支持会话召回、后台会话、搜索、项目文件夹、删除与声音提醒。
    <br><br>
    <a href="https://github.com/arnavpisces/opencode-sidebar">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Opencode Telegram Bot</b> <img src="https://badgen.net/github/stars/grinev/opencode-telegram-bot" height="14"/> - <i>面向 OpenCode CLI 的 Telegram 机器人客户端</i></summary>
  <blockquote>
    在手机上运行与监控 AI 编码任务，而一切都在你自己的机器上本地执行。
    <br><br>
    <a href="https://github.com/grinev/opencode-telegram-bot">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>OpenCode Vim</b> <img src="https://badgen.net/github/stars/leohenon/opencode-vim" height="14"/> - <i>内置 Vim 模式的 OpenCode 分支</i></summary>
  <blockquote>
    非官方 OpenCode 分支，直接在 OpenCode TUI 中加入 Vim 动作、导航与编辑能力。
    <br><br>
    <a href="https://github.com/leohenon/opencode-vim">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>opencode-handoff-p2p</b> <img src="https://badgen.net/github/stars/Eldorado-ling/opencode-handoff-p2p" height="14"/> - <i>通过私有 GitHub 收件箱仓库以 P2P 方式传输 OpenCode 会话分享链接</i></summary>
  <blockquote>
    OpenCode 技能，借助个人的 GitHub 私有收件箱仓库，在机器之间或协作者之间点对点传输会话分享链接。具备五级校验流水线（文件名正则、可信发件人白名单、字节级内容校验、GitHub 提交者与提交人归属、GPG 签名）、先取后删的事务式处理（URL 抓取失败时保留收件箱文件以便重试），以及一段中文的信任边界前置说明，防止抓取到的分享内容自动触发本地操作。每个用户拥有一个私有收件箱仓库；发送方通过协作者权限直接推入。附带一份参考 Python 校验脚本，保证跨 shell 行为一致。
    <br><br>
    <a href="https://github.com/Eldorado-ling/opencode-handoff-p2p">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>opencode-kanban</b> <img src="https://badgen.net/github/stars/qrafty-ai/opencode-kanban" height="14"/> - <i>用于 opencode 的看板式任务管理</i></summary>
  <blockquote>
    让你不必离开终端的看板工具。
    <br><br>
    <a href="https://github.com/qrafty-ai/opencode-kanban">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>OpenSpec</b> <img src="https://badgen.net/github/stars/Fission-AI/OpenSpec" height="14"/> - <i>规格驱动开发</i></summary>
  <blockquote>
    配合 opencode 做规格驱动开发 —— 结构化的规格管理。
    <br><br>
    <a href="https://github.com/Fission-AI/OpenSpec">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>OpenTab</b> <img src="https://badgen.net/github/stars/hamidi-dev/opentab" height="14"/> - <i>终端界面：按月、日、项目、会话与模型浏览你的 OpenCode 花费</i></summary>
  <blockquote>
    读取 OpenCode 本地 SQLite 数据库（只读）的终端界面，展示你的 token 与钱花在哪里 —— 按月、日、项目、会话与模型拆分，含花费随时间变化的趋势，并可下钻到最贵的会话（包含模型构成与子智能体成本）。只用 Python 标准库，默认离线。也可读取 Claude Code、Codex、Copilot CLI 等。
    <br><br>
    <a href="https://github.com/hamidi-dev/opentab">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>OrcaReplay</b> <img src="https://badgen.net/github/stars/Continuum-AI-Corp/OrcaReplay" height="14"/> - <i>录制一次 OpenCode 运行，断网离线回放，或分叉到另一个模型上重跑</i></summary>
  <blockquote>
    在不修改 OpenCode 的前提下录制一次会话，然后断网回放这次运行、在断网状态下复现，或从任意步骤分叉，使模型成为唯一改变的因素。由于 OpenCode 把提供商来源写在 opencode.json 而不是环境变量里，因此无需重定向任何东西：适配器用每次运行独立生成的 CA 终止 OpenCode 自己发起的 TLS 连接，该 CA 只对被启动的进程可见，运行结束即删除，你的配置不受影响。除模型流量外，它还记录 shell 退出码与耗时、逐回合文件变更与 MCP 调用，全部汇于同一条时间线。Apache-2.0 许可，需要 Node 20+，追踪格式已作为规范公开，可据此编写其他读取器。
    <br><br>
    <a href="https://github.com/Continuum-AI-Corp/OrcaReplay">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Orkas</b> <img src="https://badgen.net/github/stars/Orkas-AI/Orkas" height="14"/> - <i>本地优先的多智能体桌面工作区，支持 OpenCode 编排</i></summary>
  <blockquote>
    Orkas 是一个开源桌面 AI 工作台，其 Commander 负责协调各专职智能体，可以在同一个聊天中运行 OpenCode 以及 Claude Code、Codex 与 Cline。对话、文件、智能体配置与模型密钥都留在本地。
    <br><br>
    <a href="https://github.com/Orkas-AI/Orkas">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>P4OC (Pocket for OpenCode)</b> <img src="https://badgen.net/github/stars/theblazehen/P4OC" height="14"/> - <i>OpenCode 的 Android 客户端</i></summary>
  <blockquote>
    原生 Android 应用，可用手机控制 OpenCode。与 AI 聊天、管理会话、带语法高亮浏览文件、查看差异，并使用内嵌终端 —— 全部采用终端风格的界面设计。已在 Google Play 上架。
    <br><br>
    <a href="https://github.com/theblazehen/P4OC">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Parallel Code</b> <img src="https://badgen.net/github/stars/johannesjo/parallel-code" height="14"/> - <i>同时编排多个 AI 编码智能体</i></summary>
  <blockquote>
    桌面应用，在隔离的 git worktree 中同时编排多个 AI 编码智能体（Claude Code、Codex CLI、Gemini CLI）。并行运行智能体，每个在自己的分支上，就绪后合并结果。
    <br><br>
    <a href="https://github.com/johannesjo/parallel-code">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>PPT Design Skill</b> <img src="https://badgen.net/github/stars/sunchaokun/PPT-Design-Skill" height="14"/> - <i>一句话生成 PPT —— 4 万多种样式、AI 配图、完全可编辑的 .pptx</i></summary>
  <blockquote>
    面向 OpenCode、Claude Code、Codex、Cursor 等 13 个以上 AI 编码平台的 PPT 生成技能。三种模式：FreeStyle（一句话快速生成）、Build Script（用 python-pptx 做像素级交付）、VI Build（满足企业模板规范）。特性包括：通过自然语言组合 4 万多种样式（--style "dark cyberpunk"）、5 种 AI 图像引擎（Seedream/GPT Image/DALL-E/Wanx/Kimi）、10 类图表、28 项设计质量升级、高级效果（3D 形状、渐变文字、毛玻璃、形变切换），以及中日韩字体支持。直接输出完全可编辑的 .pptx 文件 —— 比"HTML 转截图"的路线快 356 倍。包含 5,500 多个 SmartArt/GroupShape 模板的组件库，并提供全平台一键安装。
    <br><br>
    <a href="https://github.com/sunchaokun/PPT-Design-Skill">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>QualityLayer</b> <img src="https://badgen.net/github/stars/maxritter/qualitylayer" height="14"/> - <i>把工程师重新放回编码智能体的回路中（OpenCode 也支持）：代码还不存在时，先由你批准计划。</i></summary>
  <blockquote>
    再好的编码模型也不会像资深工程师那样造软件。QualityLayer 把工程师重新放回编码智能体的回路，支持 OpenCode。每次变更都经过讨论、调研、规划、大纲、实现、验证与评审。在任何代码存在之前，就由你批准计划。智能体按测试先行的方式分片实现。一个并未编写这些代码的智能体，会拿完成后的变更逐项对照每个已约定要点，并给出证据。随后你批准变更，它再开 Pull Request。计划与证据都是以 Markdown 文件形式存在你的仓库里。
    <br><br>
    <a href="https://github.com/maxritter/qualitylayer">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>qwen-audio-agent</b> <img src="https://badgen.net/github/stars/QwenAudio/qwen-audio-agent" height="14"/> - <i>面向 OpenCode 及其他 ACP 智能体的全双工语音运行时</i></summary>
  <blockquote>
    实时全双工语音接口，通过 ACP 原生接入 OpenCode，支持一键安装与 DashScope 配置。OpenCode 在后台执行任务时对话不中断，任务结果会回流到同一段语音对话中。还支持 Claude Code、Codex、Kimi Code 等。附带 macOS 桌面应用、终端 TUI 与 Web 界面。
    <br><br>
    <a href="https://github.com/QwenAudio/qwen-audio-agent">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>RedCode</b> <img src="https://badgen.net/github/stars/JiaHuiRed/RedCode" height="14"/> - <i>TUI + GUI 双界面 AI 编码助手，带 MCP 生态</i></summary>
  <blockquote>
    功能丰富的 opencode 分支，具备双界面（TUI 终端 + GUI 桌面）、内置 MCP 生态（CodeGraph、TypeGraph、jCodeMunch、Browser、Vision、Web Search）、自动化记忆系统、AI 人格系统、技能扩展与三级权限护栏。隐私优先设计，个人数据与公开模板完全分离。
    <br><br>
    <a href="https://github.com/JiaHuiRed/RedCode">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>rolecraft</b> <img src="https://badgen.net/github/stars/rolecraft-sh/rolecraft" height="14"/> - <i>AI 智能体的包管理器 —— 在 86 个以上智能体中安装、测试、发布与管理技能和 MCP 服务器</i></summary>
  <blockquote>
    零依赖 CLI，可把 AI 智能体技能作为角色与行为从任意来源（本地文件夹、GitHub、GitLab、SSH）安装。支持 86 个智能体目标（26 个已验证）、基于 lockfile 的 CI 重装（`rolecraft ci`）、用于排障的 `rolecraft doctor`，以及打包好的团队引导流程。可用于 opencode、claude-code、cursor 等。
    <br><br>
    <a href="https://github.com/rolecraft-sh/rolecraft">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>SandBase CLI</b> <img src="https://badgen.net/github/stars/sandbaseai/cli" height="14"/> - <i>把编码智能体接入 2,000 多个模型的 AI CLI 与本地 MCP 服务器</i></summary>
  <blockquote>
    开源 AI CLI 与本地 MCP 服务器，把 OpenCode 及其他 25 个客户端接入 2,000 多个模型与 API，支持 OAuth 与回滚。
    <br><br>
    <a href="https://github.com/sandbaseai/cli">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>self-host</b> <img src="https://badgen.net/github/stars/ajnart/self-host" height="14"/> - <i>让智能体安装并配置自托管应用，每一步都先征求你的同意。</i></summary>
  <blockquote>
    让智能体在你自己的硬件上安装自托管应用并完成配置（管理员账号、API key、应用之间互联），每一步操作前都会征求同意。
    <br><br>
    <a href="https://github.com/ajnart/self-host">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>showagent</b> <img src="https://badgen.net/github/stars/aytzey/showagent" height="14"/> - <i>浏览 OpenCode 历史，并在编码智能体之间复制对话消息。</i></summary>
  <blockquote>
    面向本地编码智能体会话的终端选择器、CLI 与 MCP 服务器。可在 OpenCode 之外并列浏览 Codex、Claude Code、Gemini CLI、jcode 与 Pi；预览消息转移并创建新的原生会话。OpenCode 相关操作使用已安装的 OpenCode CLI。转移过程保留原会话不变，只复制提取出的用户与助手消息，不含工具与运行时状态。
    <br><br>
    <a href="https://github.com/aytzey/showagent">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>squirrelscan</b> <img src="https://badgen.net/github/stars/squirrelscan/squirrelscan" height="14"/> - <i>面向编码智能体的网站审计 CLI、MCP 服务器与技能（SEO、性能、安全、无障碍）</i></summary>
  <blockquote>
    为编码智能体打造的 CLI 网站审计工具。运行 260 多条规则，覆盖 SEO、性能、安全、无障碍与智能体体验，并把精确、带源码定位的修复方案交给智能体。可通过 MCP 与 OpenCode 配合（托管 https://mcp.squirrelscan.com/mcp，带 OAuth；或本地 `squirrel mcp` 走 stdio）运行审计、读取报告并修复问题；也可用 agent-skills 格式安装：`npx skills add squirrelscan/squirrelscan`。本地审计免费，提供 GitHub Action，CLI 与规则均为 MIT。
    <br><br>
    <a href="https://github.com/squirrelscan/squirrelscan">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>supamem</b> <img src="https://badgen.net/github/stars/dzmitrys-dev/supamem" height="14"/> - <i>面向 OpenCode 的、与项目无关的双记忆 MCP CLI</i></summary>
  <blockquote>
    通过 MCP 为 OpenCode 增加语义记忆（经调优的 Qdrant 混合检索 —— 稠密 MiniLM 与稀疏 BM25 的 RRF 融合）与结构化记忆钩子。附带安装器，可把 `qdrant-find` / `qdrant-store` 工具与快照钩子写入项目的 OpenCode 配置。需要 Python 3.12+，MIT 许可，在 PyPI 上名为 `supamem`。
    <br><br>
    <a href="https://github.com/dzmitrys-dev/supamem/">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>SuperLocalMemory</b> <img src="https://badgen.net/github/stars/qualixar/superlocalmemory" height="14"/> - <i>为每个 AI 智能体提供受治理的记忆大脑，就活在你自己的机器上。</i></summary>
  <blockquote>
    面向 AI 智能体的本地优先记忆，以 MCP 服务器形式写入 opencode.json 接入 OpenCode。它会回忆已保存的内容，随时间保持其准确性，并在没有答案时如实说不知道，而不是猜测。
    <br><br>
    <a href="https://github.com/qualixar/superlocalmemory">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>swe-mux</b> <img src="https://badgen.net/github/stars/jatoran/swe-mux" height="14"/> - <i>让多个 OpenCode 会话并排运行、各带状态，并可经 Tailscale 在手机上访问</i></summary>
  <blockquote>
    面向编码智能体的终端复用器。在你自己的机器上以真实终端运行 OpenCode（以及 Claude Code、Codex 与 pi），显示哪个会话正等你处理，并通过你自己的 Tailscale 网络把同样的实时会话提供给手机。会话在应用重启与升级后依然存活。
    <br><br>
    <a href="https://github.com/jatoran/swe-mux">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Tokscale</b> <img src="https://badgen.net/github/stars/junhoyeo/tokscale" height="14"/> - <i>token 用量跟踪 CLI</i></summary>
  <blockquote>
    用于跟踪 OpenCode 及其他编码智能体（Claude Code、Codex、Gemini CLI 与 Cursor IDE）token 用量的 CLI 工具。
    <br><br>
    <a href="https://github.com/junhoyeo/tokscale">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>UIZZE</b> <img src="https://badgen.net/github/stars/uizze/uizze" height="14"/> - <i>为 OpenCode 提供 UI 质量工作流，可选配需认证的 MCP</i></summary>
  <blockquote>
    借助免费的"反 UI 套路"Agent Skill 帮助 OpenCode 摆脱千篇一律的界面；还可选配需认证的 UIZZE MCP，从 80 多万个真实网页与 iOS 屏幕中获取聚焦的 UI 参考。
    <br><br>
    <a href="https://github.com/uizze/uizze">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Universal LLM API Proxy</b> <img src="https://badgen.net/github/stars/Mirrowel/LLM-API-Key-Proxy" height="14"/> - <i>通用多模型代理与库 —— 由 Opencode 社区共同打造</i></summary>
  <blockquote>
    通用 LLM 网关：一个 API，接入所有 LLM。提供 OpenAI/Anthropic 兼容端点，支持多提供商转换与智能负载均衡。任何支持自定义 OpenAI/Anthropic base URL 的应用都能用，现有工具无需改代码。同类方案中对 Antigravity/Gemini CLI 的支持最好。可部署到任何地方。<a href='https://discord.com/channels/1391832426048651334/1449788759917858959'>Opencode Discord 讨论</a>
    <br><br>
    <a href="https://github.com/Mirrowel/LLM-API-Key-Proxy">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Unship</b> <img src="https://badgen.net/github/stars/mbenhard/unship" height="14"/> - <i>在本地对比 AI 生成的多个 UI 变体</i></summary>
  <blockquote>
    本地 CLI 与浏览器选择器，用于对比 OpenCode 等编码智能体生成的临时 UI 变体，然后保留一个、清掉其余。
    <br><br>
    <a href="https://github.com/mbenhard/unship">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Vestige</b> <img src="https://badgen.net/github/stars/samvallad33/vestige" height="14"/> - <i>为 OpenCode 智能体提供本地持久记忆</i></summary>
  <blockquote>
    为 OpenCode 增加本地与项目级的 MCP 记忆，使智能体能跨会话记住决策、偏好、架构上下文与以往的修复。
    <br><br>
    <a href="https://github.com/samvallad33/vestige">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Vibe Kanban</b> <img src="https://badgen.net/github/stars/BloopAI/vibe-kanban" height="14"/> - <i>并行管理 AI</i></summary>
  <blockquote>
    用看板并行管理并编排 AI 编码智能体。
    <br><br>
    <a href="https://github.com/BloopAI/vibe-kanban">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<br>
<a href="./contributing.md"><b>➕ 通过 PR 添加项目</b></a>
</details>

<br>

<div id="resources"></div>

<details>
<summary><strong>📚 资源</strong></summary>
<br>

<details>
  <summary><b>Coding Agent Orchestration</b> <img src="https://badgen.net/github/stars/evermeer/CodingAgentOrchestration" height="14"/> - <i>OpenCode 配置指南 / 编排</i></summary>
  <blockquote>
    一本有主见但实用的手册：主张把 AI 编码工具视为可组合的多智能体系统而非单一助手，并逐步讲解如何借助 OpenCode 的 CLI、配置系统与生态（智能体、工具、技能与插件）落实这一思路。
    <br><br>
    <a href="https://github.com/evermeer/CodingAgentOrchestration">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Debug Log to Text File</b> - <i>排障指南</i></summary>
  <blockquote>
    如何把 opencode 的调试日志输出到文本文件以便排障。
    <br><br>
    <a href="https://github.com/awesome-opencode/awesome-opencode/discussions/19">🔗 <b>查看讨论</b></a>
  </blockquote>
</details>

<details>
  <summary><b>GoTTY</b> <img src="https://badgen.net/github/stars/sorenisanerd/gotty" height="14"/> - <i>把 CLI 变成 Web 应用</i></summary>
  <blockquote>
    一个简单的命令行工具，把 opencode 之类的 CLI 工具变成 Web 应用。
    <br><br>
    <a href="https://github.com/sorenisanerd/gotty">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Jev Social</b> <img src="https://badgen.net/github/stars/socai-io/jev-social" height="14"/> - <i>借助 Jev 与本地 socai CLI 做有浏览器依据的社交调研</i></summary>
  <blockquote>
    兼容 OpenCode 的 Agent Skill：把 Instagram、TikTok 或 LinkedIn 的调研目标经由 Jev 路由，使用用户本地的 socai CLI 与现有浏览器会话执行只读检索，并返回带来源链接的证据与一份 Markdown 报告。需要 Node 20+、较新的 socai CLI、一个浏览器会话，以及 OpenRouter Jev 或本地 System One 兼容端点。
    <br><br>
    <a href="https://github.com/socai-io/jev-social">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>LWC</b> <img src="https://badgen.net/github/stars/JanYork/llm-wiki-cli" height="14"/> - <i>为 OpenCode 提供有来源依据的项目记忆：Agent Skill、CLI 与只读 MCP 服务器</i></summary>
  <blockquote>
    面向编码智能体的本地优先项目记忆，具备有界召回、来源引用、可追溯性、原子变更集，以及可选的文档图与代码图。包含可安装的 using-lwc Agent Skill，以及一个对外暴露单一有界只读探索工具的 stdio MCP 服务器。
    <br><br>
    <a href="https://github.com/JanYork/llm-wiki-cli">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>my-opencode-deepseek-config</b> <img src="https://badgen.net/github/stars/znlgis/my-opencode-deepseek-config" height="14"/> - <i>最优的 DeepSeek V4 双模型配置 —— 11 个智能体、15 项技能、25 个命令</i></summary>
  <blockquote>
    纯配置、零依赖的 OpenCode 配置，针对 DeepSeek V4 双模型（Pro + Flash）优化。包含带 17 种意图闸门模式、委派决策表与成本感知路由的编排器；11 个专用子智能体（planner、deep-worker、oracle、reviewer、consultant、ui-builder、explore、librarian、light-orchestrator、generalist）；15 项按需技能（code-review、spec-workflow、deepwork、reflect 等）；以及 25 个斜杠命令。以极致 token 效率为设计目标：模型隔离路由、后台派发、分析类智能体只读隔离、worker 智能体只负责执行。经 14 个版本迭代，持续吸收 6 个上游参考项目的最佳实践。

    <br><br>
    <a href="https://github.com/znlgis/my-opencode-deepseek-config">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Qi Men Dun Jia</b> <img src="https://badgen.net/github/stars/skyfiredao/qmenpowers" height="14"/> - <i>纯 Bash 的奇门遁甲排盘引擎，以 OpenCode 技能形式安装</i></summary>
  <blockquote>
    零依赖的 Bash 引擎，用于奇门遁甲排盘与分析。以子技能形式安装到 OpenCode 技能目录，并把 OpenCode 列为推荐的运行智能体。
    <br><br>
    <a href="https://github.com/skyfiredao/qmenpowers">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>RunAPI MCP</b> <img src="https://badgen.net/github/stars/runapi-ai/mcp" height="14"/> - <i>面向模型 API 任务的 MCP 服务器</i></summary>
  <blockquote>
    RunAPI MCP 让编码智能体能够发现模型、查询价格，并通过 RunAPI 创建图像、视频、音乐/音频、文字转语音与 LLM 任务。
    <br><br>
    <a href="https://github.com/runapi-ai/mcp">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<details>
  <summary><b>Tapetide MCP</b> <img src="https://badgen.net/github/stars/Tapetide-hq/nse-bse-indian-stock-market-data-mcp" height="14"/> - <i>面向 OpenCode 智能体的印度股市数据（NSE 与 BSE）</i></summary>
  <blockquote>
    MCP 服务器，为 OpenCode 提供约 8,200 只 NSE 与 BSE 股票的结构化印度股市数据，包括行情、季度财报、股权结构、326 项指标的筛选器、FII/DII 资金流、期权链与公司公告。可通过 npx 以 stdio 在本地运行（使用免费个人 token），或经 OAuth 使用远程地址 https://mcp.tapetide.com/mcp。MIT 许可，提供免费套餐。
    <br><br>
    <a href="https://github.com/Tapetide-hq/nse-bse-indian-stock-market-data-mcp">🔗 <b>查看仓库</b></a>
  </blockquote>
</details>

<br>
<a href="./contributing.md"><b>➕ 通过 PR 添加资源</b></a>
</details>

<br><br>

<div align="center">
<h3>🤝 参与贡献</h3>
发现了值得收录的 Awesome Opencode 项目？<br>
<a href="./contributing.md"><b>Submit a Pull Request</b></a>，把它加进清单！
<br><br>
<sub>以 <a href="https://creativecommons.org/publicdomain/zero/1.0/">CC0 1.0 Universal</a> 协议发布。</sub>
</div>
