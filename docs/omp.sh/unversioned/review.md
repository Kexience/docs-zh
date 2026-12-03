---
source_url: https://omp.sh/docs/review
source_hash: sha256:f3a46ffdf47eadbec1db6ef9a5685208e65baee78aa7ff7dda487a6bea75d4bc
translated_at: 2026-12-03T10:47:16+08:00
translation_version: 1
---

# 代码审查

> 对 diff、pull request 或计划做严格、只读的审查，加上你自己的笔记，并把 CI 推到全绿。

omp 有四个审查命令，各有不同职责：

| 你想要 | 使用 |
|---|---|
| 让 omp 在 diff、pull request 或 merge request 里找 bug | `/review` |
| 自己在 diff、文件或回复上写笔记，然后交给 omp | `/annotate` |
| 在批准之前对 omp 的计划发表评论 | `/plan-review` |
| 让 omp 持续修复并推送直到 CI 通过 | `/green` |

`/review` 比简单说“review this”更严格。它钉住确切的 diff、去掉生成的噪音，只报告该 diff 引入的、可证明的 bug，每条都绑定到改动的行。风格、文档小毛病和旧有缺陷不在范围内。想要设计建议时，用普通提示词。

## 审查你的改动

```text
/review
```

omp 打开 **Review Mode** 菜单：

| 选项 | 审查 |
|---|---|
| **Review PR owner/repo#N from conversation** | 本对话最近提到的一个 pull request 或 merge request。最多列出三个。 |
| **1. Review against a base branch (PR Style)** | 当前分支在你选定的基础分支之上新增的全部内容。开 PR 之前用它。 |
| **2. Review uncommitted changes** | 已暂存和未暂存的改动合并看。在 Jujutsu 仓库里是工作副本的 diff。 |
| **3. Review a specific commit** | 从最近 20 个提交里挑一个。 |
| **4. Review a specific PR/MR** | 从可搜索列表里挑一个开着的 pull request 或 merge request。 |
| **5. Custom review instructions** | 你自己的指令；有未提交 diff 时作用于它。 |

审查不会编辑文件。结束时给出发现列表和一个结论。

## 跳过菜单

给 `/review` 一个目标，它立刻开始。目标之后的任何文字都是审查的重点。

| 命令 | 审查 |
|---|---|
| `/review https://github.com/acme/widgets/pull/418` | 那个 GitHub pull request |
| `/review acme/widgets#418` | 同上，短形式 |
| `/review #418` | 当前检出所在 GitHub 仓库的 pull request 418 |
| `/review !7` | 当前检出所在 GitLab 项目的 merge request 7 |
| `/review ../api #12` | `../api` 里仓库的 pull request 12 |
| `/review pr://acme/widgets/418` | 用 `pr://` 引用指定 pull request |
| `/review #418 focus on authorization checks` | pull request 418，带重点 |
| `/review focus on cancellation and cleanup` | 打开菜单，然后把重点应用到你的选择上 |

GitLab merge request 的 URL 和 `mr://` 引用同理。Pull request 需要 GitHub CLI（`gh`），merge request 需要 GitLab CLI（`glab`），且都登录到能读取该仓库的账号。见 [GitHub 与 GitLab](github.md)。

Pull request 或 merge request 的审查绑定到 omp 抓取的那份 diff，不会混入你本地检出里的文件（那可能是另一个修订）。omp 在复用缓存的 diff 之前会检查是否有更新的修订。

好的重点文本会点明失败边界：

```text
/review focus on backward compatibility of the saved session format
/review #418 focus on partial writes, retries, and idempotency
```

## 审查哪些内容

审查之前，omp 会移除只会添噪音的文件，并告诉你跳过了哪些：

- 锁文件，如 `package-lock.json`、`Cargo.lock` 和 `poetry.lock`
- 压缩文件、生成文件、快照和 source map
- 顶层 `dist/`、`build/`、`out/` 文件夹，以及 `node_modules`

如果什么都没剩下，审查以 **No reviewable files (all changes filtered out)** 停下，而不是报告一个干净的结果。

omp 把 diff 交给一个或多个 `reviewer` 子代理。小改动给一个审查者；大改动拆给几个并行运行，相关文件及其测试放在一起。审查者可以读代码并运行只读的版本控制命令。它们不能编辑文件或启动构建。

## 读结果

每条发现都有：

- **优先级**，从 `P0` 到 `P3`
- **置信度**，从 `0.0` 到 `1.0`：这个 bug 有多可能是真的
- 一个标题、带触发条件和影响面的解释，以及一个文件和短行范围

| 优先级 | 含义 |
|---|---|
| `P0` | 阻塞发布：数据损坏、认证绕过 |
| `P1` | 影响大。下个周期修。 |
| `P2` | 影响中等，例如处理不当的边界情况。最终要修。 |
| `P3` | 信息性。有则更好。 |

置信度不是严重度。`0.55` 的 `P0` 是一个证据薄弱的严重声称。`0.98` 的 `P2` 是一个几乎肯定真实的窄问题。

结论是 **correct** 或 **incorrect**，附一段简短解释和它自己的置信度。**Correct** 意思是按这些规则没发现 bug 或阻塞项，并不为风格、文档或性能背书。

