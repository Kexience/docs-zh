---
source_url: https://omp.sh/docs/security
source_hash: sha256:ca592d9dbebef9e820bc214f115bf027da3504452ebed8f964c0eb522289cd5f
translated_at: 2026-12-03T10:51:55+08:00
translation_version: 1
---

# 安全扫描

> 在后台对你的仓库做只读的漏洞审查，然后阅读、核验并导出发现。

安全扫描是一种只找漏洞的审查：攻击者控制的输入、它能走的路径，以及它能造成的破坏。它作为后台任务运行，绝不修改你的代码，并把发现存起来供你之后查看和比较。

在发布之前、改动认证或权限之后，或在解析不可信输入的代码上，用它。想评估一般代码质量，请改用[代码审查](review.md)。一次干净的扫描并不证明代码是安全的。

## 开始之前

安全扫描默认关闭，因为扫描会把仓库内容发到你的模型 provider 并消耗你的配额。打开它：

```sh
omp config set security.enabled true
```

一次扫描还需要三样东西：

- **一个 Git 仓库。** 在仓库里运行 omp。
- **一个激活的模型。** 扫描使用你会话选中的模型。
- **账号登录，而不是 API key。** 模型的 provider 必须通过 `/login` 以账号登录方式连接。不接受 API key。例如，ChatGPT 订阅通过 `openai-codex` provider 可用；API key 的 `openai` provider 不行。

如果该 provider 有多个账号，扫描之前运行 `/session pin` 选择扫描使用哪个。

## 运行扫描

扫描整个仓库：

```text
/security scan
```

omp 用扫描 ID 和操作 ID 回答：

```text
Security scan secscan_… started as <operation-id>.
```

扫描在后台运行。它跑着的时候，你可以继续在会话里工作。

也可以用日常语言提出：“Run a security scan of `src/auth` and tell me when it finishes.”

## 限定扫描范围

给 `/security scan` 加选项即可少审一些内容。所有路径都相对仓库根，即使你是在子文件夹里启动 omp。

| 你想审查 | 命令 |
| --- | --- |
| 整个仓库 | `/security scan` |
| 部分文件夹或文件 | `/security scan --path src/auth --path src/session` |
| 除一些路径之外的全部 | `/security scan --exclude vendor --exclude dist` |
| 两个修订之间的改动 | `/security scan --diff origin/main HEAD` |
| 当前检出，含未提交与未跟踪文件 | `/security scan --working-tree` |

`--path` 和 `--exclude` 可以重复，它们也会收窄 `--diff` 或 `--working-tree` 扫描。排除优先于包含。

| 选项 | 作用 |
| --- | --- |
| `--path <path>` | 只审查这个文件或文件夹。 |
| `--exclude <path>` | 把这个文件或文件夹排除在外。 |
| `--diff <base> <head>` | 审查从 `<base>` 到 `<head>` 的改动。 |
| `--working-tree` | 审查当前的检出。 |
| `--knowledge-base <file>` | 给审查者一份威胁模型、安全策略或架构说明去读。可重复。 |
| `--output <dir>` | 同时把结果写入这个文件夹。它必须为空且在仓库之外。 |
| `--archive-existing` | 配 `--output` 时，把已有的非空文件夹移开而不是失败。 |

> **注意：** 范围限制的是审查和报告什么，它不是隐私边界。审查者可能读取邻近代码以追踪调用路径，所以不要扫描含有你的 provider 不该看到的材料的检出。

### 开始之前检查范围

`/security plan` 接受相同选项但不启动审查。它检查范围并冻结它：

```text
/security plan --path src/auth --knowledge-base SECURITY.md
```

```text
Security plan secplan_… is ready. Fingerprint: ….
```

稍后用它的 ID 启动那个确切的计划：

```text
/security scan secplan_…
```

计划会钉住文件、模型和制作它时用的账号。如果其中任何一项之后变了，计划就过期了，omp 会拒绝启动它。请重新做计划。

## 跟踪正在运行的扫描

| 命令 | 效果 |
| --- | --- |
| `/security status` | 显示 omp 知道的所有扫描操作 |
| `/security status <operation-id>` | 显示一个操作：它的阶段、时间、目前发现数以及任何错误 |
| `/security cancel <operation-id>` | 请求运行中的扫描停止 |

扫描会经历 `queued`、`preparing`、`reviewing` 和 `publishing` 几个阶段，最终结束为 `completed`、`partial`、`cancelled` 或 `failed`。`partial` 扫描在没有发布完整结果的情况下结束；不要把它当作干净结果。

取消需要一点时间。反复查看 `/security status`，直到阶段显示 `cancelled`。

## 阅读结果

结果按项目存储。先列出扫描，再打开一个：

```text
/security scans
/security show <scan-id>
```

`/security scans` 为每个扫描打印一行，含 ID、状态和发现数。从这里打开你需要的那部分：

