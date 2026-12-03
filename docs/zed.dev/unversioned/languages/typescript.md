---
source_url: https://zed.dev/docs/languages/typescript
source_hash: sha256:397624549bd50d4333988816865a2b38e49e71eb925e88da242fff1e7b09df7c
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# TypeScript

Zed 原生支持 TypeScript 和 TSX。

- Tree-sitter：[tree-sitter/tree-sitter-typescript](https://github.com/tree-sitter/tree-sitter-typescript)
- 语言服务器：[yioneko/vtsls](https://github.com/yioneko/vtsls)
- 备用语言服务器：[typescript-language-server/typescript-language-server](https://github.com/typescript-language-server/typescript-language-server)
- 调试适配器：[vscode-js-debug](https://github.com/microsoft/vscode-js-debug)

<!--
TBD: Document the difference between Language servers
-->

## 语言服务器

默认情况下，Zed 对 TypeScript、TSX 和 JavaScript 文件使用 [vtsls](https://github.com/yioneko/vtsls)。
在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）的 Languages > TypeScript/TSX/JavaScript 下配置语言服务器，或添加到你的设置文件：

```json 
{
  "languages": {
    "TypeScript": {
      "language_servers": ["typescript-language-server", "!vtsls", "..."]
    },
    "TSX": {
      "language_servers": ["typescript-language-server", "!vtsls", "..."]
    },
    "JavaScript": {
      "language_servers": ["typescript-language-server", "!vtsls", "..."]
    }
  }
}
```

Prettier 也会默认用于 TypeScript 文件。要禁用它，请在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）的 Languages > TypeScript 下配置，或添加到你的设置文件：

```json 
{
  "languages": {
    "TypeScript": {
      "prettier": { "allowed": false }
    }
    //...
  }
}
```

## 在 TypeScript 中使用 Tailwind CSS 语言服务器

要在普通 TypeScript 文件（`.ts`）中获得 [Tailwind CSS 语言服务器](https://github.com/tailwindlabs/tailwindcss-intellisense/tree/HEAD/packages/tailwindcss-language-server#readme)的全部功能（自动补全、lint 等），你可以在 `settings.json` 中自定义其下的 `classRegex` 字段：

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

## 大型项目

在非常大的项目上 `vtsls` 可能会内存不足。我们把上限默认设为 8192（8 GiB），而默认值是 3072，但这对你可能仍然不够：

```json 
{
  "lsp": {
    "vtsls": {
      "settings": {
        // For TypeScript:
        "typescript": { "tsserver": { "maxTsServerMemory": 16384 } },
        // For JavaScript:
        "javascript": { "tsserver": { "maxTsServerMemory": 16384 } }
      }
    }
  }
}
```

## 内联提示

Zed 会设置以下初始化选项，让语言服务器回传内联提示（即在 Zed 设置中启用了内联提示时）。

使用 `typescript-language-server` 时，你可以在 Zed 的 `settings.json` 中覆盖这些设置：

```json 
{
  "lsp": {
    "typescript-language-server": {
      "initialization_options": {
        "preferences": {
          "includeInlayParameterNameHints": "all",
          "includeInlayParameterNameHintsWhenArgumentMatchesName": true,
          "includeInlayFunctionParameterTypeHints": true,
          "includeInlayVariableTypeHints": true,
          "includeInlayVariableTypeHintsWhenTypeMatchesName": true,
          "includeInlayPropertyDeclarationTypeHints": true,
          "includeInlayFunctionLikeReturnTypeHints": true,
          "includeInlayEnumMemberValueHints": true
        }
      }
    }
  }
}
```

更多信息见 [typescript-language-server 内联提示文档](https://github.com/typescript-language-server/typescript-language-server?tab=readme-ov-file#inlay-hints-textdocumentinlayhint)。

使用 `vtsls` 时：

```json 
{
  "lsp": {
    "vtsls": {
      "settings": {
        // For JavaScript:
        "javascript": {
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
              "suppressWhenTypeMatchesName": true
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
        },
        // For TypeScript:
        "typescript": {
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
              "suppressWhenTypeMatchesName": true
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
        }
      }
    }
  }
}
```

## Code Lens

Zed 默认为 `vtsls` 启用引用和实现 Code Lens。它们会在函数、类和接口上方显示引用次数和实现次数。要使用它们，请启用 `code_lens` 设置：

```json 
{
  "code_lens": "on"
}
```

你可以在 `settings.json` 中覆盖默认的 Code Lens 设置：

```json 
{
  "lsp": {
    "vtsls": {
      "settings": {
        "typescript": {
          "implementationsCodeLens": {
            "enabled": true,
            "showOnAllClassMethods": true,
            "showOnInterfaceMethods": true
          },
          "referencesCodeLens": {
            "enabled": true,
            "showOnAllFunctions": true
          }
        },
        "javascript": {
          "implementationsCodeLens": {
            "enabled": true,
            "showOnAllClassMethods": true,
            "showOnInterfaceMethods": true
          },
          "referencesCodeLens": {
            "enabled": true,
            "showOnAllFunctions": true
          }
        }
      }
    }
  }
}
```

## 调试

Zed 使用 `vscode-js-debug` 开箱支持调试 TypeScript 代码。
以下内容无需额外编写配置即可调试：

- 来自 `package.json` 的任务
- 使用多个流行框架（Jest、Mocha、Vitest、Jasmine、Node）编写的测试

运行 <code class="hljs">debugger: start</code>（<kbd class="keybinding">f4&#124;f4</kbd>）可以看到这些[预定义调试任务](../debugger.md)的上下文列表。

> **注意：** 当 `package.json` 中存在 `@types/bun` 时，会自动检测 Bun 测试。检测到的 Bun 测试可以作为任务运行，但不能调试，因为 `vscode-js-debug` 不支持 Bun 使用的 WebKit Inspector Protocol。

> **注意：** 当 `package.json` 中存在 `@types/node` 时，会自动检测 Node 测试（需要 Node.js 20+）。

与所有语言一样，`.vscode/launch.json` 中的配置也可以在 Zed 中用于调试。

如果你的使用场景不在上述范围内，你可以通过向 `.zed/debug.json` 添加调试配置来完全掌控。示例配置见下文。

### 配置 JavaScript 调试任务

JavaScript 调试比其他语言更复杂，因为存在两种不同的环境：Node.js 和浏览器。`vscode-js-debug` 暴露了一个 `type` 字段，你可以用它指定环境，取值为 `node` 或 `chrome`。

- [vscode-js-debug 配置文档](https://github.com/microsoft/vscode-js-debug/blob/main/OPTIONS.md)

### 在 Web 浏览器中运行的服务器上附加调试器（`npx serve`）

对于一个外部运行的 Web 服务器（例如用 `npx serve` 或 `npx live-server` 启动的），你可以附加到它并用浏览器打开它。

```json 
[
  {
    "label": "Launch Chrome (TypeScript)",
    "adapter": "JavaScript",
    "type": "chrome",
    "request": "launch",
    "url": "http://localhost:5500",
    "program": "$ZED_FILE",
    "webRoot": "${ZED_WORKTREE_ROOT}",
    "build": {
      "command": "npx",
      "args": ["tsc"]
    },
    "skipFiles": ["<node_internals>/**"]
  }
]
```

## 另见

- [Zed 的 Yarn 文档](./yarn.md)，逐步介绍如何配置项目以使用 Yarn。
- [Zed 的 Deno 文档](./deno.md)
