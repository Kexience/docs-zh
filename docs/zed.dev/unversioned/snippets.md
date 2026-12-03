---
source_url: https://zed.dev/docs/snippets
source_hash: sha256:0ae8a230b611a5bb35c0f74963b57e92fc1fa1144c019c01c842b78aa0f0658f
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 代码片段

使用 <code class="hljs">snippets: configure snippets</code> 操作可以为指定的[范围](#scopes)创建新的代码片段文件或编辑已有的代码片段文件。

代码片段位于 `~/.config/zed/snippets` 目录中，你可以通过 <code class="hljs">snippets: open folder</code> 操作导航到该目录。

## 示例配置

```json
{
  // Each snippet must have a name and body, but the prefix and description are optional.
  // The prefix is used to trigger the snippet, but when omitted then the name is used.
  // Use placeholders like $1, $2 or ${1:defaultValue} to define tab stops.
  // The $0 determines the final cursor position.
  // Placeholders with the same value are linked.
  // If the snippet contains the $ symbol outside of a placeholder, it must be escaped with two slashes (e.g. \\$var).
  "Log to console": {
    "prefix": "log",
    "body": ["console.info(\"Hello, ${1:World}!\")", "$0"],
    "description": "Logs to console"
  }
}
```

## 范围

范围由小写的语言名称决定，例如 Python 使用 `python.json`，Shell Script 使用 `shell script.json`，但此规则存在一些例外：

| 范围       | 文件名          |
| ---------- | --------------- |
| Global     | snippets.json   |
| JSX        | javascript.json |
| Plain Text | plaintext.json  |

要创建 JSX 代码片段，你必须使用 `javascript.json` 代码片段文件，而非 `jsx.json`，但这不适用于 TSX 和 TypeScript，它们遵循上述规则。

路径分隔符（`/` 与 `\`）会从文件名中移除，因此名为 `PL/X` 的语言使用 `plx.json`。

## 已知限制

- 当传入多个前缀时，只会使用第一个前缀。
- 目前仅支持 `json` 代码片段文件格式。
