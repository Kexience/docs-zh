---
source_url: https://omp.sh/docs/privacy
source_hash: sha256:b7b2c560dc474ee37433efe740f366f687ad1e5bd2e106361c4709bfc35ab019
translated_at: 2026-12-03T10:47:16+08:00
translation_version: 1
---

# 哪些数据会离开你的机器

> 看清 omp 会向模型 provider 和外部服务发送什么数据、什么留在磁盘上，以及如何限制出站流量。

omp 在你自己的机器上本地运行。你发送提示词时，omp **直接**与你选择的模型 provider 通信——除非你自己配置，模型请求中间没有 omp 中继。

有两点值得先说明：

- **omp 没有后台用量分析，也没有崩溃上报遥测。** 会联系 omp/Stencil 服务器的功能（自动 QA 缺陷上报、会话共享、协作、直播、Spotlight）要么先征求同意，要么需显式开启，唯一的例外是启动更新检查和模型目录拉取，而这两者你都可以关掉。
- **关掉 omp 服务并不改变发往模型 provider 的内容。** 你放进提示词、上下文文件或工具结果的任何内容都会发到当前模型端点（如果这些绝不能离开你的机器，请用本地模型或密钥脱敏）。同理，`--offline` 只是把辅助模型调用限制在当前 provider 内——它**不是**网络防火墙。

## 正常会话期间

以下是普通交互式会话里可能发生的网络流量：

| 数据与去处 | 为什么离开 | 如何控制 |
|---|---|---|
| 提示词、附加文件/图片、上下文文件（`AGENTS.md`、`CLAUDE.md`）和工具结果 → 你当前的模型 provider（`api.anthropic.com`、`api.openai.com`、`generativelanguage.googleapis.com` 或自定义 `baseUrl`） | 生成回复所必需。 | 改用本地引擎（`ollama`、`llama.cpp`、`lm-studio`、`apple`），开启密钥脱敏（`secrets.enabled: true`），或传 `--no-context-files`。 |
| provider API key 或 OAuth 访问 token（OAuth 续期时还有 refresh token）→ 你的模型 provider（或自定义 `baseUrl`/代理） | 为你的请求做认证。 | 用 `omp auth-broker` 或 `omp auth-gateway` 让 refresh 或 access token 不落在开发机上。 |
| 匿名安装 ID（`~/.omp/install-id`，随机 UUID v4）→ 期望设备/会话头的 provider（Codex、Anthropic 的派生设备 ID、OpenCode）、你的 auth broker/gateway，以及需显式开启的 Auto-QA 上报 | 协议兼容与去重。不含主机名、用户名或硬件 ID。 | 删除 `~/.omp/install-id` 会生成新的随机 UUID。 |
| 模型元数据请求 → 已认证 provider 的 `/models` 端点以及 `https://catalog.stencil.so/models.json.zstd` | 保持模型清单、上下文限制和定价最新。 | 本地缓存；用 `disabledProviders` 隐藏不需要的 provider。 |
| 版本检查（只发版本字符串与更新通道）→ `https://build.stencil.so`（独立二进制）或发布注册表（包管理器安装） | 有新版本时通知你。 | 设置 `startup.checkUpdate: false`（默认 `true`）。后台自动安装（`update.auto`）默认 `false`。 |
| 插件更新检查（仅当装有市场插件）→ 已配置的插件注册表 | 通知你插件更新。 | 设置 `marketplace.autoUpdate: off`（默认 `notify`）。 |

## 需显式开启和工具触发的服务

以下流量只在你启用某个功能、给予同意，或调用需要网络的工具时才会发生：

| 功能 | 去处 | 默认 | 发送什么以及如何控制 |
|---|---|---|---|
| **网页搜索与 URL 抓取**（`web_search`、`read <url>`） | 已配置的搜索/抓取 provider，或无 key 的第三方服务（Parallel、Exa、Firecrawl、Keenable、Perplexity、Jina reader、搜索引擎） | `providers.webKeyless: true`、`providers.fetch: auto` | 搜索查询或请求的 URL。设置 `providers.webKeyless: false` 只用你配置的服务，设置 `providers.fetch: local` 直接抓页面而不经第三方 reader API。 |
| **Auto-QA 工具缺陷上报**（`report_issue`） | `https://qa.omp.sh/v1/grievances` | 记录或推送前询问一次 | 只在你对同意弹窗回答 Yes **之后**发送简明的工具缺陷描述（家目录改写为 `~`、用户名改写为 `<user>`）加安装 ID。回答 No 就关闭（`dev.autoqaConsent: denied`）。彻底禁用用 `dev.autoqa: false` 或 `PI_AUTO_QA=0`。 |
| **会话共享**（`/share`、`omp share`） | `https://my.omp.sh/s`（`share.store: blob`）或私密 GitHub Gist（`share.store: gist`） | 需显式开启（仅手动命令） | 上传端到端加密的会话快照；解密密钥留在 URL `#fragment` 里。在 `secrets.enabled: true` 时遵循 `share.redactSecrets: true`。设置 `share.serverUrl` 可自托管。 |
| **实时协作**（`/collab`） | `wss://my.omp.sh`（`collab.relayUrl`） | 需显式开启（`collab.autoStart: off`） | 会话流量端到端 AES-256-GCM 加密；中继只看得到房间控制信封，永远看不到明文提示词或代码。设置 `collab.relayUrl` 可自托管。 |
| **直播与短片**（`omp stream`、`omp clip`） | `https://live.omp.sh`（需要 Stencil 登录） | 需显式开启（仅手动命令） | 发送渲染后的终端屏幕行（已去掉脱敏密钥和 `stream.redactPatterns` 匹配内容）和直播聊天——不是原始会话 JSONL。 |
| **Stencil Spotlight**（`spotlight.experiment.enabled`） | `https://cloud.stencil.so/v1/spotlight` | 关（`false`） | 实验性的工具输出整形/排序。除非你显式开启，否则保持关闭；`--no-spotlight` 或 `--offline` 也会限制它。 |
| **MCP 服务器、GitHub/GitLab、浏览器、LSP/语法、`agy`** | 已配置的服务器、GitHub/GitLab API、访问的 URL、语法/二进制下载 | 只在配置或调用时 | 用 `--no-tools`、`--no-lsp` 或 `tools.approval.<tool>: deny` 禁用外部工具和扩展。 |

