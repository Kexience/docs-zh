---
source_url: https://omp.sh/docs/github
source_hash: sha256:3e31a1bd28032ae7a5becb622148cdf041dad1e5313e0c3299c28a1dbf024368
translated_at: 2026-12-03T10:47:16+08:00
translation_version: 1
---

# GitHub 与 GitLab

> 让 omp 读取 issue、审查并更新 pull request、安全地检出 PR 分支并跟踪 CI，全部使用你自己的 gh 或 glab 登录。

omp 通过 GitHub CLI（`gh`）对接 GitHub，通过 GitLab CLI（`glab`）对接 GitLab。它看到的正是你登录账号能看到的内容，自己也不存任何单独的 token。

这里有两层：

- **引用**，如 `pr://482` 和 `issue://731`，让 omp 读取 pull request 或 issue。只要 `gh` 已登录就能用。
- **`github` 与 `gitlab` 工具**额外提供搜索、创建与更新 pull request、隔离的 PR 检出、推送和 CI 跟踪。两者默认关闭。

## 配置 GitHub

```sh
gh auth login
gh auth status
omp config set github.enabled true
```

你也可以在 `/settings` 的 **Tools → Available Tools → GitHub CLI** 下打开它。如果正在运行的会话没有拿到该工具，开一个新会话。

然后要求一个结果：

```text
Review PR #482. Summarize the behavior change, point out risky code paths, and list missing tests.
Do not check it out or change anything.
```

在远端指向 GitHub 的检出里启动 omp，`#482` 这类短数字就表示那个仓库。在别处，用 `owner/repo` 指定仓库。

## omp 在 GitHub 上能做什么

| 让 omp | 需要 `github` 工具 | 审批级别 |
|---|---|---|
| 读取 issue 或 pull request 及其讨论 | 不需要 | 读取 |
| 读取 PR 的改动文件、单个文件 diff 或完整 diff | 不需要 | 读取 |
| 按状态、作者或标签列出 issue 或 PR | 不需要 | 读取 |
| 查看仓库摘要 | 需要 | 读取 |
| 读取任意仓库任意分支的文件或列出文件夹 | 需要 | 读取 |
| 搜索 issue、pull request、代码、提交和仓库 | 需要 | 读取 |
| 观察 GitHub Actions 运行 | 需要 | 读取 |
| 创建 pull request | 需要 | 执行 |
| 更新 pull request | 需要 | 执行 |
| 把 PR 检岀到独立工作区 | 需要 | 执行 |
| 推送到它检出的 PR 分支 | 需要 | 执行 |

“审批级别”是你的[审批模式](approvals.md)用来比较的等级：读取通常自由运行，而执行级操作在更严格的模式里会先询问。

`github` 工具没有创建、编辑、评论、关闭 issue 或合并 pull request 的操作。omp 仍可以在 shell 里运行 `gh` 做这些，那会遵循你的 shell 审批规则。

### 读取 issue 和 pull request

```text
Read issue #731, trace the affected code in this checkout, and explain the most likely root cause.
```

在提示词里输入 `#482`，omp 会提议按 pull request 或 issue 补全它，因为 GitHub 给它们共用一个编号序列。输入 `pr #482` 或 `issue #482` 来指定其一。你也可以自己写引用：

| 引用 | 含义 |
|---|---|
| `pr://482` | 当前仓库的 PR 482，含评论与审查 |
| `pr://acme/widgets/482` | 同上，但指定仓库 |
| `pr://482/diff` | 改动的文件列表 |
| `pr://482/diff/3` | 该列表中第三个文件的 diff |
| `pr://482/diff/all` | 完整 diff |
| `issue://731` | issue 731 及其评论 |
| `issue://731?comments=0` | 不带讨论的 issue |
| `issue://?state=open&label=bug&limit=20` | 匹配 issue 的列表 |
| `pr://acme/widgets?state=merged&author=octocat` | 指定仓库里匹配 PR 的列表 |

