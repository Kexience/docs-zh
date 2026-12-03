---
source_url: https://orca.dev/docs/review/commit-push
source_hash: sha256:ebe9e6920077e5c7d35f6773c08a46e14d3506f45cae116069dff08c82a984dc
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# 从 Orca 提交与推送

你不必离开 Orca 就能提交、推送并打开审查。提交面板就在 diff 视图旁边，为最常见的情形设计——审查、暂存、提交、推送、继续。

## 提交

1. 在 diff 中按 hunk 或按文件暂存改动。
2. 在底部面板写提交信息，或在你希望 Orca 根据已暂存改动起草时使用 **Generate with AI**。
3. 当焦点在 Source Control 且主操作是 Commit 时，点击 **Commit**（macOS 上 `Cmd-Enter`，Windows / Linux 上 `Ctrl-Enter`）。

仓库的 pre-commit 钩子会照常运行。如果某个钩子失败，Orca 会就地显示其输出。

提交失败时，用失败详情里的 **Fix with AI** 在当前工作区启动默认智能体，并附上钩子输出、尝试过的提交信息和已暂存文件列表。智能体只会拿到一段修复提示词——不会要求它绕过钩子、提交、推送或打开审查。

## 推送

**Push** 会把工作区的分支推送到 `origin`，第一次推送时会设置 upstream。如果分支落后，Orca 不会静默强制推送。

当你重写了历史（rebase、amend、squash），而远端只有你本地提交的旧副本时，Source Control 面板会把 **Force push with lease** 作为一个明确的独立动作提供——绝不会作为普通 Push 的回退。该标签会显示将被替换的提交数量和 upstream 分支名，让你确切知道会发生什么变化。强制推送使用 `--force-with-lease`，所以如果本地对远端的视图已过期，推送会中止，而不是覆盖别人的提交。

## 打开托管审查

分支推送之后，用 Source Control 面板的托管审查动作创建拉取请求或合并请求。提交前确认基础分支、标题、描述和草稿状态。Bitbucket Cloud 可以从同一个编辑器创建拉取请求；它没有草稿 PR，所以 Draft 会被隐藏。对 GitHub 来说，当选中的基础分支已经有打开的 PR 时，你可以 **Stack this PR above #N**——参见 [堆叠拉取请求](github.md#堆叠拉取请求)。

在已经推送过的分支上，**Create PR** 会先运行配置的生成智能体来起草标题和描述，然后再提交，而不是发送占位标题和空正文。即使智能体返回了不同的草稿状态，你之前选择的 Draft 也会被保留。

如果 Orca 在 Create PR 流程中需要执行一次后续提交，而那次提交失败——钩子拒绝，或工作树处于无法提交的状态——对话框会显示带钩子输出和下一步按钮的详细失败摘要，而不是把你丢回面板且不给上下文。用摘要里的 **Fix with AI** 把失败交给智能体，或自己解决后重新运行。

当你希望 Orca 根据分支 diff 和提交起草标题、描述和草稿状态时，在创建审查对话框里使用 **Generate pull request details with AI**。生成的文案力求简短、ELI5 风格的问题 / 解决方案分段，并给出关联 issue 的指引（附加 GitHub issue 时 `Fixes` 还是 `Refs`）。Orca 会保留你选择的基础分支、拒绝空描述，并给出清晰的错误让你重试，而不是交付一个空正文。创建审查前请先检查这些字段。当 OMP 是选定的动作智能体时，Source Control AI 可以通过 OMP 运行这些生成动作。

## 按仓库的 AI 动作配方

**Generate with AI**、**Generate pull request details with AI**、**Fix with AI** 和 **Resolve with AI** 都是 Source Control AI 动作——每一个都由一份**动作配方**支撑，配方决定 Orca 在你触发该动作时运行哪个智能体、什么 CLI 参数和什么提示词模板。在 [Settings → Git & Source Control](../settings.md) → **Action recipes** 下编辑它们，可以是你的全局默认值，也可以限定在当前仓库。对于提交信息、拉取请求详情、分支名和聊天名，在动作卡片里选择智能体、**Model** 和 **Effort**，然后保存。提交信息的模型是其他文本动作的默认值，除非它们自己指定了。已有的 Arguments 继续有效；当选择器替换了可识别的模型或 effort 参数时，Orca 会在保存时移除那个参数。

模板可以包含诸如 `{basePrompt}`、`{branch}`、`{stagedFiles}`、`{stagedPatch}` 这样的变量，提交信息还支持 **`{linkedIssue}`**；PR 详情还支持 `{baseBranch}`、`{currentTitle}`、`{currentBody}`、`{commitSummary}`、`{changedFiles}` 和 `{patch}`。

`{linkedIssue}` 会展开为工作区关联的 **GitHub issue 编号**，没有关联时展开为空（包括纯 Linear / GitLab 工作区）。请使用说明性的措辞——裸的 `Fixes #{linkedIssue}` 在未关联时会变成 `Fixes #`。

当某个仓库为某个动作有自己的配方时，修改全局默认值不会影响它——设置面板会显示一条 **Repository overrides** 说明，列出哪些仓库有差异以及它们覆盖了什么（智能体、CLI 参数或命令模板），并带一个 **Review** 链接跳到该仓库的设置，方便你更新或移除覆盖。

## Amend

修订是显式的——**Commit → Amend**。Orca 不会修订已经推送过的提交，除非你确认。

## 源码管理面板

侧边栏的 **Source Control** 面板让你不必离开当前视图就能执行同样的动作：暂存和丢弃文件、编写提交信息，以及一键运行 **Commit**、**Push**、**Pull** 或 **Sync**。路径即使包含非 ASCII 字符也会以 UTF-8 呈现。即使改动文件列表被截断，**Stage all** 也会暂存每一处改动，因为宿主会解析完整的路径集合。

顶部的分支行显示当前分支（或 detached HEAD），以及 **Create PR** 或已有的 PR 链接。当分支有可用的合并基点时，状态行会显示相对于该分叉点的总增删行数（一次范围 diff，而不是已暂存 / 未暂存区域的加总）。当宿主提供细分时，悬停这些行数总计可以看到 **Code breakdown**：**Source**、**Tests** 和 **Generated**（仅在非零时显示）——这只是路径启发式判断，不是内容分析。

在 Source Control 中点击分支名可以就地切换或创建分支。文件夹工作区也有 Source Control，每个关联仓库一张卡片。

从改动文件头部或其 **More** 菜单打开 **Graph**，可以浏览本地和远程分支、标签、提交和改动文件。对某个提交，你可以检出、cherry-pick 或还原它。

用改动文件头部的按钮在 **View as tree** 和 **View as list** 之间切换。右键改动文件可以 **Copy Path** / **Copy Relative Path**（相对于工作区根目录）。

面板底部的主按钮会随状态变化，让下一个有用动作始终只差一次点击：有未暂存改动时是 **Stage Files**，然后是 **Commit**，然后根据分支相对 upstream 的位置是 **Push** / **Pull** / **Sync**。

当合并、rebase、cherry-pick 或还原暂停时，分支行会显示该操作及其下一个可用动作。启用 AI 动作时，用 **Resolve** 把冲突交给智能体，或自己审查冲突。就绪后使用 **Continue**；如果某一步失败，该行可能会提供 **Retry**。要停止该操作，打开它的 **⋯** 菜单并选择 **Abort** 两次以确认。

## 下一步

- [托管审查、issue 与 Actions](github.md) —— 连接拥有该审查的 provider。
- [标注 AI diff](annotate-ai-diff.md) —— 提交前留下行内笔记。
