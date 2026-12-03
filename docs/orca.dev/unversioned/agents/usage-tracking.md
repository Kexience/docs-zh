---
source_url: https://orca.dev/docs/agents/usage-tracking
source_hash: sha256:ec0490f42a1820723a451bab0c37e4141f1a4183bd391e769c7db989448c1446
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# 用量与速率限制跟踪

Orca 会跟踪 Claude Code、Codex、Muse Code、Gemini、OpenCode、Kimi Code、MiniMax、Cursor、ZCode 和 GLM Coding Plan 的用量，并在状态栏中呈现，让你在智能体被卡住之前就知道自己离速率限制还有多远。

## 显示的内容

- 当前账号套餐下的当前用量。
- 5 小时、每日、每周以及 Claude Fable 每周窗口的重置倒计时（适用时）。
- 超过限制 80% 时的警告芯片。
- provider 会上报余额时显示其积分余额——Claude 用量积分、OpenCode Zen 余额和 Codex 积分——与用量限制并列显示。不上报余额的 provider 会显示为不可用，而不是零。

## 工作原理

数据来源取决于 provider。Orca 会尽可能读取本地智能体状态，包括 Muse Code 的本地会话日志；Muse 的用量是本地 token 计账，不包含价格估算。OpenCode Go 的用量来自它的 console API，需要在 **Settings → Accounts** 下提供完整的 `opencode.ai` Cookie 请求头，包括 `__Host-console_session`。只有 `auth` cookie 时能找到工作区，但取不到 Go 用量。其他 provider 可能需要在 Settings 中做各自的账号配置。

对于 Cursor，Orca 读取你电脑上现有的 Cursor 登录，并在状态栏、Usage 弹层和 **Settings → Accounts → Cursor** 中显示套餐的月度用量。它不会替你登录；如果保存的会话过期了，请运行 `cursor-agent login`。用量请求被拒绝会显示为用量获取失败，而不是登录过期。

Antigravity 的用量查询默认关闭。要显示其用量，在 Usage 弹层中选择 **Turn on**，或在 **Settings → Accounts → Antigravity** 下启用 **Show Antigravity usage**，然后确认提示。从外部应用查询用量并非官方支持；即使关闭用量表，Antigravity 在 Orca 中依然可用。你也可以从用量菜单或 Settings 再次关闭它。该选择作用于运行 Antigravity 的那台主机。

对于 ZCode，**Coding Plan** 配额会与它从磁盘记录中读取的会话历史一起出现。

你还可以在 **Settings → Accounts → GLM Coding Plan** 下直接关联一个 GLM Coding Plan：选择套餐站点（Z.AI 或智谱 BigModel）并保存套餐 API key。无需 ZCode CLI 登录，且保存的 key 优先于 ZCode CLI 登录。该套餐会像其他 provider 一样出现在用量名册中。

## 多账号计账

状态栏永远反映**活动**账号。其他已配置的账号可以在账号切换器中看到各自的用量。

## 用量名册

点击状态栏的用量区段打开 **Usage** 弹层。它会列出每个被跟踪的 provider（图标 · 名称 · 套餐 · 最近重置 · 各窗口进度条），并按限制最紧的排在最前。用头部的刷新控件重新读取本地用量状态。

在窄窗口中，状态栏会隐藏迷你进度条和标签以保持一行，然后每个 provider 只显示一个百分比。如果空间仍然紧张，一些 provider 芯片会变成 **+N** 芯片。点击它即可在 **Usage** 弹层里看到所有 provider。用量达到或超过 80% 的 provider 最后才会被折叠。当 provider 上报余额时，会显示在该 provider 的限制旁边；在窄版的 **Compact** 区段中，达到套餐上限的 provider 会露出它可用的余额。

- **Detailed** —— 每个窗口都显示完整进度条、标签和百分比
- **Compact** —— 每个 provider 只显示最紧的那个窗口

在 [Settings → Appearance](../settings.md) 下，可以选择这些数字按 **% used** 还是 **% remaining** 显示。

没有实时数字的行会显示简短状态：**Loading usage…**、**not signed in**、**Usage unavailable**、**No usage data**，或某个 provider 特有的错误。Claude 和 Codex 的行可以下钻到账号切换；**Manage accounts** 会打开 Settings。

### 移动端

在伴侣 App 中，打开宿主机的 **Accounts** 界面即可看到同样的切换器 / 用量读数。当 Codex 赚到了**速率限制重置**积分时，可以在该界面消费一个（参见 [移动端伴侣](../mobile.md)）。

## 估算成本（Stats）

Stats 明细可能会为已知模型家族显示**估算成本**，包括 Claude Opus 5.5、Fable 5.1 以及 Codex GPT-5.6 和 GPT-6 Astra、Sol、Luna。Orca 使用本地价格表，而不是 provider 的实时账单。**• inferred pricing** 标记的是 Orca 推断出来的模型估算。标记为 **• excludes unpriced models** 的 Codex 成本表示这些模型未计入估算；Overview 也会标记这只是部分总额。权威支出请以 provider 控制台为准。
