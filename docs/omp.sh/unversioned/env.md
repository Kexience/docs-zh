---
source_url: https://omp.sh/docs/env
source_hash: sha256:3800f025d49aa9eeee047cd7780bea221e0e6fc61ddf678385c34fc6a79d01d7
translated_at: 2026-12-03T11:01:24+08:00
translation_version: 1
---

# 环境变量

> 找到那个提供 key、移动目录、路由流量或打开调试输出的变量。

当某个值来自 omp 之外时，环境变量是合适工具：来自密钥管理器的 API key、公司网络上的代理，或一个不能写你家目录的 CI 任务。设置一次就长期保留的偏好请用[设置](settings.md)。单次运行通常用[启动参数](cli.md)更短。

```sh
# One run with a key and a proxy
ANTHROPIC_API_KEY=sk-ant-... PI_PROXY=http://proxy.internal:8080 omp -p "Summarize the last commit"
```

本页列出多数人需要的变量，省略了逐 provider 的调优旋钮和内部开关。

## omp 从哪里读取变量

omp 先读 shell 环境。对 shell 未设置的任何变量，它随后按顺序查这些文件：

1. 你启动 omp 所在目录的 `.env`
2. `~/.omp/agent/.env`
3. `~/.omp/.env`
4. `~/.env`

第一个找到的值获胜。shell 导出总是压过文件。

当变量、设置和参数控制同一件事时，参数获胜，其次变量，再次设置文件。

## Provider key

设置一个 key，该 provider 的模型就会出现在 `/model` 里。用 `/login` 登录的 provider 不需要变量。已存登录与 key 见 [Provider](providers.md)。

| 变量 | Provider |
|---|---|
| `ANTHROPIC_API_KEY` | Anthropic（Claude）。 |
| `ANTHROPIC_OAUTH_TOKEN` | Anthropic，用 OAuth token。优先于 `ANTHROPIC_API_KEY`。 |
| `OPENAI_API_KEY` | OpenAI。 |
| `GEMINI_API_KEY` | Google Gemini。 |
| `XAI_API_KEY` | xAI（Grok）。 |
| `OPENROUTER_API_KEY` | OpenRouter。 |
| `GROQ_API_KEY` | Groq。 |
| `MISTRAL_API_KEY` | Mistral。 |
| `DEEPSEEK_API_KEY` | DeepSeek，用于模型和 DeepSeek 网页搜索。 |
| `COPILOT_GITHUB_TOKEN` | GitHub Copilot。 |
| `MOONSHOT_API_KEY` | Moonshot。 |
| `KIMI_API_KEY` | Kimi Code，中国大陆账号。 |
| `KIMI_CODE_GLOBAL_API_KEY` | Kimi Code，全球账号。 |

其他多数 provider 用自己的变量遵循同样的模式。`omp --help` 列出更多。

### 云平台

| 变量 | 作用 |
|---|---|
| `AZURE_OPENAI_API_KEY` | Azure OpenAI 的 key。 |
| `AZURE_OPENAI_RESOURCE_NAME` | 你的 Azure 资源名。omp 用它拼出端点地址。 |
| `AZURE_OPENAI_BASE_URL` | 完整的 Azure 端点地址，替代资源名。 |
| `AWS_PROFILE` | Amazon Bedrock 的 AWS profile。`AWS_ACCESS_KEY_ID` 配 `AWS_SECRET_ACCESS_KEY` 也有效。 |
| `AWS_REGION` | Bedrock 的 AWS 区域。 |
| `AWS_BEARER_TOKEN_BEDROCK` | Bedrock bearer token。设置时用它替代 profile。 |
| `GOOGLE_CLOUD_PROJECT` | Vertex AI 的 Google Cloud 项目。 |
| `GOOGLE_CLOUD_LOCATION` | Vertex AI 的 Google Cloud 区域。 |
| `GOOGLE_APPLICATION_CREDENTIALS` | Vertex AI 服务账号文件的路径。 |

### 网页搜索与 GitHub

