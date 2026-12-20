---
source_url: https://opencode.ai/docs/console/members/
source_hash: sha256:54831f23f9f45452fdca3ec9e2bc49b5217662cede1750b8b296b3dd70be2185
translated_at: 2026-12-13T10:35:32+08:00
translation_version: 3
---

# 成员

所有者和管理员可以在 **Settings › Members** 中管理人员。打开某个成员即可查看其用量和预算策略。

## 邀请成员

1. 打开 **Settings › Members**，点击 **Invite Members**。
2. 添加一个或多个邮箱地址。用空格、逗号或分号分隔，也可以直接粘贴列表。
3. 点击 **Send invitations**。

每个人会收到一封标题为 **Join Acme Inc. on OpenCode** 的邮件，其中包含 **Join workspace** 按钮。

邀请在 7 天后过期。所有人加入时都是 **Member**；加入后可以[更改其角色](../../README.md#change-a-role)。

<Callout>
  在 [OpenCode Go](../go/index.md) 和 Go Plus 上，你邀请的人使用免费模型或工作区余额。若要让每个人都拥有自己的 Go 限额，请升级到 Go Teams（每位成员每月 $20，从一位成员起算）。每位加入的成员都从加入当月起每月收取 $20。
</Callout>

成员也可以通过以下方式自动加入：

- [SSO](../sso/index.md#automatic-membership)会在用户首次登录时，将已验证邮箱域名下的人员加入。
- [目录同步](../scim/index.md)会按照你在身份提供商中的分配来添加和移除人员。

## 接受邀请

被邀请者必须使用收到邀请的邮箱地址登录。有两种接受方式：

- 点击邀请邮件中的 **Join workspace**，然后登录或创建账户。
- 登录 Console，打开工作区菜单，在 **Pending invitations** 下点击 **Join**。

如果他们已使用其他账户登录，Console 会要求他们使用受邀邮箱 **Sign out and continue**。

## 管理待处理的邀请

待处理的邀请会在 Members 表格中显示为 **Pending · Expires** 加日期，或显示为 **Expired**。

| 操作 | 方式                                                                                       |
| ------ | ----------------------------------------------------------------------------------------- |
| 重发 | **⋯ › Resend invitation**。发送一个有效期为 7 天的新链接；旧链接将停止工作。 |
| 撤销 | **⋯ › Remove...**。链接立即停止工作。                                    |

## 更改角色

打开成员所在行的角色菜单，选择 **Member**、**Admin** 或 **Owner**。

你只能授予不高于自己角色的权限，并且工作区始终至少保留一位所有者。请参阅
[角色](../workspaces/index.md#roles)。

## 移除成员

1. 在成员所在行点击 **⋯ › Remove...**。
2. 通过 **Remove member** 确认。

访问权限会立即撤销，之后你可以再次邀请他们。他们过去的用量仍会保留在工作区的报告中。

移除成员还会撤销其在工作区中创建的 API 密钥，包括服务账户密钥。服务账户本身会保留，其他人创建的密钥仍可继续使用。请参阅[撤销](../build/api/index.md#revocation)。

## 成员详情

点击某个成员即可查看其月度预算、使用的模型和客户端、用量图表以及请求日志。你可以在这里设置其[预算](../budgets/index.md#member-budgets)，并将其用量导出为 CSV。
