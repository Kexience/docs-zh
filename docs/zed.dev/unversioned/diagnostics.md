---
source_url: https://zed.dev/docs/diagnostics
source_hash: sha256:60bdfb44994eb92f38dd4d49b581965173e4783ffbda1f9169d03b628750cc2c
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 诊断

Zed 从语言服务器获取诊断，并同时支持 LSP 的 push 和 pull 两种变体，因此与所有现有语言服务器兼容。

# 常规诊断

默认情况下，Zed 会把所有诊断以带下划线的文本形式显示在编辑器与滚动条中。

编辑器诊断可以通过以下

```json 
"diagnostics_max_severity": null
```

编辑器设置进行过滤（可选值：`"off"`、`"error"`、`"warning"`、`"info"`、`"hint"`、`null`（默认，所有诊断））。

滚动条上的诊断通过以下

```json 
"scrollbar": {
  "diagnostics": "all",
}
```

配置进行设置（可选值：`"none"`、`"error"`、`"warning"`、`"information"`、`"all"`（默认））

将鼠标悬停在诊断上可显示工具提示，其中包含完整的、渲染后的诊断消息。
或者，可以用 `editor::GoToDiagnostic` 和 `editor::GoToPreviousDiagnostic` 在编辑器中的诊断之间导航，并为当前活动的诊断显示一个弹出层。

# 行内诊断（Error lens）

Zed 支持把诊断显示为代码右侧的透镜（lens）。
此功能默认禁用，但可以通过编辑器菜单临时开启（或关闭），或用以下配置永久开启：

```json 
"diagnostics": {
  "inline": {
    "enabled": true,
    "max_severity": null, // same values as the `diagnostics_max_severity` from the editor settings
  }
}
```

# 其他 UI 位置

## 项目面板

[项目面板](./project-panel.md)可以根据文件中诊断的严重程度为其条目着色。

要配置，使用

```json 
"project_panel": {
  "show_diagnostics": "all",
}
```

配置（可选值：`"off"`、`"errors"`、`"all"`（默认））

## 编辑器标签页

与项目面板类似，编辑器标签页可以用以下

```json 
"tabs": {
  "show_diagnostics": "off",
}
```

配置着色（可选值：`"off"`（默认）、`"errors"`、`"all"`）
