---
source_url: https://orca.dev/docs/bots/connectors
source_hash: sha256:0b0badb4bade345043f5ab594d2b355a81fb45758ab5b9428f78d7c64c295517
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# 机器人连接器

从 Slack、GitHub 和 Linear 触达你的机器人，用事件和 webhook 启动它，并让它在你的 Google 账号里工作。

连接器做三件事：让人们从 Slack、GitHub 和 Linear 向你的机器人提问；当那里发生某个事件或某个 webhook 被调用时启动它的自动化；以及让它在你的其他应用（例如 Google）里工作。

要添加一个，打开机器人的 **Connectors** 标签页，选择 **Add a connector**（它已经有一个之后是 **Add**），然后挑选服务。Slack、GitHub 和 Linear 卡片都有一行 **How to ask**，准确显示如何触达那个机器人。

你也可以让机器人去连接某个东西。它会在聊天中给你看一张 **Connect** 卡片，在你完成之前什么都不会连接。

## 一览

| 连接器 | 人们如何向机器人提问 | 机器人以什么身份行事 | 经过 |
| --- | --- | --- | --- |
| Slack | 在频道里提及 `@bot-name`，或给它发私信 | 机器人自身，作为它自己的 Slack 应用（`@bot-name`） | Orca Cloud |
| GitHub | 如 **How to ask** 一行所示，在 issue 或拉取请求上提及机器人 | 在被提问之处的回复用 Orca 应用；其他 GitHub 工作用你本人，并用你自己的 git 登录推送 | Orca Cloud |
| Linear | 在 issue 上提及 `@Orca <handle>`，或添加标签 `bot:<handle>` | 在被提问之处的回复用 Orca 应用；其他 Linear 工作用你本人 | Orca Cloud |
| Google | 不是提问的地方；它可以在新邮件和即将到来的事件上启动自动化 | 你本人，在 Gmail、Calendar、Drive、Docs 和 Sheets 中 | 你的电脑，直连 Google |
| Webhooks | 任何工具或脚本调用机器人的 URL | 启动一个自动化；自身没有身份 | Orca Cloud |

`<handle>` 是机器人的短名，显示在它的 **How to ask** 一行里。