## 对发现采取行动

`/review` 从不应用修复。逐条决定，然后精确说出你要什么：

```text
The P1 finding in src/auth/refresh.ts is valid. Fix the race without changing the public
token API, run the auth tests, and show me the result.
```

```text
The P2 finding assumes retries can overlap, but this worker is single-flight.
Confirm that from the code and leave it unchanged.
```

大修之后，再运行一次 `/review`。

## 用 `/annotate` 添加自己的笔记

`/annotate` 打开某个内容的全屏视图，让你给行附加笔记。完成时，笔记变成给 omp 的结构化消息。当你已经知道自己的想法、想精确表达时用它。

| 命令 | 批注 |
|---|---|
| `/annotate` | 打开 **Select content to annotate** 菜单 |
| `/annotate code-review` | 一个 diff：与 `/review` 相同的目标和参数 |
| `/annotate last` | omp 的最新回复 |
| `/annotate session` | 从本会话里挑一条消息或代码块 |
| `/annotate src/auth.ts` | 一个文件 |
| `/annotate "some text"` | 引号里的字面文本 |

在视图里：

| 按键 | 操作 |
|---|---|
| `Up` / `Down` | 在行或文件间移动 |
| `a` | 在当前行添加笔记 |
| `Shift+A` | 给整个文件或文本添加笔记 |
| `e` | 编辑笔记 |
| `u` | 撤销 |
| `Tab` | 在窗格与操作区之间切换 |

完成时选择一个操作：

- **Continue with LLM review**（仅 diff）以你的笔记为指导启动对同一 diff 的 `/review`。
- **Paste annotations into prompt** 把笔记放进提示词，让你发送前还能编辑。
- **Discard notes and close** 在第二次确认后丢弃一切。

对文本来源的笔记总是被粘贴进提示词，绝不会替你发送。未完成的笔记会随会话保存：运行 `/annotate` 并选 **Saved draft** 继续。

## 用 `/plan-review` 评论计划

在[计划模式](plan.md)里，omp 在任何代码改动之前把计划显示在审查视图里。`/plan-review` 为最新计划重新打开那个视图，例如你关掉它去查别的东西之后。按 `a` 给某节或某行加批注。计划有笔记时，**Refine plan** 把它们发回 omp 再过一遍。**Save** 把计划写入文件并保持审查视图打开。

`/plan-review` 只在计划模式激活时有效。

## 用 `/green` 把 CI 推到全绿

```text
/green
```

`/green` 让 omp 持续工作，直到当前分支的 CI 通过。omp 观察当前提交的工作流运行，读取任何失败任务的日志，做最小的正确修复，推送，然后观察新提交。它会重复，直到最新提交全绿。

当 GitHub 工具启用时，它用该工具的 Actions 监视；否则用 `gh` CLI。

> **警告：** `/green` 会在循环中把提交推送到你的远端；每次推送是否先询问取决于你的[审批模式](approvals.md)。如果当前提交带有 tag，omp 会把该 tag 移到每个新提交，并把分支和 tag 一起推送。请在一个可以这样做的分支上运行它。

## 不通过交互式 UI 审查

在[无头运行](headless.md)里没有菜单。给一个目标，或者让 omp 以你的文字为重点审查最近的改动：

```sh
omp -p "/review https://github.com/acme/widgets/pull/418 focus on API compatibility"
omp -p "/review focus on authentication regressions"
```

这里 `/annotate code-review` 的行为与 `/review` 相同。其他 `/annotate` 来源需要交互式 UI。

## 故障排查

| 消息 | 解决方式 |
|---|---|
| **No uncommitted changes found** | 工作区是干净的。对已经提交的工作选基础分支或提交模式。 |
| **No diff content found** | 有改动但产生不了 diff，通常因为它们只是未跟踪文件。暂存它们再运行 `/review`。 |
| **No changes between `base` and `branch`** | 你选了当前分支，或一个已经包含你工作的基础分支。换一个基础分支。 |
| **No common history between `base` and `branch`** | 两个分支无关。选你实际分叉自的那个分支。 |
| **No git branches found**、**No commits found** | 在你想审查的仓库里运行 omp。 |
| **No reviewable files (all changes filtered out)** | 每个改动的文件都是噪音。这不是一次干净的审查；如果那些文件重要，用普通提示词提问。 |
| **No repository in …; use /review `<dir>` or /review owner/repo#N** | omp 不在某个检出里。指定文件夹或完整引用。 |
| **Cannot resolve #N in …** | `gh` 或 `glab` 无法判断仓库。用完整的 `owner/repo#N` 形式或一个 URL。 |
| **Failed to fetch PR diff for …**、**Failed to fetch MR diff for …** | 检查 `gh auth status` 或 `glab auth status`，以及你的账号能否读取该仓库。 |
| 你提到的 pull request 不在菜单里 | 只列出最近三个。把它作为参数传进去。 |

## 相关

- [GitHub 与 GitLab](github.md)：配置 `gh` 和 `glab`、检出 PR、观察 CI
- [提交与 git](commit.md)：提交审查过的工作，并用 `/git` 浏览 diff
- [计划模式](plan.md)：计划审查在哪一环
- [安全扫描](security.md)：专门针对漏洞的审查
