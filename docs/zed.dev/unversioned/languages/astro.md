---
source_url: https://zed.dev/docs/languages/astro
source_hash: sha256:034a8c76b9de34c36017fe3d8663afb943ec57d9adf1e248e5dc04051f777628
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Astro

Astro 支持通过 [Astro 扩展](https://github.com/zed-extensions/astro)提供。

- Tree-sitter：[virchau13/tree-sitter-astro](https://github.com/virchau13/tree-sitter-astro)
- 语言服务器：[withastro/language-tools](https://github.com/withastro/astro/tree/main/packages/language-tools/language-server)

## 在 Astro 中使用 Tailwind CSS 语言服务器

要在 Astro 文件中获得 [Tailwind CSS 语言服务器](https://github.com/tailwindlabs/tailwindcss-intellisense/tree/HEAD/packages/tailwindcss-language-server#readme)的全部功能（自动补全、lint 等），你需要配置该语言服务器，让它知道到哪里查找 CSS 类名，把以下内容添加到 `settings.json`：

```json 
{
  "lsp": {
    "tailwindcss-language-server": {
      "settings": {
        "includeLanguages": {
          "astro": "html"
        },
        "experimental": {
          "classRegex": [
            "class=\"([^\"]*)\"",
            "class='([^']*)'",
            "class:list=\"{([^}]*)}\"",
            "class:list='{([^}]*)}'"
          ]
        }
      }
    }
  }
}
```

有了这些设置，你就能在 Astro 模板文件中获得 Tailwind CSS 类的补全。示例：

```astro
---
const active = true;
---

<!-- Standard class attribute -->
<div class="flex items-center <completion here>">
  <p class="text-lg font-bold <completion here>">Hello World</p>
</div>

<!-- class:list directive -->
<div class:list={["flex", "items-center", "<completion here>"]}>
  Content
</div>

<!-- Conditional classes -->
<div class:list={{ "flex <completion here>": active, "hidden <completion here>": !active }}>
  Content
</div>
```
