---
source_url: https://zed.dev/docs/languages/tailwindcss
source_hash: sha256:3daf0d45f1943da5757e5187abf739940f4b37c46c4a31e6753ccf12d1c839ad
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Tailwind CSS

Zed 内置支持 Tailwind CSS 的自动补全、lint 和悬停预览。

- 语言服务器：[tailwindlabs/tailwindcss-intellisense](https://github.com/tailwindlabs/tailwindcss-intellisense)

在 Zed 中可配合 Tailwind CSS 使用的语言：

- [Astro](./astro.md#using-the-tailwind-css-language-server-with-astro)
- [CSS](./css.md)
- [ERB](./ruby.md#using-the-tailwind-css-language-server-with-ruby)
- [Gleam](./gleam.md#using-the-tailwind-css-language-server-with-gleam)
- [Go (Templ)](./go.md#using-the-tailwind-css-language-server-with-templ)
- [HEEx](./elixir.md#using-the-tailwind-css-language-server-with-heex-templates)
- [HTML](./html.md#using-the-tailwind-css-language-server-with-html)
- [TypeScript](./typescript.md#using-the-tailwind-css-language-server-with-typescript)
- [JavaScript](./javascript.md#using-the-tailwind-css-language-server-with-javascript)
- [PHP](./php.md#using-the-tailwind-css-language-server-with-php)
- [Svelte](./svelte.md#using-the-tailwind-css-language-server-with-svelte)
- [Vue](./vue.md#using-the-tailwind-css-language-server-with-vue)

## 配置

如果默认情况下该语言服务器不足以让 Tailwind 在某种语言中生效，你可以配置语言服务器设置，并把它们加到 `settings.json` 的 `lsp` 段中：

```json 
{
  "lsp": {
    "tailwindcss-language-server": {
      "settings": {
        "classFunctions": ["cva", "cx"],
        "experimental": {
          "classRegex": ["[cls|className]\\s\\:\\=\\s\"([^\"]*)"]
        }
      }
    }
  }
}
```

更多信息见 [Tailwind CSS 语言服务器设置文档](https://github.com/tailwindlabs/tailwindcss-intellisense?tab=readme-ov-file#extension-settings)。

### 在 CSS 文件中使用 Tailwind CSS 模式

Zed 支持 Tailwind CSS 语言模式，即使使用 `@apply`、`@layer`、`@theme` 等 Tailwind 专属 at-rule，也能提供完整的 CSS IntelliSense 支持。
在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）的 Languages > CSS 下配置语言服务器，或添加到你的设置文件：

```json 
{
  "languages": {
    "CSS": {
      "language_servers": [
        "tailwindcss-intellisense-css",
        "!vscode-css-language-server",
        "..."
      ]
    }
  }
}
```

`tailwindcss-intellisense-css` 语言服务器是默认 CSS 语言服务器的替代方案，在保留所有标准 CSS IntelliSense 功能的同时增加了对 Tailwind 专属语法的支持。

### Prettier 插件

Zed 开箱支持 Prettier，这意味着如果你安装了 [Tailwind CSS Prettier 插件](https://github.com/tailwindlabs/prettier-plugin-tailwindcss)，把它加入你的 Prettier 配置即可自动生效：

```json
// .prettierrc
{
  "plugins": ["prettier-plugin-tailwindcss"]
}
```
