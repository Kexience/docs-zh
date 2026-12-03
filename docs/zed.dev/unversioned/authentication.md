---
source_url: https://zed.dev/docs/authentication
source_hash: sha256:454cca4fa0192a06975fcb8a8c0711bb4eb42a24606207a8f0bfaed56c7a9a8a
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 使用 Zed 进行认证

登录 Zed 并非必需。你无需登录就能使用代码编辑器中你预期的大多数功能。下面介绍少数确实需要登录的功能，以及如何登录。

## 哪些功能需要登录？

1. 所有实时[协作功能](collaboration/overview.md)。
2. [由 LLM 驱动的功能](ai/overview.md)，如果你使用 Zed 作为 LLM 模型的提供方。要在不登录的情况下使用 AI，你可以[自带并配置自己的 API 密钥](ai/use-api-access.md)。

## 登录

Zed 使用 GitHub 的 OAuth 流程对用户进行认证，只要求 `read:user` 这一 GitHub 权限范围，它授予对你 GitHub 个人资料信息的只读访问。

1. 打开 Zed，点击窗口右上角的 `Sign In` 按钮，或从命令面板运行 <code class="hljs">client: sign in</code> 命令（macOS 上为 `cmd-shift-p`，Windows/Linux 上为 `ctrl-shift-p`）。
2. 你的默认浏览器会打开 Zed 登录页面。
3. 在提示时用你的 GitHub 账户进行认证。
4. 认证成功后，浏览器会显示确认信息，你也会自动登录到 Zed。

**注意**：如果你位于企业防火墙之后，请确保允许连接到 `zed.dev` 和 `collab.zed.dev`。

## 退出登录

要退出 Zed 登录，你可以使用以下任一方式：

- 点击右上角的个人资料图标，并从下拉菜单中选择 `Sign Out`。
- 打开命令面板并运行 <code class="hljs">client: sign out</code> 命令。

## 电子邮件地址 {#email}

你的 Zed 账户电子邮件地址是 GitHub OAuth 提供的地址。如果你有公开的电子邮件地址，则会使用它，否则会使用你的 GitHub 主电子邮件地址。你在 GitHub 上更改电子邮件地址后，可以通过[登录 zed.dev](https://zed.dev/sign_in) 同步到你的 Zed 账户。

账单使用 Stripe，它在开始订阅时会使用你 Zed 账户的电子邮件地址。目前更改 Zed 账户电子邮件地址不会更新 Stripe 中使用的电子邮件地址。关于如何更改该电子邮件地址，见[更新账单信息](account/billing.md#updating-billing-info)。

## 在界面中隐藏 Sign In 按钮

如果未使用登录功能，可以通过 `show_sign_in` 设置属性把它从界面中隐藏。
更多细节见[视觉自定义页面](./visual-customization.md)。
