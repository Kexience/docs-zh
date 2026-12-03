---
source_url: https://zed.dev/docs/troubleshooting
source_hash: sha256:df5986ce84445d9b53a329e039e867d1182899e6c990161f3f2d20e7d4e90251
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 故障排查

本指南介绍 Zed 的常见故障排查技巧。
有时你可以借助这些信息自行定位并解决问题。
另一些时候，故障排查意味着收集正确的信息（日志、性能剖析或复现步骤），以帮助我们诊断并修复问题。

> **注意**：要打开[命令面板](./command-palette.md)，在 macOS 上使用 `cmd-shift-p`，在 Windows / Linux 上使用 `ctrl-shift-p`。

## 获取 Zed 与系统信息

在报告问题或寻求帮助时，了解你的 Zed 版本和系统规格会很有用。你可以通过命令面板中的以下操作获取这些信息：

- <code class="hljs">zed: about</code>：查看你的 Zed 版本号
- <code class="hljs">zed: copy system specs into clipboard</code>：将 Zed 版本号、操作系统版本与硬件规格复制到剪贴板
- <code class="hljs">zed: copy installed extensions into clipboard</code>：将已安装扩展及其版本列表复制到剪贴板

## Zed 日志

排查 Zed 中任何问题时，Zed 日志往往是一个不错的入手点，它可能包含出错的线索。
你可以通过命令面板运行 <code class="hljs">zed: open log</code> 操作来查看最近 1000 行日志。
如果你想查看完整文件，可以通过命令面板的 <code class="hljs">zed: reveal log in file manager</code> 在操作系统的原生文件管理器中显示它。

Zed 日志在各自操作系统中的位置如下：

- macOS：`~/Library/Logs/Zed/Zed.log`
- Windows：`C:\Users\YOU\AppData\Local\Zed\logs\Zed.log`
- Linux：`~/.local/share/zed/logs/Zed.log` 或 `$XDG_DATA_HOME`

> **注意：** 某些情况下，实时监控日志会很有用，例如[开发 Zed 扩展](extensions/developing-extensions.md)时。
> 示例：`tail -f ~/Library/Logs/Zed/Zed.log`

日志可能包含足够的上下文，帮你自行调试问题；你也可能在其中找到特定错误，在提交 [GitHub issue](https://github.com/zed-industries/zed/issues/new/choose)或在我们的 [Discord 服务器](https://zed.dev/community-links#forums-and-discussions)与 Zed 团队交流时很有用。

## 性能问题（性能剖析）

如果你在 Zed 中遇到性能问题（卡顿、挂起或整体无响应），在 issue 中附上性能剖析结果将有助于我们定位卡住的地方。

### macOS

Xcode Instruments（随你的 [Xcode](https://apps.apple.com/us/app/xcode/id497799835) 下载一起提供）是 macOS 上性能剖析的标准工具。

1. 在 Zed 运行的情况下，打开 Instruments
1. 选择 `Time Profiler` 作为剖析模板
   ![已选中 Time Profiler 的 Instruments 模板选择器](https://images.zed.dev/docs/troubleshooting/instruments-template-picker.webp)
1. 在 `Time Profiler` 配置中，将目标设为正在运行的 Zed 进程
1. 开始录制
   ![Time Profiler 配置，显示目标下拉菜单与录制按钮](https://images.zed.dev/docs/troubleshooting/instruments-target-and-record.webp)
1. 在 Zed 中执行导致性能问题的操作
1. 停止录制
   ![Instruments 中已完成的一次 Time Profiler 录制](https://images.zed.dev/docs/troubleshooting/instruments-recording.webp)
1. 保存 trace 文件
1. 将 trace 文件压缩为 zip 归档
1. 提交一个 [GitHub issue](https://github.com/zed-industries/zed/issues/new/choose)，并附上 trace 的 zip 文件

<!--### Windows-->

<!--### Linux-->

## 启动与工作区问题

Zed 会创建本地 SQLite 数据库来持久化与其工作区和你的项目相关的数据。这些数据库存储的内容包括：项目中打开的标签页和窗格、每个打开文件的滚动位置、你打开过的所有项目列表（用于最近项目模态选择器）等。你可以在以下位置找到并查看这些数据库：

- macOS：`~/Library/Application Support/Zed/db`
- Linux 与 FreeBSD：`~/.local/share/zed/db`（或在 `XDG_DATA_HOME` 或 `FLATPAK_XDG_DATA_HOME` 中）
- Windows：`%LOCALAPPDATA%\Zed\db`

这些数据库的命名约定为 `0-<zed_channel>` 形式：

- Stable：`0-stable`
- Preview：`0-preview`
- Nightly：`0-nightly`
- Dev：`0-dev`

虽然少见，但我们见过一些工作区数据库损坏导致 Zed 无法启动的情况。
如果你遇到启动问题，可以临时把数据库移出其位置，然后再次尝试启动 Zed，以测试问题是否与工作区相关。

> **注意**：移动工作区数据库会导致 Zed 创建一个全新的数据库。
> 你的最近项目、打开的标签页等都会被重置为“出厂”状态。

如果重新生成数据库后问题仍然存在，请[提交 issue](https://github.com/zed-industries/zed/issues/new/choose)。

## 语言服务器问题

如果你遇到语言服务器相关问题，例如诊断信息陈旧或跳转到定义有问题，通过命令面板的 <code class="hljs">editor: restart language server</code> 重启语言服务器通常可以解决。

## 智能体错误信息

### “Max tokens reached”

当智能体的响应超出模型的最大 token 限制时，你会看到此错误。发生这种情况的情形包括：

- 智能体生成了极长的响应
- 会话上下文加上响应超出了模型的容量
- 工具输出很大，占满了可用的 token 预算

**解决方法：**

1. 开始一个新会话以减小上下文大小
2. 在 AI 设置中使用 token 限制更大的模型
3. 把你的请求拆分为更小、更聚焦的任务
4. 使用会话控件清除工具输出或先前的消息

token 限制因模型而异——请查阅你的模型提供方的文档了解具体限制。