| 变量 | 作用 |
|---|---|
| `EXA_API_KEY` | Exa 网页搜索。 |
| `BRAVE_API_KEY` | Brave 网页搜索。 |
| `TAVILY_API_KEY` | Tavily 网页搜索。 |
| `PERPLEXITY_API_KEY` | Perplexity 网页搜索。 |
| `FIRECRAWL_API_KEY` | Firecrawl 网页搜索与页面阅读。 |
| `GITHUB_TOKEN`、`GH_TOKEN` | omp 读取 GitHub 页面和仓库时用的 token。先检查 `GITHUB_TOKEN`。 |

omp 如何挑选搜索 provider 见 [Web 与浏览器](web.md)。

## 端点与本地模型

| 变量 | 默认值 | 作用 |
|---|---|---|
| `OPENAI_BASE_URL` | 无 | OpenAI 请求的端点，例如网关。模型或 provider 上设置的 base URL 获胜。 |
| `ANTHROPIC_BASE_URL` | `https://api.anthropic.com` | Anthropic 请求的端点，例如网关。 |
| `OLLAMA_BASE_URL` | `http://127.0.0.1:11434` | omp 在哪里找 Ollama。未设置时用 `OLLAMA_HOST`。 |
| `LM_STUDIO_BASE_URL` | `http://127.0.0.1:1234/v1` | omp 在哪里找 LM Studio。 |
| `LLAMA_CPP_BASE_URL` | `http://127.0.0.1:8080` | omp 在哪里找 llama.cpp 服务器。 |
| `LITELLM_BASE_URL` | `http://localhost:4000/v1` | LiteLLM 代理的地址。 |

想改用文件定义端点与模型，见[自定义与本地模型](custom-models.md)。

## 模型角色

| 变量 | 作用 |
|---|---|
| `PI_SMOL_MODEL` | 本次运行 `smol` 角色的模型。同 `--smol`。 |
| `PI_SLOW_MODEL` | 本次运行 `slow` 角色的模型。同 `--slow`。 |
| `PI_PLAN_MODEL` | 本次运行 `plan` 角色的模型。同 `--plan`。 |

## Profile 与目录

| 变量 | 默认值 | 作用 |
|---|---|---|
| `OMP_PROFILE` | 无 | 命名 profile，有自己的登录、会话、设置和缓存。同 `--profile`。 |
| `PI_CONFIG_DIR` | `.omp` | omp 在你家目录里的文件夹名。 |
| `PI_CODING_AGENT_DIR` | `~/.omp/agent` | 存放设置、登录和会话的文件夹完整路径。仅作用于默认 profile。 |
| `PI_CODING_AGENT_SESSION_DIR` | 无 | 会话文件的文件夹。同 `--session-dir`。 |
| `PI_CONFIG_FILES` | 无 | 要加载的额外设置文件，用 `:`（Windows 上是 `;`）分隔。在任何 `--config` 文件之前加载。 |
| `OMP_WORKTREE_DIR` | `~/.omp/wt` | omp 创建的 git 工作区的文件夹。必须是绝对路径或以 `~` 开头。 |

## 网络、代理与证书

| 变量 | 作用 |
|---|---|
| `PI_PROXY` | omp 发往 provider 的一切所用的代理，包括登录和用量检查。 |
| `PI_PROXY_<PROVIDER>` | 单个 provider 的代理。provider ID 转大写，其他字符换成 `_`：`PI_PROXY_GITHUB_COPILOT`。对该 provider 的模型请求优先于 `PI_PROXY`。 |
| `HTTPS_PROXY`、`HTTP_PROXY`、`ALL_PROXY` | 标准代理变量，在没有适用的 `PI_PROXY` 变量时使用。 |
| `NO_PROXY` | 绕过代理的主机。本地和私有地址总是绕过。 |
| `NODE_EXTRA_CA_CERTS` | 额外 CA 证书包的路径，用于检查 TLS 的网络。 |

## 界面与行为

