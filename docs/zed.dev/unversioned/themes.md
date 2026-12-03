---
source_url: https://zed.dev/docs/themes
source_hash: sha256:0e2513fad68eefac34914573a771e08c6207e6d252df317cf40f316242f77c69
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 主题

Zed 自带多款内置主题，更多主题以扩展形式提供。

## 选择主题

通过主题选择器查看已安装的主题并预览它们；你可以从命令面板用 <code class="hljs">theme selector: toggle</code> 操作打开它（绑定到 <kbd class="keybinding">cmd-k cmd-t&#124;ctrl-k ctrl-t</kbd>）。

在主题列表中上下移动会实时切换主题，按回车会把所选主题保存到你的设置文件中。

## 安装新主题

你可以在 Zed 的扩展商店中找到数百种不同的主题，通过命令面板的 <code class="hljs">zed: extensions</code> 或 [Zed 网站](https://zed.dev/extensions?filter=themes)即可访问。

许多流行主题已被移植到 Zed，如果你难以抉择，可以访问 [zed-themes.com](https://zed-themes.com)，这是一个第三方主题画廊，其中许多主题都有可见的预览。

## 打造你自己的主题

你可以使用 [Zed 的主题构建器](https://zed.dev/theme-builder)，基于已有主题设计你自己的自定义主题。

该工具让你可以微调并预览 Zed 应用中每个界面的外观。
之后你可以导出 JSON 以便[本地使用](./themes.md#local-themes)或[发布到 Zed 的扩展商店](extensions/themes.md)。

## 配置主题

你选择的主题会保存在设置文件中。
你可以从命令面板用 <code class="hljs">zed: open settings file</code> 打开设置文件（绑定到 <kbd class="keybinding">cmd-alt-,&#124;ctrl-alt-,</kbd>）。

默认情况下，Zed 维护两个主题：一个用于浅色模式，一个用于深色模式。
你可以把 mode 设为 `"dark"` 或 `"light"`，以忽略当前系统模式。

```json 
{
  "theme": {
    "mode": "system",
    "light": "One Light",
    "dark": "One Dark"
  }
}
```

### 用键盘切换主题模式

使用 <kbd class="keybinding">cmd-k cmd-shift-t&#124;ctrl-k ctrl-shift-t</kbd> 在当前主题的浅色和深色模式之间切换。

如果你的设置当前使用静态主题值，例如：

```json 
{
  "theme": "Any Theme"
}
```

第一次切换会把它转换为带默认主题的动态主题选择：

```json 
{
  "theme": {
    "mode": "system",
    "light": "One Light",
    "dark": "One Dark"
  }
}
```

第一次切换之后，你需要手动设置 `light` 和 `dark` 两个主题。

此后，切换只会更新 `theme.mode`。
如果 `light` 和 `dark` 是同一个主题，在你自己为 `light` 和 `dark` 设置不同的值之前，第一次切换可能不会产生可见的界面变化。

## 主题覆盖

要覆盖主题的特定属性，请使用 `theme_overrides` 设置。
该设置可用于配置针对特定主题的覆盖。

例如，如果你希望覆盖编辑器的背景色，并把注释和文档注释显示为斜体，请把以下内容添加到你的 `settings.json`：

```json 
{
  "theme_overrides": {
    "One Dark": {
      "editor.background": "#333",
      "syntax": {
        "comment": {
          "font_style": "italic"
        },
        "comment.doc": {
          "font_style": "italic"
        }
      },
      "accents": [
        "#ff0000",
        "#ff7f00",
        "#ffff00",
        "#00ff00",
        "#0000ff",
        "#8b00ff"
      ]
    }
  }
}
```

要查看捕获项（例如 `comment` 和 `comment.doc`）的完整列表，请参见[语言扩展：语法高亮](extensions/languages.md#syntax-highlighting)。

要查看可用主题属性的列表，请查看你所用主题的 JSON 文件。
例如，默认的 One Dark 和 One Light 主题见 [assets/themes/one/one.json](https://github.com/zed-industries/zed/blob/main/assets/themes/one/one.json)。

## 本地主题 {#local-themes}

把新主题放在 `~/.config/zed/themes` 目录（macOS 和 Linux）或 `%USERPROFILE%\AppData\Roaming\Zed\themes\`（Windows）中，即可在本地存储它们。

例如，要创建一个名为 `my-cool-theme` 的新主题，请在该目录中创建一个名为 `my-cool-theme.json` 的文件。
下次 Zed 加载时，它就会出现在主题选择器中。
