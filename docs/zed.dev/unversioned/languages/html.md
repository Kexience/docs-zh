---
source_url: https://zed.dev/docs/languages/html
source_hash: sha256:86985affcc62cd2d254432882ad97209162dcb2931a31209eca80b9d24d2ccd7
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# HTML

HTML 支持可通过 [HTML 扩展](https://github.com/zed-industries/zed/tree/main/extensions/html)获得。

- Tree-sitter：[tree-sitter/tree-sitter-html](https://github.com/tree-sitter/tree-sitter-html)
- 语言服务器：[microsoft/vscode-html-languageservice](https://github.com/microsoft/vscode-html-languageservice)

该扩展会自动安装，但如果你不想使用它，可以把以下内容添加到你的设置中：

```json 
{
  "auto_install_extensions": {
    "html": false
  }
}
```

## 格式化

默认情况下 Zed 使用 [Prettier](https://prettier.io/) 格式化 HTML。

在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）中的 Languages > HTML 下配置格式化，或添加到你的设置文件：

```json 
  "languages": {
    "HTML": {
      "format_on_save": "off",
    }
  }
```

你仍然可以用 <kbd class="keybinding">cmd-shift-i&#124;ctrl-shift-i</kbd> 手动触发格式化，或打开[命令面板](../command-palette.md)（<kbd class="keybinding">cmd-shift-p&#124;ctrl-shift-p</kbd>）并选择 "Format Document"。

### LSP 格式化

要使用 `vscode-html-language-server` 语言服务器的自动格式化而不是 Prettier，请在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）中的 Languages > HTML 下配置格式化器，或添加到你的设置文件：

```json 
  "languages": {
    "HTML": {
      "formatter": "language_server",
    }
  }
```

你可以通过 Zed 的 `settings.json` 为 `vscode-html-language-server` 自定义各种[格式化选项](https://code.visualstudio.com/docs/languages/html#_formatting)：

```json 
  "lsp": {
    "vscode-html-language-server": {
      "settings": {
        "html": {
          "format": {
            // Indent under <html> and <head> (default: false)
            "indentInnerHtml": true,
            // Disable formatting inside <svg> or <script>
            "contentUnformatted": "svg,script",
            // Add an extra newline before <div> and <p>
            "extraLiners": "div,p"
          }
        }
      }
    }
  }
```

## 在 HTML 中使用 Tailwind CSS 语言服务器

要在 HTML 文件中获得 [Tailwind CSS 语言服务器](https://github.com/tailwindlabs/tailwindcss-intellisense/tree/HEAD/packages/tailwindcss-language-server#readme)的全部功能（自动补全、lint 等），你需要配置该语言服务器，让它知道去哪里查找 CSS 类，方法是把以下内容添加到你的 `settings.json`：

```json 
{
  "lsp": {
    "tailwindcss-language-server": {
      "settings": {
        "experimental": {
          "classRegex": ["class=\"([^\"]*)\""]
        }
      }
    }
  }
}
```

有了这些设置，你就能在 HTML 的 `class` 属性中获得 [Tailwind CSS](./tailwindcss.md) 类的补全。示例：

```html
<div class="flex items-center <completion here>">
  <p class="text-lg font-bold <completion here>">Hello World</p>
</div>
```

## 另请参见

- [CSS](./css.md)
- [JavaScript](./javascript.md)
- [TypeScript](./typescript.md)
