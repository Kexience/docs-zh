---
source_url: https://zed.dev/docs/development/ui-checklist
source_hash: sha256:32de04e8da09c4c34294aaa0f36e5c64e518b3e2baf29a95868ba107f216f3c4
translated_at: 2026-12-03T16:14:15+08:00
translation_version: 1
---

# UI/UX 检查清单

当你的改动影响 UI 时，请使用此检查清单。

## 无障碍 / 人体工学 {#accessibility-ergonomics}

- 所有快捷键都按预期工作吗？
- 快捷键可被发现吗（工具提示、菜单、文档）？
- 不用鼠标也能使用吗（仅键盘导航）？
- 所有鼠标操作都能工作吗（拖拽、上下文菜单、调整大小、滚动）？
- 该功能在浅色和深色主题下都看起来很好吗？
- 悬停状态和焦点指示器是否清晰且一致？

## 响应性 {#responsiveness}

- UI 能否在以下情况下优雅地伸缩：
  - 窄窗格（例如并排的分屏视图）？
  - 矮窗格（例如 13" 显示屏的笔记本）？
  - 高 DPI / Retina 显示屏？
- 调整窗格或窗口大小时，UI 是否仍然可用且美观？
- 对话框或模态窗口是否保持居中并位于视口内？

## 平台一致性 {#platform-consistency}

- 该功能在 Windows、Linux 和 macOS 上都完全可用吗？
- 它是否遵循系统级设置（字体、缩放、输入法）？

## 性能 {#performance}

- 所有用户交互都必须有即时反馈。
  - 如果用户请求的操作很慢（例如 LLM 生成），应当有正在进行中的提示。
- 它能否处理大文件、大项目或高负载而不出现退化？
- 每一帧的耗时不得超过 8ms（120fps）

## 一致性 {#consistency}

- 它是否符合 Zed 的设计语言（间距、排版、图标）？
  - 请务必查看[图标设计指南](https://github.com/zed-industries/zed/blob/main/crates/icons/README.md)
- 术语、标签和语气是否与 Zed 的其余部分一致？
- 交互是否一致（例如标签页如何关闭、模态窗口如何消失、错误如何展示）？

## 国际化与文本 {#internationalization-text}

- 字符串是否简洁、清晰且无歧义？
- 我们是否避免了只有内部人士才懂的 Zed 行话？

## 用户路径与边界情况 {#user-paths-edge-cases}

- 顺畅通路（happy path）是什么样子？
- 不顺畅的通路（unhappy path）是什么样子？（错误、拒绝、非法状态）
- 它在离线与在线状态下分别如何工作？
- 它在未认证与已认证状态下分别如何工作？
- 如果数据缺失、损坏或延迟，它会如何表现？
- 错误消息是否可操作，并与 Zed 的语气一致？

## 可发现性与学习 {#discoverability-learning}

- 第一次使用的用户能在不看文档的情况下搞懂它吗？
- 是否有直观的方式来撤销/重做操作？
- 高级功能是否可被发现但又不打扰用户？
- 是否有从初学者到专家使用的路径（渐进式披露）？

准备拉取请求请参阅[贡献指南](https://github.com/zed-industries/zed/blob/main/CONTRIBUTING.md)。
