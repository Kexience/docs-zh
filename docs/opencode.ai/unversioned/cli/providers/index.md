---
source_url: https://opencode.ai/docs/cli/providers/
source_hash: sha256:888648f0961bee37ef5f51339e377b965ebba1b6e13b79e2a356e3c274514a72
translated_at: 2026-12-20T10:22:50+08:00
translation_version: 3
---

# CLI provider

在 TUI 中连接 provider，然后选择其下的某个模型：

```text
/connect
/models
```

`/connect` 会列出当前 server 与 project 可用的集成。选择一个 provider，若其提供多种认证方式则选择其中一种，然后按提示操作。

## TUI

TUI 支持 API key、OAuth 以及 provider 认证命令。OAuth 会打开授权 URL 或显示需要输入的 code；按 `o` 打开 URL，按 `c` 复制授权信息。

```text
/connect
# Select OpenAI, then Codex device code (legacy).
```

再次运行 `/connect` 可添加另一个账户。选择已连接的 provider 会打开其账户列表，你可以在其中激活、重命名或删除已保存的账户。

## CLI

使用 `auth login` 可在不打开 TUI 的情况下使用相同的 provider 认证方式。不带 provider 参数时，该命令会打开交互式 provider 选择器。

```bash
opencode auth login
```

传入集成 ID 或名称可跳过第一个选择器。使用 `--method key` 显式选择 API key 输入。

```bash
opencode auth login anthropic --method key
```

Method ID 因 provider 而异。当 provider 有多种方式时，不带 `--method` 运行该命令即可查看可用方式。

```bash
opencode auth login openai
```

API key 输入与 provider 表单需要交互式终端。要求你粘贴授权码的 OAuth 方式同样需要交互式终端。

## 方式

OpenCode 通过四种集成方式获取 provider 凭据：

| 方式 | 行为 |
| --- | --- |
| API key | 提示输入密钥，并将其保存为 provider 账户。 |
| OAuth | 提供浏览器 URL、设备码或授权码提示，然后保存 token，并在支持时刷新。 |
| Command | 运行 provider 提供的认证命令，并将其标准输出保存为 key。 |
| Environment | 从 server 进程读取受支持的环境变量，但不保存。 |

provider 可以为 API key 与 OAuth 方式添加表单，用于填写必需信息，例如 Azure 资源名称或 GitHub Enterprise 域名。CLI 与 TUI 会在开始认证前渲染这些表单。

## 环境变量

在运行模型请求的 server 进程上设置 provider 支持的环境变量。对于一次性的私有 server，在启动 standalone 模式时传入该变量。

```bash
ANTHROPIC_API_KEY=sk-ant-... opencode --standalone
```

对于共享的后台 server，将该变量添加到其受管环境中。此操作会停止正在运行的服务；下一条 OpenCode 命令会使用新值启动它。

```bash
opencode service set env ANTHROPIC_API_KEY sk-ant-...
opencode auth list
```

环境变量连接会在 `auth list` 中以类型 `environment` 显示。它们不是账户：`auth logout` 无法移除它们，因此要取消设置该变量才能断开连接。对于同一集成，已保存的账户优先于环境变量连接。

```bash
opencode auth list
opencode service unset env ANTHROPIC_API_KEY
```

某些 provider 还会使用其原生的环境凭据链，而不是 API key 变量：

- Amazon Bedrock 支持 AWS 默认凭据链，包括 profile、访问密钥环境变量、Web 身份与容器凭据。它还支持 `AWS_BEARER_TOKEN_BEDROCK`。
- Google Vertex 使用应用默认凭据（Application Default Credentials）以及可解析的 project。例如，使用 `gcloud auth application-default login` 进行认证，并设置 `GOOGLE_CLOUD_PROJECT`。
- 安装 `az` 后，Azure 会将 **Microsoft Entra ID (Azure CLI)** 作为连接方式提供。先运行 `az login`，然后在 `/connect` 或 `auth login azure` 中选择该方式。
- [Claude Agent](../../providers/index.md#claude-agent) 使用你的 Claude Code 登录。先运行 `claude auth login`，然后在 `/connect` 中选择 Claude Agent，或运行 `auth login claude-agent`。

```bash
gcloud auth application-default login
GOOGLE_CLOUD_PROJECT=my-project opencode
```

provider 专属设置与服务端设置请参见 [Providers](../../providers/index.md)。

## 账户

每次成功的 API key、OAuth 或命令登录都会创建一个已保存的账户。最新的账户会成为活跃账户；可通过账户标签或凭据 ID 切换活跃账户。

```bash
opencode auth list
opencode auth switch anthropic work
```

使用 `auth logout` 移除已保存的账户。这两个命令在省略参数时都会打开选择器。在没有交互式终端时，需同时传入集成和账户的标签或凭证 ID。

```bash
opencode auth logout anthropic work
```

在 TUI 中，`/connect` 为已保存的账户提供相同的添加、激活、重命名与删除操作。

## 存储

保存的 API key 与 OAuth token 存放在 server 的 SQLite 数据库中。对于本地 server，可用以下命令打印其数据库路径：

```bash
opencode debug paths db
```

正式版通常的路径是 `~/.local/share/opencode/opencode.db`；`XDG_DATA_HOME`、发布通道以及 `OPENCODE_DB` 都可能改变该路径。不要通过编辑数据库来管理凭据；请使用 `/connect` 或 `auth` 命令。

V2 在数据库迁移期间会从 OpenCode 数据目录中的旧版 `auth.json` 导入受支持的凭据。新增与更新的凭据存储在 SQLite 中，而不会写回该文件。
