---
source_url: https://orca.dev/docs/github-errors
source_hash: sha256:91020143b929f3f1c691b41fc3c7280074f776af353da53a90c503e098cc34b8
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# GitHub 错误排查

诊断 Orca 的 PR 检查、Tasks 和 Source Control 中出现的速率限制、认证失败以及其他 GitHub CLI 错误。

Orca 通过你机器上（或远程 Orca 主机上）的 **GitHub CLI（`gh`）** 与 GitHub 通信。当 PR 状态、检查、issue 或 Tasks 刷新失败时，原因几乎总是 GitHub 认证、权限或 API 速率限制——而不是 PR 面板本身坏了。

本页覆盖你最常遇到的错误以及如何修复。

## 快速分诊

| 你看到的现象 | 可能原因 | 首先尝试 |
| --- | --- | --- |
| "GitHub is rate-limiting requests" / "rate limit exceeded (core)" | 你的用户的 GitHub REST（core）配额已用尽 | 等重置；停止额外的 `gh` / 智能体 / Orca 用量；检查 [Settings → Git → GitHub API Budget](settings.md) |
| "GitHub authentication is unavailable" / `gh auth` 提示 | `gh` 未登录、token 过期，或 `GITHUB_TOKEN` 不正确 | `gh auth status`，然后 `gh auth login` |
| "GitHub did not allow access" / HTTP 403（非速率限制） | 缺少 scope，或无权访问该仓库 | 用 `repo`（以及需要的组织 SSO）重新认证；确认你能在浏览器里打开该 PR |
| "repository is unavailable" / HTTP 404 | remote 不对、无权访问的私有仓库，或仓库已改名 | 检查 `git remote -v` 和浏览器访问 |
| "GitHub is unreachable" / 超时 | 网络、代理、VPN 或 GitHub 故障 | 检查 [githubstatus.com](https://www.githubstatus.com/)；关掉 VPN 重试 |
| "GitHub CLI is unavailable" | Orca 使用的 PATH 里找不到 `gh` | 安装 `gh` 并重启 Orca |

## 速率限制（最常见）

GitHub 给每个**已认证用户**一份共享的每小时预算。**该账号上的每个工具都共享它**：Orca、终端里的 `gh`、调用 `gh` 的 Claude / Codex / Grok 智能体、CI 脚本、浏览器扩展和其他应用。

### Orca 关心的配额桶

| 桶 | 覆盖什么 | 典型限额（已认证） |
| --- | --- | --- |
| **REST (core)** | 大多数 PR / issue / API 调用（`gh pr view`、检查元数据、许多 REST 端点） | 5,000 / 小时 |
| **GraphQL** | 项目 / Tasks 以及一些更丰富的 PR 查询 | 5,000 点 / 小时 |
| **Search** | 由搜索驱动的列表 | 30 / 分钟 |

当主桶耗尽时，GitHub 会返回 HTTP **403** 并带有类似 `API rate limit exceeded` 的消息。Orca 会把这种情况归类为速率受限，尽可能保留最后已知的 PR 状态，并在短窗口内**停止再派生 `gh` 调用**，以免一次限制演变成失败风暴。

### 为什么 Settings 看起来"正常"，PR 面板却被阻塞

**Settings → Git → GitHub API Budget** 读取的是 GitHub 特殊的 `rate_limit` 端点。该探测**不**计入速率限制账目，所以有时同一用户的真实 REST 调用已经返回 `remaining: 0`，而它仍显示有剩余配额。

两者冲突时，请信任这个顺序：

1. **PR / Checks 面板上的错误**（真实请求失败）
2. 真实的 CLI 检查（见下）
3. Settings 里的预算数字（有用，但只是探测）

另外不要把 **GitHub API Budget** 与 Accounts 下的 **Claude / Codex / Grok 用量**搞混——那些是 AI provider 的限制，不是 GitHub 的 REST 配额。

### 从终端确认速率限制

```
# Probe (does not consume quota; can look healthier than reality)
gh api rate_limit --jq '.resources | {core, graphql, search}'

# Real REST call — this is what PR refresh depends on
gh api user -i 2>&1 | head -40
```

如果 `gh api user` 返回 **403** 并带有 `API rate limit exceeded` 和 `X-Ratelimit-Remaining: 0`，那么该账号的 REST 在 `X-Ratelimit-Reset`（Unix 纪元秒）之前都被阻塞。

### 通常是什么在烧配额

- 同时打开多个 Orca 窗口或 electron-dev 构建（每个都可能刷新 PR / Tasks）
- 智能体自动化 `gh`（分配 PR / issue、轮询检查、批量 GraphQL）
- 在刷新 PR 面板的同时做繁重的 Tasks / 多仓库扇出
- 其他使用同一个 GitHub 用户 token 的应用

### 怎么办

1. **等待**错误里或 `X-Ratelimit-Reset` 显示的每小时重置。
2. **减少并发的 GitHub 客户端**——退出多余的 Orca 实例，暂停批量 `gh` 自动化。
3. 受限期间不要在 PR 面板上猛点刷新；Orca 已经在退避。
4. 脚本里优先批量使用 GraphQL；不要用个人账号对大批对象逐个循环 REST。
5. 重置之后如果 PR 刷新仍然失败，重新检查认证（下一节）。

## 认证问题

Orca 继承该主机上 `gh` 所使用的凭据。

### 检查状态

```
gh auth status -h github.com
gh api user --jq '{login, id}'
```

健康的输出：已登录、token 有效、`gh api user` 返回你的登录名。

### 常见的坑

**shell profile 里的 `GITHUB_TOKEN` / `GH_TOKEN`**
如果它们被导出（例如在 `~/.bash_profile` 或 `~/.zshrc` 里 `export GITHUB_TOKEN=$(gh auth token)`），`gh` 会优先用它们而不是 keyring。过期或错误的环境 token 会产生令人困惑的认证或速率限制行为。取消它们并重新登录：

```
unset GITHUB_TOKEN GH_TOKEN
gh auth logout -h github.com
gh auth login -h github.com
```

**token 过期或被吊销**
`gh auth status` 可能显示 token 无效。运行 `gh auth login`（或 `gh auth refresh`）并重启 Orca，让它拾取新凭据。

**组织 SAML SSO**
私有组织仓库可能要求 token 获得 SSO 授权。从 GitHub token 设置中打开该组织的 SSO 授权链接，然后重试。

**远程 / SSH 工作区**
GitHub 认证是**按主机**的。在你笔记本上登录并不会让远程机器上的 `gh` 也登录。SSH 到该主机并在那里运行 `gh auth login`，或使用 Orca 针对该环境的远程服务器 GitHub 预算视图。

## 权限与仓库错误

| 症状 | 含义 |
| --- | --- |
| HTTP 403 但没有 "rate limit" | token 缺少 scope，或你无权查看该资源 |
| HTTP 404 / "could not resolve to a Repository" | 仓库不存在、已改名，或对该 token 不可见 |
| "resource not accessible by integration" | 应用 / token 类型无法执行该动作 |

修复方法：

- 确认在以与 `gh api user` 相同的用户登录时，PR / 仓库能在浏览器中打开
- 用包含 `repo`（如果你用到那些功能，再加 `read:org` / `project`）的经典 scope 重新认证
- 对于 GitHub Enterprise，确保 `gh` 已认证到那个主机名（`gh auth login --hostname …`）

## 网络与 GitHub 故障

关于超时、"could not resolve host" 或 "GitHub is unreachable" 的消息都是连接问题：

- 检查 [GitHub Status](https://www.githubstatus.com/)
- 试试不用 VPN / 公司代理
- 在远程主机上，确认到 `api.github.com` 的出站 HTTPS 可用

## 缺少 GitHub CLI

如果 Orca 报告 GitHub CLI 不可用：

1. 安装 [`gh`](https://cli.github.com/)
2. 在普通终端里确认 `which gh` 可用
3. 完全退出并重新打开 Orca（让 PATH 保持一致）
4. 在 Windows 上，安装到 Orca 启动所在的同一个环境（WSL 还是原生）

## GitHub 失败时 Orca 的表现

- **速率限制 / 故障**：PR 和 Checks 面板优先显示**最后已知状态**加一条短横幅，而不是清空 UI。
- **硬性的认证 / 权限失败**：你会看到清晰的空状态或横幅文案，告诉你修复登录或访问权限。
- **断路器**：在主速率限制 403 之后，Orca 会短暂拒绝对该桶（`core`、`search` 或 `graphql`）派发新的 `gh` 进程，让应用保持响应，不至于把坑挖得更深。

## 在 Orca 中查看 GitHub API 预算

打开 **[Settings → Git](settings.md)**，找到 **GitHub API Budget**：

- **REST / Search / GraphQL** 的剩余计数来自 GitHub 的探测
- 等过限制后刷新
- 在远程 Orca 服务器上，使用远程高级预算视图查看**服务器拥有的** `gh` 身份（本地 Settings 只显示桌面客户端）

## 还是卡住？

1. 在 Orca 所用的同一台机器、同一个用户下，用 `gh pr view` 或 `gh api user` 在终端里复现一次。
2. 收集日志：**Help → Open Logs**。
3. 提交 issue，附上归类后的错误文本（不要带密钥）、打码后的 `gh auth status` 输出，以及终端里的 `gh` 是否也以同样方式失败。

- [GitHub Issues](https://github.com/stablyai/orca/issues)
- [Discord](https://discord.gg/fzjDKHxv8Q)

## 相关

- [托管审查、issue 与 Actions](review/github.md) —— 依赖 GitHub 的 PR 与 Checks 功能
- [设置参考](settings.md) —— Integrations 与 Git 面板
- [用量与速率限制跟踪](agents/usage-tracking.md) —— AI provider 限制（Claude / Codex），不是 GitHub API
- [故障排查与常见问题](troubleshooting.md) —— 一般性 Orca 问题
