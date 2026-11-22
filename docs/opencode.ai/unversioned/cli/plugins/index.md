---
source_url: https://opencode.ai/docs/cli/plugins/
source_hash: sha256:df9682b8cb13fa00f32bbe532f20f7556151313ca92ac63018133eb64dedc191
translated_at: 2026-11-22T10:22:17+08:00
translation_version: 2
---

# CLI 插件

在 `opencode.json(c)` 中配置、且暴露 TUI 组件的插件会由 CLI 自动加载。如需了解如何构建插件，请参阅 [构建插件](../../build/plugins/index.md)。你无需将同一个包添加到 `cli.json`。CLI 会从已连接的 OpenCode 服务器获取当前启用的插件列表，因此即使服务器位于远程，该机制也同样有效。

对于仅用于 CLI 的插件，请使用 `cli.json`。这些插件在终端本地运行，并且当 CLI 连接到远程服务器时仍保持启用：

```json title="cli.json"
{
  "plugins": [
    "opencode.example",
    "opencode.example@1.0.0",
    "@example/opencode-tui",
    "@example/opencode-tui@1.0.0",
    "./plugins/status",
    "../plugins/status",
    "/home/user/plugins/status",
    "file:///home/user/plugins/status"
  ]
}
```

条目按顺序处理。在 ID 或通配符前加上 `-` 可禁用匹配的插件：

```json title="cli.json"
{
  "plugins": ["*", "-opencode.notifications", "-team.*"]
}
```

使用对象形式传递插件选项：

```json title="cli.json"
{
  "plugins": [
    {
      "package": "@example/opencode-tui",
      "options": {
        "compact": true
      }
    }
  ]
}
```

OpenCode 还会在全局配置目录和项目的 `.opencode` 目录下发现插件。每个插件都采用与已发布包相同的布局，并将 server 与 TUI 入口点放在一起。

```text title="Plugin discovery paths"
<global-config>/plugins/status/index.ts
<global-config>/plugins/status/tui.ts
<project>/.opencode/plugins/status/index.ts
<project>/.opencode/plugins/status/tui.ts
```

被发现的插件可以直接导入 `@opencode/plugin/tui`；OpenCode 会在运行时解析该包。有关示例，请参阅 [构建 TUI 插件](../../build/plugins/cli/index.md)。
