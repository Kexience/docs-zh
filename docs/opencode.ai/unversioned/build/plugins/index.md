---
source_url: https://opencode.ai/docs/build/plugins/
source_hash: sha256:94b48bc0f9dfe28833883964edb06f4e5d9d272f3e2757d261c9a599df38c766
translated_at: 2026-12-20T10:22:50+08:00
translation_version: 3
---

# 构建插件

插件修改 OpenCode 的行为并添加新功能。插件是一个包，包含服务端部分、TUI 部分、GUI 部分，或它们的任意组合。

```ts title=".opencode/plugins/example/index.ts"
import { Plugin } from "@opencode/plugin"

export default Plugin.define({
  id: "example",
  async setup(ctx) {
    await ctx.storage.set("loaded", true)
  },
})
```

正在迁移现有的 OpenCode 1 插件？请遵循 [V1 插件迁移指南](migrate-v1/index.md)。

## 部分

每个部分都是该包的一个导出。每个部分的 SDK 都来自同一个 `@opencode/plugin` 依赖。

```json title="package.json"
{
  "name": "opencode-acme-plugin",
  "version": "1.0.0",
  "type": "module",
  "exports": {
    ".": "./src/index.ts",
    "./tui": "./src/tui.tsx",
    "./gui-experimental": "./gui/plugin.toml",
    "./rpc": "./src/rpc.ts"
  },
  "files": ["src", "gui"],
  "dependencies": {
    "@opencode/plugin": "latest"
  }
}
```

- **服务端**（`.` 或 `./server`）使用 `@opencode/plugin` 在 OpenCode 服务端中运行。它添加工具、hooks、集成、命令和 agent。参见[服务端](server/index.md)，或查看 [Effect 插件](effect/index.md)了解 Effect API。
- **TUI**（`./tui`）使用 `@opencode/plugin/tui` 在终端 UI 中运行。参见 [TUI](cli/index.md)。
- **GUI**（`./gui-experimental`）指向 `plugin.toml`，声明在每个 OpenCode Desktop 窗口中运行的面板、命令和设置。其 `files` 字段必须包含该目录。参见 [GUI](gui/index.md)。
- **RPC**（`./rpc`）是一种类型化契约，由服务端部分实现，供其他部分和客户端调用。参见 [RPC](rpc/index.md)。

插件的 `id` 来自其服务端部分的 `Plugin.define`。配置了 GUI 但没有服务端部分的包，会以其包名（或本地目录名）作为其 `id`。TUI 部分声明自己的 `id`；GUI 部分不声明，并使用插件的 `id`。

## 加载

`.opencode/plugins/` 下的插件会自动加载，就像上面的本地示例一样。要从其他位置加载已发布的包或插件目录，请将它们添加到 `opencode.json(c)` 中的 `plugins`：

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "plugins": [
    "opencode-acme-plugin",
    "opencode-acme-plugin@1.2.0",
    "@acme/opencode-plugin",
    "./plugins/local",
    "../shared/plugin",
    "/absolute/path/plugin",
    "file:///home/me/plugins/local",
    {
      "package": "@acme/opencode-plugin",
      "options": {
        "agent": "reviewer",
        "strict": true,
      },
    },
  ],
}
```

- 一个条目会加载所有部分。TUI 会加载其服务端所加载的插件的 TUI 部分，而 OpenCode Desktop 会加载全局 `opencode.json(c)` 中插件的 GUI 部分，以及经你批准后生效的项目 `opencode.json(c)` 文件中的 GUI 部分。
- 仅包含 TUI 部分的包则应放入 [`cli.json`](../../cli/plugins/index.md)。
- 对于其 `package.json` 包含 `name` 和 `exports` 的本地插件目录，会像已发布的包一样通过这些字段加载其各部分。如果没有这些字段，则使用其根目录下的文件名：`server`（否则 `index`）、`tui` 和 `rpc`，扩展名为 `.ts`、`.tsx` 或 `.js`，以及 `gui/plugin.toml`。
- 有关更多加载和配置选项，请参见[配置插件](../../plugins/index.md)。

## 发布

已发布的插件是一个 npm 包，带有上面的 `package.json`。其各部分使用与本地插件相同的默认导出。

```bash
npm publish
```

- 如果其他插件和客户端需要在不加载你的实现的情况下导入你的 [RPC 契约](rpc/index.md)，请导出 `./rpc`。
- 在没有服务端部分的情况下配置 GUI，并在 `files` 中包含 `gui/plugin.toml` 和它引用的文件。参见[打包](gui/index.md#构建打包产物)。
- 使用与你所面向的 OpenCode 发行版兼容的版本，并测试已安装的包，而不只是工作区中链接的副本。当你采用更新的 API 契约时，发布兼容的插件更新。

<CardGroup cols={2}>
  <Card title="Server" href="server/index.md">
    在 OpenCode 服务端中添加工具、hooks、集成、命令和 agent。
  </Card>
  <Card title="TUI" href="cli/index.md">
    向终端 UI 添加命令、路由、插槽和 Markdown 渲染器。
  </Card>
  <Card title="GUI" href="gui/index.md">
    向 OpenCode Desktop 添加面板、命令、设置页面和原生集成。
  </Card>
  <Card title="RPC" href="rpc/index.md">
    从服务端部分向其他部分和客户端暴露类型化方法和事件。
  </Card>
</CardGroup>
