---
source_url: https://zed.dev/docs/languages/javascript
source_hash: sha256:df766c73f3afeec40b36454238ed161c737ecc1cda1aa4d058c75f42ef6424d8
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# JavaScript

Zed 原生支持 JavaScript。

- Tree-sitter：[tree-sitter/tree-sitter-javascript](https://github.com/tree-sitter/tree-sitter-javascript)
- 语言服务器：[yioneko/vtsls](https://github.com/yioneko/vtsls)
- 备选语言服务器：[typescript-language-server/typescript-language-server](https://github.com/typescript-language-server/typescript-language-server)
- 调试适配器：[vscode-js-debug](https://github.com/microsoft/vscode-js-debug)

## 代码格式化

JavaScript 默认关闭保存时格式化。

要开启 `format-on-save`，你可以全局启用该设置，或针对 `JavaScript` 或 `TypeScript` 单独启用。

```json 
{
  "languages": {
    "JavaScript": {
      "format_on_save": "on"
    },
    "TypeScript": {
      "format_on_save": "on"
    }
  }
}
```

许多 JavaScript 项目使用命令行代码格式化工具，例如 [Prettier](https://prettier.io/)。
你可以在设置中为 JavaScript 指定一个_外部_代码格式化器来使用这类工具。
更多信息请参见[配置文档](../reference/all-settings.md)。

例如，如果你已安装 Prettier 并且它在你的 `PATH` 中，就可以用它格式化 JavaScript 文件。

在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）中的 Languages > JavaScript 下配置格式化，或添加到你的设置文件：

```json 
{
  "languages": {
    "JavaScript": {
      "formatter": {
        "external": {
          "command": "prettier",
          "arguments": ["--stdin-filepath", "{buffer_path}"]
        }
      }
    }
  }
}
```

## JSX

Zed 开箱即用地支持 JSX 语法高亮。

在 JSX 字符串中，会使用 [`tailwindcss-language-server`](./tailwindcss.md) 为 Tailwind CSS 类提供自动补全。

## JSDoc

Zed 在 JavaScript 和 TypeScript 注释中支持符合 JSDoc 语法的 JSDoc 语法。
Zed 使用 [tree-sitter/tree-sitter-jsdoc](https://github.com/tree-sitter/tree-sitter-jsdoc) 解析并高亮 JSDoc。

## ESLint

你可以通过让 Zed 在格式化时运行 ESLint 代码操作，用 `eslint --fix` 来格式化代码。

在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）中的 Languages > JavaScript 下配置格式化时的代码操作，或添加到你的设置文件：

```json 
{
  "languages": {
    "JavaScript": {
      "code_actions_on_format": {
        "source.fixAll.eslint": true
      }
    }
  }
}
```

在使用 `fixAll` 时，你也可以只执行单条 ESLint 规则：

```json 
{
  "languages": {
    "JavaScript": {
      "code_actions_on_format": {
        "source.fixAll.eslint": true
      }
    }
  },
  "lsp": {
    "eslint": {
      "settings": {
        "codeActionOnSave": {
          "rules": ["import/order"]
        }
      }
    }
  }
}
```

> **注意：** 你配置的其他格式化器仍然会运行，在 ESLint 之后。
> 因此如果你的语言服务器或 Prettier 配置没有按照
> ESLint 的规则格式化，它们会覆盖 ESLint 修好的内容，最终你还是会得到
> 错误。

如果你**只**想在保存时运行 ESLint，可以把代码操作配置为格式化器。

在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）中的 Languages > JavaScript 下配置，或添加到你的设置文件：

```json 
{
  "languages": {
    "JavaScript": {
      "formatter": [],
      "code_actions_on_format": {
        "source.fixAll.eslint": true
      }
    }
  }
}
```

### 配置 ESLint 的 `nodePath`：

你可以配置 ESLint 的 `nodePath` 设置：

```json 
{
  "lsp": {
    "eslint": {
      "settings": {
        "nodePath": ".yarn/sdks"
      }
    }
  }
}
```

### 配置 ESLint 的 `problems`：

你可以配置 ESLint 的 `problems` 设置。

例如，下面是如何设置 `problems.shortenToSingleLine`：

```json 
{
  "lsp": {
    "eslint": {
      "settings": {
        "problems": {
          "shortenToSingleLine": true
        }
      }
    }
  }
}
```

### 配置 ESLint 的 `rulesCustomizations`：

你可以配置 ESLint 的 `rulesCustomizations` 设置：

```json 
{
  "lsp": {
    "eslint": {
      "settings": {
        "rulesCustomizations": [
          // set all eslint errors/warnings to show as warnings
          { "rule": "*", "severity": "warn" }
        ]
      }
    }
  }
}
```

### 配置 ESLint 的 `workingDirectory`：

你可以配置 ESLint 的 `workingDirectory` 设置：

```json 
{
  "lsp": {
    "eslint": {
      "settings": {
        "workingDirectory": {
          "mode": "auto"
        }
      }
    }
  }
}
```

## 在 JavaScript 中使用 Tailwind CSS 语言服务器

要在原生 JavaScript 文件（`.js`）中获得 [Tailwind CSS 语言服务器](https://github.com/tailwindlabs/tailwindcss-intellisense/tree/HEAD/packages/tailwindcss-language-server#readme)的全部功能（自动补全、lint 等），你可以在 `settings.json` 中自定义它下面的 `classRegex` 字段：

```json 
{
  "lsp": {
    "tailwindcss-language-server": {
      "settings": {
        "experimental": {
          "classRegex": [
            "\\.className\\s*[+]?=\\s*['\"]([^'\"]*)['\"]",
            "\\.setAttributeNS\\(.*,\\s*['\"]class['\"],\\s*['\"]([^'\"]*)['\"]",
            "\\.setAttribute\\(['\"]class['\"],\\s*['\"]([^'\"]*)['\"]",
            "\\.classList\\.add\\(['\"]([^'\"]*)['\"]",
            "\\.classList\\.remove\\(['\"]([^'\"]*)['\"]",
            "\\.classList\\.toggle\\(['\"]([^'\"]*)['\"]",
            "\\.classList\\.contains\\(['\"]([^'\"]*)['\"]",
            "\\.classList\\.replace\\(\\s*['\"]([^'\"]*)['\"]",
            "\\.classList\\.replace\\([^,)]+,\\s*['\"]([^'\"]*)['\"]"
          ]
        }
      }
    }
  }
}
```

## 调试

Zed 使用 `vscode-js-debug` 开箱即用地支持调试 JavaScript 代码。
以下内容无需额外配置即可调试：

- `package.json` 中的任务
- 使用几种流行框架编写的测试（Jest、Mocha、Vitest、Jasmine、Node）

运行 <code class="hljs">debugger: start</code>（<kbd class="keybinding">f4&#124;f4</kbd>）即可看到这些预定义[调试任务](../debugger.md)的上下文列表。

> **注意：** 当 `package.json` 中存在 `@types/bun` 时会自动检测 Bun 测试。检测到的 Bun 测试可以作为任务运行，但无法调试，因为 `vscode-js-debug` 不支持 Bun 使用的 WebKit Inspector Protocol。

> **注意：** 当 `package.json` 中存在 `@types/node` 时会自动检测 Node 测试（需要 Node.js 20+）。

与所有语言一样，`.vscode/launch.json` 中的配置也可以在 Zed 中用于调试。

如果你的用例不在上述任何情况之内，你可以通过把调试配置添加到 `.zed/debug.json` 来完全掌控。示例配置见下文。

### 配置 JavaScript 调试任务

JavaScript 调试比其他语言更复杂，因为存在两种不同的环境：Node.js 和浏览器。`vscode-js-debug` 暴露了一个 `type` 字段，你可以用它指定环境，取值可以是 `node` 或 `chrome`。

- [vscode-js-debug 配置文档](https://github.com/microsoft/vscode-js-debug/blob/main/OPTIONS.md)

### 用 Node 调试当前文件

```json 
[
  {
    "adapter": "JavaScript",
    "label": "Debug JS file",
    "type": "node",
    "request": "launch",
    "program": "$ZED_FILE",
    "skipFiles": ["<node_internals>/**"]
  }
]
```

### 在 Chrome 中启动 Web 应用

```json 
[
  {
    "adapter": "JavaScript",
    "label": "Debug app in Chrome",
    "type": "chrome",
    "request": "launch",
    "file": "$ZED_WORKTREE_ROOT/index.html",
    "webRoot": "$ZED_WORKTREE_ROOT",
    "console": "integratedTerminal",
    "skipFiles": ["<node_internals>/**"]
  }
]
```

## 另请参见

- [Yarn 文档](./yarn.md)：逐步介绍如何配置项目使用 Yarn。
- [TypeScript 文档](./typescript.md)