列表接受 `state`、`author`、`label` 和 `limit`。对于检出之外的 GitHub Enterprise 仓库，把主机写在最前面：`pr://ghe.example.com/acme/widgets/482`。

要对 pull request 做完整的 bug 审查，用 `/review #482`。见[代码审查](review.md)。

### 搜索

```text
Search code across the acme organization for calls to legacyAuthenticate( and list the repositories and paths.
```

```text
Find open PRs in this repository that mention token rotation, created in the last two weeks.
```

搜索默认在当前仓库。要搜别处就指定组织、用户或仓库。结果简短且有上限，所以请缩小查询而不是要“全部”。

### 在本地处理 pull request

```text
Check out PR 482 in its own worktree, run the targeted tests, fix the failing redirect test, and show me the diff.
```

omp 绝不会把你当前的工作区切到某个 PR。它在一个名为 `pr-482` 的本地分支上创建独立 git 工作区并报告路径。再次检出同一个 PR 会复用该工作区。一次请求里可以检出多个 PR。

当你批准修复时：

```text
Commit the change and push it back to PR 482's branch, then watch CI.
```

omp 只能推送它以这种方式检出的分支，因为检出里记录了 PR 分支所在的位置，包括 fork。如果 PR 作者禁用了维护者编辑，或你的账号没有权限，推送仍会失败。

### 创建与更新 pull request

```text
Create a draft PR from the current branch into main. Fill the title and body from the commits,
add the bug label, and request review from octocat.
```

PR 存在之后，omp 可以更新它：

| 改动 | 示例请求 |
|---|---|
| 标题、描述或基础分支 | “Retitle PR 482 to 'Fix login redirect after SSO' and retarget it to `release`.” |
| 审查者、指派者、标签 | “Add octocat as reviewer and the `security` label to PR 482.” |
| 草稿状态 | “Mark PR 482 ready for review.” |
| 打开或关闭 | “Close PR 482.” 或 “Reopen PR 482.” |

更新会添加审查者、指派者和标签，但不会移除已有的。空描述永远不会清掉现有描述。

### 观察 CI

```text
Watch GitHub Actions for the current commit. If a job fails, summarize the failure.
```

omp 跟踪该提交的每个工作流运行，任务运行时更新卡片，并在某个任务失败时提前停止。结果会显示每个失败任务日志的尾部；完整日志随会话保存，omp 可以继续读。你也可以粘贴一个运行 URL 来观察某一次运行。

想让 omp 修复失败并推送直到 CI 通过，用 `/green`。见[代码审查](review.md)。

## 配置 GitLab

GitLab 支持是一个独立、需显式开启的工具，形状相同。

```sh
glab auth login
omp config set gitlab.enabled true
```

或在 `/settings` 里打开 **Tools → Available Tools → GitLab CLI**。

| 方面 | omp 能做什么 |
|---|---|
| 项目与文件 | 查看项目、读取文件、列出文件夹、读取 issue |
| Merge request | 创建、更新、检出到独立工作区、推回 |
| 讨论 | 列出讨论、回复、评论 diff 行、添加总体备注、解决讨论 |
| 搜索 | 在项目、组或全局搜索 merge request、issue、代码、提交和项目 |
| CI | 列出与查看流水线、观察流水线、读取任务日志、重试任务、lint CI 配置 |

读取是读取级。创建、更新、检出、推送、评论、解决讨论、重试任务和 lint 都是执行级。

Merge request 也有引用：

| 引用 | 含义 |
|---|---|
| `mr://` | 当前项目里开着的 merge request |
| `mr://7` | merge request 7：概览、批准、head 流水线、讨论 |
| `mr://7?unresolved=1` | 只看未解决的讨论 |
| `mr://7/diff` | 改动的文件；`mr://7/diff/2` 是单个文件，`mr://7/diff/all` 是全部 |
| `mr://gitlab.example.com/group/project/7` | 另一个项目或主机上的 merge request |

