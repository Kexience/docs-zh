---
source_url: https://orca.dev/docs/review/jira
source_hash: sha256:e76155a648c778e05416bdd21d4f2bd48b2cdd8793b86fb8da9a9e6759e5500a
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# Jira 条目抽屉

浏览、编辑 Jira Cloud 或自托管 Server / Data Center 的 issue，并把它们关联到工作区——方式与关联 Linear 或 GitHub 条目完全相同。

Jira 与 GitHub、Linear 并列出现在任务抽屉中。浏览 Jira issue、更新它们，并从任意 issue 创建工作区，全程不必离开 Orca。

## 连接一个 Jira 站点

1. 打开 **Tasks** 侧边栏条目，在来源选择器中选择 **Jira**——Jira 默认与 GitHub、Linear 并列，即使尚未保存任何凭据也如此。
2. 点击 **Connect Jira**。会出现 **Connect Jira site** 对话框。
3. 选择 **Cloud** 或 **Self-hosted (Server / Data Center)**。

**Cloud**

- **Jira Cloud site URL** —— 例如 `https://example.atlassian.net`。
- **Atlassian email** —— 你 Atlassian 账号上的地址。
- **Atlassian API token** —— 在 [id.atlassian.com → Security → API tokens](https://id.atlassian.com/manage-profile/security/api-tokens) 创建一个。

**Self-hosted**

- **Jira base URL** —— 你的 Server / DC 基础地址（如果 Jira 不在 `/` 下，要包含路径）。
- 认证方式：
  - **Personal access token** —— Bearer PAT（现代 Server / DC 上推荐）。
  - **Username and password** —— 用于不支持 PAT 的较旧实例的 Basic 认证。

1. 点击 **Connect**。Orca 会验证凭据并加载你的站点。

你可以连接多个 Atlassian 站点。连接站点之后，Tasks 头部会出现站点选择器；选择 **All sites** 可以把多个站点的 issue 合并显示。

如果你完全不用 Jira，可以通过 [Settings → Tasks](../settings.md) 把它从来源选择器中隐藏。

## 使用 Jira

- 每个来源启用后，任务抽屉会在一个统一列表中显示 GitHub、Linear 和 Jira 的 issue。
- 搜索框接受普通词语，而不仅是 JQL。不含 JQL 操作符的输入会搜索 issue 文本（支持部分词匹配），而像 `ABC-1` 这样形如 issue key 的输入会先精确查找该 issue，再回退到文本搜索。如果 Jira 以 400 拒绝看起来像 JQL 的查询，Orca 会改为显示文本匹配，并把 Jira 的原因收在 **Details** 后面。
- 打开 issue 可以在侧边抽屉中看到完整描述、评论和元数据。可就地编辑状态（通过可用的流转）、优先级、指派人和自定义字段。
- 用抽屉的评论编辑器添加评论。
- **New Jira issue** 会在你意外关闭对话框时保留标题和描述——按 Escape、Cancel、点击外部或关闭。在同一个应用会话中重新打开对话框时文本会恢复；草稿在成功创建后清空，且不会跨应用重启保留。issue 类型和其他选择器仍使用它们通常的打开时默认值。
- 同一个对话框让你提前设置指派人——**Automatic**（项目默认）、**me**，或搜索任意可指派的用户。只有当 Jira 的创建界面接受指派人时才会出现该选择器，并且限定在所选项目和站点。
- 从 Jira issue 创建工作区会预填任务名并把工作区关联到该 issue，让审查和 issue 保持绑定。
- 在 **Create workspace** 对话框中，你也可以把 Jira issue URL（`https://…/browse/ABC-123`）粘贴到名称字段，或把字段切换为 **Jira** 搜索并按文本挑选一个 issue。Orca 会填入工作区名、关联该 issue，并在工作区卡片上显示 key + 摘要以及 **View on Jira**。粘贴支持多站点：当多个已连接站点的地址与该 URL 的来源匹配时，Orca 会询问使用哪个站点；都不匹配时，它会提示该站点尚未连接。
- Orca 会按仓库记住你上次使用的任务来源，所以由 Jira 驱动的仓库下次打开时默认是 Jira。

> **凭据存放在哪里**
>
> 你的 Atlassian API token 或自托管凭据通过操作系统钥匙串加密并保存在本地——只用于调用你配置的 Jira 站点。如果你不再使用 Orca，请在 Atlassian 账号设置中吊销 token。

## 下一步

- [Linear 条目抽屉](linear.md) —— 针对 Linear 的相同流程。
- [托管审查、issue 与 Actions](github.md) —— Jira issue 进行中之后，把工作区交给托管审查。
- [从 Orca 提交与推送](commit-push.md) —— 不离开 Orca 就交付分支。
