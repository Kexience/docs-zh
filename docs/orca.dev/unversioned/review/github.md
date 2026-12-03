---
source_url: https://orca.dev/docs/review/github
source_hash: sha256:7a0822958805e2331b7fefa50a5ee555c6d04bd74509ed71cdd4efbdbb98daa9
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# 托管审查、issue 与 Actions

托管代码审查是工作区的一等公民。Orca 把工作区与其拉取请求或合并请求关联起来，就地呈现审查状态，并让你不必离开应用就能分诊 issue。

![GitHub 集成——不离开工作区就能查看打开的 PR、观察检查、分诊 issue。](https://orca.dev/whats-new/posters/orca-github.jpg)

GitHub 集成——不离开工作区就能查看打开的 PR、观察检查、分诊 issue。

## 连接 provider

在 [Settings → Integrations](../settings.md) 下连接你的仓库所用的 provider。GitHub 的 Actions 与 issue 支持最深入；GitLab 合并请求和 issue 使用同一套工作区审查流程。

Bitbucket Cloud 可在同一面板内就地连接——用 **Email & API token** 或 **Access token** 点 **Connect**。Orca 会先验证凭据再保存，并且可以从 Source Control 创建拉取请求。Bitbucket Cloud 没有草稿 PR，所以编辑器会隐藏 Draft 开关。`ORCA_BITBUCKET_*` 环境变量仍然优先于已保存的凭据。Azure DevOps 和 Gitea 的拉取请求会与 GitHub、GitLab、Bitbucket 一起出现在工作区侧边栏和 Checks 面板中——创建工作区的流程会在推送前检查它们是否有远程冲突。

## 审查

- 工作区推送之后，从 Source Control 面板打开托管审查——创建前确认基础分支、标题、描述和草稿状态。
- 在你创建或打开托管审查时，Source Control 会在分支上下文行中保持当前分支可见，所以 Create PR 动作永远不会替换分支标签。
- 已关联的审查会带状态出现在侧边栏，让你判断分支仍打开、已合并还是已关闭。
- 当 Orca 有已关联 PR / MR 的 URL 时，分支上下文行会显示一个紧凑的 **Open review page in browser** 链接——一键跳到 GitHub、GitLab、Bitbucket、Azure DevOps 或 Gitea 上的审查，而不必打开内部 PR 视图。
- 从已关联的审查或 issue 的更多操作菜单中，选择 **Open in Orca browser**，即可在当前工作区的浏览器标签页中打开它的 URL，而不用离开终端或任务视图。
- 对于 GitHub 拉取请求，用侧边栏的 PR 动作菜单可以复制审查链接、关闭审查，或在确认状态变更后重新打开。
- 对于草稿状态的 GitHub 拉取请求和 GitLab 合并请求，用侧边栏动作 **Mark ready for review** 或 **Close**。GitLab 的动作会移除其 Draft / WIP 状态；审查仍是草稿时，合并和自动合并仍不可用。
- 对于已关联的 GitLab 合并请求，打开 Checks 侧边栏中的审查链接菜单，可以 **Unlink MR** 或 **Link another MR**。
- 在 SSH 工作区中，GitLab 合并请求和 issue 动作会通过工作区宿主的 `GITLAB_HOST` 路由，所以写入会到达正确的服务器。
- GitHub 的检查、审查和评论会在 PR 标签页中就地打开；GitLab 合并请求和 issue 在同一个审查界面中打开。
- 在 GitHub PR 页面上，标签页下方的状态条显示审查状态和可用的下一步动作。Files 工具栏控制文件树、统一或分栏布局、空白字符、自动换行和折叠文件。把文件标记为 **Viewed** 后，GitHub 确认变更就会折叠它。**Review** 会在 GitHub 上打开该 PR 的 Files 页面去提交审查。
- 对于 GitLab pipeline，**Checks** 侧面板包含 bridge 和子 pipeline 任务（不只是顶层任务）。展开某个任务时，如果可用会加载该任务的 trace（日志）——与 GitHub 检查详情打开的位置相同——所以失败的任务不会变成"无内联详情"的死胡同。
- 在 Checks 面板中，你可以回复审查线程里的任何评论，而不只是根评论。
- GitHub PR 会话评论和行内审查线程评论都有一个与 GitHub 八种表情一致的反应选择器（👍 👎 😄 😕 ❤️ 🎉 🚀 👀）。已有的反应芯片是开关。GitLab 评论保持不变。
- 分组的 PR 评论区块按最新优先排序，所以一条新回复会把它的线程顶到最前。Timeline 标签页仍按最旧优先。
- 当某个 GitHub 拉取请求有失败的检查时，从 PR 视图用 **Fix broken checks** 把失败的检查名和链接交给智能体。

### 自动合并

对于打开的 GitHub PR，PR 视图的合并按钮提供 **Enable auto-merge**，让 GitHub 在其要求（检查、必需审查）通过后自动合并分支。合并方式跟随仓库默认值，是 **Squash and merge**、**Create merge commit** 或 **Rebase and merge** 之一——仓库不允许的方式不会显示。用同一个控件里的 **Disable auto-merge** 可以取消待处理的自动合并。当基础分支使用 GitHub 的合并队列时，同一个控件显示 **Merge when ready**，并改为把 PR 加入队列。对于 GitHub 报告为草稿、已关闭、有冲突或不稳定的 PR，以及不允许自动合并的仓库，该控件会被隐藏——这些情况下你只会看到手动合并动作。

### 堆叠拉取请求

当你创建的 GitHub 拉取请求所选基础分支已有打开的 PR 时，编辑器会提供 **Stack this PR above #N**。勾选它会创建一个 GitHub Stack（或扩展父 PR 已有的 stack），并把提交标签改为 **Create PR in stack**（或 **Create draft PR in stack** / **Push & Create PR in stack**）。一小段预览会显示父 PR 和新分支。该选项仅限 GitHub，且只在执行宿主支持堆叠创建时出现。GitLab 合并请求和 Bitbucket 拉取请求仍然是单个 PR 创建。

当 GitHub 把某个拉取请求登记为 **stack** 的一部分时，PR 侧边栏会显示一个可折叠的 **Stack #N** 图：你在 stack 中的位置、stack 大小以及 stack 的基础分支。展开它可以看到有序的各层及其状态（打开、草稿、检查挂起 / 失败、需要审查、冲突、已合并、已关闭）。点击某一层即可在 Orca 中打开那个 PR。

支持 stack 的合并会把单个 PR 的合并标签替换为 **Merge through #N · M PRs**（当仓库使用合并队列时是 **Queue through #N · M PRs**）。该动作覆盖当前 PR 以及 stack 中位于它下面的每一个 PR。当 stack 元数据完整时，确认框会列出所包含的编号。原子性的 stack 合并是失败即全败——只要有一层无法合并，就都不合并。没有 GitHub 登记 stack 元数据的普通依赖 PR 链仍走正常的单 PR 合并流程。GitLab 合并请求不受影响。

## Issue

issue 抽屉让你在 Orca 内浏览、筛选和编辑 GitHub 与 GitLab issue。从 GitHub issue 或 PR 创建工作区会打开交互式工作区编辑器（而不是静默的后台创建），这样 issue 命令自动化、SSH 目标和文件夹工作区都与其他创建路径表现一致。编辑器会预填任务名并关联该 issue，让审查始终挂在任务上。

对于 GitHub issue，详情对话框有一个 **Activity** 分区，把评论与时间线事件交错呈现——指派、提及、交叉引用、状态变化和项目列移动——让你不必离开 Orca 就能看到完整历史。

用工作区侧边栏中的关联 issue 菜单可以在不打开抽屉的情况下复制 issue 链接。

对于 GitLab 仓库，抽屉列出所选项目的打开 issue，并可以把列表收窄到指派给你的 issue。

## Actions

失败的 GitHub Actions 检查会在工作区上显示为红色芯片。点进去可以就地看到失败任务的日志。

## Tasks

Orca 在 **Tasks** 侧边栏条目下提供完整的 GitHub Projects 视图——跨仓库浏览项目卡片、按来源仓库筛选、查看草稿拉取请求状态，并从任何卡片创建工作区。看板式项目视图会渲染成可以拖动卡片的 kanban，放下时会把卡片的状态字段写回项目；表格和其他项目视图保持它们的列表布局。

## 故障排查

如果 PR 状态、检查或 Tasks 刷新失败——速率限制、`gh` 认证、权限或网络——参见 **[GitHub 错误排查](../github-errors.md)**。

## 下一步

- [从 Orca 提交与推送](commit-push.md) —— 暂存改动、推送分支，然后创建托管审查。
- [Linear 条目抽屉](linear.md) —— 当任务来源在你的 git provider 之外时使用 Linear。
- [GitHub 错误排查](../github-errors.md) —— 速率限制、认证和 `gh` 失败。
