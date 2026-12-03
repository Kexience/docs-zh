---
source_url: https://zed.dev/docs/languages/elm
source_hash: sha256:2952d0b8b1e215776772a1f49da56b2331c035ab9f0805ed83b8b18794fbd274
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Elm

Elm 支持通过 [Elm 扩展](https://github.com/zed-extensions/elm)提供。

- Tree-sitter：[elm-tooling/tree-sitter-elm](https://github.com/elm-tooling/tree-sitter-elm)
- 语言服务器：[elm-tooling/elm-language-server](https://github.com/elm-tooling/elm-language-server)

## 设置

Zed 对 Elm 的支持需要安装 `elm`、`elm-format` 和 `elm-review`。

1. [安装 Elm](https://guide.elm-lang.org/install/elm.html)（或在 macOS 上运行 `brew install elm`）。
2. 安装 `elm-review` 以支持代码 lint：
   ```sh
   npm install elm-review --save-dev
   ```
3. 安装 `elm-format` 以支持自动格式化
   ```sh
   npm install -g elm-format
   ```

## 配置 `elm-language-server`

Elm 语言服务器可以在你的 `settings.json` 中配置，例如：

```json 
{
  "lsp": {
    "elm-language-server": {
      "initialization_options": {
        "disableElmLSDiagnostics": true,
        "onlyUpdateDiagnosticsOnSave": false,
        "elmReviewDiagnostics": "warning"
      }
    }
  }
}
```

`elm-format`、`elm-review` 和 `elm` 需要安装并在环境中可用，或在设置中配置。[服务器设置的完整列表见这里](https://github.com/elm-tooling/elm-language-server?tab=readme-ov-file#server-settings)。
