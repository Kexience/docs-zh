---
source_url: https://omp.sh/docs/commit
source_hash: sha256:a79dd56d22a6f9358d3a8a0f50d912fc1dc3be1422ab43142493beca0789e215
translated_at: 2026-12-03T10:47:16+08:00
translation_version: 1
---

# 提交与 git

> 只提交 omp 改过的东西、在 git 视图里手工审查并暂存，以及把有风险的工作移进工作区。

omp 从不自行提交。想要提交时，挑合适的工具：

| 你想要 | 使用 |
|---|---|
| 只把 omp 自己的改动提交，不动你的其他编辑 | 会话里的 `/commit` |
| 为所有已暂存内容生成 Conventional Commits、按主题拆分、并写 changelog 条目 | shell 里的 `omp commit` |
| 阅读 diff、按块暂存、丢弃改动并手工提交 | 会话里的 `/git`，或 shell 里的 `omp git` |
| 把会话的工作挡在主检出之外 | `/wt` |

## 用 `/commit` 提交 omp 改过的东西

```text
/commit
```

`/commit` 用 omp 及其子代理在本次会话里写过的行创建一个提交。工作区里其他内容保持原样：你自己的编辑、另一个智能体的编辑，以及你已经暂存的东西。因此当你和 omp 同时在同一检出里工作时，它是安全的。

工作方式：

1. omp 记录它写过的每一行，包括它运行的命令和脚本改过的文件。
2. `/commit` 根据这份记录构建草稿。omp 写过的行被选中，其他都被排除。
3. 需要决策的行会被标出待审，例如 omp 编辑了你尚未提交的行，或格式化工具事后重写了 omp 的行。omp 在提交前解决这些。
4. omp 用你最近提交的风格写一条消息并创建提交。你的提交钩子照 `git commit` 的方式运行。

在命令后加指令来引导它：

```text
/commit split the parser fix from the docs update
/commit only the changes under packages/api
```

`/commit` 不推送。需要时再让 omp 推送。

| 行为 | 细节 |
|---|---|
| 无关工作 | omp 把它拆成独立提交。 |
| 你已暂存的文件 | 不动。提交是在你的暂存区之外构建的。 |
| 有 merge、rebase、cherry-pick 或 revert 进行中 | `/commit` 会拒绝，直到你完成或中止它。 |
| 未解决的冲突 | `/commit` 会拒绝。 |

`/commit` 需要 `commit.enabled` 设置（默认开）和 eval 工具。缺了会得到 **/commit needs the eval tool and the `commit.enabled` setting.**

## 用 `omp commit` 提交已暂存的工作

`omp commit` 是 shell 命令。它看你已暂存的改动，写 Conventional Commit 消息，把无关改动按依赖顺序拆成独立提交，并在附近的 changelog 里添加条目。它不知道哪些行是 omp 写的；它处理的是已暂存的内容。

先预览：

```sh
git add src/widget.ts test/widget.test.ts
omp commit --dry-run
```

然后提交，并可选择推送：

```sh
omp commit
omp commit --push
```

| 选项 | 默认 | 作用 |
|---|---|---|
| `--dry-run` | 关 | 打印消息或拆分计划。不创建提交、不写 changelog、不推送。 |
| `--push` | 关 | 所有提交成功后推送。没有可提交内容时，推送已有的提交。 |
| `--no-changelog` | 关 | 跳过 changelog 检测与更新。 |
| `--context <text>`、`-c` | 无 | 补充 diff 表达不出的意图，例如 issue 编号。 |
| `--model <selector>`、`-m` | 先用 `commit` 角色，其次 `smol` | 选择本次运行使用的模型。见[模型与角色](roles.md)。 |
| `--legacy` | 关 | 使用旧流程：一个提交，不拆分。 |

预期行为：

- **范围。** 如果有暂存内容，只考虑暂存改动。如果什么都没暂存，omp 先暂存所有内容（相当于 `git add -A`）并打印 **No staged changes detected, staging all changes...**。`--dry-run` 也如此，所以预览前先暂存你要提交的内容。
- **拆分计划。** 单个提交不会询问就直接创建。拆分时会问 **Split commit plan has N commits. Proceed? (y/N):**，在终端里。除 `y` 或 `yes` 外任何输入都会中止。在非交互式 shell 里计划会继续。
- **Changelog。** 对每个改动的文件，omp 向上寻找最近的 `CHANGELOG.md`，并在其 unreleased 节里添加条目。
- **钩子。** 每个提交都会运行你的提交钩子。钩子拒绝时，`omp commit` 打印它的输出并以非零退出。
- **部分拆分。** 如果拆分中途失败，已经做出的提交保留，其余改动留在原处。omp 会报告创建了多少提交，并说明 **No changes were lost.** 再次运行前检查 `git status` 和 `git log`。
- **兜底。** 如果模型失败，omp 可能创建一个普通的兜底提交，并仍然以非零退出。非零退出不总意味着什么都没提交。

## 在 git 视图里审查与暂存

```text
/git
```

`/git` 在会话里打开全屏 git 视图：一侧是改动文件列表，另一侧是 diff。`omp git` 从 shell 打开同样的视图。用它阅读 omp 改了什么、精确暂存你要的块或行、丢弃其余，并自己写提交。

```sh
omp git            # working tree of the current folder
omp git HEAD~2     # pin the view to one commit
omp git -C ~/projects/app
```

