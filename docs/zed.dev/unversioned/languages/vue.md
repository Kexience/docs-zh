---
source_url: https://zed.dev/docs/languages/vue
source_hash: sha256:b21955fb3f37e6a6d25830602153252670e5bf9affaa339b7e05224845a7b6b8
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Vue

Vue 支持可通过 [Vue 扩展](https://github.com/zed-extensions/vue)获得。

- Tree-sitter：[tree-sitter-grammars/tree-sitter-vue](https://github.com/tree-sitter-grammars/tree-sitter-vue)
- 语言服务器：[vuejs/language-tools](https://github.com/vuejs/language-tools)

## 初始化选项

### 指定 TypeScript SDK 的位置

默认情况下，该扩展假定你在一个有 `node_modules` 目录的项目中工作，并在该目录内查找
TypeScript SDK。

情况并不总是如此；例如在使用 Yarn PnP 的项目中就没有 `node_modules`。为了获得
编辑器支持，[官方文档](https://yarnpkg.com/getting-started/editor-sdks)推荐的做法是运行
`yarn dlx @yarnpkg/sdks` 之类的命令。在这种情况下，你可以在 Zed 设置中提供以下初始化选项：

```json
{
  "lsp": {
    "vue": {
      "initialization_options": {
        "typescript": {
          "tsdk": ".yarn/sdks/typescript/lib"
        }
      }
    }
  }
}
```

## 设置选项

`lsp.vue.settings` 会直接传给 Vue 语言服务器（Volar / [`vuejs/language-tools`](https://github.com/vuejs/language-tools)）。默认启用以下设置：

```json
{
  "lsp": {
    "vue": {
      "settings": {
        // Display inlay hints for the `$event` parameter in inline event handlers.
        "vue.inlayHints.inlineHandlerLeading": true,
        // Display hints when required component props are missing in templates.
        "vue.inlayHints.missingProps": true,
        // Display inlay hints for patterns that wrap component options.
        "vue.inlayHints.optionsWrapper": true,
        // Display inlay hints related to `v-bind` shorthand (`:`).
        "vue.inlayHints.vBindShorthand": true
      }
    }
  }
}
```

上游设置的配置 schema 可以在[`这里`](https://github.com/vuejs/language-tools/blob/ee5041d27940cf6f9a5150635d3b13140a9dff54/extensions/vscode/package.json#L252)找到。

> 注意：某些设置（例如 `vue.editor.focusMode`）可能不会生效。

## 在 Vue 中使用 Tailwind CSS 语言服务器

要在 Vue 文件中获得 [Tailwind CSS 语言服务器](https://github.com/tailwindlabs/tailwindcss-intellisense/tree/HEAD/packages/tailwindcss-language-server#readme)的全部功能（自动补全、lint 等），你需要配置该语言服务器，让它知道到哪里查找 CSS 类名，把以下内容添加到 `settings.json`：

```json 
{
  "lsp": {
    "tailwindcss-language-server": {
      "settings": {
        "includeLanguages": {
          "vue": "html"
        },
        "experimental": {
          "classRegex": [
            "class=\"([^\"]*)\"",
            "class='([^']*)'",
            ":class=\"([^\"]*)\"",
            ":class='([^']*)'"
          ]
        }
      }
    }
  }
}
```

使用这些设置，你就能在 Vue 模板文件中获得 Tailwind CSS 类的补全。示例：

```vue
<template>
  <!-- Static class attribute -->
  <div class="flex items-center <completion here>">
    <p class="text-lg font-bold <completion here>">Hello World</p>
  </div>

  <!-- Dynamic class binding -->
  <div
    :class="
      active ? 'bg-blue-500 <completion here>' : 'bg-gray-200 <completion here>'
    "
  >
    Content
  </div>

  <!-- Array syntax -->
  <div :class="['flex', 'items-center', '<completion here>']">Content</div>

  <!-- Object syntax -->
  <div
    :class="{
      'flex <completion here>': isFlex,
      'block <completion here>': isBlock,
    }"
  >
    Content
  </div>
</template>
```
