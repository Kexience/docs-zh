---
source_url: https://opencode.ai/docs/build/plugins/rpc/
source_hash: sha256:7eb60871ba217929f31e8e7cd4446452e336f42de6bd471ab9b8db3cffa62efb
translated_at: 2026-11-29T10:21:28+08:00
translation_version: 3
---

# 插件 RPC

插件可以暴露在服务器上运行的自定义方法和事件，其他插件或客户端可以调用它们。

## 定义

使用 `Rpc.define` 列出 RPC 的方法、错误和事件。

```ts title="src/rpc.ts"
import { Rpc } from "@opencode/plugin/rpc"

export const Acme = Rpc.define({
  id: "acme",
  methods: {
    search: {
      input: {
        type: "object",
        properties: { query: { type: "string" } },
        required: ["query"],
        additionalProperties: false,
      },
      output: {
        type: "object",
        properties: { text: { type: "string" } },
        required: ["text"],
        additionalProperties: false,
      },
      errors: {
        not_found: {
          type: "object",
          properties: { query: { type: "string" } },
          required: ["query"],
          additionalProperties: false,
        },
      },
    },
  },
  events: {
    updated: {
      schema: {
        type: "object",
        properties: {
          itemID: { type: "string" },
          text: { type: "string" },
        },
        required: ["itemID", "text"],
        additionalProperties: false,
      },
    },
  },
})
```

### 验证

RPC 定义描述方法、事件和错误的输入输出形状。它支持两种 schema 格式：

- JSON Schema，简单且无需依赖。
- 任何符合 Standard Schema 的验证器
  - Zod
  - Valibot
  - ArkType

### 输入和输出

每个方法都需要为其参数提供 `input` schema，为其返回值提供 `output` schema。当方法不接受或返回任何值时，使用空对象 schema，以 `{}` 调用并返回 `{}`：

```ts
refresh: {
  input: { type: "object", additionalProperties: false },
  output: { type: "object", additionalProperties: false },
}
```

返回 `undefined` 的方法会以 `rpc.invalid_output` 失败。

```ts
search: {
  input: {
    type: "object",
    properties: { query: { type: "string" } },
    required: ["query"],
  },
  output: {
    type: "object",
    properties: { text: { type: "string" } },
    required: ["text"],
  },
}
```

在 TypeScript 中，JSON Schema 的值是 `unknown`，因此在使用前需要收窄类型。Standard Schema 会推断输入和输出类型。

### 错误

为方法添加 `errors` 映射来表示预期失败。每个键成为错误的 `type`，其 schema 定义错误的 `data`。

```ts
errors: {
  not_found: {
    type: "object",
    properties: { query: { type: "string" } },
    required: ["query"],
    additionalProperties: false,
  },
}
```

以 `rpc.` 开头的错误名称由 OpenCode 保留。

### 事件

将事件添加到顶层 `events` 映射。每个事件都有一个 schema，用于描述发送给订阅者的数据。该映射是必需的；RPC 没有事件时使用 `events: {}`。

事件数据必须是对象。没有数据时使用空对象 schema：

```ts
events: {
  refreshed: {
    schema: { type: "object", additionalProperties: false },
  },
}
```

标量、数组、`null` 和 `undefined` 都不是有效的事件数据。

## 实现

在 `setup` 内注册实现：

```ts title="src/index.ts"
import { Plugin } from "@opencode/plugin"
import { Acme } from "./rpc.js"

export default Plugin.define({
  id: "acme-plugin",
  async setup(ctx) {
    const registration = await ctx.rpc.register(Acme, {
      search: async (input, context) => {
        const { query } = input as { query: string }
        const text = await findText(query, { signal: context.signal })
        if (!text) return context.error("not_found", "Result not found", { query })
        return { text }
      },
    })

    const acme = ctx.rpc(Acme)
    const result = await acme.search({ query: "hello" })

    await registration.events.emit("updated", { itemID: "item-1", text: "ready" })
  },
})
```

注册 RPC 后，同一插件可以通过 `ctx.rpc(Acme)` 调用它。

第二个参数包含用于取消的 `signal`，以及用于声明错误的 `context.error(...)`。你可以返回或抛出该错误。

一个插件可以注册多个 RPC。释放注册项会将其移除。

## 调用

RPC 注册后，可以通过 HTTP 或从其他插件调用。

### HTTP

创建一个 OpenCode 客户端，然后使用 `client.rpc` 为 RPC 创建子客户端：

```ts
import { OpenCode } from "@opencode/client"
import { Acme } from "opencode-acme-plugin/rpc"

const client = OpenCode.make({
  baseUrl: "http://localhost:4096",
})

const acme = client.rpc(Acme)
const result = await acme.search({ query: "hello" })
```

### 插件

插件已经拥有 OpenCode 客户端。例如，TUI 插件可以从 `context.client` 创建相同的 RPC 子客户端：

```ts title="src/tui.ts"
import { Plugin } from "@opencode/plugin/tui"
import { Acme } from "opencode-acme-plugin/rpc"

export default Plugin.define({
  id: "acme-tui",
  async setup(context) {
    const acme = context.client.rpc(Acme)
    const result = await acme.search({ query: "hello" })
    console.log(result)
  },
})
```

[GUI 插件](../gui/index.md) 从 `ctx.client` 读取桌面应用自身服务器的客户端：

```tsx title="src/gui.tsx"
import { Command, Plugin } from "@opencode/plugin/gui"
import { Acme } from "opencode-acme-plugin/rpc"

export default Plugin.define({
  setup(ctx) {
    ctx.add(Command, {
      id: "search",
      title: "Search Acme",
      run: async () => {
        const result = await ctx.client.rpc(Acme).search({ query: "hello" })
        console.log(result)
      },
    })
  },
})
```

在调用处读取 `ctx.client`：它在服务器重启后会变化。当服务器不可达时，每次调用都会被拒绝。

### 订阅

使用 `events.on` 注册回调，并在不再需要监听器时取消订阅：

```ts
const unsubscribe = acme.events.on("updated", (event) => {
  console.log(event.type, event.location.directory, event.data.text)
})

unsubscribe()
```

对于异步可迭代对象，使用 `events.subscribe("updated")`：

```ts
for await (const event of acme.events.subscribe("updated")) {
  console.log(event.data.text)
}
```

事件订阅仅限实时，因此断开的订阅者会错过事件。

- 使用本地名称订阅，例如 `updated`。
- 接收到的类型带有前缀，例如 `rpc.acme.updated`。
- 每个事件包含 `data` 和 `location`。
- 插件卸载时会关闭其订阅。

外部客户端会接收来自每个位置的事件，因此需要时请检查 `event.location`。服务器插件仍然需要配置并运行。