`/git <revision>` 以同样方式钉住会话内的视图。按 `?` 查看完整按键列表。

| 按键 | 操作 |
|---|---|
| `Up` / `Down`、`Enter` | 移动选择；在 diff 里打开文件 |
| `Tab` | 在 diff 与改动列表之间切换 |
| `]` / `[` | 下一个或上一个文件 |
| `Alt+Down` / `Alt+Up` | 下一个或上一个改动 |
| `Space` | 暂存或取消暂存该行 |
| `s` / `u` | 暂存或取消暂存该块，或选中的行 |
| `Shift+Up` / `Shift+Down` | 在 diff 里选中行 |
| `x`（两次） | 丢弃该块或选中的行 |
| `Delete`（两次） | 丢弃该文件或文件夹 |
| `v`，或 `1` 到 `4` | 切换 diff 视图：文件、分栏、内联或块 |
| `b` | 忽略空白，然后忽略格式 |
| `w` | 长行折行 |
| `t` | 在路径与文件夹树之间切换 |
| `c` | 写提交消息。留空则自动生成一条。 |
| `r` | 刷新 |
| `q` | 退出 |

未暂存列表的表头还有一个魔杖：描述哪些内容属于这次提交，omp 会替你暂存匹配的块和文件。

`omp git` 需要交互式终端。在脚本里它会以 **omp git is interactive and requires a TTY** 退出。

## 用 `/wt` 把会话移进工作区

工作区是同一仓库在另一个分支上的第二份检出。`/wt` 创建一个，并把正在运行的会话移进去（含未提交改动），这样工作就不再碰你的主检出。

```text
/wt
/wt fix/token-refresh
```

不给名字时，分支是 `wt/` 加日期和时间。omp 停止当前轮次、创建工作区、切换会话的文件夹，并用类似 **Moved to worktree … on branch … (… uncommitted changes carried over)** 的一行确认。仓库的 `post-checkout` 钩子会在新工作区里运行。`/worktree` 是同一个命令。

你的原检出也保留它的改动，除非 `worktree.cleanSource` 开着。

在 omp 的写时复制检出工具 ovnfs 可用的系统上，`/wt` 改为创建 ovnfs 检出。确认信息会说明这一点，并给出把其提交带回的命令：`ovnfs land <name>`。

| 设置项 | 默认值 | 作用 |
|---|---|---|
| `worktree.onStart` | `off` | `ask` 在每个新的交互式会话开始时提供工作区选项。`create` 总是从工作区开始。 |
| `worktree.onExit` | `keep` | 退出时对 omp 启动以来创建的工作区做什么：`keep`、`ask`、`remove`（只处理没有可丢失内容的；否则询问）或 `force`（全部移除）。 |
| `worktree.cleanSource` | `false` | `/wt` 之后重置原检出并移除其未跟踪文件，因为它们现在在工作区里。 |
| `worktree.clone` | `true` | 从 pull request 检出和 `git worktree add` 得到的工作区，以当前检出的写时复制克隆开始，因此被忽略的文件也会带过去：`node_modules` 这类构建产物，也包括 `.env` 这类密钥。 |
| `worktree.base` | `~/.omp/wt` | omp 存放它管理的工作区的位置。`OMP_WORKTREE_DIR` 可覆盖。 |
| `bash.gitGuard` | `false` | 拒绝在主检出里丢弃或移动工作的 git 命令，例如 `git reset --hard`、`git stash` 和 `git rebase`。在工作区里它们仍会运行。 |

从 shell 用 `omp worktree`（或 `omp wt`）管理工作区：

```sh
omp worktree                          # list worktrees omp manages
omp worktree clear --dry-run          # show orphaned worktrees that would be removed
omp worktree clear                    # remove them
omp worktree add -b feature ../feature origin/main
```

`clear --all` 也会移除仍在使用的工作区。`add` 接受与 `git worktree add` 相同的参数。

子代理也可以在隔离副本里工作。见[子代理](subagents.md)。

## 故障排查

| 症状 | 解决方式 |
|---|---|
| `/commit` 漏掉了 omp 改过的文件 | 该文件是被 omp 未记录的东西改的，或这些行与你的重叠。告诉 omp：“include `path/to/file` in the commit”。 |
| `/commit` 在 merge 或 rebase 期间拒绝 | 先完成或中止该操作。 |
| `omp commit` 报 **No changes to commit.** | 没有暂存或修改的内容。配 `--push` 时，omp 改为推送已有提交。 |
| `omp commit` 暂存了你不想提交的文件 | 索引是空的，所以所有内容都被暂存了。运行 `git reset` 取消暂存（你的编辑会保留），暂存正确的文件，再预览一次。 |
| 钩子拒绝了提交 | 修复钩子报告的问题。重试拆分前检查 `git status` 和 `git log`。 |
| **Worktree creation failed: Not inside a git repository** | 在 git 检出里启动 omp。 |
| **Branch '…' already exists; pick another name.** | 给 `/wt` 一个新的分支名。 |
| **Cannot create a worktree: … has no commits.** | 先做第一次提交，再运行 `/wt`。 |
| 状态栏里缺少 git 分支和状态 | 检查 `git.enabled` 是否开着。 |

## 相关

- [代码审查](review.md)：提交之前审查 diff
- [GitHub 与 GitLab](github.md)：开 pull request 并观察 CI
- [编辑代码](editing.md)：改动如何到达工作区
- [子代理](subagents.md)：并行工作的隔离副本
