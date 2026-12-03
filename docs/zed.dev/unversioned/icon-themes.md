---
source_url: https://zed.dev/docs/icon-themes
source_hash: sha256:284d0f8186a62fbf9661eba9455568d3e273659985a1a3e36946c87cf12c74c2
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 图标主题

Zed 自带一款内置图标主题，更多图标主题以扩展形式提供。

## 选择图标主题

通过图标主题选择器查看已安装的图标主题并预览它们；你可以从命令面板用 <code class="hljs">icon theme selector: toggle</code> 打开它。

在图标主题列表中上下移动会实时切换图标主题，按回车会把它保存到你的设置文件中。

## 安装更多图标主题

更多图标主题可在扩展页面获取，你可以通过命令面板的 <code class="hljs">zed: extensions</code> 或 [Zed 网站](https://zed.dev/extensions?filter=icon-themes)访问。

## 配置图标主题

你选择的图标主题会保存在设置文件中。
你可以从命令面板用 <code class="hljs">zed: open settings file</code> 打开设置文件（绑定到 <kbd class="keybinding">cmd-alt-,&#124;ctrl-alt-,</kbd>）。

与主题一样，Zed 允许为浅色和深色模式配置不同的图标主题。
你可以把 mode 设为 `"light"` 或 `"dark"`，以忽略当前系统模式。

```json 
{
  "icon_theme": {
    "mode": "system",
    "light": "Light Icon Theme",
    "dark": "Dark Icon Theme"
  }
}
```

## 图标主题开发

参见：[开发 Zed 图标主题](extensions/icon-themes.md)
