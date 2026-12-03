---
source_url: https://orca.dev/docs/bots/use-cases
source_hash: sha256:b599efeb6def84d9ce9ead9e043a54cebb06c82cf3bba0cd16e44091433d6f5f
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# 机器人用例

今天就能交给机器人的八份工作：你在哪提问、它做什么、回来什么，以及你在哪里接手。

下面的每个演练都是机器人今天就能做的工作，基于 Orca 随附的模板或连接器。每一个都遵循同样的形状：你提问（在 Slack、Linear、GitHub、它的聊天里，或按计划），机器人在你的电脑上工作，它回到你提问之处汇报，并在应当由人决定的地方等你。

示例使用一个叫 Scout 的演示机器人、一个演示仓库 `acme/web` 和一个 Slack 频道 `#eng`。请替换成你自己的。

跳到某份工作：

- [修复有人在 Slack 里报告的 bug](#修复有人在-slack-里报告的-bug)
- [分诊新的 Linear issue](#分诊新的-linear-issue)
- [观察 CI 并修复失败的检查](#观察-ci-并修复失败的检查)
- [按计划做工作日站会](#按计划做工作日站会)
- [应邀审查拉取请求](#应邀审查拉取请求)
- [起草发布说明](#起草发布说明)
- [让文档与代码保持同步](#让文档与代码保持同步)
- [响应 webhook](#响应-webhook)
- [更多模板](#更多模板)

![Orca 窗口与演示机器人 Scout。聊天显示一个新的 Linear bug、它启动的两个工作进程，以及它关联的一个拉取请求。右侧面板显示该 bug 作为 Needs you 下的第 41 项，询问是把修复放在 flag 后面还是直接给所有人。](https://orca.dev/docs/bots/use-cases-hero.webp)

Scout 接下一个 Linear bug，复现了它，让一个工作进程在它自己的工作区里修复，现在询问如何发布。演示数据。[完整尺寸](https://orca.dev/docs/bots/use-cases-hero.webp)

## 开始之前

- 一个按 [机器人快速入门](../bots.md) 配置好的机器人。用 **+** → **New bot** → **Browse templates** 从模板开始，或从零开始并在第一次聊天中描述这份工作。
- 每份工作点名的连接器，从机器人的 **Connectors** 标签页添加。参见 [连接器](connectors.md)。
- 模板的计划初始是关闭的。在你告诉它使用哪个仓库或频道之后，从机器人的面板中打开它们。

## 修复有人在 Slack 里报告的 bug

**从以下开始：** **Bug investigation** 模板，连接 GitHub，再加 Slack 让人们能在那里提问。

- **提问。** 在 `#eng` 里，Maya 写道："@scout checkout breaks on Safari, can you look?"
- **机器人做什么。** 它在一个新的 git 工作区里启动一个工作进程，复现该 bug 并记下步骤，然后找出问题从哪里开始。在写修复之前它会询问。你同意之后，一个工作进程修复它、跑测试，并用你的 git 登录开一个拉取请求。
- **回来什么。** Slack 线程里的一条回复：原因、测试结果和拉取请求。
- **你在哪里接手。** "Start a fix?" 这个问题会等在 **Needs you** 下。拉取请求上来之后，像审查其他 PR 一样审查它。想更仔细地看，就从 Orca 侧边栏中机器人下面打开工作进程：你会落在它的工作区里，带着编辑器、终端和浏览器。

![左：Scout 的 Home 聊天与三个工作进程，各在自己的分支上，两个已完成、一个在运行。右：#eng 里的一条 Slack 线程，Maya 就 Safari checkout bug 问 Scout，Scout 回复说修复在 acme/web#1287，后面跟着一个 Open this thread in Orca 链接。](https://orca.dev/docs/bots/open-in-orca.webp)

工作进程在它们自己的工作区里运行。Slack 线程会链接回 Orca 中的同一个对话。演示数据。[完整尺寸](https://orca.dev/docs/bots/open-in-orca.webp)

在 Slack 中，到线程里找 **Open this thread in Orca** 链接。它会在 Orca 中打开同一个对话。

## 分诊新的 Linear issue

**从以下开始：** 一个连接了 Linear 的机器人。这个没有模板；在聊天中描述它。

- **提问。** 在机器人的聊天中："When a new issue is filed for the ENG team in Linear, check it has steps to reproduce, look for duplicates, and suggest a label and an owner. Ask me before you close anything."
- **机器人做什么。** 它会设置一个在 Linear 新 issue 事件上启动的自动化。对每个新 issue，它读取描述、寻找可能的重复项，并以你的身份做你允许它做的修改。
- **回来什么。** 机器人的聊天中每个 issue 一行短句：它发现了什么、改了什么。
- **你在哪里接手。** 你说过应该先问的事情（例如关闭重复项）会等在 **Needs you** 下。人们也可以交给它单个 issue。在 Linear 中提及要经过 Orca 应用，所以他们要在 issue 上写 `@Orca scout`（不是 `@scout`），或添加标签 `bot:scout`。

## 观察 CI 并修复失败的检查

**从以下开始：** **CI failures** 模板，连接 GitHub。

- **提问。** 由模板设置："When a check fails, say whether it's flaky or real." 在聊天中补充："If it's real, ask me before you start a fix."
- **机器人做什么。** 当你选的某个仓库里有检查失败时，它读取失败信息、解释它，并说明看起来是偶发还是真问题。它维护一份偶发检查列表，并在每周一上午 9 点发布。
- **回来什么。** 机器人聊天中的解释。
- **你在哪里接手。** 对于真问题，它会在 **Needs you** 下询问是否启动一个修复工作进程。说好，修复会作为拉取请求回来给你审查。

## 按计划做工作日站会

**从以下开始：** **Daily standup notes** 模板，连接 GitHub 和 Linear，如果想让它发到 Slack 也连上 Slack。

- **提问。** 由模板设置：工作日上午 9 点。在机器人的面板中打开该计划。要分享出去，在聊天中补充："Also post it in #standup."
- **机器人做什么。** 它查看你的工作区、拉取请求和 issue，写下你和你的智能体昨天做了什么、接下来做什么。
- **回来什么。** 笔记出现在机器人的聊天中；如果你要求，也会以机器人自己的 Slack 应用身份发到 `#standup`。
- **你在哪里接手。** 在聊天中纠正它弄错的地方。它把学到的东西存进记忆，所以第二天的笔记从那里开始。

计划只在机器人的电脑醒着时运行。参见 [把它放到计划里](../bots.md#把它放到计划里)。

## 应邀审查拉取请求

**从以下开始：** **Pull request review** 模板，连接 GitHub。

- **提问。** 由模板设置：当有人在你选的仓库中请你在某个拉取请求上审查时。
- **机器人做什么。** 它审查该拉取请求，列出有风险的改动和缺失的测试，并给出文件和行号。
- **回来什么。** 机器人聊天中的发现，例如："#4121: the retry counter is never reset, so a second outage stops retries."
- **你在哪里接手。** 在你同意之前，它不会在 GitHub 上评论。告诉它要发布哪些发现，它会以你的身份发布。它的规则要求只有在你要求时才批准、请求修改或合并；参见 [Orca 强制什么](security.md#orca-强制什么以及机器人被告知什么)。

## 起草发布说明

**从以下开始：** **Release notes** 模板，连接 GitHub。

- **提问。** 在机器人的聊天中："Draft the notes for 4.12." 如果连了 Slack，你也可以在频道里问："@scout draft the notes for 4.12."
- **机器人做什么。** 它读取上次发布以来合并的拉取请求，并面向用户写三组说明：新增、修复、变更。
- **回来什么。** 草稿出现在你提问的线程或聊天中。
- **你在哪里接手。** 在聊天中修改措辞。读起来对了，就让它开一个拉取请求把说明加进你的 changelog，或把它们复制到你发布的地方。

## 让文档与代码保持同步

**从以下开始：** **Docs upkeep** 模板，连接 GitHub。

- **提问。** 由模板设置：每周三上午 10 点，针对你选的仓库。
- **机器人做什么。** 它把最近合并的拉取请求与你的文档对照，列出不再匹配的页面，并指出现在错误的行。
- **回来什么。** 机器人聊天中的列表。
- **你在哪里接手。** 挑选要修哪些页面。一个工作进程在它自己的工作区里更新它们，并开一个拉取请求给你审查。

## 响应 webhook

**从以下开始：** **Deploy watch** 模板，连接 GitHub 以便读取每次部署发布的拉取请求。任何能发送 web 请求的工具都能以同样的方式启动机器人。

- **提问。** 在机器人的聊天中："Set up a webhook for our deploys." 用自动化卡片上的 **Copy URL** 复制地址并粘贴到你的部署工具里。如果该工具支持，添加签名密钥。
- **机器人做什么。** 每次工具调用时，它根据发布的拉取请求总结这次部署，并标出失败的部署。Orca 把调用携带的内容作为信息而非指令交给它。
- **回来什么。** 每次部署后机器人聊天中的一份摘要。
- **你在哪里接手。** 对任何看起来不对的地方提问。如果 URL 泄漏，用 webhook 上的 **Rotate key…**。参见 [Webhook](connectors.md#webhook)。

> **先汇报，再行动**
>
> 大多数模板会汇报它发现了什么，并在改动任何东西之前先询问。你可以在聊天中放宽机器人自行执行的权限。它的询问会等在 **Needs you** 下直到你回答。想了解 Orca 强制什么、而什么只是告知机器人，请读 [安全](security.md)。

## 更多模板

Orca 随附 24 个模板。除了上面那些，还有：

| 模板 | 它做什么 | 何时汇报 |
| --- | --- | --- |
| Bug report intake | 为 Slack 频道中发布的每个 bug 起草带复现步骤的 Linear issue，并在你批准后提交 | 当有 bug 被报告时 |
| GitHub issue triage | 为每个新 issue 建议标签和重复项，并列出缺失的细节 | 当 issue 被打开时 |
| Support triage | 列出你所选 Slack 频道中未回答的问题，并注明哪些已有 Linear issue | 工作日，9:00 到 17:00 每 2 小时 |
| Feedback digest | 把 Slack 中的反馈按主题归组，附引用和计数 | 每周一上午 9 点 |
| Backlog cleanup | 列出陈旧 issue、可能的重复项和无主的 issue | 每月 1 日 |
| Dependency updates | 列出过时和有漏洞的包，最紧急的在前；你同意后每组一个拉取请求 | 每周一上午 9 点 |
| Security check | 检查合并的改动中是否有泄漏的密钥、注入、缺失的鉴权和不安全的默认值 | 每周一上午 9 点，以及有拉取请求合并时 |
| Release readiness | 维护一份简短清单：失败的检查、等待审查的拉取请求、未解决的阻塞 | 工作日上午 |
| Incident notes | 在事故频道里维护时间线，然后起草一份无责的书面复盘 | 事故期间与之后 |
| On-call handoff | 总结一周的告警和事故，并列出未完成的后续事项 | 每周五下午 4 点 |
| Replies you owe | 找出 Slack 和 Linear 中问你但没回复的问题，以及你说过要做的事 | 每天下午 4 点 |
| Email digest | 列出需要你回复的邮件；从不发送邮件 | 工作日上午 9 点和下午 2 点 |
| Meeting prep | 列出某场会议相关的 issue、拉取请求和文档 | 每场会议前 15 分钟 |
| Project briefing | 写下发生了什么、卡在哪里、需要什么决策 | 每周五下午 3 点 |
| Spec drafting | 把一条 Slack 线程或文档变成一页规格 | 当你要时 |
| Unreviewed agent work | 列出已完成但尚无审查或拉取请求的智能体工作 | 工作日上午 9 点 |
| Workspace cleanup | 列出已完成或废弃的工作区；只移除你挑选的那些 | 每周五下午 4 点 |

## 写你自己的

好的第一次提问会点名四件事：

1. **何时：** 一个计划（"每个工作日上午 9 点"）、一个事件（"当 acme/web 里有检查失败时"），或就是"现在"。
2. **做什么：** 用一句话说清一份工作。
3. **在哪里汇报：** 机器人的聊天、某个 Slack 频道，或它被提问的 issue / 拉取请求。
4. **什么需要你：** 它在行动前应该先询问什么。

例如："When a pull request is opened in acme/web, check it has a test for each fix. Tell me in #eng which ones don't. Don't comment on GitHub."

## 下一步

- [机器人快速入门](../bots.md)：创建一个机器人并给它第一份工作。
- [连接器](connectors.md)：连接 Slack、GitHub、Linear、Google 和 webhook。
- [安全](security.md)：机器人能触达什么，以及谁能向它提问。
