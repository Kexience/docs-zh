---
source_url: https://opencode.ai/docs/console/scim/
source_hash: sha256:7896e3ab6ea9c3e08efea510866bf631660a234612b1c7c395e76c9a26321cd6
translated_at: 2026-12-20T10:22:50+08:00
translation_version: 2
---

# 目录同步

目录同步（SCIM 2.0）会在你于身份提供商中给某人分配工作区时把他加入工作区，并在你取消分配时移除其访问权。角色始终在 Console 中管理。

```text
https://opencode.ai/console/scim/v2
```

## 开始之前

- 为工作区设置 [SSO](../sso/index.md)。
- [验证](../sso/index.md#verify-email-domains)你的成员用来登录的每一个邮箱域名。目录同步只添加已验证域名下的人；其他人请从 [Members](../members/index.md) 邀请。

## 创建 token

只有工作区所有者可以设置目录同步，或创建和吊销其 token。

1. 打开 **Settings › Identity**，点击 **Set up directory sync**。
2. 复制 **SCIM base URL** 和 token。token 只显示一次，请存放在密钥管理器中。

你的身份提供商会在每次请求时携带这个 token。

```text
Authorization: Bearer <token>
```

## 连接你的身份提供商

### Okta

1. 添加 **SCIM 2.0 Test App (Header Auth)** 应用。
2. 设置 base URL，并在 **API Token** 中输入 `Bearer ` 加 token。
3. 启用 **Create Users**、**Update User Attributes** 和 **Deactivate Users**。保持 **Import Groups** 和密码同步关闭。

### Microsoft Entra ID

1. 在你的企业应用中打开 **Provisioning**，把模式设为 **Automatic**。
2. 把 base URL 填入 **Tenant URL**，把 token 填入 **Secret Token**。
3. 分配用户和组，然后启动 provisioning。

### 其他提供商

使用带请求头 token 认证的 SCIM 2.0 应用，指向该 base URL。Console 支持 `/Users` 和 `/Groups` 端点。

先分配一个测试账号。在第一次请求之后，**Directory sync** 会显示 **Connected to your identity provider**。

## 同步内容

| 在你的身份提供商中 | 在 Console 中                                                              |
| ------------------ | -------------------------------------------------------------------------- |
| 分配一个人         | 以 **Member** 身份加入。已有成员保持其角色。                               |
| 更新姓名           | 更新个人资料。                                                             |
| 取消分配或停用     | 显示为 **Deactivated**。访问被暂停，个人 API key 被吊销。              |
| 重新分配           | 恢复访问。已吊销的 key 保持吊销。                                          |
| 删除               | 从工作区移除。其账号和其他工作区不受影响。                                 |

- 只有当工作区已验证当前域名和新域名时，目录同步才会更改成员的登录邮箱。更改后会结束其现有会话。仅修改 `userName` 不会改变登录邮箱。
- 最后一位活跃的所有者不能被停用或删除。
- Go 和 Go Plus 允许免费新增成员。在 [Go Teams](../go/index.md) 上，如果成员的席位尚未付费，添加或重新激活成员可能会产生费用。

## 组

推送组以便为其成员打标签，例如使用 Okta 的 **Push Groups** 或 Entra 的组分配。先分配人员，再推送他们的组。

```text
Platform Admins  →  platform-admins
```

拥有者和管理员可以打开 **Settings › Identity**，通过 **Directory groups** 选择每个目录组同步到哪个工作区组。
多个目录组可以同步到同一个工作区组。打开 **Team › Groups** 可管理适用于其成员的规则。

## 轮换 token

1. 点击 **New token**，把它安装到你的身份提供商。
2. 等到新 token 显示出最后使用时间。
3. 吊销旧 token。

吊销 token 会停止后续更新，但不会改变现有成员。删除 SSO 连接会吊销所有 token。

## SSO 与目录同步

创建 SCIM token 会暂停[通过 SSO 自动添加成员](../sso/index.md#automatic-membership)。只有当所有 token 都被吊销且工作区中不再有 SCIM 用户时才会恢复。已停用的用户也计入其中。
