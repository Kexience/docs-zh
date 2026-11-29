---
source_url: https://opencode.ai/docs/build/plugins/effect/rpc/
source_hash: sha256:3da69989153f34971c3ac0ee234a862679f6f8152521b03794a36a4074e8d0c0
translated_at: 2026-11-29T10:21:28+08:00
translation_version: 3
---

# Effect 插件 RPC

Effect 插件可以暴露返回类型化 Effect 和 Stream 的方法与事件。

## 定义

使用 `Rpc.define` 配合 Effect Schema 定义 RPC。

```ts title="src/rpc.ts"
import { Rpc } from "@opencode/plugin/rpc"
import { Schema } from "effect"

export const Acme = Rpc.define({
  id: "acme",
  methods: {
    search: {
      input: Schema.Struct({ query: Schema.String }),
      output: Schema.Struct({ text: Schema.String }),
      errors: {
        not_found: Schema.Struct({ query: Schema.String }),
      },
    },
  },
  events: {
    updated: {
      schema: Schema.Struct({ itemID: Schema.String, text: Schema.String }),
    },
  },
})
```

### 校验

Effect Schema 会校验值并推断其 TypeScript 类型。

```ts
input: Schema.Struct({ query: Schema.String })
```

也支持 JSON Schema 和 Standard Schema。

### 输入与输出

使用 `input` 表示方法参数，使用 `output` 表示其返回值。两者都是必需的。当方法不接受或返回任何值时，使用 `Schema.Struct({})`，以 `{}` 调用并返回 `{}`。

```ts
search: {
  input: Schema.Struct({ query: Schema.String }),
  output: Schema.Struct({ text: Schema.String }),
}
```

### 错误

将预期失败添加到 `errors`。每个键都会成为错误的 `type`。

```ts
errors: {
  not_found: Schema.Struct({ query: Schema.String }),
}
```

### 事件

将事件添加到顶层 `events` 映射。事件数据必须是对象。该映射是必需的；RPC 没有事件时使用 `events: {}`。

```ts
events: {
  updated: {
    schema: Schema.Struct({ itemID: Schema.String, text: Schema.String }),
  },
}
```

## 实现

在插件的 Effect 中注册实现：

```ts title="src/index.ts"
import { Plugin } from "@opencode/plugin/effect"
import { Effect } from "effect"
import { Acme } from "./rpc.js"

export default Plugin.define({
  id: "acme-effect-plugin",
  effect: (ctx) =>
    Effect.gen(function* () {
      const registration = yield* ctx.rpc.register(Acme, {
        search: ({ query }, context) =>
          findText(query).pipe(
            Effect.flatMap((text) =>
              text
                ? Effect.succeed({ text })
                : Effect.fail(context.error("not_found", "Result not found", { query })),
            ),
          ),
      })

      const acme = ctx.rpc(Acme)
      const result = yield* acme.search({ query: "hello" })

      yield* registration.events.emit("updated", { itemID: "item-1", text: result.text })
    }).pipe(Effect.orDie),
})
```

错误映射会成为每个方法 Effect 的错误类型。使用 `context.error(...)` 创建声明过的错误。

## 调用

RPC 注册后，即可通过 HTTP 或从另一个插件中调用。

### HTTP

创建 Effect 客户端，然后创建 RPC 子客户端：

```ts
import { OpenCode } from "@opencode/client/effect"
import { Effect } from "effect"
import { FetchHttpClient } from "effect/http"
import { Acme } from "opencode-acme-plugin/rpc"

const program = Effect.gen(function* () {
  const client = yield* OpenCode.make({ baseUrl: "http://localhost:4096" })
  const acme = client.rpc(Acme)
  return yield* acme.search({ query: "hello" })
})

const result = await Effect.runPromise(program.pipe(Effect.provide(FetchHttpClient.layer)))
```

### 插件

另一个 Effect 插件可以从其上下文创建本地子客户端：

```ts
import { Effect } from "effect"

effect: (ctx) =>
  Effect.gen(function* () {
    const acme = ctx.rpc(Acme)
    const result = yield* acme.search({ query: "hello" })
    yield* Effect.logInfo(result.text)
  }).pipe(Effect.orDie)
```

### 订阅

RPC 事件是 Stream。按事件名称订阅，并在作用域 fiber 中运行该 Stream：

{/* prettier-ignore */}
```ts
import { Effect, Stream } from "effect"

const acme = ctx.rpc(Acme)

yield* acme.events.subscribe("updated").pipe(
  Stream.runForEach((event) => Effect.logInfo(event.data.text)),
  Effect.forkScoped,
)
```

订阅仅实时有效，并在 Stream 消费停止时关闭。
