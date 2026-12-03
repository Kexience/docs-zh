---
source_url: https://zed.dev/docs/languages/deno
source_hash: sha256:be2fa99db9cd8db40ec2a4af6fe40abf6c6acc81ca0c33e2dc33a6697890919e
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Deno

Deno 支持通过 [Deno 扩展](https://github.com/zed-extensions/deno)提供。

- 语言服务器：[Deno Language Server](https://docs.deno.com/runtime/manual/advanced/language_server/overview/)

## Deno 配置

要在 TypeScript 和 TSX 文件中使用 Deno 语言服务器，你很可能希望禁用默认语言服务器并启用 Deno。

在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）的 Languages > JavaScript/TypeScript/TSX 下配置语言服务器和格式化器，或添加到你的设置文件：

```json 
{
  "lsp": {
    "deno": {
      "settings": {
        "deno": {
          "enable": true
        }
      }
    }
  },
  "languages": {
    "JavaScript": {
      "language_servers": [
        "deno",
        "!typescript-language-server",
        "!vtsls",
        "!eslint"
      ],
      "formatter": "language_server"
    },
    "TypeScript": {
      "language_servers": [
        "deno",
        "!typescript-language-server",
        "!vtsls",
        "!eslint"
      ],
      "formatter": "language_server"
    },
    "TSX": {
      "language_servers": [
        "deno",
        "!typescript-language-server",
        "!vtsls",
        "!eslint"
      ],
      "formatter": "language_server"
    }
  }
}
```

更多信息见 Zed 文档中的[配置支持的语言](../configuring-languages.md)。

<!--
TBD: Deno TypeScript REPL instructions [docs/repl#typescript-deno](../repl.md#typescript-deno)
-->

## 配置补全

要为 `deno.json` 或 `package.json` 获得补全，请把以下内容添加到你的设置文件（[如何编辑](https://zed.dev/docs/configuring-zed#settings-files)）。更多细节见 [JSON](./json.md)。

```json 
"lsp": {
    "json-language-server": {
      "settings": {
        "json": {
          "schemas": [
            {
              "fileMatch": [
                "deno.json",
                "deno.jsonc"
              ],
              "url": "https://raw.githubusercontent.com/denoland/deno/refs/heads/main/cli/schemas/config-file.v1.json"
            },
            {
              "fileMatch": [
                "package.json"
              ],
              "url": "https://www.schemastore.org/package"
            }
          ]
        }
      }
    }
  }
```

## DAP 支持

要调试 deno 程序，请把以下内容添加到 `.zed/debug.json`

```json 
[
  {
    "adapter": "JavaScript",
    "label": "Deno",
    "request": "launch",
    "type": "pwa-node",
    "cwd": "$ZED_WORKTREE_ROOT",
    "program": "$ZED_FILE",
    "runtimeExecutable": "deno",
    "runtimeArgs": ["run", "--allow-all", "--inspect-wait"],
    "attachSimplePort": 9229
  }
]
```

## 可运行任务支持

要从 UI 运行 deno 任务（例如测试），请把以下内容添加到 `.zed/tasks.json`

```json 
[
  {
    "label": "deno test",
    "command": "deno test -A $ZED_FILE",
    "tags": ["js-test"]
  }
]
```

## 另见：

- [TypeScript](./typescript.md)
- [JavaScript](./javascript.md)