## 什么留在你的机器上

除非你显式共享、推流、协作，或把它们放进提示词发给远程模型，以下内容留在本地磁盘：

- **会话对话记录：** `~/.omp/agent/sessions/`（JSONL 对话历史）。
- **凭据与本地状态：** `~/.omp/agent/agent.db`（以及 Ask-and-remember 授权的 `approval-cache.db`）。
- **暂存文件与外溢输出：** `local://` 会话暂存目录。
- **记忆数据库与统计：** 本地记忆后端和 `/stats`（`omp stats`）仪表板（在环回地址上本地提供）。
- **项目文件：** 只有当你或工具去查看时，磁盘上的文件才会被读取；只有真正放进某一轮的内容才会发到模型 provider。

## 在离开机器之前脱敏

开启内置密钥混淆（`secrets.enabled: true`，默认关闭），在凭据发往任何模型 provider 或 `/share` 上传之前，从提示词、工具结果和重放文本里擦掉它们：

```yaml
# ~/.omp/agent/config.yml
secrets:
  enabled: true
```

启用后，omp 自动识别：

- 名字匹配常见密钥模式（`KEY`、`SECRET`、`TOKEN`、`PASSWORD`、`PASS`、`AUTH`、`CREDENTIAL`、`PRIVATE`、`OAUTH`）且值至少 8 个字符的环境变量，以及嵌在连接 URL 里的密码（如 `DATABASE_URL`）；
- 内置的凭据格式（GitHub、GitLab、OpenAI、Anthropic、AWS、Google、Slack、npm、Stripe、Hugging Face、SendGrid、JWT、Bearer token 和 PEM 私钥）；以及
- `~/.omp/agent/secrets.yml`（全局）和 `.omp/secrets.yml`（项目）里的自定义条目。

自定义条目支持两种模式：

- `obfuscate`（默认）：在发往 provider 的文本里把密钥换成确定性占位符，例如 `$$GITHUBTOKEN_3P8W5JH1TK2Q:L$$`，并在执行前于工具参数和本地显示里恢复真实值。
- `replace`：用固定字符串单向替换（永不恢复）。

```yaml
# .omp/secrets.yml
- type: plain
  content: github_pat_abc123def456
  friendlyName: GitHub Token
- type: regex
  content: "postgres://[^\\s]+"
  mode: replace
  replacement: "postgres://***"
```

> **注意：** 密钥混淆**不会**扫描静态系统提示词、静态工具定义，或图片和 PDF 这类二进制载荷。凭据存储与 auth broker 见[凭据与密钥](secrets.md)。

## 限制出站流量（`--offline` 与气隙环境）

三个启动参数（以及对应的设置）阻止辅助功能——例如 `find` 判定、Spotlight、技能压缩、任务小部件和记忆辅助——在背后调用*第二个* provider：

| 参数 | 设置项 | 默认 | 效果 |
|---|---|---|---|
| `--no-judge` | `models.noJudge` | `false` | 把判定调用限制在当前模型的 provider 内。 |
| `--no-spotlight` | `models.noSpotlight` | `false` | 把 Spotlight 调用限制在当前模型的 provider 内。 |
| `--offline` | `models.offline` | `false` | 同时应用上面两项限制。 |

> **警告：** `--offline` 只约束辅助模型路由。它**不会**阻止 `bash`、`eval`、`web_search`、`read <url>` 或 MCP 服务器建立网络连接。

在配合本地模型引擎（如 `ollama` 或 `llama.cpp`）的封闭或气隙环境里，把下面这些设置组合进 `~/.omp/agent/config.yml`：

```yaml
startup:
  checkUpdate: false
update:
  auto: false
marketplace:
  autoUpdate: off
models:
  offline: true
providers:
  webKeyless: false
  fetch: local
dev:
  autoqa: false
tools:
  approval:
    web_search: deny
    browser: deny
```

## 核实什么离开了你的机器

你可以在自己的机器上直接验证 omp 的网络行为：

1. 用 `omp config get startup.checkUpdate`、`omp config get providers.webKeyless` 和 `omp config get secrets.enabled` 检查生效的设置。
2. 用本地检查代理跑一次测试启动（`HTTPS_PROXY=http://127.0.0.1:8080 omp -p "hello"`），或用操作系统防火墙（`lsof -i`、Little Snitch 或 `tcpdump`）监控连接。
3. 查看 `~/.omp/agent/`，了解 omp 在本地持久化了什么。

## 相关

- [凭据与密钥](secrets.md)：API key 与 OAuth token 如何存储、加密，并借助 auth broker 或网关隔离。
- [工具审批](approvals.md)：管住 shell 命令、受限文件夹和能上网的工具。
- [自定义与本地模型](custom-models.md)：用 Ollama、llama.cpp 或 LM Studio 完全本地运行模型。
- [协作与推流](collab.md)：自托管协作中继，或了解实时会话如何加密流量。
