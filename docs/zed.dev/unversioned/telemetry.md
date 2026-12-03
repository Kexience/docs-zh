---
source_url: https://zed.dev/docs/telemetry
source_hash: sha256:e81a6f660bba35c6fdc2c9991ee36fcbf3dc017c62d381b82cec045a94a6b73d
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Zed 中的遥测

Zed 会收集匿名遥测数据，以了解使用模式并诊断问题。

遥测分为两类：

- **客户端**：使用指标和崩溃报告。你可以在设置中禁用它们。
- **服务端**：在使用 AI 或协作等托管服务时收集。这些功能需要它才能运作。

## 配置遥测设置

你对 Zed 发出的数据拥有完全控制权。
要开启或关闭部分或全部遥测类型，请打开设置（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）并搜索 "telemetry"，或把以下内容添加到你的设置文件：

```json 
"telemetry": {
    "diagnostics": false,
    "metrics": false
},
```

## 数据流

遥测数据每 5 分钟（或累积到 50 个事件时）从应用发送到我们的服务器，然后被路由到相应的服务。我们目前使用：

- [Sentry](https://sentry.io)：崩溃监控服务——存储诊断事件
- [Snowflake](https://snowflake.com)：数据仓库——同时存储诊断事件和指标事件
- [Hex](https://www.hex.tech)：仪表盘与数据探索——访问存储在 Snowflake 中的数据
- [Amplitude](https://www.amplitude.com)：仪表盘与数据探索——访问存储在 Snowflake 中的数据

## 遥测类型

### 诊断

崩溃报告由一个 [minidump](https://learn.microsoft.com/en-us/windows/win32/debug/minidump-files) 和调试元数据组成。报告会在崩溃后的下一次启动时发送，让 Zed 能够识别并修复问题，而无需你提交 bug 报告。

你可以在 [crates/crashes/src/crashes.rs](https://github.com/zed-industries/zed/blob/main/crates/crashes/src/crashes.rs) 中的 `CrashInfo` 结构体查看发送了哪些数据。另请参见：[调试崩溃](development/debugging-crashes.md)。

### 客户端指标

客户端遥测包括：

- 打开文件的文件扩展名
- 编辑器中使用的功能和工具
- 项目统计信息（例如文件数量）
- 在你的项目中检测到的框架

这些数据不包含你的代码或敏感的项目细节。事件通过 HTTPS 发送，并做了速率限制。

使用数据与一个随机遥测 ID 关联。如果你已通过身份验证，该 ID 可能会与你的邮箱关联，以便 Zed 分析长期模式并就反馈与你联系。

要审计 Zed 报告了哪些内容，请从命令面板运行 <code class="hljs">zed: open telemetry log</code>，或点击 `Help > View Telemetry Log`。

完整的事件类型列表，请参见 [telemetry_events.rs](https://github.com/zed-industries/zed/blob/main/crates/telemetry_events/src/telemetry_events.rs) 中的 `Event` 枚举。

### 服务端指标

使用 Zed 的托管服务时，我们会收集用于速率限制和账单的元数据（例如 token 用量）。Zed 不会存储你的提示词或代码，除非你明确分享反馈或选择加入编辑预测训练数据收集。

关于 AI 请求路径和选择性数据共享的细节，请参见 [AI 隐私](ai/privacy-and-security.md)与[反馈与训练数据](ai/ai-improvement.md)。

## Zed Business

Zed Business 的管理员可以在整个组织范围内强制执行不共享策略；成员无法选择加入[编辑预测训练数据共享](ai/ai-improvement.md#edit-predictions)或 [AI 反馈评分](ai/ai-improvement.md#ai-feedback-with-ratings)。请参见 Admin Controls 中的[数据共享](business/admin-controls.md#data-sharing)。

<!-- 待办：待遥测的组织级禁用控制上线后补上链接（目前计划在未来的版本中提供） -->

## 疑虑与问题

如果你对遥测有疑虑，可以[提交 issue](https://github.com/zed-industries/zed/issues/new/choose)或发邮件至 hi@zed.dev。
