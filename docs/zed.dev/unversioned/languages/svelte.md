---
source_url: https://zed.dev/docs/languages/svelte
source_hash: sha256:3027d200f50e305dfc5d7f8280301a61b506d8d52904105c59813a5ec069a347
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Svelte

Svelte 支持可通过 [Svelte 扩展](https://github.com/zed-extensions/svelte)获得。

- Tree-sitter：[tree-sitter-grammars/tree-sitter-svelte](https://github.com/tree-sitter-grammars/tree-sitter-svelte)
- 语言服务器：[sveltejs/language-tools](https://github.com/sveltejs/language-tools)

## 额外的主题样式配置

你可以修改某些样式（例如指令和修饰符）在属性中的呈现方式：

```json
"syntax": {
  // Styling for directives (e.g., `class:foo` or `on:click`) (the `on` or `class` part of the attribute).
  "attribute.function": {
    "color": "#ff0000"
  },
  // Styling for modifiers at the end of attributes, e.g. `on:<click|preventDefault|stopPropagation>`
  "attribute.special": {
    "color": "#00ff00"
  }
}
```

## 内联提示

当 Zed 中启用了内联提示时，为了让语言服务器回传它们，Zed 会设置以下初始化选项：

```json
"inlayHints": {
  "parameterNames": {
    "enabled": "all",
    "suppressWhenArgumentMatchesName": false
  },
  "parameterTypes": {
    "enabled": true
  },
  "variableTypes": {
    "enabled": true,
    "suppressWhenTypeMatchesName": false
  },
  "propertyDeclarationTypes": {
    "enabled": true
  },
  "functionLikeReturnTypes": {
    "enabled": true
  },
  "enumMemberValues": {
    "enabled": true
  }
}
```

要覆盖这些设置，请使用以下内容：

```json 
"lsp": {
  "svelte-language-server": {
    "initialization_options": {
      "configuration": {
        "typescript": {
          // ......
        },
        "javascript": {
          // ......
        }
      }
    }
  }
}
```

更多信息见 [TypeScript 语言服务器的 `package.json`](https://github.com/microsoft/vscode/blob/main/extensions/typescript-language-features/package.json)。

## 在 Svelte 中使用 Tailwind CSS 语言服务器

要在 Svelte 文件中获得 [Tailwind CSS 语言服务器](https://github.com/tailwindlabs/tailwindcss-intellisense/tree/HEAD/packages/tailwindcss-language-server#readme)的全部功能（自动补全、lint 等），你需要配置该语言服务器，让它知道到哪里查找 CSS 类名，把以下内容添加到 `settings.json`：

```json 
{
  "lsp": {
    "tailwindcss-language-server": {
      "settings": {
        "includeLanguages": {
          "svelte": "html"
        },
        "experimental": {
          "classRegex": [
            "class=\"([^\"]*)\"",
            "class='([^']*)'",
            "class:\\s*([^\\s{]+)",
            "\\{\\s*class:\\s*\"([^\"]*)\"",
            "\\{\\s*class:\\s*'([^']*)'"
          ]
        }
      }
    }
  }
}
```

使用这些设置，你就能在 Svelte 文件中获得 Tailwind CSS 类的补全。示例：

```svelte
<!-- Standard class attribute -->
<div class="flex items-center <completion here>">
  <p class="text-lg font-bold <completion here>">Hello World</p>
</div>

<!-- Class directive -->
<button class:active="bg-blue-500 <completion here>">Click me</button>

<!-- Expression -->
<div class={active ? "flex <completion here>" : "hidden <completion here>"}>
  Content
</div>
```
