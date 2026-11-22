---
source_url: https://opencode.ai/docs/build/sdk/
source_hash: sha256:cebfd544a5fa8d071060569dc9ffa1577b35ac97d4ccb5b8d2475a92f87c1ba6
translated_at: 2026-11-22T10:22:17+08:00
translation_version: 2
---

# SDK 概览

`@opencode/sdk` 将 OpenCode 直接托管在你的应用内。与[网络客户端](../client/index.md)不同，它会组装 OpenCode 服务端，并通过内存中的 HTTP 路由器路由 API 调用。它不开启任何 HTTP 监听器，也不会在客户端与服务端之间增加网络跳转。

如需用于 Cloudflare Durable Objects，请参阅 [Cloudflare 指南](cloudflare/index.md)。

安装 SDK：

```sh
bun add @opencode/sdk
```

## 创建宿主

`OpenCode.create()` 返回一个所有权明确的宿主。使用 `await using` 释放其路由器、Location 服务、纤程以及作用域内的插件注册：

```ts
import { OpenCode } from "@opencode/sdk"

await using opencode = await OpenCode.create()
const session = await opencode.sessions.create({
  location: { directory: "/workspace" },
})

await opencode.sessions.prompt({
  sessionID: session.id,
  text: "Review the current changes",
})
```

当显式资源管理不可用时，请显式调用 `await opencode.close()`。

嵌入式宿主使用与 `@opencode/client` 相同的 Promise 值、声明错误、请求选项和 `AsyncIterable` 流。它暴露完整的生成客户端，并新增便捷别名 `sessions` 和 `events`，分别对应会话组和事件组。

## Worktree

Worktree 操作需要 `projectID`。创建和刷新会从项目保存的规范检出加载配置和插件。列表只读取已保存的清单；移除会激活规范插件并使用记录的策略，若该策略不可用则失败。

```ts
const projectID = session.projectID
const worktree = await opencode.worktree.create({ projectID, name: "task" })
await opencode.worktree.refresh({ projectID })
await opencode.worktree.remove({ projectID, directory: worktree.directory, force: false })
```

刷新会使用所有可用策略，在已知检出根目录中发现 worktree。通过[插件的 worktree 转换](../plugins/server/index.md#worktrees)注册自定义策略。

## 流式事件

```ts
for await (const event of opencode.events.subscribe()) {
  console.log(event.type)
}
```

通过生成的请求选项传入 `AbortSignal`，或退出迭代以取消其响应体。

## 自定义

通过注册插件来自定义你的 OpenCode 实例。将插件传给 `OpenCode.create()`，以便在嵌入式宿主启动时自定义 agent、模型、工具及其他行为：

```ts
import { Plugin } from "@opencode/plugin"
import { OpenCode } from "@opencode/sdk"

const plugin = Plugin.define({
  id: "customize-agent",
  async setup(ctx) {
    await ctx.agent.transform((agents) => {
      agents.update("build", (agent) => {
        agent.description = "Builds features and fixes bugs for our team"
      })
    })
  },
})

await using opencode = await OpenCode.create({ plugins: [plugin] })
```

调用 `await opencode.plugin(plugin)` 可在启动后注册其他插件。

有关插件 hooks、转换、工具以及完整的插件上下文，请参阅[完整插件文档](../plugins/server/index.md)。