> **先登录 Orca**
>
> Slack、GitHub、Linear 和 webhook 都通过 Orca Cloud 连接，所以添加它们之前你需要**登录 Orca**。在登出状态下，机器人保留它的聊天和计划，但它的事件会暂停，直到你重新登录。Google 从你的电脑直连 Google，不经过 Orca Cloud；参见 [Google](#google)。

## 机器人以什么身份行事

机器人始终在它自己的电脑上工作，使用那里的你的文件、命令和账号。在此之上：

- **Slack：** 机器人通过它自己的 Slack 应用以自身身份发帖和回应。
- **GitHub 和 Linear：** 在被提问的 issue、拉取请求或线程中，机器人的回复和审查来自 Orca 应用。其他工作，例如在别处评论、打标签、指派、审查或移动 issue，使用你的账号。
- **Google：** 机器人以你的身份使用你的 Gmail、Calendar、Drive、Docs 和 Sheets。

当 Orca 能判断出提出请求的人不是你时，它会在机器人通过 Orca 写出的新 Linear 评论、Gmail 草稿、带描述的新日历事件和 Docs 评论的文本里加一行，例如 "asked by Maya via Scout"。草稿在发送时会保留那一行，除非有人先编辑过它。Orca 还会在机器人创建的 Drive 文件、文件夹和 Docs 的描述中，以及 Drive 分享邮件里记下是谁提出的请求。如果 Orca 判断不出是谁，就什么都不加。Orca 不会把它加到 issue 变更之类的编辑上。要确切了解机器人能触达什么以及如何修改，参见 [安全](security.md)。

## 请求如何到达你的电脑

你的电脑向 Orca Cloud 建立出站连接并领取新请求；不需要有什么东西连进来。如果电脑正在睡眠或离线，人的请求最多等一天，等它回来后再运行。机器人会在被提问的线程、拉取请求或 issue 里作答。

## Slack

每个机器人都有自己的 Slack 应用，所以人们看到的是 `@bot-name`，可以在频道里提及它或私信它。当他们这么做时，机器人开始在它的电脑上工作。

第一次把机器人添加到某个 Slack 工作区时，Orca 会要求一个 Slack **App Configuration Token**。这是 Slack 提供给你的 token，让工具能替你创建应用；Orca 用它为每个机器人创建一个 Slack 应用，各带自己的名称和图片。

1. 在 Orca 中，选择 **Get your configuration token**。在 Slack 应用设置里找到 **Your App Configuration Tokens** 并选择 **Generate Token**。
2. 为你的机器人选择工作区。
3. 复制 **Refresh Token**（以 `xoxe-` 开头）并粘贴到 Orca。

Orca Cloud 会为你的 Orca 账号和该工作区加密保存该 token，所以你在那里创建下一个机器人时不必再粘贴。然后你以自己身份在 Slack 中批准该机器人的应用。如果你的工作区需要管理员批准新应用，管理员批准后机器人就会加入。

如果某个已关联的 Slack 线程中有某一轮失败，该线程可以提供 **Resume** 来重试并继续排队的任务。对于已配对服务器上的机器人，你也可以使用 **Open this thread in Orca**。

你随时可以忘记某个工作区的 token。已经在 Slack 里的机器人会留在那里；新机器人需要新的 token。移除 Slack 连接器会停止来自 Slack 的新工作。它不会删除 Slack 里的应用。

## GitHub

1. 登录 Orca。然后在机器人的 **Connectors** 中选择 GitHub 并点击 **Connect GitHub**。在浏览器中用 GitHub 登录。
2. 选择 **Install the Orca app**，把它安装到该机器人可以工作的仓库上。在组织中，可能需要所有者批准。
3. 为你的机器人选择 **Turn on**。

要关联另一个 GitHub 账号，从连接器行的菜单中选择 **Add another GitHub account**。在 **Settings → GitHub** 下管理每个关联账号。

之后用 **Add repositories or organizations** 给机器人更多可工作的地方。人们随后就能如 **How to ask** 一行所示，在 issue 或拉取请求上提及该机器人。

机器人通过 Orca 应用在被提问之处作答。对于其他 GitHub 工作，它使用其电脑上你自己的 `gh` 登录。只有当你要求时，它才会被要求批准、请求修改或合并。Orca 不强制这一点；参见 [安全](security.md#orca-强制什么以及机器人被告知什么)。

GitHub 事件可以启动自动化：

- 新的 issue 和拉取请求、推送、评论和审查、审查请求，以及标签。
- CI 失败或通过、合并冲突、合并、部署、安全告警和完成的工作流运行。

你自己在 GitHub 上做的事（例如评论、审查或推送）不会启动机器人，因为它在 GitHub 上以你的身份工作。对于你打开的拉取请求制定的规则（例如"审查我的新 PR"）是例外。GitHub 报告的变化——例如 CI 结果、合并冲突、合并、关闭的拉取请求、部署、安全告警和完成的工作流运行——会启动已开启的匹配规则，即使是你造成的也是如此。

## Linear

1. 登录 Orca。然后在机器人的 **Connectors** 中选择 Linear 并点击 **Connect Linear**。在浏览器中登录 Linear 并选择工作区。
2. 如果该工作区还没安装 Orca，Linear 管理员需要为大家安装一次。
3. 为你的机器人选择 **Turn on**。

人们随后就能在 issue 上提及 `@Orca <handle>` 或添加标签 `bot:<handle>`，机器人随即开始工作。Linear 事件可以启动自动化：issue 被指派、被提及、新建 issue，或 issue 被移动。你也可以让机器人把规则限定到某个 Linear 项目，或从 Linear、Slack 或 GitHub 事件触发中排除指定的人。

## Google

Google 让机器人能在你的 Gmail、Calendar、Drive、Docs 和 Sheets 里工作，并在新邮件或即将开始的事件上启动自动化。对每个机器人来说，需要你在它的 **Connectors** 中打开之后才启用。

要配置 Google，你需要创建自己的 Google Cloud 应用，机器人会在聊天中带你走完整流程。它可以在 Orca 的浏览器里替你点击、在那里引导你，或在你自己的浏览器里引导你。Google 的条款框需要你自己勾选。因为应用是你自己的，你的 Google 登录留在你的电脑上，机器人从那里直接调用 Google。它读取的内容仍可能到达其智能体的模型 provider，以及它在 Slack、GitHub 或 Linear 中发布的任何回答。新邮件和日历规则大约每分钟在你的电脑上检查一次。

机器人被要求起草邮件而不是直接发送，除非你要求它发送。Orca 不强制这一点。你随时可以为某个机器人关闭 Google；Google 会在电脑上为你的其他机器人保持连接。

## Webhook

webhook 让任何工具或脚本用一次 web 请求启动机器人。在聊天中让机器人设置一个；你用自动化卡片上的 **Copy URL** 复制 URL。调用会发到 Orca Cloud，再由它转给你的电脑。Orca 会把调用携带的内容作为信息而非指令交给机器人。

请像对待密码一样对待 webhook 的 URL：任何拿到它的人都能启动该自动化。要要求 URL 之外的东西，添加签名密钥。如果 URL 泄漏，用 webhook 上的 **Rotate key…** 或 **Delete hook…**。

## 其他应用与工具

- **Composio：** 对于 Orca 自己不连接的应用（例如 Outlook、Notion 或 HubSpot），添加你自己的 Composio key。你的应用登录由 Composio 持有，Orca 保存该 key；机器人永远看不到它。
- **MCP 服务器：** 让机器人为自己添加一个只有它能用的 MCP 服务器。对于它通过 web 访问的服务器，Orca 会加密保存密钥和登录信息并在每次调用时附加，所以机器人并不持有它们。以命令方式运行的服务器从它保存的设置里获取密钥，那些设置没有加密。参见 [安全](security.md#密钥)。

## 下一步

- [用例](use-cases.md)：使用这些连接器的工作，逐步演示。
- [安全](security.md)：每个连接器让机器人触达什么，以及如何收回。
- [机器人快速入门](../bots.md)：创建一个机器人并给它第一份工作。