支持嵌套组：把项目写成 `group/subgroup/project`。

> **注意：** 当你的环境里设置了 GitLab token（`GITLAB_TOKEN`、`GITLAB_ACCESS_TOKEN` 或 `OAUTH_TOKEN`），omp 只会联系 gitlab.com、`GITLAB_HOST` 指定的主机、你 `glab` 配置里的主机，以及当前检出的 GitLab 主机。这样 token 不会被发到意外的服务器。

## 权限与缓存数据

- **你的账号就是上限。** omp 无法绕过组织 SSO、仓库权限、分支保护或 fork 限制。
- **检出是隔离的。** PR 与 MR 检出进入独立工作区，绝不切换你所在的分支。
- **视图有缓存。** issue、PR、MR 视图和 diff 缓存在 `~/.omp/cache/github-cache.db`。缓存可能含私有 issue 正文、评论、审查和 diff，请当作敏感数据。缓存的视图复用 5 分钟，任何内容保存不超过 7 天。每次读取 diff 都会与最新修订核对。

## 设置

| 设置项 | 默认值 | 作用 |
|---|---|---|
| `github.enabled` | `false` | 打开 `github` 工具。 |
| `gitlab.enabled` | `false` | 打开 `gitlab` 工具。 |
| `github.cache.enabled` | `true` | 在磁盘上缓存 issue、PR、MR 视图与 diff。 |
| `github.cache.softTtlSec` | `300` | 缓存视图复用多少秒后重新核对。 |
| `github.cache.hardTtlSec` | `604800` | 缓存数据的最大存活秒数。 |
| `worktree.base` | `~/.omp/wt` | PR 与 MR 工作区的创建位置。`OMP_WORKTREE_DIR` 可覆盖。 |
| `worktree.clone` | `true` | PR 工作区以你检出的写时复制克隆开始，因此 `node_modules` 和 `.env` 这类被忽略文件会带过去。 |

修改位置见[设置](settings.md)。

## 故障排查

| 症状 | 解决方式 |
|---|---|
| omp 说没有 GitHub 工具 | 检查 `gh --version` 能否运行，以及 `omp config get github.enabled` 是否打印 `true`。启用后开新会话。`gh` 不在 `PATH` 上时该工具会隐藏。 |
| **GitHub CLI is not authenticated. Run `gh auth login`.** | 运行 `gh auth login`。对组织仓库，确保为 token 授权了 SSO。 |
| **GitLab CLI is not authenticated. Run `glab auth login`.** | 对正确的主机运行 `glab auth login`。 |
| **GitHub repository context is unavailable.** | 在 GitHub 检出里启动 omp，或用 `owner/repo` 指定仓库。 |
| PR 或 issue 看起来已过期 | 视图缓存最多 5 分钟。稍后再问、调低 `github.cache.softTtlSec`，或关闭 `github.cache.enabled`。 |
| 检出失败，因为 `pr-482` 已存在 | 同名本地分支指向另一个提交。让 omp 告诉你差异之后再让它重置该分支。 |
| **branch … has no PR push metadata; check it out via op: pr_checkout first** | omp 只能推送它自己检出的 PR 分支。先让它检出该 PR。 |
| 推送被拒绝 | PR 作者禁用了维护者编辑，或分支保护生效。在 GitHub 上处理。 |
| 没有出现 CI 运行 | 先推送提交。如果知道是哪次运行，粘贴它的 URL。 |

## 相关

- [代码审查](review.md)：用 `/review` 审查 pull request 与 merge request，用 `/green` 处理 CI
- [提交与 git](commit.md)：提交、git 视图和工作区
- [工具审批](approvals.md)：读取级和执行级在各模式里意味着什么
- [哪些数据会离开你的机器](privacy.md)：仓库数据去往何处