| 命令 | 显示 |
| --- | --- |
| `/security show security://scans/<scan-id>/findings` | 每条发现及其严重度和标题 |
| `/security show security://scans/<scan-id>/findings/<finding-id>` | 一条发现：位置、证据和修复方式 |
| `/security show security://scans/<scan-id>/report` | 完整书面报告 |
| `/security show security://scans/<scan-id>/coverage` | 审查了什么、跳过了什么，以及未决问题 |

严重度是 `critical`、`high`、`medium`、`low` 或 `informational` 之一。

除了发现，也要读覆盖情况。发现很少而覆盖很薄的扫描，告诉你的东西也很少。

你也可以向 omp 询问结果：“Explain finding `<finding-id>` from the last security scan and show me the code.”

## 核验并跟踪发现

一条发现是模型提出的主张。采取行动之前先核验它。

`/security validate` 让当前会话在不改代码的前提下重读被引用的代码，并记录该发现是否成立：

```text
/security validate <scan-id> <finding-id>
```

该发现随后被标为 `validated`、`rejected` 或 `partial`，检查本身失败时是 `error`。没人检查过的发现是 `unvalidated`。

用 `/security disposition` 记录你决定怎么处理某条发现：

```text
/security disposition <scan-id> <finding-id> false_positive "Input cannot cross the authenticated boundary"
/security disposition <scan-id> <finding-id> fixed "Patched in the archive extraction path"
```

处置值是 `open`、`false_positive`、`accepted_risk`、`fixed` 和 `wont_fix`。除 `open` 外每个都需要理由。

修完之后，再扫一遍同样的范围并比较：

```text
/security compare <before-scan-id> <after-scan-id>
```

比较会列出哪些发现未变、哪些是新增、哪些已解决。

## 导出与导入

导出一次扫描以便分享或喂给别的工具：

```text
/security export <scan-id> --output artifacts/results.sarif --format sarif
/security export <scan-id> --output artifacts/security-report.md --format report
```

| 格式 | 内容 |
| --- | --- |
| `bundle`（默认） | 一个 JSON 文件里包含所有内容 |
| `sarif` | SARIF，供代码扫描工具使用 |
| `report` | 书面报告，Markdown |

从别的扫描器导入结果，与自己的结果放在一起：

```text
/security import artifacts/results.sarif
```

`/security import` 接受 SARIF 文件或 Codex Security 结果文件夹。

## 使用 Codex Security 云扫描

如果你的 ChatGPT 账号有 Codex Security，omp 可以启动它的云扫描并把发现拉进同一个存储。这是一个独立服务，有自己的额度。omp 绝不会在两者之间自动兜底。

| 命令 | 效果 |
| --- | --- |
| `/security cloud scans` | 列出你账号的云扫描配置 |
| `/security cloud start --repo-id <id> --repo-url <url> --environment <id> --lookback <days>` | 启动一次云扫描。这会用掉你的云扫描额度。 |
| `/security cloud status <configuration-id>` | 显示它的进度 |
| `/security cloud pull <configuration-id>` | 把它的发现导入本项目 |

`--lookback all` 扫描全部历史。拉取只在 `origin` 远端与该云扫描仓库匹配的检出里有效。

## 扫描能做什么、不能做什么

- **只读不写。** 扫描会话可以搜索和读取仓库，仅此而已。它不运行 shell 命令、不加载扩展或 MCP 服务器、不编辑文件。
- **只用同一个模型和同一个账号。** 扫描不会在失败时切换模型或账号，它会失败。
- **不能跨重启存活。** 扫描运行时 omp 退出，该扫描会被标为 `failed`。请重新开始一次。
- **发现是敏感的。** 报告描述了如何攻击你的代码。保护好导出文件，并记住关闭 `security.enabled` 不会删除已存的扫描。

## 故障排查

| 症状 | 解决方式 |
| --- | --- |
| **Security is disabled. Enable security.enabled before using /security.** | 运行 `omp config set security.enabled true`。 |
| `Security: Security scans require a Git repository` | 在 Git 仓库里启动 omp。 |
| `Security: Security scan preflight requires an active model` | 用 `/model` 选一个模型。 |
| `Security: Security scans require a stored OAuth account for <provider>` | 用 `/login` 登录该 provider。API key 不够。或者换到某个你已登录 provider 的模型。 |
| `Security: Security output directory must be outside the scanned repository` | 把 `--output` 指向仓库之外的文件夹。 |
| 计划无法启动 | 文件、模型或账号在计划之后变了。重新运行 `/security plan`。 |
| **No security scans are stored for this project.** | 这里还没有扫描完成或被导入。用 `/security status` 查看正在运行的那个。 |

## 相关

- [代码审查](review.md)：从正确性与质量角度审查改动
- [哪些数据会离开你的机器](privacy.md)：扫描会向 provider 发送什么
- [Provider](providers.md)：登录 provider
- [工具审批](approvals.md)：控制 omp 在常规会话里能运行什么