| 变量 | 作用 |
|---|---|
| `VISUAL`、`EDITOR` | `Ctrl+G` 和 `/todo edit` 这类命令打开的编辑器。优先 `VISUAL`。 |
| `PI_NO_TITLE` | 任意值关闭自动会话标题。同 `--no-title`。 |
| `PI_NO_PTY` | `1` 不用伪终端运行 shell 命令。同 `--no-pty`。 |
| `PI_MOTION` | 动画预设：`full`、`reduced` 或 `none`。同 `--motion`。 |
| `PI_NOTIFICATIONS` | `off`、`0` 或 `false` 关闭桌面通知。 |
| `PI_FORCE_IMAGE_PROTOCOL` | 强制图片绘制方式：`kitty`、`iterm2`、`sixel` 或 `none`。 |
| `OMP_SKIP_SETUP` | 除 `0`、`false`、`no` 外的任意值跳过首次运行设置界面。 |
| `OMP_AUTH_ENCRYPT` | `1` 加密已存凭据；`0` 以未加密存储。见[凭据与密钥](secrets.md)。 |

## MCP 服务器

| 变量 | 默认值 | 作用 |
|---|---|---|
| `OMP_MCP_TIMEOUT_MS` | `30000` | 对 MCP 服务器单个请求的时间限制（毫秒）。`0` 移除限制。 |
| `OMP_MCP_STARTUP_TIMEOUT_MS` | `250` | 交互式启动等 MCP 服务器连接多久（毫秒）。`0` 等到每个服务器连接成功或失败。 |
| `OMP_MCP_REQUIRE_READY` | 关 | `1` 让打印模式在配置的 MCP 服务器仍待处理或已失败时，于第一轮之前以状态 1 退出。没有它时，打印模式只警告并继续。 |

见 [MCP 服务器](mcp.md)。

## 安装与更新

| 变量 | 默认值 | 作用 |
|---|---|---|
| `PI_INSTALL_DIR` | `~/.local/bin` | 安装脚本放 `omp` 二进制的位置。 |
| `PI_BUILD_URL` | `https://build.stencil.so` | 安装器和 `omp update` 下载二进制的服务器，用于镜像。 |

见[安装与更新](install.md)。

## 调试

| 变量 | 作用 |
|---|---|
| `OMP_LOG_LEVEL` | 写入日志文件的最高详细级别：`error`、`warn`、`info` 或 `debug`。默认 `debug`。 |
| `PI_DEBUG_STARTUP` | 任意值在标准错误上打印每个启动阶段开始与结束的一行。omp 在提示词出现前挂住时用它。 |
| `PI_TIMING` | 任意值把 omp 自身工作的计时打印到标准错误。 |
| `OTEL_EXPORTER_OTLP_ENDPOINT` | 把 OpenTelemetry 追踪、日志和指标发给该收集器。 |

日志文件在 `~/.omp/logs`。如何收集完整报告见[故障排查](troubleshooting.md)。

## omp 为它运行的命令设置的变量

omp 运行的 shell 命令可以读到这些。在钩子和脚本里使用它们。

| 变量 | 值 |
|---|---|
| `PI_SESSION_ID` | 当前会话的 ID。 |
| `PI_SESSION_FILE` | 会话文件的路径。会话未保存时为空。 |
| `PI_TOOL_CALL_ID` | 启动该命令的工具调用 ID。 |

## 保护 key

- shell 配置里的 key 对你启动的每个程序可见。`~/.omp/agent/.env` 里的 key 由 omp 读取，而不在 shell 里导出。
- omp 会从它运行的 shell 命令里移除来自项目 `.env` 文件的凭据。
- 在 provider 支持时优先用 `/login`。登录由 omp 存储并为你刷新。

## 相关

- [Provider](providers.md)：每个 provider 以及如何连接
- [设置](settings.md)：设置文件及其优先级
- [CLI 参考](cli.md)：为单次运行覆盖这些变量的参数
- [凭据与密钥](secrets.md)：key 和登录如何存储
