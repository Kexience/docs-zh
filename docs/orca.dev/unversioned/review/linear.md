---
source_url: https://orca.dev/docs/review/linear
source_hash: sha256:2d5d3103c793ecb23eea5928bdc02de04aa10f46b457198e23ac933a06e2ac08
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# Linear 条目抽屉

Linear 与托管审查 provider 并列出现在任务抽屉中。浏览、创建、更新 Linear issue 并把它们关联到工作区——方式与关联 GitHub issue 相同。

## 配置

1. 打开 [Settings → Integrations → Linear](../settings.md)。
2. 粘贴来自 [Linear → Settings → API](https://linear.app/settings/api) 的个人 API token。
3. 选择你想查看的团队。

## 使用 Linear

- 任务抽屉在一个合并视图中显示 GitHub 和 Linear 的 issue。
- 在 Linear 任务视图中使用 **Has Workspace** 模式，只列出已经关联到本地工作区或文件夹工作区的 issue。带关联工作区的行会打开该工作区；需要第二份检出时，你仍可以从同一个 issue 新建一个。
- 从 Linear issue 创建工作区会打开交互式工作区编辑器（与 GitHub 条目相同的路径），所以 issue 命令自动化、SSH 和文件夹工作区都适用。Orca 会预填名称并附加 issue ID。当 Linear 为该 issue 提供分支名时，Orca 会把它用作工作区分支（与 Linear 建议的命名一致），而不只是把标题转成 slug。issue 详情菜单可以 **Copy suggested branch name**。
- 创建之后，在工作区卡片上打开 **Edit Worktree Details**，用带 **Linear** 芯片的 **Issue** 字段（或粘贴 Linear URL）来关联或更换 issue，而无需重新创建工作区。GitHub 和 Linear 共用这一个字段——保存新链接会替换之前的 provider 链接。
- 打开 issue 详情视图可以更新状态、指派人、优先级、标签和估算等字段。优先级会用 Linear 自己的优先级图标渲染，让抽屉与你在 Linear 里看到的一致。
- 当你从 Linear issue 启动智能体时，Orca 会把 issue 描述、评论和子 issue 中嵌入的内联图片和媒体放进提示词上下文，这样智能体就能看到原型图或 bug 复现，而你不必手动粘贴截图。issue 描述中的私有 Linear 图片也会在抽屉里加载，而不是显示为破图。
- **New Linear issue** 和 **New Linear project** 会在你意外关闭对话框时保留标题 / 描述（以及项目名称、摘要和简介）——按 Escape、Cancel、点击外部或关闭。在同一个应用会话中重新打开对话框时文本会恢复；草稿在成功创建后清空，且不会跨应用重启保留。团队 / 项目选择器仍使用它们通常的打开时默认值。
- 长列表通过 **Load more** 动作分页——当某个项目的 issue 超过初始抽屉容量时很有用。
- 布局选择会跨重启保留：列表还是看板、分组方式、排序方式、可见列和属性筛选。属性筛选按 **Linear 工作区**分别存储，所以切换工作区不会套用另一个工作区的筛选分面。
- Orca 会按仓库记住你上次使用的任务来源（GitHub、Linear 或 Jira）。

> Linear 状态同步（创建工作区时把 issue 移到 "In Progress"）是按团队选择加入的。

## 智能体与 CLI

智能体可以通过 `orca linear`（以及 `orca-linear` 技能）读写 Linear。该接口包含 MCP 兼容的创建 / 更新和列表筛选（`save-issue`、`list-issues`、关联项的添加 / 移除），以及 `--activity` 和 `--full` 之类的 issue 上下文参数。参见 [CLI 参考 → Linear](../cli/reference.md#linear)。

## 下一步

- [托管审查、issue 与 Actions](github.md) —— 任务进行中之后，把代码审查状态接到工作区上。
- [从 Orca 提交与推送](commit-push.md) —— 不离开 Orca 就交付分支。
