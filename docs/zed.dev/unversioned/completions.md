---
source_url: https://zed.dev/docs/completions
source_hash: sha256:45964b16c9fb3daa3d3e30d7d4431295f4e889c53e539c660df3bac77f0b0925
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 补全

Zed 支持两种补全来源：

1. “代码补全”，由 Zed 自动安装的语言服务器（LSP）或通过 [Zed 语言扩展](languages.md)提供。
2. “编辑预测”，由 Zed 自有的 Zeta 模型或外部提供方（如 [GitHub Copilot](ai/edit-prediction.md#github-copilot)）提供。

## 语言服务器代码补全 {#code-completions}

当有合适的语言服务器可用时，Zed 会为当前文件中的变量名、函数和其他符号提供补全。你可以把以下内容加入 Zed 的 `settings.json` 文件来禁用它们：

```json 
"show_completions_on_input": false
```

你可以用 `ctrl-space` 手动触发补全，或从命令面板触发 `editor::ShowCompletions` 操作。

> 注意：在 Zed 中使用 `ctrl-space` 需要禁用 macOS 的全局快捷键。
> 打开 **System Settings** > **Keyboard** > **Keyboard Shortcut**s >
> **Input Sources** 并取消勾选 **Select the previous input source**。

更多信息见：

- [配置支持的语言](./configuring-languages.md)
- [Zed 支持的语言列表](./languages.md)

## 编辑预测 {#edit-predictions}

Zed 内置支持一次预测多处编辑，[通过 Zeta](https://huggingface.co/zed-industries/zeta) 实现——Zed 的开源、开放数据模型。
编辑预测会在你输入时出现，大多数情况下按 `tab` 即可接受。

有关如何设置和配置 Zed 编辑预测的更多信息，见[编辑预测文档](ai/edit-prediction.md)。
