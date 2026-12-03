---
source_url: https://omp.sh/docs/secrets
source_hash: sha256:e6d1649cf32c8b7bfed27ae9f241afcd296cea32ac31c3b7b9360016dee09620
translated_at: 2026-12-03T10:47:16+08:00
translation_version: 1
---

# 凭据与密钥

> 理解 omp 如何存储和加密凭据、如何解析优先级、如何加载 .env 文件，以及如何跨机器共享认证。

本页讲 omp 如何存储、加密、选择、传输和代理 **provider 凭据**（OAuth 登录和 API key）。如果你想在提示词和工具结果到达模型 provider 之前脱敏其中的密钥，见[哪些数据会离开你的机器](privacy.md#在离开机器之前脱敏)。

推荐的登录方式是在会话里用 `/login`（或在 shell 里用 `omp login`）。它避免把 key 写进 shell 历史、自动刷新 OAuth token，并让你在同一个菜单里查看或移除账号：

```text
/login
/login anthropic
/logout anthropic
```

只把 API key 或回调 URL 粘贴到 omp 的登录提示里——绝不要粘进聊天消息。omp 会把 `/login <callback-or-code>` 命令从输入框历史里排除。

## 凭据在哪里以及静态加密

没有 auth broker 时，已存凭据放在 SQLite 里：

```text
~/.omp/agent/agent.db
```

命名 profile（`--profile`）、`PI_CODING_AGENT_DIR` 和 XDG 数据目录可以重定位这个文件；`/login` 保存后会打印当前路径。在 POSIX 系统上，omp 以 `0700` 创建目录、以 `0600` 创建数据库。请用同样的权限保护 `agent.db-wal`、`agent.db-shm` 和备份。

### 用操作系统保险库加密凭据（`auth.encrypt`）

omp 可以把 `agent.db` 里的凭据行用 AES-256-GCM 加密，主密钥为 32 字节，存放在你的操作系统凭据保险库中：macOS 钥匙串、Windows Credential Manager，或 Linux Secret Service keyring。

当 `auth.encrypt` 未设置（默认）时：

- 已有的未加密库保持不加密；
- 已有的加密库保持加密；以及
- 如果操作系统保险库无需询问就能响应，全新的库会自动加密。无头主机（SSH 会话、CI、无显示器的 Linux）永远不会自动访问保险库。

要显式控制加密，在全局 `~/.omp/agent/config.yml` 里设置 `auth.encrypt`（项目配置不能改这一项），或导出 `OMP_AUTH_ENCRYPT`：

```yaml
# ~/.omp/agent/config.yml
auth:
  encrypt: true   # or OMP_AUTH_ENCRYPT=1
```

设置 `auth.encrypt: false`（或 `OMP_AUTH_ENCRYPT=0`）会在下次启动时解密已加密的行（最后一次读取保险库），之后不再使用操作系统保险库。

要备份主密钥或复制到另一台机器：

```sh
omp auth key                           # print the base64 master key (keep secret)
omp auth key | ssh host omp auth key - # install on another machine and re-encrypt its agent.db
```

> **注意：** Google AI Ultra 登录绑定到设备专属密钥，留在那台机器的 `agent.db` 里，即使你复制数据库或配置了 auth broker 也是如此。请在每台机器上分别登录。

## 哪个凭据优先

当同一个 provider 存在多个凭据时，omp 按这个顺序取第一个匹配：

| 优先级 | 来源 | 说明 |
|---|---|---|
| 1 | `omp --api-key <key>` | 对所选模型 provider 的单次运行覆盖。避免在共享主机上用（会出现在 shell 历史和进程列表里）。 |
| 2 | `models.yml` 里的 `providers.<id>.apiKey` | 显式的 provider 覆盖，通常用于自定义 `baseUrl` 或网关。有意优先于已存 OAuth。 |
| 3 | 已存 OAuth 登录 | 自动刷新，并在多个账号间轮换。 |
| 4 | 通过 `/login` 保存的 API key | 交互式 `/login` 输入的 key 优先于环境变量。 |
| 5 | 扩展 provider 的 `apiKey` 兜底 | 当扩展同时注册了 `apiKey` 引用和登录流程时使用。 |
| 6 | provider 环境变量 | 包括从 `.env` 文件加载的值（例如 `ANTHROPIC_API_KEY`、`OPENAI_API_KEY`、`GEMINI_API_KEY`）。 |
| 7 | 其他已存静态 API key | 例如迁移到 broker 的 key。 |

因为已存的 `/login` 凭据优先于环境变量，导出 `ANTHROPIC_API_KEY` **不会**覆盖已有的 `/login anthropic` 会话。请先运行 `/logout anthropic`，或在 `models.yml` 里钉住该 key。

## `.env` 文件如何加载

在查找 provider 环境变量之前，omp 按这个顺序加载 `.env` 文件。对每个变量，第一个**非空**值获胜：

1. 进程环境里已有的非空值
2. `<project>/.env`
3. `~/.omp/agent/.env`（当前 agent 目录）
4. `~/.omp/.env`（当前配置根）
5. `~/.env`

环境里的空变量可以被 `.env` 文件填充。同一个文件里，`OMP_*` 键还会镜像到对应的 `PI_*` 名称。绝不要把含密钥的 `.env` 文件提交到版本控制。

## 管理多个账号与登出

再运行一次 `/login <provider>` 可添加另一个账号、组织或工作区（例如个人 Claude Max 套餐加一个 Team 席位，或多个 ChatGPT 工作区）。omp 会自动在已存账号间轮换；见[速度、用量与成本](usage.md#跨多账号轮换)。

运行 `/logout`（或 `/logout <provider>`）移除**一个**选定的已存账号。`/logout` 不会清掉环境变量、删除 `models.yml` 里的 key，也不会清除 `--api-key`；移除凭据后，omp 会告诉你是否还有其他来源仍然生效。

删除本地记录不会在 provider 端撤销 token。如果机器丢失或 key 泄露：

1. 在 provider 的安全控制台撤销 OAuth 授权或 API key（对 Google AI Ultra，`/logout google-ai-ultra` 还提供 `F5` 上的 **Disconnect Google Account**）。
2. 用 `/logout` 移除本地条目。
3. 重新登录或替换 key，并在 `/login` 里核实。

## 在机器之间复制凭据（`omp auth`）

用 `omp auth export` 和 `omp auth import` 把已存的本地凭据从一台机器的 `agent.db` 移到另一台：

```sh
# Export to a file (keep it secret and delete after import)
omp auth export > credentials.json
omp auth import credentials.json

# Or copy directly over SSH without writing a file
omp auth export | ssh devbox omp auth import -
```

`omp auth import` 合并进目标库：导入的 OAuth 登录替换同一账号的已有登录，导入的 API key 替换该 provider 已存的 API key，其他凭据保持不动。两个命令只操作本地 `agent.db`，并且在配置了 auth broker 时拒绝运行。

> **警告：** `omp auth export` 会输出活跃密钥，包括 OAuth refresh token。每次使用都轮换 refresh token 的 provider 只接受最新的 token——第二台机器刷新后，原来的机器可能被登出。要在机器之间共享活跃 OAuth 账号而不产生 token 冲突，请改用 auth broker。

## 跨机器共享凭据（`omp auth-broker`）

当多台可信机器应共享同一池账号，并把 OAuth refresh token 留在一台主机上时，用 `omp auth-broker`。

在 broker 主机上：

```sh
omp auth-broker login anthropic
omp auth-broker serve                # default bind: 127.0.0.1:8765
omp auth-broker token                # print the bearer token
```

对于 OAuth 浏览器回调必须到达你笔记本的远程 broker 主机，可通过 SSH 隧道转发回调：

```sh
omp auth-broker login anthropic --via=user@broker
```

只通过私有网络（如 Tailscale 或 WireGuard）或 TLS 终结的反向代理暴露 broker——broker 本身讲明文 HTTP。

在每台客户端机器上，通过环境变量或全局 `~/.omp/agent/config.yml` 把 omp 指向 broker（项目配置永远不能重定向凭据）：

```sh
export OMP_AUTH_BROKER_URL="https://auth.example.internal"
export OMP_AUTH_BROKER_TOKEN="<broker-token>"
omp auth-broker status
```

broker 的关键行为：

- **信任边界：** 客户端拿到 API key 和 OAuth **access** token，以便直接调用 provider；OAuth **refresh** token 留在 broker 上。客户端在 `~/.omp/cache/auth-broker-snapshot.enc` 缓存一份短命的加密快照。
- **失败关闭：** 如果设置了 `auth.broker.url` 却没有 token，启动会失败，而不是悄悄回退到本地 `agent.db`。
- **迁移与轮换：** 用 `omp auth-broker migrate --from-local` 上传已有的本地凭据（按需加 `--include-oauth` 或 `--include-env`）。用 `omp auth-broker token --regenerate` 轮换 broker bearer，然后重启 broker 并更新客户端。

## 不共享 token 地代理请求（`omp auth-gateway`）

当可信度较低的客户端（容器、CI runner、辅助工具）需要调用模型，却绝不能拿到 provider API key 或 OAuth token 时，用 `omp auth-gateway`。

### 网络网关（`serve`）

网络网关位于 auth broker 之前，提供 OpenAI、Anthropic、Responses、pi 原生、图像、语音、转写、嵌入、重排和 Spotlight 路由：

```sh
omp auth-gateway serve               # default bind: 127.0.0.1:4000
omp auth-gateway token               # print or --regenerate the gateway bearer
omp auth-gateway check               # verify broker credentials
```

要为特定工具或 CI 任务签发受限 token，传 `--clients=<file>`，其中含 SHA-256 token 摘要（`tokenSha256`）、允许的 `models`，以及可选的 `accounts`（来自 `omp usage accounts` 的身份键）：

```json
{
  "ci": {
    "tokenSha256": "<hex-sha256-of-client-token>",
    "models": ["anthropic/claude-opus-5-5", "openai-codex/*"],
    "accounts": {
      "anthropic": ["email:ci@example.com|org:org-team"]
    }
  }
}
```

客户端 token 不能查询 `/v1/usage`，不能用未列出的模型或账号，并且每 10 秒重新加载一次，无需重启网关。

### 本地父进程网关（`stdio`）

对单个可信的本地父进程（编辑器、脚本或辅助工具），运行：

```sh
omp auth-gateway stdio
```

`stdio` 不需要端口、bearer token 或 auth broker——它从 `stdin` 读 JSON 行请求，并使用 omp 自己的凭据、`models.yml` 和模型角色（包括 `@role` 选择器和 `retry.fallbackChains`）。

## 设置

| 设置项 | 默认值 | 作用 |
|---|---|---|
| `auth.encrypt` | 未设置 | 使用操作系统保险库对 `agent.db` 凭据强制 AES-256-GCM 加密（`true`、`false` 或 `OMP_AUTH_ENCRYPT`）。仅全局。 |
| `auth.broker.url` | 未设置 | 共享 `omp auth-broker serve` 实例的 URL（`OMP_AUTH_BROKER_URL`）。仅全局。 |
| `auth.broker.token` | 未设置 | auth broker 的 bearer token（`OMP_AUTH_BROKER_TOKEN`）。仅全局。 |
| `auth.unpausedProviders` | `[]` | 重新启用因账号风险而被暂停的 provider。仅全局。 |

## 故障排查

| 症状 | 解决方式 |
|---|---|
| 导出的 API key 被忽略 | 已存的 `/login` 账号、`models.yml` 里的 key 或 `--api-key` 优先于环境变量。运行 `/logout <provider>`，或查看 `/login` 了解哪个来源生效。 |
| `/logout` 之后 provider 仍处于认证状态 | 你还有另一个已存账号、导出的环境变量、`.env` 条目或 `models.yml` 里的 key。看 `/logout` 后的消息了解剩余来源。 |
| `omp auth export` 拒绝运行 | 配置了 auth broker；凭据在 broker 主机上，不在本地 `agent.db`。在 broker 主机上运行 `omp auth export`，或清除 `auth.broker.url`。 |
| 远程机器上浏览器 OAuth 回调失败 | 用 provider 的设备流（例如 `/login openai-codex-device`），在提示时粘贴回调 URL 或 code，或使用 `omp auth-broker login <provider> --via=user@host`。 |
| broker 客户端启动失败 | 运行 `omp auth-broker status`。核对 URL 可达性，以及 `OMP_AUTH_BROKER_TOKEN` 与运行中的 broker 一致（`--regenerate` 后重启 broker）。 |

## 相关

- [Provider](providers.md)：各 provider 的登录步骤、套餐路线和注意事项。
- [哪些数据会离开你的机器](privacy.md)：密钥脱敏（`secrets.yml`）与出站网络流量。
- [环境变量](env.md)：每个 provider 和认证设置的确切环境变量名。
- [速度、用量与成本](usage.md)：账号轮换、用量限制和 `omp usage accounts`。
