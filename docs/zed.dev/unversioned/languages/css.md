---
source_url: https://zed.dev/docs/languages/css
source_hash: sha256:f2dfc70db2e32e8238df867f715f1281a80ef56035693cbb545831412284251a
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# CSS

Zed 内置支持 CSS。

- Tree-sitter：[tree-sitter/tree-sitter-css](https://github.com/tree-sitter/tree-sitter-css)
- 语言服务器：
  - [microsoft/vscode-css-languageservice](https://github.com/microsoft/vscode-css-languageservice)
  - [tailwindcss-language-server](https://github.com/tailwindlabs/tailwindcss-intellisense)

## Tailwind CSS

Zed 也开箱支持 [Tailwind CSS](./tailwindcss.md)。要在 CSS 文件中使用 Tailwind CSS IntelliSense，请为 `CSS` 语言配置 Tailwind CSS 语言服务器并禁用默认的 CSS 语言服务器。更多细节见 Tailwind CSS 的[文档页面](./tailwindcss.md#using-tailwind-css-mode-in-css-files)。

这会为 `@apply`、`@layer`、`@theme` 等 Tailwind 专属 CSS 启用自动补全、诊断和悬停预览。`tailwindcss-intellisense-css` 语言服务器由 Zed 内置的 Tailwind CSS 能力提供，是默认 CSS 语言服务器的替代方案；不要同时启用两者。

关于其他语言和框架中的 Tailwind CSS 类名，见[语言专属配置示例](./tailwindcss.md)。

## 推荐阅读

- [HTML](./html.md)
- [TypeScript](./typescript.md)
- [JavaScript](./javascript.md)
