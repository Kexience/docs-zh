---
source_url: https://opencode.ai/docs/build/client/effect/
source_hash: sha256:e88d99c180a67229829b08016bc3b0eb17cfea476f1eb1b172f9f965f626e7a5
translated_at: 2026-11-22T10:22:17+08:00
translation_version: 2
---

# Effect 客户端

`@opencode/client/effect` 是 OpenCode HTTP API 的 Effect 原生客户端。它返回类型化的 Effect 和 Stream，并将响应解码为 OpenCode schema 值。

```sh
bun add @opencode/client effect@4.0.1
```

## 创建客户端

使用服务器 URL 创建客户端，然后调用按 API 资源分组的方法。

```ts
import { AbsolutePath, Location, OpenCode } from "@opencode/client/effect"
import { Effect } from "effect"
import { FetchHttpClient } from "effect/http"

const program = Effect.gen(function* () {
  const client = yield* OpenCode.make({ baseUrl: "http://localhost:4096" })
  const session = yield* client.session.create({
    location: Location.Ref.make({ directory: AbsolutePath.make("/workspace") }),
  })
  yield* client.session.prompt({
    sessionID: session.id,
    text: "Review the current changes",
  })
  return session
})

const session = await Effect.runPromise(program.pipe(Effect.provide(FetchHttpClient.layer)))
```

## 请求头与请求

在提供的 `HttpClient` 上配置默认请求头。原生操作使用常规 Effect 中断进行取消。RPC 方法还接受按调用传入的 location、header 和 signal 选项。

{/* prettier-ignore */}
```ts
import { HttpClient, HttpClientRequest } from "effect/http"

const httpClient = yield* HttpClient.HttpClient
const client = yield* OpenCode.make({ baseUrl: "https://opencode.example.com" }).pipe(
  Effect.provideService(
    HttpClient.HttpClient,
    HttpClient.mapRequest(httpClient, (request) =>
      HttpClientRequest.setHeaders(request, { authorization: `Bearer ${process.env.OPENCODE_TOKEN}` }),
    ),
  ),
)

const sessions = yield* client.session.list()
```

## 流式事件

`event.subscribe()` 和 `experimental.session.log()` 等流式操作会返回 Effect Stream。

{/* prettier-ignore */}
```ts
import { Effect, Stream } from "effect"

yield* client.event
  .subscribe()
  .pipe(Stream.runForEach((event) => Effect.logInfo("OpenCode event", { type: event.type })))
```

每个客户端的原生与 RPC 事件 Stream 共享一个惰性连接。构造 Stream 不会建立连接；消费它才会。停止一个消费者不会影响其他消费者继续运行；最后一个消费者离开时会关闭源。源的 EOF 或失败会结束当前订阅，不会自动重试或重放。较晚加入的原生消费者会在实时事件前收到当前连接标记。

## 插件 RPC

使用与 Promise 客户端和服务器插件相同的共享契约：

{/* prettier-ignore */}
```ts
import { Acme } from "opencode-acme-plugin/rpc"

const acme = client.rpc(Acme)
const result = yield* acme.search({ query: "hello" }, { location: { directory: "/workspace" } })

yield* acme.events
  .subscribe("updated")
  .pipe(
    Stream.runForEach((event) =>
      Effect.logInfo("Plugin event", { type: event.type, location: event.location, text: event.data.text }),
    ),
  )
```

方法参数和结果从契约推断。第二个可选参数包含 `location`、`signal` 和 `headers`；省略 location 时使用常规请求默认值。调用会随消费它的 Effect 一起被中断。方法错误映射会在 Effect 错误通道中推断。已声明的错误通过其数据 schema 解码。类型化子客户端移除了通用 HTTP RPC 错误包装器；保留的 `rpc.*` 类型用于标识框架故障。

RPC 事件是类型化的 Stream，而不是回调风格的 `on` 监听器。它们接收来自所有 location 的该 RPC 事件，每个事件都带有必需的 `location` 和常规的带前缀类型，例如 `rpc.acme.updated`。这不同于服务器插件句柄，后者固定在其自身的 location。有关定义、schema、注册和实时订阅语义，请参阅 [Effect 插件 RPC](../../plugins/effect/rpc/index.md)。

## 本地后台服务

仅支持 Node 的 `@opencode/client/effect/service` 入口点以 Effect 形式发现、启动、认证并停止本地后台服务。

```sh
bun add @effect/platform-node@4.0.1
```

为已确保的服务创建经过认证的客户端。

```ts
import { NodeFileSystem } from "@effect/platform-node"
import { OpenCode } from "@opencode/client/effect"
import { Service } from "@opencode/client/effect/service"
import { Effect } from "effect"
import { FetchHttpClient, HttpClient, HttpClientRequest } from "effect/http"

const program = Effect.gen(function* () {
  const endpoint = yield* Service.ensure()
  const httpClient = yield* HttpClient.HttpClient
  const client = yield* OpenCode.make({ baseUrl: endpoint.url }).pipe(
    Effect.provideService(
      HttpClient.HttpClient,
      HttpClient.mapRequest(httpClient, (request) =>
        HttpClientRequest.setHeaders(request, Service.headers(endpoint) ?? {}),
      ),
    ),
  )
  return yield* client.server.info()
})

const health = await Effect.runPromise(
  program.pipe(Effect.provide(FetchHttpClient.layer), Effect.provide(NodeFileSystem.layer)),
)
```

只发现而不启动，或停止精确匹配的已注册服务。

{/* prettier-ignore */}
```ts
const endpoint = yield* Service.discover()
yield* Service.stop()
```
